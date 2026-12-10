# Production Plan — Episode 04: The Pen That Never Left His Shirt Pocket

## 1. Visual & Color Direction
- **Palette**: Warm early-morning kitchen tungsten (`#E6B16A`), faded cotton shirt blues (`#5A7084`), aged paper cream, and soft walnut wood grain.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — protect natural skin tones on older hands and faces)
  - `Contrast`: `5`
  - `Highlights`: `-32` (gentle roll-off on white cotton shirts, paper, and morning window light)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 74`, `Intensity 0.27`) **ONLY** on dawn kitchen window shafts, warm practical desk lamps, and title layers — **never** globally over hands or faces.
- **Mood**: Tender, grounded, tactile — cotton weave, clicking plastic pen, morning coffee steam, quiet reverence.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Look at the left breast pocket of an old button-down shirt, and you can still see the faint blue smudge." | Macro close-up of a folded cotton dress shirt hanging in warm closet light, focus on the breast pocket. | `folded dress shirt cotton fabric warm light` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.2–7.6 | "He carried the same cheap ballpoint everywhere—" | Tight shot of a classic blue ballpoint pen resting on an oak table beside eyeglasses. | `ballpoint pen wooden table eyeglasses warm` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.6–10.8 | "to the hardware store, to weddings," | Older man adjusting his jacket lapel in soft golden afternoon light, warm natural bokeh. | `older man adjusting suit jacket warm light` | Slow push-in `180% → 188%`; skin-safe per-layer `Highlights -15` |
| 04 | 10.8–14.2 | "to the kitchen table at dawn." | Quiet morning kitchen table with a newspaper, steaming mug, and sunlight streaming across wood. | `morning kitchen table newspaper coffee sunlight` | Pull-out `189% → 181%`; local halation glow on window beam |
| 05 | 14.2–18.0 | "Whenever a form needed a signature," | Close-up of weathered hands clicking a ballpoint pen and signing a paper form calmly. | `older hand writing pen paper close up` | Slow push-in `182% → 189%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 06 | 18.0–21.5 | "or a phone number had to be written on a napkin," | Hand jotting quick notes on a paper napkin at a warm café table. | `hand writing note napkin cafe table` | Pull-out `188% → 180%`; `0.2s` cross-dissolve |
| 07 | 21.5–25.2 | "his hand moved before anyone finished asking." | Warm candid shot of an older man reaching gently into his shirt pocket with a quiet smile. | `senior father warm smile portrait indoor` | Slow push-in `180% → 187%`; `0.2s` cross-dissolve; NO glow |
| 08 | 25.2–29.0 | "Back then, it just looked like an old habit from an office job." | Vintage wooden desk with notebooks, a brass lamp, and stacks of neatly tied envelopes. | `vintage wooden desk lamp notebooks warm` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 09 | 29.0–33.0 | "Now, whenever you dig through a bag looking for something to write with," | Young adult rummaging through a canvas backpack at a counter in muted daylight. | `person searching inside bag hands close up` | Slow push-in `182% → 190%`; exposure harmonized (`-0.25 EV`) |
| 10 | 33.0–36.2 | "you finally understand." | Quiet close-up of a person pausing at a sunlit doorway, looking down thoughtfully. | `person standing sunlit doorway pensive portrait` | Pull-out `188% → 181%`; `0.2s` cross-dissolve; skin-safe check |
| 11 | 36.2–39.5 | "Some people keep a pen over their heart" | Macro shot of a hand clipping a simple pen neatly into the left breast pocket of a shirt. | `putting pen in shirt pocket close up` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 12 | 39.5–42.0 | "so they are always ready to help." | Warm amber sunlight falling across an empty wooden chair and a pen resting on a notebook. | `pen on notebook warm sunlight table` | Pull-out `190% → 182%`; local halation glow on sunlit edge |
| 13 | 42.0–45.5 | *(Outro End-Card)* | Deep charcoal fade (`#050608`) with warm amber aura and native blurry-reveal typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`50 pt`) + gold accent hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shots 04 (morning kitchen window), 08 (desk lamp), and 12 (sunlit notebook). Keep Shots 03, 05, 07, 10 completely glow-free.
- **Outro Amber Aura (`42.0s–45.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 23%`).
- **Visual QA (`see-frame`)**: Verify `2.0s` (intro), `23.0s` (Shot 07 father's face skin tone), `34.5s` (Shot 10 portrait skin tone), `40.8s` (Shot 12 sunlit notebook + subtitle legibility), and `43.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep04`)**: `0 dB`.
- **BGM (`BGM_Ep04`)**: Warm fingerpicked acoustic guitar + soft upright piano harmonics in G major, `68 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–41.5s`: Hold at `-15 dB`
  - `41.5s–44.0s`: Swell `-15 dB → -10 dB`
  - `44.0s–45.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `14.5s`: Crisp double-click of a ballpoint pen (`-20 dB`)
  - `15.5s`: Soft pen scratching on paper (`-22 dB`)
  - `25.2s`: Gentle air whoosh on blur transition (`-20 dB`)
  - `36.5s`: Soft fabric brush as pen clips into pocket (`-21 dB`)
