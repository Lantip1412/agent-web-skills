#!/usr/bin/env python3
"""
Post-update / post-upgrade skill filter and integrity verifier for workspace (auto-resolved from script path).

Usage:
  python .agents/scripts/apply-skill-filter.py --dry-run
  python .agents/scripts/apply-skill-filter.py --apply
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import sys
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = WORKSPACE_ROOT / ".agents" / "skills"
GLOBAL_SKILLS_DIR = Path.home() / ".agents" / "skills"
LOCK_FILE = WORKSPACE_ROOT / "skills-lock.json"
POLICY_FILE = WORKSPACE_ROOT / ".agents" / "skill-filter-policy.json"
BACKUP_DIR = WORKSPACE_ROOT / ".agents" / ".backups"


def load_policy() -> dict:
    if not POLICY_FILE.exists():
        print(f"ERROR: Policy file not found: {POLICY_FILE}", file=sys.stderr)
        sys.exit(2)
    return json.loads(POLICY_FILE.read_text(encoding="utf-8"))


def is_explicitly_deprecated(skill_dir: Path) -> bool:
    sm = skill_dir / "SKILL.md"
    if not sm.exists():
        return False
    head = "\n".join(sm.read_text(encoding="utf-8", errors="replace").splitlines()[:25])
    return bool(re.search(r"(\[DEPRECATED|description:\s*>?-?\s*\r?\n?\s*DEPRECATED\b|^#\s*Deprecated\b)", head, re.I | re.M))


def find_incoming_relative_links(target_names: set[str], ignore_sources: set[str]) -> dict[str, list[str]]:
    """Return {target_skill: [referencing_skill, ...]} for ../<target>/SKILL.md links."""
    incoming: dict[str, list[str]] = {}
    for d in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        if d.name in target_names or d.name in ignore_sources:
            continue
        sm = d / "SKILL.md"
        if not sm.exists():
            continue
        txt = sm.read_text(encoding="utf-8", errors="replace")
        for m in re.finditer(r"\.\./([a-zA-Z0-9_-]+)/SKILL\.md", txt):
            ref = m.group(1)
            if ref in target_names:
                incoming.setdefault(ref, []).append(d.name)
    return incoming


def verify_workspace(protected: set[str], ignore_link_sources: set[str]) -> tuple[int, list[str]]:
    errors: list[str] = []
    if not SKILLS_DIR.exists():
        return 0, [f"Missing skills directory: {SKILLS_DIR}"]

    dirs = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir())
    dir_set = set(dirs)
    bundled_global_dir = WORKSPACE_ROOT / ".agents" / "global-skills"
    global_set = set()
    for gdir in (GLOBAL_SKILLS_DIR, bundled_global_dir):
        if gdir.exists():
            global_set.update(p.name for p in gdir.iterdir() if p.is_dir())

    # 1. Verify protected skills still exist (workspace or global ~/.agents/skills)
    missing_protected = sorted(p for p in protected if p not in dir_set and p not in global_set)
    for mp in missing_protected:
        errors.append(f"PROTECTED SKILL MISSING: {mp}")

    # 2. Verify YAML frontmatter and broken relative links
    for name in dirs:
        sm = SKILLS_DIR / name / "SKILL.md"
        if not sm.exists():
            errors.append(f"MISSING SKILL.md: {name}")
            continue
        txt = sm.read_text(encoding="utf-8", errors="replace")
        if not re.match(r"^---\s*\r?\n.*?\bname\s*:.*?\r?\n---", txt, re.S):
            errors.append(f"INVALID FRONTMATTER: {name}")
        if name not in ignore_link_sources:
            for m in re.finditer(r"\.\./([a-zA-Z0-9_-]+)/SKILL\.md", txt):
                ref = m.group(1)
                if ref not in dir_set:
                    errors.append(f"BROKEN RELATIVE LINK: {name} -> {m.group(0)}")

    # 3. Verify skills-lock.json sync
    if LOCK_FILE.exists():
        try:
            lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
            lock_keys = sorted(lock.get("skills", {}).keys())
            if lock_keys != dirs:
                extra_lock = sorted(set(lock_keys) - dir_set)
                extra_dirs = sorted(dir_set - set(lock_keys))
                errors.append(
                    f"LOCKFILE OUT OF SYNC: extra_in_lock={extra_lock[:10]} extra_in_dirs={extra_dirs[:10]}"
                )
        except Exception as e:
            errors.append(f"INVALID skills-lock.json: {e}")

    return len(dirs), errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply persistent skill deduplication filter.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Report what would be removed without modifying files (default).")
    mode.add_argument("--apply", action="store_true", help="Remove blocked/deprecated skills and sync skills-lock.json.")
    args = parser.parse_args()
    do_apply = args.apply

    policy = load_policy()
    blocked_map: dict = policy.get("blocked_standalone_skills", {})
    protected: set[str] = set(policy.get("protected_skills", []))
    ignore_sources: set[str] = set(policy.get("known_non_critical_cross_links", []))

    existing_dirs = sorted(p.name for p in SKILLS_DIR.iterdir() if p.is_dir()) if SKILLS_DIR.exists() else []
    existing_set = set(existing_dirs)

    # Identify blocked skills currently present
    present_blocked = [name for name in sorted(blocked_map) if name in existing_set and name not in protected]

    # Identify any NEW explicitly deprecated skills not yet in policy
    new_deprecated = [
        name for name in existing_dirs
        if name not in blocked_map and name not in protected and is_explicitly_deprecated(SKILLS_DIR / name)
    ]

    candidate_removals = sorted(set(present_blocked + new_deprecated))

    # Safety check: do not auto-remove any skill referenced via ../<skill>/SKILL.md by a kept skill
    incoming = find_incoming_relative_links(set(candidate_removals), ignore_sources)
    safe_removals = []
    held_for_safety = {}
    for name in candidate_removals:
        if name in incoming:
            held_for_safety[name] = incoming[name]
        else:
            safe_removals.append(name)

    print(f"=== Skill Filter Policy Check ({'APPLY' if do_apply else 'DRY-RUN'}) ===")
    print(f"Workspace skills scanned : {len(existing_dirs)}")
    print(f"Blocked skills found     : {len(present_blocked)}")
    print(f"New DEPRECATED detected  : {len(new_deprecated)}")
    if held_for_safety:
        print(f"Held back (cross-linked) : {held_for_safety}")

    if safe_removals:
        print("\nSkills scheduled for removal:")
        for name in safe_removals:
            reason = blocked_map.get(name, {}).get("reason", "Auto-detected DEPRECATED skill")
            print(f"  - {name}: {reason}")
    else:
        print("\nNo blocked or deprecated skills need removal.")

    if do_apply and (safe_removals or LOCK_FILE.exists()):
        if LOCK_FILE.exists() and safe_removals:
            BACKUP_DIR.mkdir(parents=True, exist_ok=True)
            ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
            backup_file = BACKUP_DIR / f"skills-lock.{ts}.json"
            shutil.copy2(LOCK_FILE, backup_file)
            print(f"\nBacked up lockfile -> {backup_file}")

        for name in safe_removals:
            shutil.rmtree(SKILLS_DIR / name)

        if LOCK_FILE.exists():
            lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
            skills_map = lock.get("skills", {})
            current_dirs = {p.name for p in SKILLS_DIR.iterdir() if p.is_dir()}
            stale_keys = [k for k in list(skills_map.keys()) if k not in current_dirs]
            for k in stale_keys:
                del skills_map[k]
            if stale_keys:
                lock["skills"] = dict(sorted(skills_map.items()))
                LOCK_FILE.write_text(json.dumps(lock, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
                print(f"Synced skills-lock.json (removed {len(stale_keys)} entries).")

    # Final integrity verification
    total_remaining, errors = verify_workspace(protected, ignore_sources)
    print(f"\n=== Integrity Verification ===")
    print(f"Total workspace skills   : {total_remaining}")
    print(f"Protected skills checked : {len(protected)}")
    print(f"Integrity issues found   : {len(errors)}")
    for err in errors:
        print(f"  [!] {err}")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
