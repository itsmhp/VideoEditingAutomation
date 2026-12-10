# Production Plan — Episode 38: The Ghost Signs Painted on Brick Walls

## 1. Visual & Color Direction
- **Mood**: Late-afternoon urban archaeology, weathered terracotta brick, faded hand-painted typography, crisp architectural shadows.
- **Lighting Palette**: Low golden-hour raking sunlight (`3800K`) grazing weathered red brick against cool twilight steel-blue alley shadows (`5800K`). Tactile mortar texture and desaturated cream lettering.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keep red brick natural without oversaturating into neon orange)
  - `Contrast`: `+6`
  - `Highlights`: `-32` (tame bright sky strips between tall city buildings)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to sunset glass reflections and dusk streetlamps without faces (Shots 7, 11, 12) and title layers—never on global Adjustment Layers or pedestrian shots.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Look three stories up along an old brick alley, and you’ll catch half a word floating in faded cream paint—" | Low-angle tilt looking up a narrow brick city alley toward weathered upper-story masonry catching low sun. | `old brick building alley looking up city` | Ken Burns push-in `182% → 191%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–8.0` | "—a shoe repair, a flour mill, a pharmacy closed before your parents were born." | Medium shot of a faded vintage hand-painted advertisement ("ghost sign") worn into an aged brick facade. | `faded vintage painted sign brick wall city` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `8.0–11.2` | "Historians call them ghost signs." | Tight framing on peeling serif lettering and cracked mortar on weathered terracotta brick. | `old faded typography painted brick wall close up` | Slow push-in `184% → 193%`, `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `8.0s` |
| 4 | `11.2–15.0` | "A hundred years ago, sign painters mixed lead into their oil paint..." | Close-up of a fine bristle brush gliding thick cream paint across rough textured brick or masonry. | `paintbrush painting white paint on brick wall close up` | Gentle pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 5 | `15.0–18.8` | "...so it fused straight into the porous brick." | Macro architectural texture of aged red brick and deeply absorbed faded pigment in raking afternoon light. | `aged red brick wall texture sunlight macro` | Slow push-in `182% → 190%`, `0.2s` cross-dissolve |
| 6 | `18.8–22.8` | "When neighboring buildings were torn down decades later..." | Wide shot of an empty urban corner lot exposing the blank painted brick side-wall of a historic tenement. | `old city brick building side wall empty lot` | Slow pull-out `190% → 182%`, `ADJ_Blur_Transitions` pulse at `18.8s` |
| 7 | `22.8–26.8` | "...those hidden billboards stepped back into the sunlight." | Golden late-afternoon sunbeams breaking between modern skyscrapers to illuminate an antique brick facade. | `sunlight hitting old brick building downtown afternoon` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 8 | `26.8–30.5` | "Cities love to pretend they’re brand new." | Sleek reflective glass-and-steel skyscraper tower towering right beside an old historic masonry wall. | `modern glass skyscraper next to old brick building` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 9 | `30.5–34.5` | "The old brick walls still quietly remember..." | Quiet evening pedestrians walking past the base of a weathered brick corner building at blue hour. | `people walking past old brick building evening city` | Gentle push-in `180% → 188%`, `0.2s` cross-dissolve |
| 10 | `34.5–38.0` | "...every single name that ever paid the rent." | Hero shot of a weathered brick wall with faded lettering softly lit by a warm sodium streetlamp at dusk. | `vintage brick wall streetlamp dusk city moody` | Slow pull-out `190% → 183%`, `0.2s` cross-dissolve |
| 11 | `38.0–40.5` | *(breathing pause / musical swell)* | Calm twilight skyline silhouette of historic brick rooftops and glowing city streetlamps below. | `historic city brick rooftops dusk lights` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `40.5–44.0` | *(Outro End-Card)* | Soft warm streetlamp bokeh over deep dusk slate, transitioning smoothly into the amber end-card aura. | `warm streetlamp bokeh dark city night` | `ADJ_Blur_Transitions` pulse at `40.5s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 38`), `Gaussian Blur` (`30 → 0 → 26`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent bar.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 64%`) centered behind lower-third karaoke text.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` emphasis words remain legible against textured brick and sunlit glass.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 7 (raking sunset glare), Shot 10 (dusk streetlamp), Shot 11 (twilight lamps), and Shot 12 (bokeh). Keep Shot 9 (pedestrians) glow-free.
- **Outro Amber Aura (`40.5s–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep38`)**: `0 dB` (observant, crisp, slightly resonant urban-essay tone).
- **BGM (`BGM_Ep38`)**: Subtle ambient strings + minimalist muted piano chords (timeless architectural wonder). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.0s`, fade-out `-10 dB → -48 dB` (`42.2–44.0s`).
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle distant city breeze & far-off avenue hush (`-26 dB` ambient bed)
  - `8.0s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `18.8s`: Soft air-whoosh synced to chapter shift (`-20 dB`)
  - `40.5s`: Warm swell whoosh into end-card (`-20 dB`)
