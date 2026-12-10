# Production Plan — Episode 31: The Spare Key Taped Under the Porch

## 1. Visual & Color Direction
- **Mood**: Late-night homecoming, damp wood, quiet tungsten porchlight, unspoken forgiveness and safety.
- **Lighting Palette**: Warm amber porch bulb (`2700K–3000K`) cutting through cool slate-blue rain shadows (`5600K` ambient night). Deep charcoal shadows with tactile specular highlights on wet railings and brass.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; never push global yellow onto hands/faces)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (smooth roll-off on wet skin, sleeves, and porch bulb edges)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 72`, `Intensity 0.26`) applied **ONLY** to practical porch-light shots without faces (Shots 1, 8, 12) and native title layers—never on global Adjustment Layers or shots showing hands/faces.

---

## 2. Beat-Synced Shotlist (12 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–3.8` | "Look under the wooden lip of an old front porch..." | Low-angle dusk exterior of an old timber front porch with a single warm bulb glowing above the steps. | `old wooden front porch night warm light` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `3.8–7.2` | "...and your fingers might find a strip of gray duct tape—dry at the edges, holding one brass key." | Tight macro of fingers reaching under a weathered wooden ledge, brushing past rough grain to touch an old brass key. | `hand holding vintage brass key close up moody` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.2–10.8` | "Nobody puts it there for burglars, and nobody puts it there for convenience." | Dark quiet residential street at night, wet asphalt reflecting porch lamps, a solitary house in mid-frame. | `quiet neighborhood street night rain reflections` | Subtle drift push-in `180% → 188%`, `ADJ_Blur_Transitions` pulse (`0→24→0`, 12f) at `7.2s` |
| 4 | `10.8–14.5` | "It’s taped there for the version of you who comes home late..." | Silhouette of a person walking slowly up wet front steps in a dark jacket under evening mist. | `person walking home night rain silhouette` | Slow push-in `184% → 192%`, `0.2s` cross-dissolve |
| 5 | `14.5–18.0` | "...pockets empty, rain dripping off your sleeves..." | Close-up of raindrops beading and falling from a dark wool coat sleeve under dim streetlamp light. | `raindrops on dark coat sleeve night close up` | Gentle pull-out `194% → 186%`, `0.2s` cross-dissolve |
| 6 | `18.0–22.0` | "...too tired to knock and wake the house." | Darkened front window with drawn curtains and a faint sliver of warm hallway light behind the glass. | `house window night curtain dim warm light` | Slow push-in `182% → 189%`, `0.2s` cross-dissolve |
| 7 | `22.0–25.5` | "They never asked where you were going." | Quiet empty kitchen table at night, a single glass of water left beside a folded dishcloth in dim amber light. | `quiet kitchen night dim warm lamp` | Hold-drift pull-out `188% → 182%`, `ADJ_Blur_Transitions` pulse at `22.0s` |
| 8 | `25.5–29.5` | "They just made sure the door would never stay locked against you." | Macro shot of a brass key sliding into a worn deadbolt lock, turning slowly with a soft metallic catch. | `key unlocking front door night close up` | Push-in `184% → 194%`, `0.2s` cross-dissolve |
| 9 | `29.5–33.5` | "Years later, the lock is stiff and the tape has turned to dust—" | Weathered painted wood grain, peeling paint near a doorframe, aged brass hardware showing patina. | `old weathered wooden door lock patina macro` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 10 | `33.5–37.8` | "—yet the house still remembers how to let you in." | Front door easing open just a crack, spilling a warm golden bar of interior light onto the dark porch floor. | `door opening warm light dark hallway night` | Slow push-in `180% → 190%`, `0.2s` cross-dissolve |
| 11 | `37.8–41.0` | *(breathing pause / musical swell)* | Wide tranquil shot of the porch light glowing steady against falling rain as the frame settles. | `porch light glowing in rain night cinema` | Slow pull-out `188% → 182%`, `0.3s` cross-dissolve |
| 12 | `41.0–45.0` | *(Outro End-Card)* | Soft out-of-focus bokeh of warm amber porch light over deep charcoal, transitioning into the amber aura end-card. | `warm amber light bokeh dark background night` | `ADJ_Blur_Transitions` pulse at `41.0s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` subtitle tag `STILL LIT · EP 31`), animated `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), accented by a thin `#F5C77A` horizontal gold rule expanding from center.
- **Subtitle Scrim**: Full-comp `#04060B` solid with `create-mask` (`shape: "ellipse"`, `feather: 230`, `Opacity: 64%`) centered behind the lower-third karaoke text block.
- **Karaoke Layer**: Clean sans/serif legibility with subtle `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` highlighted words pop cleanly over wet reflections.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) strictly to Shot 1 (porch bulb), Shot 10 (door light spill), and Shot 11 (rain-lit porch lamp). Keep Shots 2, 4, 5 completely free of glow.
- **Outro Amber Aura (`41.0s–45.0s`)**: Full-comp `#F5A63B` solid with centered elliptical mask (`feather: 280`, `Opacity: 22%`) behind native blurry-reveal end-card title and closing line.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep31`)**: `0 dB` (intimate close-mic warmth, subtle low-shelf de-mud at 120 Hz).
- **BGM (`BGM_Ep31`)**: Sparse solo felt piano with soft low cello drone (minor-to-warm-major resolution). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB` during narration, swell `-15 dB → -10 dB` at `37.8s`, fade-out `-10 dB → -48 dB` (`43.2–45.0s`).
- **SFX (`-20 dB`)**:
  - `0.2s`: Soft distant rain bed + subtle porch-wood creak (`-24 dB` ambient bed under Shots 1–6)
  - `7.2s`: Soft muted air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `22.0s`: Soft muted air-whoosh synced to chapter shift (`-20 dB`)
  - `26.8s`: Delicate brass key-in-lock turn click (`-19 dB`, crisp foley accent)
  - `41.0s`: Gentle warm swell whoosh into end-card (`-20 dB`)
