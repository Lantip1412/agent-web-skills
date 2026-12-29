# Panduan Instalasi pada Perangkat Baru

Panduan langkah demi langkah ini membantu Anda memasang ulang seluruh ekosistem *Skill Agent Web Developer*, aturan global `GEMINI.md`, dan sistem filter secara konsisten pada komputer baru.

---

## Prasyarat

- **Git** (`2.30+`)
- **Python 3.10+** (diperlukan untuk menjalankan `.agents/scripts/apply-skill-filter.py`)
- **Node.js 18+ / npm** (opsional, diperlukan bila Anda ingin menjalankan `npx skills update`)
- **GitHub CLI (`gh`)** yang terautentikasi melalui protokol HTTPS (opsional, untuk alur kerja Git/GitHub otomatis)

---

## Langkah 1 — Kloning Repositori ke Ruang Kerja Web

```powershell
git clone https://github.com/Lantip1412/agent-web-skills.git
cd agent-web-skills
```

*(Anda dapat menyalin isi `.agents/`, `AGENTS.md`, dan `skills-lock.json` ke direktori ruang kerja pengembangan web pilihan Anda, atau langsung menggunakan folder hasil kloning tersebut).*

---

## Langkah 2 — Pasang Aturan Global (`GEMINI.md`)

Salin berkas `GEMINI.md` ke direktori konfigurasi global Gemini/Antigravity di akun pengguna Anda:

### Windows (PowerShell)
```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.gemini" | Out-Null
Copy-Item -Path ".\GEMINI.md" -Destination "$HOME\.gemini\GEMINI.md"
```

### Linux / macOS
```bash
mkdir -p ~/.gemini
cp ./GEMINI.md ~/.gemini/GEMINI.md
```

---

## Langkah 3 — Pasang 2 *Skill* Kustom Global

Salin dua *skill* orkestrasi kustom (`autonomous-ui-ux-architect` dan `fullstack-web-orchestrator`) ke direktori *skill* global pengguna (`~/.agents/skills/`):

### Windows (PowerShell)
```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force -Path ".\.agents\global-skills\*" -Destination "$HOME\.agents\skills\"
```

### Linux / macOS
```bash
mkdir -p ~/.agents/skills
cp -R ./.agents/global-skills/* ~/.agents/skills/
```

---

## Langkah 4 — Verifikasi Integritas Seluruh *Skill*

Jalankan skrip verifikasi dalam mode *dry-run*:

```powershell
python .agents/scripts/apply-skill-filter.py --dry-run
```

Pastikan keluaran menampilkan:
- `Total workspace skills   : 568`
- `Protected skills checked : 38`
- `Integrity issues found   : 0`

---

## Langkah 5 — Praktik Keamanan Identitas Git (Direkomendasikan)

Agar alamat surel pribadi Anda tidak terekspos pada riwayat *commit* Git:

```powershell
git config --global user.name "Lantip1412"
git config --global user.email "Lantip1412@users.noreply.github.com"
```
