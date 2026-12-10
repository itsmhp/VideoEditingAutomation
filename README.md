# VideoEditingAutomation — Vesperlit

Workflow otomatis untuk memproduksi video pendek (YouTube Shorts / Reels / TikTok, 9:16) dengan **Adobe After Effects 2026 + MCP + Motion Array + FFmpeg**. Dipakai untuk channel **Vesperlit**, serial 60 episode orisinal berbahasa Inggris (target audiens US).

> Repo ini berisi **script, rencana, naskah, dan aturan kerja**. File media (`.mp4`, `.mov`, `.mp3`, `.aep`) dan aset Motion Array **tidak** disertakan (berlisensi dan berukuran besar). Kamu perlu mengunduh aset sendiri dengan akun Motion Array.

## Isi Repo

| Path | Fungsi |
|---|---|
| `AGENTS.md` | Aturan agent: sumber aset 100% Motion Array, koneksi After Effects MCP, standar grading skin-safe, subtitle, watermark, audio mix, render. **Baca ini dulu.** |
| `projects/still-lit-series/SERIES_MASTER_PLAN.md` | Rencana 60 episode (20 Memory, 20 City, 20 Psychology) |
| `projects/still-lit-series/VESPERLIT_US_GROWTH_PLAYBOOK.md` | Strategi pertumbuhan untuk audiens US |
| `projects/still-lit-series/episodes/epXX_<slug>/` | Per episode: `script.md` (naskah) dan `production_plan.md` (rencana shot) |
| `projects/the-light-left-on/` | Proyek contoh pertama (film pendek) |
| `scripts/align_captions.py` | Transkripsi voiceover (faster-whisper) menjadi caption per kata dengan timing |
| `scripts/make_vesperlit_karaoke.py` | Render overlay subtitle karaoke 1080×1920 (ProRes 4444 + alpha) |
| `scripts/tts_*.py` | Eksperimen TTS lokal (hanya jika kamu memang ingin; standar proyek ini memakai voiceover Motion Array) |
| `fonts/` | Font untuk subtitle |

## Prasyarat

- Windows 10/11 + PowerShell
- Adobe After Effects 2026 (v26.5)
- Akun Motion Array (footage, voiceover, musik, SFX)
- [Git](https://git-scm.com), [Python 3.10+](https://www.python.org), [FFmpeg](https://ffmpeg.org) (`ffmpeg` dan `ffprobe` ada di PATH), [Node.js](https://nodejs.org)
- Agent yang mendukung MCP (mis. Antigravity)

## Setup

```powershell
git clone https://github.com/itsmhp/VideoEditingAutomation.git
cd VideoEditingAutomation

# Python env untuk caption + karaoke
python -m venv .venv-tts
.\.venv-tts\Scripts\pip install faster-whisper numpy pillow soundfile
```

### Hubungkan After Effects lewat MCP

1. Pasang server `aftereffects-mcp` (v2.6.4) dan build, lalu daftarkan ke konfigurasi MCP agent kamu dengan env:
   - `AE_MCP_BRIDGE_DIR` = folder bridge, mis. `C:\Users\<kamu>\Documents\ae-mcp-bridge`
   - `AE_MCP_ALLOW_RAW_SCRIPT` = `1`
2. Salin `mcp-bridge-auto.jsx` ke `...\Adobe\After Effects\26.5\Scripts\ScriptUI Panels\`.
3. Di After Effects: **Preferences > Scripting & Expressions > Allow Scripts to Write Files and Access Network** (aktifkan), lalu buka **Window > mcp-bridge-auto.jsx**.
4. Cek koneksi dengan tool `get-bridge-status` (harus `panelAlive: true`).

Jika Documents kamu disinkronkan OneDrive, pastikan folder bridge yang dibaca server sama dengan yang ditulis After Effects (lihat catatan junction di `AGENTS.md`).

## Alur Produksi Satu Episode

1. **Baca** `episodes/epXX_*/script.md` dan `production_plan.md`.
2. **Aset Motion Array**: generate voiceover dari naskah, unduh klip stok HD sesuai shot list, lalu taruh di `episodes/epXX_*/assets/motion_array/`. BGM dan SFX juga dari Motion Array.
3. **Caption per kata**:
   ```powershell
   .\.venv-tts\Scripts\python.exe scripts\align_captions.py --audio "<voiceover>.mp3" --offset 0.4 --out "<dir>\captions_ma_synced.json"
   ```
4. **Overlay karaoke**:
   ```powershell
   .\.venv-tts\Scripts\python.exe scripts\make_vesperlit_karaoke.py --audio "<voiceover>.mp3" --captions "<dir>\captions_ma_synced.json" --out "<dir>\subtitles_karaoke_ma_overlay.mov" --duration <durasi_VO + 4>
   ```
5. **Rakit di After Effects** lewat MCP (comp 1080×1920, 30 fps): footage, grading skin-safe, judul, subtitle, watermark `VESPERLIT`, audio mix. Detail lengkap ada di `AGENTS.md`.
6. **QA visual** dengan `see-frame`: intro, setiap shot wajah/kulit, shot paling terang, outro.
7. **Render**:
   ```powershell
   & "C:\Program Files\Adobe\Adobe After Effects 2026\Support Files\aerender.exe" `
     -project "<path>.aep" -comp "<CompName>" `
     -RStemplate "Best Settings" -OMtemplate "High Quality" -output "<tmp>.mov"

   ffmpeg -y -i "<tmp>.mov" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p `
     -c:a aac -b:a 320k -movflags +faststart "<output>_v1.mp4"
   ```
   Naikkan versi nama file (`_v2`, `_v3`) setiap render ulang agar tidak kena cache.

## Aturan Penting (ringkas)

- **100% Motion Array** untuk footage, voiceover, BGM, SFX. Jangan ganti ke gambar AI atau TTS lokal tanpa izin pemilik channel.
- **Jangan pasang Glow di adjustment layer global** saat ada wajah. Glow hanya untuk lampu, jendela, dan judul.
- Setiap video wajib punya watermark `VESPERLIT` di top-center (`[540, 148]`).

## Catatan Lisensi

Naskah, rencana, dan script dibuat untuk channel Vesperlit. Aset Motion Array tunduk pada lisensi Motion Array dan tidak boleh didistribusikan ulang. Jangan commit file media ke repo ini (sudah di-ignore lewat `.gitignore`).
