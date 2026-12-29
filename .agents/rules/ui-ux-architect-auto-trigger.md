---
description: Aktifkan otomatis skill autonomous-ui-ux-architect setiap kali pengguna meminta pembuatan, perancangan, atau redesain UI/UX situs web sebelum menulis kode apa pun.
---

# Aturan Pemicu Otomatis — `autonomous-ui-ux-architect`

## Kapan Aturan Ini Aktif Otomatis
Aktifkan skill `autonomous-ui-ux-architect` secara otomatis (tanpa perlu pengguna menyebut nama skill-nya) apabila permintaan pengguna mencakup salah satu maksud berikut:
- Meminta pembuatan UI/UX atau tampilan untuk situs web / aplikasi web / *landing page* / *dashboard* yang akan dibuat.
- Meminta perancangan konsep visual, tata letak, palet warna, atau tipografi situs web baru.
- Meminta redesain menyeluruh terhadap tampilan situs web yang sudah ada.

## Prosedur Eksekusi Wajib
1. **Baca instruksi lengkap skill** di `~/.agents/skills/autonomous-ui-ux-architect/SKILL.md` sebelum merespons dengan konsep atau kode.
2. **Dilarang langsung menulis kode** (HTML, CSS, JS, React, Next.js, Vue, Tailwind, dll.) sebelum:
   - Tahap 1 (Analisis 5 Dimensi) selesai;
   - Tahap 2 (3 opsi konsep desain UI/UX berbeda dengan 6 pilar + kode warna Hex) disajikan;
   - Tahap 3 (Kelebihan & Kekurangan komparatif + Gerbang Persetujuan) disetujui oleh pengguna.
3. **Transisi ke Tahap Implementasi (Setelah Disetujui):**
   - Setelah pengguna memilih satu konsep (atau kombinasi elemen), barulah agen boleh menulis kode implementasi, dan dapat memadukannya dengan skill `frontend-design-direction`, `make-interfaces-feel-better`, serta `frontend-a11y`.

## Pengecualian (Batas Aman)
Jangan memicu alur 3 konsep penuh untuk:
- Perbaikan bug minor CSS/JS atau isu layout kecil.
- Edit ringan teks/copy atau satu atribut warna pada halaman yang desainnya sudah final.
- Pekerjaan murni backend, API, database, atau CLI.
- Permintaan di mana pengguna secara eksplisit meminta melewati tahap eksplorasi konsep dan langsung mengodekan spesifikasi yang sudah final.
