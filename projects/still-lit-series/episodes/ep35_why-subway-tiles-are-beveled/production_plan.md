# Production Plan — Episode 35: Why Subway Tiles Are Beveled

## 1. Visual & Color Direction
- **Mood**: Underground architectural poetry, crisp ceramic geometry, tungsten station bulbs reflecting off glossy porcelain.
- **Lighting Palette**: Subway steel-blue and slate shadows (`5600K`) cut by warm sodium/tungsten platform globes (`3000K`) dancing across glossy white tile bevels.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; prevent commuter skin tones from going sickly green or orange)
  - `Contrast`: `+6`
  - `Highlights`: `-32` (tame glossy white ceramic specular highlights and fluorescent glare)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to empty tiled tunnels, platform bulbs, and headlight reflections without faces (Shots 1, 5, 11, 12) and title layers—never globally over commuters.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Run your eyes down an old subway station wall, and you’ll see thousands of glossy white rectangles—" | Sweeping architectural perspective along a tiled subway corridor with repeating white ceramic tiles catching overhead lights. | `subway station white tile wall architecture moody` | Ken Burns push-in `182% → 191%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–7.5` | "—each one shaved down along its four edges like a tiny cut gem." | Tight macro glancing angle across glossy beveled white ceramic tiles showing crisp light reflections on the angled edges. | `white subway ceramic tile bevel close up light` | Slow pull-out `194% → 185%`, `0.2s` cross-dissolve |
| 3 | `7.5–11.0` | "In 1904, New York’s underground was a terrifying idea." | Moody dark tunnel entrance descending underground, vintage ironwork and low-key shadows evoking early transit history. | `dark underground subway tunnel vintage station` | Subtle push-in `180% → 188%`, `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `7.5s` |
| 4 | `11.0–14.5` | "People feared the tunnels would feel like tombs." | Deep dark metro tunnel tracks receding into pitch black with faint rails glinting in the distance. | `dark subway tracks tunnel perspective moody` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 5 | `14.5–18.5` | "So the designers angled every single tile border to catch dim electric bulbs..." | Overhead warm vintage globe lights glowing along an arched tiled station ceiling. | `vintage subway station ceiling lights warm glow` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 6 | `18.5–22.5` | "...and bounce light deeper down the platform." | Long symmetrical view down a glowing subway platform where light cascades smoothly across tiled walls and pillars. | `empty subway platform warm light symmetry` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 7 | `22.5–26.5` | "Those beveled edges also shed soot and wash clean in minutes." | Close-up of light gliding over clean glazed ceramic tile seams, crisp architectural texture. | `glossy white tile wall texture reflections` | Push-in `184% → 192%`, `ADJ_Blur_Transitions` pulse at `22.5s` |
| 8 | `26.5–30.5` | "More than a century later, they’re still doing their quiet job—" | Subway train gliding past a tiled station wall in smooth motion blur, headlights streaking across the white tiles. | `subway train passing white tiled station motion blur` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 9 | `30.5–34.5` | "—turning buried concrete into something bright enough..." | Wide shot of a quiet evening commuter standing calmly under warm tiled arches waiting for a train. | `person waiting subway platform night quiet` | Gentle push-in `180% → 188%`, `0.2s` cross-dissolve |
| 10 | `34.5–38.0` | "...to wait inside." | Medium shot of tiled station signage and warm reflection pools along the platform edge. | `subway station platform lights evening reflection` | Slow pull-out `189% → 182%`, `0.2s` cross-dissolve |
| 11 | `38.0–40.5` | *(breathing pause / musical swell)* | Symmetrical wide shot of the illuminated station tunnel softly breathing in warm amber and steel-blue tones. | `subway station architecture night cinema` | Hold-drift push-in `182% → 187%`, `0.3s` cross-dissolve |
| 12 | `40.5–44.0` | *(Outro End-Card)* | Soft warm bokeh of underground station globe lights over deep slate-charcoal, leading into the amber end-card aura. | `warm subway lights bokeh dark background` | `ADJ_Blur_Transitions` pulse at `40.5s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 35`), `Gaussian Blur` (`30 → 0 → 26`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent bar.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 230`, `Opacity: 66%`)—critical here because white subway tiles are bright in the lower third.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 48%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` emphasis words remain legible against porcelain highlights.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 1 (overhead fixtures), Shot 5 (arched ceiling globes), Shot 11 (tunnel lamps), and Shot 12 (bokeh). Keep Shot 9 (commuter) glow-free.
- **Outro Amber Aura (`40.5s–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep35`)**: `0 dB` (crisp documentary-poetic clarity).
- **BGM (`BGM_Ep35`)**: Subtle pulsing analog synth pad + minimalist upright piano ostinato (urban wonder, architectural precision). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.0s`, fade-out `-10 dB → -48 dB` (`42.2–44.0s`).
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle distant underground station air resonance (`-26 dB` bed)
  - `7.5s`: Deep muted tunnel whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `22.5s`: Soft air-whoosh synced to chapter shift (`-20 dB`)
  - `27.0s`: Distant soft rumble of a passing train (`-22 dB`, low-passed)
  - `40.5s`: Warm swell whoosh into end-card (`-20 dB`)
