---
description: Terapkan filter deduplikasi skill dan verifikasi integritas otomatis setiap kali melakukan install, update, atau upgrade skill maupun ekstensi di proyek ini.
---

# Aturan Filter Otomatis Saat Update & Upgrade Skill

Setiap kali pengguna meminta atau menjalankan pembaruan, upgrade, atau penambahan skill/ekstensi (seperti `npx skills update`, `npx skills add ...`, `agy plugin ...`, atau `gemini extensions update/install`), agen **WAJIB** mengikuti prosedur berikut secara berurutan:

## 1. Sumber Kebenaran Kebijakan
- Baca kebijakan filter permanen di `.agents/skill-filter-policy.json`.
- Gunakan skrip deterministik `.agents/scripts/apply-skill-filter.py` untuk menerapkan filter dan verifikasi integritas.

## 2. Alur Wajib Setelah `npx skills update` / `npx skills add`
1. Jalankan perintah update/upgrade skill yang diminta pengguna.
2. Segera jalankan filter otomatis:
   ```powershell
   python .agents/scripts/apply-skill-filter.py --apply
   ```
   Skrip ini secara otomatis akan:
   - Membuat cadangan `skills-lock.json` di `.agents/.backups/` sebelum mengubah apa pun.
   - Menghapus kembali skill dalam daftar `blocked_standalone_skills` (38 skill duplikat/deprecated/khusus Claude Code CLI) bila ikut terpasang ulang saat upgrade.
   - Mendeteksi skill baru yang bertanda eksplisit `DEPRECATED` dan membersihkannya bila tidak dilindungi dan tidak memiliki *cross-link* aktif.
   - Menahan penghapusan skill apa pun yang masuk `protected_skills` atau dirujuk lewat *relative link* `../<skill>/SKILL.md` oleh skill yang dipertahankan.
   - Menyinkronkan `skills-lock.json` agar 100% cocok dengan folder di `.agents/skills/`.
   - Memverifikasi validitas YAML frontmatter seluruh skill tersisa.

## 3. Penyaringan Skill Baru yang Belum Ada di Kebijakan
Jika hasil update/upgrade menambahkan **skill baru** yang sebelumnya belum ada:
1. Bandingkan secara semantik dengan skill aktif di workspace maupun plugin global (`Superpowers`, `Cloudflare security-audit`, `affaan-m/ECC`, `google/skills`).
2. Evaluasi duplikat baru menggunakan 3 kriteria rubrik (masing-masing skor 1–5, maks 15):
   - Kelengkapan tahapan kerja (*step-by-step clarity*)
   - Ketegasan aturan verifikasi dan batasan keamanan (*guardrails*)
   - Kejelasan contoh dan struktur instruksi
3. **Jangan menghapus skill baru secara diam-diam** jika belum tercatat di `blocked_standalone_skills` dan bukan bertanda `DEPRECATED` resmi — tampilkan perbandingan singkatnya kepada pengguna dan minta persetujuan sebelum menambahkannya ke `.agents/skill-filter-policy.json` dan menghapusnya.

## 4. Aturan Perlindungan Bundel & Integritas
- **Jangan pernah** menghapus file satuan di dalam plugin bundel Antigravity (`~/.gemini/config/plugins/*`) atau ekstensi bundel Gemini CLI (`~/.gemini/extensions/*`).
- Untuk ekstensi Gemini CLI, hindari menginstal kembali ekstensi pada `blocked_gemini_extensions` (`claude-code-workflows`, `gemini-plan-commands`) dan jangan mencopot ekstensi dengan MCP server unik pada `protected_gemini_extensions` (seperti `gemini-cli-security`, `firebase`, `chrome-devtools-mcp`).
- Selalu laporkan ringkasan hasil filter dan status `Integrity Verification` kepada pengguna setelah selesai.
