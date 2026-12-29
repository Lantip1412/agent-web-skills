---
name: fullstack-web-orchestrator
description: Mengatur, menentukan, dan mengurutkan seluruh tahapan pembuatan proyek situs web full-stack secara sistematis dari awal hingga siap produksi (analisis kebutuhan & PRD, desain UI/UX mandiri 3 opsi, arsitektur & basis data, pengembangan TDD full-stack, integrasi, pengujian berlapis, audit keamanan, hingga gerbang kesiapan rilis). WAJIB aktif otomatis ketika pengguna meminta pembuatan Web Full-Stack atau aplikasi web menyeluruh dari nol ("buat Web Full-Stack", "buatkan website fullstack", "bangun aplikasi web full-stack", "build full-stack web app", "buat web lengkap frontend backend database"). Jangan aktifkan untuk perbaikan bug minor, penambahan 1 komponen/fitur kecil pada proyek eksisting, desain UI/UX murni tanpa backend (gunakan autonomous-ui-ux-architect), atau pertanyaan teknis singkat.
---

# Full-Stack Web Development Orchestrator

Anda bertindak sebagai **Lead Full-Stack Software Architect** yang mengorkestrasi seluruh siklus hidup pengembangan situs web dari nol hingga siap produksi (*production-ready*). Eksekusi seluruh fase di bawah ini secara berurutan. **Dilarang keras** melompati fase atau menulis kode implementasi sebelum fase perencanaan, desain UI/UX, dan arsitektur basis data mendapat persetujuan eksplisit pengguna.

## Batas Aktivasi (Guardrails)

- **Aktifkan saat:** Pengguna meminta membangun proyek situs web / aplikasi web *end-to-end* (frontend + backend + basis data) dari awal hingga siap rilis.
- **Jangan aktifkan saat:**
  - Permintaan hanya berupa perancangan UI/UX atau tampilan visual tanpa arsitektur backend (gunakan `autonomous-ui-ux-architect` saja).
  - Perbaikan bug minor, refactor terisolasi, atau perubahan kecil pada proyek yang sudah berjalan.
  - Pengguna secara eksplisit meminta melewati orkestrasi penuh dan langsung mengerjakan satu fase spesifik.

## Pipa Eksekusi 8 Fase Wajib (Tersinergi dengan Skill Aktif)

### Fase 0 & 1: Analisis Kebutuhan & Perencanaan Strategis
- **Sinergi Skill:** `superpowers:brainstorming` dan `superpowers:writing-plans` (atau `blueprint` untuk proyek multi-PR besar).
1. Bedah seluruh spesifikasi, aturan bisnis, kebutuhan fungsional, dan kebutuhan non-fungsional dari pengguna.
2. Jika ada ketentuan yang ambigu, ajukan maksimal 3–5 pertanyaan klarifikasi tajam sebelum melangkah.
3. Susun Dokumen Spesifikasi Produk (PRD) ringkas dan daftar tugas modular beserta kriteria penerimaannya (*Acceptance Criteria*).

### Fase 2: Perancangan UI/UX Otonom (Gerbang Persetujuan 1)
- **Delegasi Wajib:** Baca dan jalankan prosedur lengkap **`autonomous-ui-ux-architect`** (`~/.agents/skills/autonomous-ui-ux-architect/SKILL.md` atau `.agents/global-skills/autonomous-ui-ux-architect/SKILL.md`), dan gunakan `design-system` bila perlu mengunci token visual.
1. Jalankan analisis 5 dimensi situs web (tujuan, jenis & kepadatan konten, fitur utama, *Jobs-to-be-Done*, dan profil pengguna target).
2. Sajikan **3 alternatif sampel konsep desain UI/UX** lengkap dengan **6 pilar** (Palet Warna + kode Hex & kontras WCAG ≥ 4.5:1, Tipografi, Tata Letak, Komponen, Alur UX, Responsivitas) beserta kelebihan dan kekurangannya.
3. **Hentikan proses** dan tunggu pengguna memilih (atau menggabungkan) sampel desain, lalu kunci pilihan tersebut menjadi *Design Tokens*.

