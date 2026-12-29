# Agent Web Skills — Ekosistem *Skill*, Aturan, dan Filter Agen Pengembang Web

Repositori terpusat yang menghimpun seluruh ***skill* agen pengembang web yang telah terfilter dan terverifikasi**, lengkap dengan aturan global (`GEMINI.md`), aturan ruang kerja (`AGENTS.md`), aturan pemicu otomatis (`.agents/rules/`), kebijakan deduplikasi (`.agents/skill-filter-policy.json`), skrip verifikasi integritas (`.agents/scripts/apply-skill-filter.py`), serta dua *skill* orkestrasi kustom (`autonomous-ui-ux-architect` dan `fullstack-web-orchestrator`).

---

## Ringkasan Status Verifikasi

| Komponen | Jumlah / Status | Keterangan |
| :--- | :---: | :--- |
| ***Skill* Ruang Kerja (`.agents/skills/`)** | **568 *skill*** | 100% lolos validasi *YAML frontmatter*, tautan relatif, dan sinkronisasi `skills-lock.json`. |
| ***Skill* Kustom Global (`.agents/global-skills/`)** | **2 *skill*** | `autonomous-ui-ux-architect` dan `fullstack-web-orchestrator`. |
| **Berkas Aturan Otomatis (`.agents/rules/`)** | **4 berkas** | Filter pembaruan *skill*, pemicu UI/UX, pemicu *Full-Stack*, dan pemicu Git/GitHub. |
| ***Skill* Terblokir dalam Kebijakan Filter** | **38 *skill*** | Daftar permanen *skill* usang (*deprecated*), duplikat semantik, atau khusus CLI lain. |
| ***Skill* Terlindungi (*Protected*)** | **38 *skill*** | Dijamin tidak terhapus oleh filter otomatis (termasuk tautan silang aktif). |
| **Masalah Integritas (`apply-skill-filter.py`)** | **0 masalah** | Terverifikasi melalui `python .agents/scripts/apply-skill-filter.py --dry-run`. |
| **Pemindaian Privasi & Rahasia** | **0 kebocoran** | Bebas berkas `.env`, kredensial, data pribadi, dan jalur lokal spesifik pengguna. |

---

## Struktur Repositori

```text
.
├── GEMINI.md                                  # Aturan prioritas global (EYD/KBBI, Privacy First, Confirm-Before-Execute, Isolasi Folder Tugas)
├── AGENTS.md                                  # Aturan utama ruang kerja Agent Web Developer
├── skills-lock.json                           # Berkas kunci sinkronisasi 568 skill ruang kerja
├── README.md                                  # Ringkasan repositori dan panduan cepat
├── .gitignore                                 # Daftar pengecualian berkas cadangan, kredensial, dan cache
├── .agents/
│   ├── skill-filter-policy.json               # Kebijakan filter permanen (38 blocked, 38 protected, rubrik 15 poin)
│   ├── scripts/
│   │   └── apply-skill-filter.py              # Skrip deterministik filter deduplikasi & verifikasi integritas
│   ├── rules/
│   │   ├── skill-upgrade-filter.md            # Prosedur filter otomatis setiap kali update/upgrade skill
│   │   ├── ui-ux-architect-auto-trigger.md    # Aturan aktivasi otomatis autonomous-ui-ux-architect
│   │   ├── fullstack-web-orchestrator-auto-trigger.md # Aturan aktivasi otomatis fullstack-web-orchestrator
│   │   └── git-github-auto-trigger.md         # Aturan aktivasi otomatis Git & GitHub pada 4 momen kerja
│   ├── global-skills/
│   │   ├── autonomous-ui-ux-architect/        # Skill kustom perancangan UI/UX mandiri 3 konsep & 6 pilar
│   │   └── fullstack-web-orchestrator/        # Skill kustom orkestrasi web full-stack 8 fase & 2 gerbang
│   └── skills/                                # 568 direktori skill terfilter & terverifikasi
└── docs/
    ├── ARSITEKTUR_ATURAN_DAN_PEMICU.md        # Hierarki prioritas GEMINI.md, AGENTS.md, dan 4 aturan pemicu
    ├── PANDUAN_FILTER_DAN_VERIFIKASI.md       # Penjelasan kebijakan filter, rubrik evaluasi, dan cara pembaruan
    ├── PANDUAN_INSTALASI_PERANGKAT_BARU.md    # Langkah pemasangan ulang ekosistem di perangkat baru
    └── KATALOG_SKILL.md                       # Katalog lengkap 570 skill terverifikasi berdasarkan kategori
```

