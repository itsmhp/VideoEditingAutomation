# Production Plan — Episode 40: The Umbrella Always Left by the Door

## 1. Visual & Color Direction
- **Mood**: Quiet domestic entryway warmth transitioning into sudden cool silver rain, ending in intimate early-morning kitchen stillness.
- **Lighting Palette**: Warm wooden hallway tones (`3100K`) paired with crisp overcast rain-blue (`5800K`) at the bus stop, returning to soft golden dawn light (`3300K`) by the window.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keep natural skin tones under both morning light and overcast rain)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (control bright doorway daylight and wet umbrella canopy glare)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 72`, `Intensity 0.26`) applied **ONLY** to warm hallway/streetlamp/dawn-window shots without faces (Shots 1, 7, 11, 12) and title layers—never globally or over shots showing hands/faces.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Standing in the corner beside the front door is a heavy black umbrella with a curved wooden handle—" | Static-feeling cinematic framing of a classic black umbrella with a curved timber handle resting neatly in a quiet home entryway corner. | `black umbrella wooden handle by front door home` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–7.5` | "—dry for weeks, never put away in the closet." | Close-up of the smooth polished wood grain of the curved umbrella handle catching soft warm hallway light. | `wooden umbrella handle close up warm light` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.5–11.5` | "Even on the clearest July morning, somebody leans it right where your hand has to pass it on the way out." | Warm bright morning sunbeams slanting across a front doorframe and wooden floor as a hand reaches for the doorknob. | `morning sunlight front door entryway hand doorknob` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 4 | `11.5–15.0` | "You never notice it on sunny days." | Crisp golden-hour sidewalk shadows of someone walking lightly outdoors under a clear summer sky. | `walking sunny sidewalk morning shadows summer` | Slow pull-out `190% → 182%`, `ADJ_Blur_Transitions` pulse (`0→25→0`, 12f) at `11.5s` |
| 5 | `15.0–19.0` | "You only remember it when clouds break over a bus stop three miles from home..." | Sudden gray downpour falling hard over a sheltered city bus stop at dusk, headlights gleaming off wet asphalt. | `rain falling city bus stop evening moody` | Subtle push-in `180% → 189%`, `0.2s` cross-dissolve |
| 6 | `19.0–23.0` | "...and you reach into your bag to find it already tucked there." | Close-up of hands unzipping a tote/backpack under a bus shelter and pulling out a compact folded umbrella. | `hand pulling umbrella out of bag rain` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 7 | `23.0–27.0` | *(visual beat: umbrella opening against the rain)* | Slow-motion shot of a black umbrella popping open in the rain as glowing amber streetlights reflect through the drops. | `opening black umbrella rain night streetlights slow motion` | Push-in `184% → 193%`, `ADJ_Blur_Transitions` pulse at `23.0s` |
| 8 | `27.0–31.0` | "Most love doesn’t announce itself with speeches." | Quiet silhouette of a person walking steadily home under a black umbrella along a rain-slicked neighborhood street. | `person walking under black umbrella rain evening` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 9 | `31.0–35.2` | "It just checks the weather before you wake up." | Early dawn silhouette of a parent/partner standing quietly by a misty kitchen window with a mug, looking out at gray morning clouds. | `person looking out rainy window early morning quiet` | Gentle push-in `180% → 188%`, `0.2s` cross-dissolve |
| 10 | `35.2–38.5` | *(breathing pause)* | Close-up of wet raindrops beading on a black umbrella resting neatly back in the entryway corner to dry. | `wet black umbrella raindrops doorway close up` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 11 | `38.5–41.0` | *(musical swell)* | Warm hallway lamp glowing softly beside the front door as early morning blue light filters through the sidelight glass. | `warm hallway lamp front door morning quiet` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `41.0–44.5` | *(Outro End-Card)* | Soft golden rain-lit bokeh over deep charcoal, transitioning smoothly into the amber end-card aura. | `warm rain lights bokeh dark background` | `ADJ_Blur_Transitions` pulse at `41.0s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 40`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent bar.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 64%`) centered behind lower-third karaoke text.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` emphasis words pop against both bright morning light and rainy reflections.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) strictly on Shot 1 (entryway lamp), Shot 7 (rainy streetlights), Shot 11 (hallway lamp), and Shot 12 (rain bokeh). Keep Shots 3, 6, 8, 9 (hands/silhouettes) glow-free.
- **Outro Amber Aura (`41.0s–44.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep40`)**: `0 dB` (warm, tender, unhurried storytelling cadence).
- **BGM (`BGM_Ep40`)**: Delicate felt piano + warm swelling string pad (quiet devotion, gentle dawn resolution). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.5s`, fade-out `-10 dB → -48 dB` (`42.7–44.5s`).
- **SFX (`-20 dB`)**:
  - `11.5s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `15.2s`: Soft sudden rain shower on pavement & shelter roof (`-22 dB` atmospheric bed through Shot 8)
  - `23.0s`: Crisp mechanical click & canvas pop of an umbrella opening (`-19 dB`) blended with blur transition
  - `41.0s`: Warm swell whoosh into end-card (`-20 dB`)
