# Production Plan — Episode 34: The Receipt Folded Inside a Wallet

## 1. Visual & Color Direction
- **Mood**: Tactile nostalgia, warm leather and cream paper, overcast rain outside a café, quiet keepsakes.
- **Lighting Palette**: Soft tungsten tabletop light (`2900K`) paired with muted silver-blue rainy afternoon window light (`5500K`). Rich browns, cream paper highlights, soft filmic shadow roll-off.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserve natural hand skin tones against brown leather and white paper)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (prevent thermal paper and café windows from clipping)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 72`, `Intensity 0.26`) applied **ONLY** to warm café/train window lights without faces (Shots 5, 9, 12) and title layers—never on global Adjustment Layers or hands/faces.

---

## 2. Beat-Synced Shotlist (12 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Pull open the back pocket of a worn leather wallet..." | Overhead macro of a weathered brown leather wallet resting on a dark timber table under a warm lamp. | `vintage brown leather wallet wooden table moody` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–8.0` | "...and tucked behind the expired cards sits a thermal paper receipt—faded almost blank along the creases." | Tight close-up of fingers carefully unfolding a creased, worn paper slip/receipt on a wooden surface. | `hands unfolding old paper receipt close up` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `8.0–11.8` | "You can barely make out the date, or the two coffees..." | Two half-empty ceramic coffee cups left across from each other on a small café table beside a rain-streaked window. | `two coffee cups wooden table rainy window cafe` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 4 | `11.8–15.5` | "...or the train ticket from a town you only visited once." | Moody view through a moving commuter train window gliding past wet twilight platforms and warm station lamps. | `train window evening rain station lights moody` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 5 | `15.5–19.0` | "Nobody keeps a receipt for the math." | Soft-focus bokeh of warm café counter lights and a glowing register lamp in the evening quiet. | `warm cafe counter lights evening bokeh` | Subtle push-in `180% → 188%`, `ADJ_Blur_Transitions` pulse (`0→25→0`, 12f) at `15.5s` |
| 6 | `19.0–23.0` | "You keep it because paper holds proof that an ordinary Tuesday actually happened—" | Sun-and-cloud afternoon light falling across an empty sidewalk after light rain, ordinary street life passing slowly. | `quiet city street after rain afternoon light` | Slow pull-out `189% → 182%`, `0.2s` cross-dissolve |
| 7 | `23.0–27.0` | "—that you sat across from someone, laughed too loud..." | Warm, candid over-the-shoulder shot of two people smiling across a wooden diner/café table in soft tungsten light. | `two friends laughing cafe table warm light` | Gentle push-in `182% → 189%`, `0.2s` cross-dissolve |
| 8 | `27.0–30.5` | "...and split the bill in the rain." | Close-up of raindrops running down a café windowpane while warm interior light reflects softly in the glass. | `raindrops running down cafe window warm light` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 9 | `30.5–34.2` | "Ink vanishes in a year." | Extreme macro of faint printed text/paper fibers illuminated by a raking warm beam of light. | `old paper texture macro warm light` | Slow push-in `184% → 193%`, `ADJ_Blur_Transitions` pulse at `30.5s` |
| 10 | `34.2–38.5` | "Still, we fold it back carefully, like a ticket we might need again." | Hands gently folding the paper slip along its original creases and sliding it back inside the leather wallet. | `hands folding paper putting in leather wallet` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 11 | `38.5–41.5` | *(breathing pause / musical swell)* | Quiet resting shot of the closed leather wallet on the wooden table beside a warm pool of lamplight. | `leather wallet table warm evening lamp` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `41.5–45.0` | *(Outro End-Card)* | Soft warm golden bokeh over deep espresso-charcoal tones, transitioning into the amber end-card aura. | `warm golden light bokeh dark background` | `ADJ_Blur_Transitions` pulse at `41.5s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 34`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold divider.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 220`, `Opacity: 62%`) centered behind lower-third karaoke text.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` words stand out clearly over paper textures.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) strictly on Shot 5 (café lights), Shot 8 (rainy window reflections), and Shot 12 (golden bokeh). Keep Shots 2, 7, 10 (hands/faces) glow-free.
- **Outro Amber Aura (`41.5s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep34`)**: `0 dB` (warm, unhurried, intimate delivery).
- **BGM (`BGM_Ep34`)**: Gentle nylon-string acoustic guitar + soft felt piano chords (bittersweet warmth). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.5s`, fade-out `-10 dB → -48 dB` (`43.2–45.0s`).
- **SFX (`-20 dB`)**:
  - `4.2s`: Crisp, delicate paper unfolding foley (`-20 dB`)
  - `15.5s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `30.5s`: Soft air-whoosh synced to chapter shift (`-20 dB`)
  - `35.0s`: Soft paper fold + leather wallet crease (`-20 dB`)
  - `41.5s`: Warm swell whoosh into end-card (`-20 dB`)
