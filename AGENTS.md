# Aturan Workspace — Agent Web Developer (`<WORKSPACE_WEB>`)

Workspace ini dikhususkan untuk kelompok **Skill Agent Web Developer** dan dikelola secara independen dari workspace **Agent Riset & Sains** (`<WORKSPACE_AKADEMIK>`). Seluruh fitur filter dan pemicu otomatis berikut berlaku aktif di workspace ini.

## 1. Manajemen & Filter Skill Otomatis

Setiap kali pengguna melakukan **install, update, atau upgrade skill/ekstensi** (misalnya `npx skills update`, `npx skills add ...`, `gemini extensions update/install`, atau pembaruan plugin) di proyek ini:

1. **Wajib Terapkan Filter Permanen:** Setelah perintah update/upgrade selesai, jalankan:
   ```powershell
   python .agents/scripts/apply-skill-filter.py --apply
   ```
2. **Kebijakan & Panduan Lengkap:** Selalu ikuti kebijakan daftar blokir/perlindungan di `.agents/skill-filter-policy.json` dan prosedur lengkap di `.agents/rules/skill-upgrade-filter.md`.
3. **Perlindungan Integritas:**
   - Jangan pernah menghapus skill yang ada pada `protected_skills` (termasuk `accessibility` karena *cross-link* dari skill React) atau memutus *relative link* `../<skill>/SKILL.md`.
   - Jangan pernah menghapus file satuan di dalam plugin bundel Antigravity (`~/.gemini/config/plugins/*`) atau ekstensi bundel Gemini CLI (`~/.gemini/extensions/*`).
   - Jika update menghadirkan skill baru yang duplikat secara semantik (belum ada di `blocked_standalone_skills`), evaluasi dengan 3 kriteria (Tahapan Kerja, Guardrails & Verifikasi, Contoh & Struktur) dan laporkan kepada pengguna sebelum menghapusnya.

## 2. Aktivasi Otomatis Skill `autonomous-ui-ux-architect` (Wajib untuk UI/UX Web)

Setiap kali pengguna meminta **membuat, merancang, mendesain, atau meredesain UI/UX / tampilan situs web** (misalnya: *"buatkan UI/UX web..."*, *"desain tampilan website..."*, *"rancang landing page/dashboard..."*, *"buatkan tampilan web dari awal"*, atau *"redesain situs web"*):

1. **Wajib Aktifkan & Baca Skill Lebih Dulu:** Sebelum menulis satu baris kode HTML/CSS/JS/React/Vue/Tailwind pun, agen **WAJIB** membaca dan mematuhi seluruh prosedur di `~/.agents/skills/autonomous-ui-ux-architect/SKILL.md` (rujukan lengkap di `.agents/rules/ui-ux-architect-auto-trigger.md`).
2. **Alur 3 Tahap Wajib Tanpa Lompat ke Kode:**
   - **Tahap 1:** Analisis 5 Dimensi Situs Web (ajukan maksimal 3 pertanyaan klarifikasi jika konteks masih sangat singkat).
   - **Tahap 2:** Susun **3 sampel konsep desain UI/UX yang berbeda** dengan bedah lengkap **6 pilar** (Palet Warna + kode Hex & kontras WCAG, Tipografi, Tata Letak, Komponen Antarmuka, UX, Responsivitas).
   - **Tahap 3:** Evaluasi **Kelebihan & Kekurangan** tiap sampel + **Gerbang Persetujuan** — tunggu pengguna memilih atau menggabungkan konsep sebelum mulai menulis kode.
3. **Pengecualian (Jangan Aktifkan):** Jangan memicu alur 3 konsep ini untuk perbaikan bug minor CSS/JS, perubahan kecil copy/warna satu elemen, refactor backend tanpa perubahan visual, atau saat pengguna secara eksplisit menyatakan sudah menetapkan desain final / meminta langsung menulis kode.

## 3. Aktivasi Otomatis Skill `fullstack-web-orchestrator` (Proyek Web Full-Stack Menyeluruh)

