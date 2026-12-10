# Production Plan — Episode 39: Why We Smile Before Answering the Phone

## 1. Visual & Color Direction
- **Mood**: Intimate evening minimalism, warm desk-lamp sanctuary, subtle human micro-expressions, quiet tenderness across distance.
- **Lighting Palette**: Warm tungsten key light (`2900K`) on one side of the room against cool twilight window fill (`5600K`). Soft skin roll-off with crisp phone-screen specular accents.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (strictly neutral—this episode features multiple close-up human faces; never push global amber onto skin)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (smooth highlight roll-off on cheekbones, foreheads, and glowing phone screens)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to empty lamp/window/city-distance shots without faces (Shots 1, 7, 11, 12) and title layers—**strictly prohibited** on Shots 2, 4, 5, 8, 9 (human faces/hands).

---

## 2. Beat-Synced Shotlist (12 Shots | 44.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–3.8` | "Watch someone alone in a quiet room the second their phone rings—" | Close-up of a smartphone lighting up silently on a dark wooden desk beside a warm brass table lamp. | `smartphone ringing lighting up dark wooden desk night` | Ken Burns push-in `182% → 191%`, `motionBlur: true`, intro title overlay |
| 2 | `3.8–7.8` | "—before they even press accept, the corners of their mouth lift, and their shoulders soften." | Intimate medium close-up of a person sitting alone in soft evening light, subtle tired posture shifting into a gentle, unconscious smile. | `person smiling gently answering phone evening light` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 3 | `7.8–11.0` | "Nobody on the other end can see them." | Wide shot of an empty, quiet apartment room at dusk with one person silhouetted near the window holding a phone to their ear. | `person talking on phone alone by window dusk` | Subtle push-in `180% → 188%`, `ADJ_Blur_Transitions` pulse (`0→25→0`, 12f) at `7.8s` |
| 4 | `11.0–15.0` | "Yet acoustic researchers proved the human ear can actually hear a smile—" | Tight clean profile shot of a person listening intently on a phone, soft warm key light across their ear and cheek. | `close up person listening on phone warm light` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 5 | `15.0–19.0` | "—lifted cheeks reshape your vocal tract, brightening the warmth of every vowel." | Natural candid close-up of someone speaking softly with a warm half-smile by a rain-dappled evening window. | `woman talking on phone smiling soft window light` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 6 | `19.0–23.0` | "Without thinking, we rearrange our faces..." | Quiet reflection of a person talking on the phone seen softly in dark evening window glass. | `reflection person talking phone night window` | Slow pull-out `190% → 182%`, `ADJ_Blur_Transitions` pulse at `19.0s` |
| 7 | `23.0–27.0` | "...so our voice won’t sound heavy to the person calling." | Distant night view across a quiet city or dark highway lights stretching into the horizon—visualizing distance between callers. | `distant city lights night highway quiet bokeh` | Slow push-in `180% → 189%`, `0.2s` cross-dissolve |
| 8 | `27.0–31.0` | "Even when we’re exhausted, alone at a desk..." | Medium shot of a tired person rubbing their eyes at a dimly lit study desk before reaching for their ringing phone. | `tired person at desk night warm lamp moody` | Slow pull-out `189% → 182%`, `0.2s` cross-dissolve |
| 9 | `31.0–35.0` | "...we put on a gentler voice—just so someone miles away feels welcomed." | Warm, natural close-up of the person leaning back calmly with the phone to their ear, genuine soft smile resting on their face. | `man smiling softly on phone call evening home` | Gentle push-in `182% → 189%`, `0.2s` cross-dissolve |
| 10 | `35.0–38.0` | *(breathing pause)* | Exterior twilight shot of two separate warm lit apartment windows glowing peacefully in a dark building facade. | `warm lit apartment windows night building facade` | Slow pull-out `190% → 183%`, `0.2s` cross-dissolve |
| 11 | `38.0–40.5` | *(musical swell)* | Calm close-up of a warm desk lamp glowing steadily over an uncluttered evening desk. | `warm desk lamp glowing quiet room night` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `40.5–44.0` | *(Outro End-Card)* | Soft warm amber bokeh over deep charcoal, transitioning into the end-card aura. | `warm amber light bokeh dark background` | `ADJ_Blur_Transitions` pulse at `40.5s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 39`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 62%`) behind lower-third karaoke text.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) for crisp `#F5C77A` gold emphasis.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 1 (desk lamp), Shot 7 (distant city lights), Shot 10 (lit apartment windows), Shot 11 (desk lamp), and Shot 12 (bokeh). **Verify via `see-frame` on Shots 2, 4, 5, 8, 9** that skin tones remain completely clean and non-waxy.
- **Outro Amber Aura (`40.5s–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card typography.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep39`)**: `0 dB` (warm, gently smiling vocal tone—matching the episode's premise!).
- **BGM (`BGM_Ep39`)**: Soft solo felt piano + subtle warm cello harmonics (intimate, comforting evening pulse). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.0s`, fade-out `-10 dB → -48 dB` (`42.2–44.0s`).
- **SFX (`-20 dB`)**:
  - `0.6s`: Soft muffled phone vibration buzz on wood (`-21 dB`)
  - `7.8s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `19.0s`: Soft air-whoosh synced to chapter shift (`-20 dB`)
  - `40.5s`: Warm swell whoosh into end-card (`-20 dB`)
