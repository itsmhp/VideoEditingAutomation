# VideoEditingAutomation — Agent Rules & After Effects MCP Playbook

Aturan dan standar produksi otomatis untuk workspace **VideoEditingAutomation** (Adobe After Effects 2026 + MCP + Motion Array + FFmpeg). File ini otomatis dibaca oleh Antigravity di setiap sesi baru.

---

## 0. Sumber Aset Wajib: 100% Motion Array (DILARANG Improvisasi)

- **Footage video, BGM, SFX, dan Voiceover WAJIB memakai Motion Array** (bukan gambar AI `image-generator`, bukan TTS lokal `Kokoro`, bukan motion-graphics-only sebagai pengganti footage kecuali user meminta).
- **DILARANG** mengganti sumber aset ke gambar AI atau TTS lokal tanpa izin eksplisit user.
- Jika aset Motion Array untuk suatu episode belum ada di folder `episodes/epXX_<slug>/assets/`, **berhenti dan koordinasikan dulu** dengan user (download dari Motion Array via browser atau tunggu user menaruh file di folder `assets/`) sebelum merakit di After Effects.

---

## 1. Koneksi & Kontrol Adobe After Effects 2026 (MCP)

- **MCP Server**: `after-effects` (`aftereffects-mcp` v2.6.4, 278 tools + raw ExtendScript)
  - Binary: `C:\Users\muham\mcp-servers\aftereffects-mcp\server\build\index.js`
  - Konfigurasi: `C:\Users\muham\.gemini\config\mcp_config.json`
  - Env aktif:
    - `AE_MCP_BRIDGE_DIR = C:\Users\muham\OneDrive\Documents\ae-mcp-bridge`
    - `AE_MCP_ALLOW_RAW_SCRIPT = 1` (mengaktifkan `run-extendscript`)
- **Bridge Panel di AE**: `C:\Users\muham\AppData\Roaming\Adobe\After Effects\26.5\Scripts\ScriptUI Panels\mcp-bridge-auto.jsx`
  - Catatan Windows + OneDrive: `Folder.myDocuments` di ExtendScript mengarah ke `OneDrive\Documents\ae-mcp-bridge`. Junction sudah dibuat dari `Documents\ae-mcp-bridge` → `OneDrive\Documents\ae-mcp-bridge`.
- **Protokol Awal Sesi**:
  1. Selalu panggil `get-bridge-status` terlebih dahulu.
  2. Jika `panelAlive: false`, minta user membuka **Window > mcp-bridge-auto.jsx** di After Effects 2026 (pastikan *Allow Scripts to Write Files and Access Network* aktif di Preferences).
  3. Gunakan `batch` untuk rangkaian perintah (1 round-trip, 1 undo group).
  4. Untuk tool di luar 62 core tools (mis. `create-text-layer`, `set-text-style`, `create-mask`), panggil melalui `call-tool` atau di dalam `batch`.

### Gotcha Teknis After Effects MCP
- **`apply-effect` `settings` bisa melewatkan nama properti berspasi** (mis. `Transition Completion`, `Glow Threshold`, `Highlights`). Selalu gunakan `set-property-value` dengan path lengkap (`Effects/<EffectName>/<PropertyName>`) dan verifikasi nilai jika ragu dengan `list-layer-effects(includeProperties: true)`.
- **Jangan blur solid kecil untuk scrim/aura**: `Gaussian Blur` pada solid berukuran kecil terpotong di batas layer dan meninggalkan kotak tajam. Selalu buat **solid seukuran comp penuh** lalu pakai **`create-mask` (`shape: "ellipse"`, `feather: 200–280`)**.
- **Crop overlay**: Gunakan `create-mask` (`shape: "rectangle"`) alih-alih `Linear Wipe` agar presisi dan tidak terbalik arahnya.

---

## 2. Standar Visual, Color Grading & Skin-Safe Rules

- **DILARANG memasang `Glow` (`ADBE Glo2`) pada Adjustment Layer global** saat ada shot wajah/manusia — glow global membuat highlight dahi, pipi, dan baju putih menjadi kuning/waxy.
  - Pasang **Optical Halation Glow** (`Threshold 85`, `Radius 70–75`, `Intensity 0.25–0.28`) **hanya pada layer lampu/lentera/jendela** yang tidak menampilkan wajah manusia, atau khusus pada layer judul/subtitle.
- **Lumetri Global Skin-Safe Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (netral — jangan dorong kuning/oranye secara global)
  - `Contrast`: `4–6`
  - `Highlights`: `-25` s.d. `-35` (roll-off halus di kulit & baju putih)
  - `Whites`: `-10` s.d. `-15`
  - `Shadows`: `-5`
  - `Saturation`: `88–92`
  - Tambahkan `film-grain` halus (`amount: 3.5`) dan `vignette` lembut (`amount: 45`).
