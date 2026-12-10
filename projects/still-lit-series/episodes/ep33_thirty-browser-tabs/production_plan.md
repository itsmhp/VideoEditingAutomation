# Production Plan — Episode 33: The Guilt of Closing Thirty Browser Tabs

## 1. Visual & Color Direction
- **Mood**: Late-night desk solitude, crisp moody minimalism, quiet digital clutter glowing in a dim room.
- **Lighting Palette**: Cool laptop-screen luminescence (`5800K`) balanced against a single warm brass desk lamp (`2800K`) casting soft pools across a dark wood desk. Clean negative space and controlled screen highlights.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keep laptop glow from turning skin overly blue or lamp light from turning skin yellow)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (prevent blown-out white browser pages and harsh glare on fingers/face)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to the desk lamp/screen bokeh shots without faces (Shots 1, 10, 12) and native title layers—never on global Adjustment Layers or shots with hands/faces.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Look at the top of your screen right now—those thirty tiny favicons squeezed so tight you can’t even read their names." | Extreme close-up of a glowing laptop screen at night showing a crowded browser tab bar in shallow depth of field. | `laptop screen night dark room close up` | Ken Burns push-in `184% → 193%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–7.5` | "You haven’t clicked most of them in two weeks..." | Medium-tight shot of fingers resting motionless on a laptop trackpad in dim desk-lamp light. | `hand on laptop trackpad night desk lamp` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.5–11.2` | "...yet hovering over the little X feels strangely violent." | Macro shot of a cursor/screen pixels or thumb hesitating above the keyboard keys in dark room glow. | `typing keyboard dark room slow motion macro` | Slow push-in `182% → 190%`, `0.2s` cross-dissolve |
| 4 | `11.2–14.5` | "Because each tab isn’t a webpage." | Silhouette of a person leaning back from a glowing monitor in a quiet midnight study, warm lamp behind them. | `person sitting at desk night laptop moody` | Subtle pull-out `188% → 181%`, `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `11.2s` |
| 5 | `14.5–18.2` | "It’s a small promise you made to a more ambitious version of yourself—" | Clean overhead shot of a desk with an untouched notebook, pen, cold tea mug, and open laptop. | `minimalist desk night lamp notebook laptop` | Slow push-in `180% → 188%`, `0.2s` cross-dissolve |
| 6 | `18.2–21.5` | "—the recipe you’ll cook, the essay you’ll finish..." | Quick poetic montage beat: open cookbook/ingredients on a quiet counter in warm evening light. | `open book kitchen table warm evening light` | Gentle pull-out `190% → 183%`, `0.2s` cross-dissolve |
| 7 | `21.5–25.0` | "...the flight you might finally take." | Nighttime airplane window view looking down at tiny glowing city grids or quiet airport terminal glass. | `airplane window night city lights moody` | Slow push-in `182% → 190%`, `0.2s` cross-dissolve |
| 8 | `25.0–29.5` | "Closing them means admitting that week has already passed." | Close-up of a minimalist desk clock or wall shadow shifting slowly beside a dim warm lamp. | `clock night dim room shadow minimalist` | Slow pull-out `192% → 184%`, `ADJ_Blur_Transitions` pulse at `25.0s` |
| 9 | `29.5–33.5` | "So we leave them glowing at midnight..." | Wide shot of a half-open laptop lid glowing softly on a desk in a dark bedroom, curtains faintly lit by streetlamp. | `open laptop glowing dark bedroom night` | Slow push-in `180% → 189%`, `0.2s` cross-dissolve |
| 10 | `33.5–37.5` | "...keeping our almost-lives warm—" | Warm desk lamp filament and amber reflection resting across the metallic edge of a laptop. | `warm desk lamp dark room reflection close up` | Slow pull-out `190% → 183%`, `0.2s` cross-dissolve |
| 11 | `37.5–40.5` | "—just in case we circle back." | Calm final frame of the illuminated desk from the doorway as the room rests in twilight quiet. | `cozy dark study desk warm lamp doorway` | Subtle push-in `182% → 188%`, `0.3s` cross-dissolve |
| 12 | `40.5–44.0` | *(Outro End-Card)* | Soft warm desk-lamp bokeh over deep charcoal, blending seamlessly into the amber end-card aura. | `warm lamp light bokeh dark background` | `ADJ_Blur_Transitions` pulse at `40.5s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 33`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` thin gold rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 65%`) behind lower-third karaoke captions (extra density helps against bright laptop screens).
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) highlighting the 15 gold `#F5C77A` words.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 1 (screen glow edges), Shot 10 (desk lamp filament), and Shot 12 (lamp bokeh). Keep Shots 2, 3, 4 (hands/silhouette) glow-free.
- **Outro Amber Aura (`40.5s–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep33`)**: `0 dB` (dry, intimate, conversational late-night tone).
- **BGM (`BGM_Ep33`)**: Soft muted Rhodes electric piano + delicate plucked synth arpeggio (gentle nocturnal introspection). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `37.5s`, fade-out `-10 dB → -48 dB` (`42.2–44.0s`).
- **SFX (`-20 dB`)**:
  - `2.0s`: Soft quiet trackpad hover / faint laptop fan room tone (`-26 dB` subtle bed)
  - `11.2s`: Soft muted air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `25.0s`: Soft muted air-whoosh + single faint clock tick (`-20 dB`)
  - `40.5s`: Warm swell whoosh into end-card (`-20 dB`)