Setiap kali pengguna meminta **membuat Web Full-Stack** atau **membangun proyek situs web / aplikasi web menyeluruh dari nol** (misalnya: *"buat Web Full-Stack..."*, *"buatkan website fullstack..."*, *"bangun aplikasi web lengkap frontend, backend, dan database..."*, atau *"build full-stack web app"*):

1. **Wajib Aktifkan & Baca Skill Lebih Dulu:** Sebelum menulis satu baris kode pun, baca dan jalankan pipa 8 fase di `~/.agents/skills/fullstack-web-orchestrator/SKILL.md` (rujukan lengkap di `.agents/rules/fullstack-web-orchestrator-auto-trigger.md`) secara berurutan tanpa melompati 2 gerbang persetujuan (Gerbang 1: pilihan konsep UI/UX; Gerbang 2: persetujuan arsitektur, skema basis data, & kontrak API).
2. **Koordinasi dengan Skill Aktif:**
   - **Fase 0–1 (Analisis & PRD):** Sinergikan dengan `superpowers:brainstorming` & `superpowers:writing-plans`.
   - **Fase 2 (UI/UX):** Delegasikan penuh ke `autonomous-ui-ux-architect` (3 opsi konsep + 6 pilar + persetujuan).
   - **Fase 4–7 (Kode, Audit, Rilis):** Wajib mematuhi `superpowers:test-driven-development` / `tdd-workflow`, `security-review`, `security-audit` (Cloudflare), `verification-loop`, dan `superpowers:verification-before-completion`.
3. **Pemisahan Pemicu (Tidak Bentrok):** Jika permintaan hanya berfokus pada desain UI/UX atau tampilan web tanpa backend, gunakan `autonomous-ui-ux-architect` saja; jangan aktifkan `fullstack-web-orchestrator` untuk perbaikan bug minor atau perubahan kecil pada proyek eksisting.

## 4. Aktivasi Otomatis Skill Git & GitHub (Pasca-Web, Perubahan Kode, Dokumentasi, & Baca Kode)

Setelah akun GitHub CLI (`gh`) aktif, agen **WAJIB** mengaktifkan skill Git/GitHub yang relevan secara otomatis sesuai 4 kondisi berikut (rujukan lengkap di `.agents/rules/git-github-auto-trigger.md`):

1. **Selesai Membuat Web (Akhir Proyek / Fase 6–7):** Aktifkan `git-workflow`, `conventional-commit-review`, `finishing-a-development-branch`, `github-ops`, dan `pr` — periksa `.gitignore` & keamanan rahasia, verifikasi seluruh tes lulus, susun commit rapi, lalu minta konfirmasi singkat sebelum `git push`, `gh repo create`, atau `gh pr create`.
2. **Selesai Melakukan Perubahan Kode pada Kode yang Sedang Dijalankan:** Aktifkan `conventional-commit-review` dan `git-workflow` (serta `finishing-a-development-branch` bila satu branch tugas selesai) — tinjau `git status`/`git diff`, pastikan bebas rahasia & log debug, susun pesan commit sesuai konvensi repo, dan minta konfirmasi sebelum `git push`.
3. **Selesai Melakukan Dokumentasi pada Sebuah Kode:** Aktifkan `conventional-commit-review` (tipe `docs(...)`) dan `git-workflow` untuk merapikan diff serta menyiapkan/mengonfirmasi commit & push dokumentasi.
4. **Selesai Membaca Sebuah Kode (Mode *Read-Only*):** Jika berada di dalam repositori Git, gunakan mode *read-only* `git-workflow` / `github-ops` untuk menyertakan konteks branch aktif, `git status --short`, atau riwayat commit singkat file terkait (`git log -n 5 --oneline`) bila relevan — **DILARANG** memodifikasi file, membuat commit, atau `git push` pada sesi baca-saja.
5. **Guardrail Wajib:** Jangan pernah `git push` / `gh repo create` / `gh pr create` / `gh pr merge` tanpa izin eksplisit pengguna, jangan pernah meng-commit `.env` atau kredensial, dan cek `git config user.name` & `user.email` sebelum commit pertama.