- **Exposure Harmonization per Shot**: Shot yang terlalu terang/daylight-looking disesuaikan langsung di layernya (`Exposure` lembut + `Lumetri Highlights` negatif + koreksi `Temperature` jika ada cast lampu kuning di wajah).
- **Wajib Verifikasi Visual (`see-frame`) Sebelum Render**:
  - Cek minimal: (1) intro title, (2) **setiap shot yang menampilkan kulit/wajah manusia**, (3) shot paling terang (lampu/lentera) untuk cek keterbacaan subtitle, dan (4) outro end-card.

---

## 3. Motion, Transisi, Judul & Subtitle

- **Framing 9:16 (`1080×1920`, `30 fps`)**: Skala klip landscape hingga penuh tanpa black bar (`1920×1080` → `180–190%`, `1920×1012` → `192–201%`, `1080×1920` → `102–109%`) dengan gerakan Ken Burns lambat (push-in / pull-out bergantian) dan `motionBlur: true`.
- **Transisi**: Overlap cross-dissolve halus (`0.2s`) pada cut emosional + `ADJ_Blur_Transitions` (`Gaussian Blur 0 → 26 → 0` selama ~12 frame, `Repeat Edge Pixels: true`) pada pergantian bab utama.
- **Native Blurry-Reveal Titles (pengganti MOGRT)**:
  - Gunakan teks native AE (`Georgia` / `Georgia-Italic` / font terpasang) dengan animasi `Gaussian Blur` + `Opacity` + `Scale` drift + `Glow` lembut + garis aksen emas (`#F5C77A`).
  - Outro end-card memakai aura amber (`#F5A63B` full-comp solid + elliptical mask `feather: 280`, opacity lembut `20–24%`).
- **Keterbacaan Subtitle**:
  - Selalu pasang **feathered dark ellipse scrim** (`#04060B`, full-comp solid + ellipse mask `feather: 220`, `Opacity: 60–68%`) tepat di belakang area subtitle.
  - Tambahkan `Drop Shadow` lembut + `Glow` ringan pada layer karaoke subtitle agar kata yang di-highlight emas tetap menonjol di segala background.
- **Watermark Vesperlit (Wajib di Setiap Video)**:
  - Pasang teks `VESPERLIT` (`Georgia`, `22 px`, tracking `280`, `#FFF4DE`, `Opacity: 36–38%`, `Drop Shadow` lembut) di posisi **top-center safe zone (`[540, 148]`)** agar tidak pernah tertutup tombol UI YouTube Shorts, Reels, maupun TikTok.
  - Fade-in setelah Intro Title selesai (`~3.2s`) dan fade-out tepat sebelum Outro End-Card (karena Outro sudah punya signature `VESPERLIT` di bawah tagline).

---

## 4. Standar Audio Mix

- Matikan audio bawaan (`audioEnabled: false`) di semua layer video B-roll.
- **Voiceover**: `0 dB`.
- **BGM**: `-15 dB` saat narasi berjalan, fade-in lembut (`-48 → -15 dB`), swell halus ke `-10 dB` saat outro end-card, lalu fade-out ke `-48 dB` di akhir comp.
- **SFX Whoosh / Transisi**: `-20 dB` hanya di 3–5 titik pergantian bab utama (jangan berlebihan).

---

## 5. Render & Versioning di Windows

- Tool `export-video` pada `aftereffects-mcp` hanya mendukung macOS. Di Windows, gunakan pipeline ini:
  1. Simpan project AE terlebih dahulu (`save-project` → `*.aep`).
  2. Render master via `aerender.exe`:
     ```powershell
     & "C:\Program Files\Adobe\Adobe After Effects 2026\Support Files\aerender.exe" `
       -project "<path>.aep" -comp "<CompName>" `
       -RStemplate "Best Settings" -OMtemplate "High Quality" -output "<tmp>.mov"
     ```
  3. Encode ke MP4 final siap upload via `ffmpeg`:
     ```powershell
     ffmpeg -y -i "<tmp>.mov" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p `
       -c:a aac -b:a 320k -movflags +faststart "<output>_vN.mp4"
     ```
  4. Hapus file `<tmp>.mov` setelah encode sukses.
- **Aturan Penamaan File (Anti-Cache)**: Setiap kali render ulang/revisi, **selalu naikkan versi nama file** (mis. `_v2_SkinSafe.mp4`, `_v3.mp4`) agar player web/HP tidak memutar versi cache lama.
