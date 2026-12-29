---
description: Aktifkan otomatis skill fullstack-web-orchestrator setiap kali pengguna meminta pembuatan Web Full-Stack atau aplikasi web menyeluruh dari nol (frontend, backend, dan basis data) sebelum menulis kode apa pun.
---

# Aturan Pemicu Otomatis — `fullstack-web-orchestrator`

## Kapan Aturan Ini Aktif Otomatis
Aktifkan skill `fullstack-web-orchestrator` secara otomatis (tanpa perlu pengguna menyebut nama skill-nya) apabila permintaan pengguna mencakup salah satu maksud berikut:
- Meminta pembuatan **Web Full-Stack** (misalnya: *"buat Web Full-Stack..."*, *"buatkan website fullstack..."*, *"bangun aplikasi web full-stack..."*, *"build full-stack web app..."*).
- Meminta pembuatan proyek situs web atau aplikasi web secara menyeluruh dari nol yang mencakup frontend, backend, API, dan basis data hingga siap produksi.

## Prosedur Eksekusi Wajib
1. **Baca instruksi lengkap skill** di `~/.agents/skills/fullstack-web-orchestrator/SKILL.md` sebelum menulis kode apa pun.
2. **Eksekusi 8 Fase Berurutan dengan 2 Gerbang Persetujuan Wajib:**
   - **Fase 0 & 1:** Analisis kebutuhan, maks 3–5 pertanyaan klarifikasi tajam bila ambigu, lalu PRD ringkas & Acceptance Criteria (`superpowers:brainstorming` + `superpowers:writing-plans`).
   - **Fase 2 (Gerbang Persetujuan 1 — UI/UX):** Delegasikan penuh ke `autonomous-ui-ux-architect` (5 dimensi → 3 sampel konsep 6 pilar + Hex & kontras WCAG → Pro/Kontra → tunggu pilihan pengguna, kunci jadi *Design Tokens*).
   - **Fase 3 (Gerbang Persetujuan 2 — Arsitektur & Basis Data):** Rancang struktur direktori, skema basis data, migrasi, dan kontrak endpoint API (`api-design`, `backend-patterns`, `postgres-patterns`/`mysql-patterns`, `database-migrations`, `architecture-decision-records`) → tunggu persetujuan pengguna sebelum masuk ke kode.
   - **Fase 4 & 5 (Pengembangan TDD & Integrasi):** Wajib patuhi `superpowers:test-driven-development` / `tdd-workflow`, `security-review`, `frontend-design-direction`, `make-interfaces-feel-better`, `frontend-a11y`, dan `superpowers:systematic-debugging` bila terjadi error.
   - **Fase 6 & 7 (Final Release Gate):** Wajib laporkan bukti nyata dari `e2e-testing`, `verification-loop`, `security-audit` (Cloudflare), `superpowers:requesting-code-review`, dan `superpowers:verification-before-completion` + dokumentasi `README.md`.

## Pemisahan Pemicu & Pengecualian (Batas Aman)
- **Hanya UI/UX atau tampilan web tanpa backend:** Gunakan `autonomous-ui-ux-architect` saja (jangan memicu 8 fase full-stack).
- **Jangan aktifkan** untuk perbaikan bug minor, penambahan satu fitur/komponen kecil pada proyek eksisting, refactor terisolasi, atau ketika pengguna secara eksplisit meminta langsung menulis kode untuk bagian tertentu saja.
