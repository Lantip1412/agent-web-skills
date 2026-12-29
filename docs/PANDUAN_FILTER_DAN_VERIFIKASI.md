# Panduan Sistem Filter dan Verifikasi Integritas *Skill*

Dokumen ini menjelaskan cara kerja sistem penyaringan permanen untuk mencegah duplikasi, menjaga kualitas instruksi agen, serta memastikan keutuhan tautan lintas-*skill*.

---

## 1. Komponen Sistem Filter

1. **Kebijakan Filter ([`.agents/skill-filter-policy.json`](../.agents/skill-filter-policy.json)):**
   - **`blocked_standalone_skills` (38 *skill*):** Daftar permanen *skill* yang diblokir karena berstatus *deprecated* resmi (Tier 1), merupakan *wrapper* pendek tanpa *guardrail*, khusus untuk CLI lain di luar Antigravity/Gemini CLI, atau duplikat semantik yang kualitasnya di bawah *skill* pengganti (Tier 2).
   - **`protected_skills` (38 *skill*):** Daftar *skill* inti dan *skill* yang memiliki ketergantungan tautan silang (seperti `accessibility`, `security-audit`, `tdd-workflow`, `autonomous-ui-ux-architect`, dan `fullstack-web-orchestrator`) yang dilindungi dari penghapusan otomatis.
   - **`blocked_gemini_extensions` (2 ekstensi) & `protected_gemini_extensions` (11 ekstensi):** Daftar tata kelola ekstensi Gemini CLI.
   - **`known_non_critical_cross_links`:** Daftar pengecualian tautan silang nonkritis yang telah diaudit.
2. **Skrip Eksekusi Deterministik ([`.agents/scripts/apply-skill-filter.py`](../.agents/scripts/apply-skill-filter.py)):**
   - Mendukung mode pemeriksaan tanpa perubahan (`--dry-run`) dan mode penerapan (`--apply`).
   - Otomatis mendeteksi akar ruang kerja relatif terhadap lokasi skrip dan memeriksa *skill* global di `~/.agents/skills/` maupun `.agents/global-skills/` di dalam repositori.

---

## 2. Rubrik Evaluasi *Skill* Baru (Skor Maksimal 15)

Ketika pembaruan menghadirkan *skill* baru yang berpotensi tumpang tindih secara semantik dan belum tercantum di `blocked_standalone_skills`, evaluasi dilakukan menggunakan tiga kriteria berikut:

| No | Kriteria Penilaian | Skala | Fokus Evaluasi |
| :---: | :--- | :---: | :--- |
| **1** | Kelengkapan tahapan kerja (*step-by-step clarity*) | 1–5 | Kejelasan urutan kerja, kondisi mulai, dan definisi selesai. |
| **2** | Ketegasan verifikasi & batasan keamanan (*guardrails*) | 1–5 | Keberadaan larangan tegas, pemeriksaan bukti, dan pencegahan risiko. |
| **3** | Kejelasan contoh & struktur instruksi (*examples & structure*) | 1–5 | Kelengkapan contoh konkret, templat, serta keterbacaan struktur dokumen. |

*Skill* baru yang belum masuk daftar blokir **tidak boleh dihapus secara diam-diam** sebelum hasil perbandingan skornya dilaporkan dan disetujui pengguna.

---

## 3. Pemeriksaan yang Dijalankan oleh `apply-skill-filter.py`

Saat dijalankan, skrip melakukan enam langkah berurutan:

1. **Pembuatan Cadangan (khusus `--apply`):** Menyimpan salinan berstempel waktu dari `skills-lock.json` ke `.agents/.backups/`.
2. **Deteksi *Skill* Terblokir & *Deprecated*:** Mencocokkan isi `.agents/skills/` terhadap 38 entri `blocked_standalone_skills` serta memindai 25 baris pertama setiap `SKILL.md` untuk tanda `DEPRECATED`.
3. **Perlindungan *Protected Skills* & Tautan Masuk (*Incoming Relative Links*):** Menahan penghapusan *skill* apa pun yang berada di `protected_skills` atau dirujuk oleh *skill* lain melalui `../<nama-skill>/SKILL.md`.
4. **Sinkronisasi `skills-lock.json` (khusus `--apply`):** Memastikan daftar kunci di `skills-lock.json` sama persis dengan direktori aktual di `.agents/skills/`.
5. **Validasi *YAML Frontmatter*:** Memastikan setiap `SKILL.md` memiliki blok *frontmatter* `--- ... name: ... ---` yang valid.
6. **Validasi Tautan Relatif Keluar:** Memastikan tidak ada tautan `../<skill>/SKILL.md` yang patah di seluruh *skill* tersisa.

---

## 4. Perintah Operasional

```powershell
# 1. Cek status filter dan integritas tanpa mengubah berkas apa pun
python .agents/scripts/apply-skill-filter.py --dry-run

# 2. Terapkan filter setelah menjalankan npx skills update / npx skills add
python .agents/scripts/apply-skill-filter.py --apply
```

Hasil yang diharapkan pada kondisi sehat:

```text
=== Skill Filter Policy Check (DRY-RUN) ===
Workspace skills scanned : 568
Blocked skills found     : 0
New DEPRECATED detected  : 0

=== Integrity Verification ===
Total workspace skills   : 568
Protected skills checked : 38
Integrity issues found   : 0
```
