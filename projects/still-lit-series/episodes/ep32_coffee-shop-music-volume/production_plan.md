# Production Plan — Episode 32: Why Coffee Shops Play Music Slightly Too Loud

## 1. Visual & Color Direction
- **Mood**: Urban twilight refuge, tactile café geometry, brass espresso steam, crisp glass-and-brick reflections.
- **Lighting Palette**: Twilight steel-blue outside the café window (`6000K`) balanced against warm tungsten pendant lamps (`3000K`) and dark walnut tabletops inside. Clean contrast with subtle steam haze.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserve natural skin tones of café patrons)
  - `Contrast`: `+6`
  - `Highlights`: `-32` (control bright window sky and shiny chrome espresso machines)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to pendant lamps/window bokeh shots without faces (Shots 1, 7, 12) and title layers—never on global Adjustment Layers or patron shots.

---

## 2. Beat-Synced Shotlist (12 Shots | 43.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–3.8` | "Notice how the music in a neighborhood café is never quite background, and never quite a concert." | Dusk exterior looking through a fogged café window—warm pendant lights glowing over silhouettes at wooden tables. | `cozy coffee shop window dusk street view` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `3.8–7.2` | "It sits right at the edge of seventy decibels—" | Close-up of a matte-black wall-mounted café speaker vibrating subtly near exposed brick and warm Edison bulbs. | `vintage speaker wall coffee shop interior` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.2–11.0` | "—loud enough to swallow the clink of spoons, soft enough that you don’t leave." | Macro slow-motion of a silver teaspoon stirring crema in a ceramic cup on a dark wooden table. | `spoon stirring coffee cup slow motion moody` | Slow push-in `184% → 193%`, `0.2s` cross-dissolve |
| 4 | `11.0–14.5` | "Architects call it acoustic masking." | Clean architectural wide shot of a café interior showing wooden rafters, ceiling baffles, and repeating pendant lamps. | `modern cafe interior architecture warm lighting` | Subtle push-in `180% → 188%`, `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `11.0s` |
| 5 | `14.5–18.5` | "Without it, a quiet room full of strangers turns into a courtroom..." | Quiet row of small bistro tables spaced close together, people reading or typing in stillness. | `people sitting alone coffee shop tables wide` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 6 | `18.5–22.5` | "...where every whisper travels three tables over." | Over-the-shoulder shot of two friends leaning in to talk softly across a tiny café table, out-of-focus patrons nearby. | `two people talking quietly cafe warm light` | Gentle push-in `182% → 189%`, `0.2s` cross-dissolve |
| 7 | `22.5–26.8` | "That steady hum of indie drums and espresso steam..." | Dramatic backlit jet of espresso steam rising from a chrome steam wand against a dark tiled bar. | `espresso machine steam wand dark cafe slow motion` | Slow pull-out `194% → 185%`, `ADJ_Blur_Transitions` pulse at `22.5s` |
| 8 | `26.8–30.5` | "...builds invisible walls around your table." | Top-down shot of a single wooden table—open notebook, ceramic mug, warm pool of lamp light isolating the space. | `coffee cup open notebook wooden table top down` | Slow push-in `182% → 190%`, `0.2s` cross-dissolve |
| 9 | `30.5–33.5` | "It isn’t noise at all." | Hands resting around a warm mug by the window while blurred city traffic passes outside in blue twilight. | `hands holding coffee mug by cafe window twilight` | Hold-drift pull-out `188% → 182%`, `0.2s` cross-dissolve |
| 10 | `33.5–37.5` | "It’s the city handing you a private room—" | Medium shot of a solitary reader by a rain-speckled window, completely absorbed, framed by warm interior shadows. | `person reading alone coffee shop window evening` | Slow push-in `182% → 190%`, `0.2s` cross-dissolve |
| 11 | `37.5–40.0` | "—right in the middle of a crowd." | Wide bustling café foreground softly out of focus, keeping one calm illuminated corner table sharp in the background. | `busy coffee shop warm bokeh people evening` | Slow pull-out `190% → 183%`, `0.3s` cross-dissolve |
| 12 | `40.0–43.5` | *(Outro End-Card)* | Soft amber bokeh of café pendant lights and twilight street reflections transitioning into the end-card aura. | `warm pendant lights bokeh cafe night` | `ADJ_Blur_Transitions` pulse at `40.0s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 32`), `Gaussian Blur` (`30 → 0 → 26`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 220`, `Opacity: 62%`) positioned behind lower-third karaoke subtitles.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) to keep `#F5C77A` emphasis words crisp over steam and bright glass.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 1 (window pendant lights), Shot 7 (backlit steam highlight), and Shot 12 (pendant bokeh). No glow on Shots 5, 6, 9, 10 (human faces/hands).
- **Outro Amber Aura (`40.0s–43.5s`)**: Full-comp `#F5A63B` solid + centered elliptical mask (`feather: 280`, `Opacity: 21%`) beneath end-card typography.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep32`)**: `0 dB` (clean mid-presence to sit effortlessly above café texture).
- **BGM (`BGM_Ep32`)**: Minimalist lo-fi upright bass + brushed snare + muted electric piano (warm urban nocturnal pulse). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `37.5s`, fade-out `-10 dB → -48 dB` (`41.8–43.5s`).
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle filtered café room tone + distant porcelain clink (`-25 dB` bed, ducks cleanly at `14.5s` for the "quiet room" contrast, then blooms back at `22.5s`)
  - `11.0s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `22.5s`: Espresso steam hiss accent (`-20 dB`) blended into blur transition
  - `40.0s`: Warm low-pass transition whoosh (`-20 dB`)