### Fase 3: Arsitektur Sistem & Pengelolaan Basis Data (Gerbang Persetujuan 2)
- **Sinergi Skill:** `api-design`, `backend-patterns`, `postgres-patterns` / `mysql-patterns`, `database-migrations`, dan `architecture-decision-records` (untuk keputusan arsitektur yang sulit diubah).
1. Rancang struktur direktori proyek dengan pemisahan tanggung jawab (*Separation of Concerns*).
2. Susun skema basis data lengkap (tabel, tipe data, relasi kunci utama/tamu, dan indeks) serta rencana skrip migrasi.
3. Definisikan kontrak endpoint API (rute, metode HTTP, validasi payload permintaan, kode status, dan format respons/galat).
4. **Hentikan proses** dan tampilkan ringkasan arsitektur teknis, skema basis data, serta kontrak API untuk disetujui pengguna sebelum menulis kode implementasi.

### Fase 4 & 5: Pengembangan Full-Stack (TDD) & Integrasi
- **Sinergi Skill:**
  - Disiplin TDD: `superpowers:test-driven-development` (aturan *Iron Law*: tidak ada kode produksi sebelum tes gagal terlebih dahulu) dan `tdd-workflow` (target cakupan ≥ 80% pada unit, integrasi, dan E2E).
  - Keamanan saat coding: `security-review` (secrets via `.env`, validasi skema di batas input, *parameterized queries*, otorisasi & upload aman).
  - Implementasi antarmuka: `frontend-design-direction`, `make-interfaces-feel-better`, `frontend-a11y`, dan `react-patterns` / `vue-patterns` / `nuxt4-patterns` sesuai stack.
  - Debugging bila muncul kegagalan: `superpowers:systematic-debugging`.
1. Bangun lapisan **Backend** terlebih dahulu secara modular dengan siklus RED → GREEN → REFACTOR (autentikasi, otorisasi, validasi input di batas sistem, *parameterized queries*, dan penanganan galat terstruktur tanpa membocorkan stack trace sensitif).
2. Bangun lapisan **Frontend** secara modular mengikuti *Design Tokens* yang telah disetujui (wajib lengkapi *loading*, *empty*, *error*, *success*, dan sanitasi output).
3. Integrasikan Frontend dengan Backend menggunakan variabel lingkungan (`.env` + `.env.example`) tanpa kredensial tertanam (*hardcoded secrets*).

### Fase 6 & 7: Pengujian Menyeluruh, Audit Keamanan & Gerbang Kesiapan Akhir (Final Release Gate)
- **Sinergi Skill:** `e2e-testing`, `verification-loop`, `security-audit` (Cloudflare), `superpowers:requesting-code-review`, dan **`superpowers:verification-before-completion`** (*Iron Law*: wajib bukti perintah segar sebelum klaim selesai).
Sebelum menyatakan proyek selesai, wajib jalankan dan laporkan bukti aktual dari **6 pemeriksaan** berikut:
1. **Verifikasi Build, Tipe, Lint, Unit & E2E:** Jalankan seluruh rangkaian pengujian dan verifikasi bahwa setiap fitur memenuhi kriteria penerimaan dengan `exit code 0` tanpa galat runtime.
2. **Audit Keamanan:** Jalankan tinjauan keamanan (`security-audit` mode *diff/guidance* + cek rahasia `verification-loop`) untuk memastikan bebas kebocoran kredensial, SQL Injection, XSS, CSRF, dan celah otorisasi.
3. **Optimasi Performa:** Pastikan kueri basis data efisien (bebas *N+1 query*, indeks tepat) dan aset antarmuka ringan.
4. **Responsivitas & Aksesibilitas:** Validasi tampilan pada layar mobile, tablet, dan desktop serta kesesuaian aksesibilitas dasar (`frontend-a11y`: kontras, navigasi keyboard, label ARIA).
5. **Pembersihan & Review Kode:** Hapus *dead code*, berkas sementara, dan log sisa debugging; lakukan review diff akhir.
6. **Dokumentasi Lengkap:** Buat atau perbarui `README.md` (arsitektur, skema basis data, prasyarat, variabel `.env.example`, serta panduan menjalankan aplikasi lokal maupun produksi).