---

## Hierarki Aturan yang Berlaku

Ekosistem ini menerapkan tata kelola berlapis dari aturan paling tinggi hingga aturan operasional ruang kerja:

1. **`GEMINI.md` (Prioritas Tertinggi — Global *Always-On*):**
   - Kewajiban penggunaan bahasa Indonesia yang baik, benar, dan baku sesuai EYD serta KBBI dengan penjelasan runtut langkah demi langkah.
   - **Keamanan & Privasi Data Pribadi (*Privacy First*):** Larangan kebocoran kredensial (*zero-leak*), redaksi otomatis data pribadi (`<REDACTED>`), minimisasi data, izin eksplisit sebelum pengiriman eksternal, dan *Privacy-by-Design*.
   - **Konfirmasi Sebelum Eksekusi (*Confirm-Before-Execute*):** Agen wajib menyampaikan ringkasan pemahaman (maksud, ruang lingkup, rencana langkah, dan dampak privasi) serta menunggu persetujuan eksplisit sebelum mengubah berkas atau menjalankan perintah mutasi.
   - **Pengorganisasian Folder untuk Tugas Baru (Isolasi Folder Tugas):** Setiap tugas baru yang tidak terkait proyek sebelumnya wajib disimpan dalam folder baru tersendiri bernama deskriptif di ruang kerja yang sesuai.
2. **`AGENTS.md` (Aturan Ruang Kerja Agent Web Developer):**
   - Menghubungkan 4 mekanisme otomatisasi utama: filter pascapembaruan *skill*, aktivasi `autonomous-ui-ux-architect`, aktivasi `fullstack-web-orchestrator`, dan integrasi Git/GitHub aman.
3. **`.agents/rules/*.md` (Prosedur Operasional Rinci):**
   - Menjabarkan batas aktivasi, pengecualian (*guardrails*), serta tahapan wajib pada masing-masing alur kerja.

---

## Penggunaan Cepat

### 1. Memverifikasi Integritas *Skill* (Mode *Dry-Run*)

```powershell
python .agents/scripts/apply-skill-filter.py --dry-run
```

### 2. Menerapkan Filter Setelah Pembaruan *Skill*

Setiap kali menjalankan `npx skills update` atau `npx skills add ...`, segera jalankan:

```powershell
python .agents/scripts/apply-skill-filter.py --apply
```

Skrip akan membuat cadangan `skills-lock.json` di `.agents/.backups/`, menghapus *skill* terblokir atau berstatus *deprecated* resmi, menjaga 38 *skill* terlindungi beserta seluruh tautan relatif antar-*skill*, menyinkronkan `skills-lock.json`, dan memverifikasi *YAML frontmatter*.

---

## Dokumentasi Lengkap

Silakan baca panduan terperinci pada direktori `docs/`:
- [**Arsitektur Aturan dan Pemicu Otomatis**](docs/ARSITEKTUR_ATURAN_DAN_PEMICU.md)
- [**Panduan Sistem Filter dan Verifikasi Integritas**](docs/PANDUAN_FILTER_DAN_VERIFIKASI.md)
- [**Panduan Instalasi pada Perangkat Baru**](docs/PANDUAN_INSTALASI_PERANGKAT_BARU.md)
- [**Katalog Lengkap 570 *Skill* Terverifikasi**](docs/KATALOG_SKILL.md)
