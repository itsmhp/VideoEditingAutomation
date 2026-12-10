# Production Plan — Episode 03: The Phantom Urgency of One Left in Stock

## 1. Visual & Color Direction
- **Palette**: Crisp midnight minimalism — cool phone-screen cyan (`#7EA8BE`), muted crimson UI alert accent (`#C44536`), and a single warm bedside desk lamp (`#E2A459`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — let the natural screen vs. lamp contrast speak without tinting faces)
  - `Contrast`: `5`
  - `Highlights`: `-30` (control bright phone glass reflections and forehead glare)
  - `Whites`: `-12`
  - `Shadows`: `-6`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 70`, `Intensity 0.25`) **ONLY** on bedside lamp bulbs, warehouse overhead fixtures, and title layers — **never** on a global adjustment layer over faces lit by phone screens.
- **Mood**: Quiet, slightly hypnotic, crisp late-night intimacy transitioning to cold industrial scale.

---

## 2. Beat-Synced Shotlist (12 Shots | 43.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | "You weren't even sure you wanted the jacket—until five small red words appeared under the price." | Close-up over-the-shoulder shot of someone scrolling an online clothing store on a phone in a dark room. | `person scrolling phone dark room night shopping` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.0–6.8 | "Only one left in stock." | Extreme macro of a glowing smartphone screen with soft bokeh reflections on the glass. | `smartphone screen close up night reflection` | Pull-out `190% → 183%`; crisp cut on beat |
| 03 | 6.8–10.8 | "Suddenly your thumb hovers over the glass," | Tight close-up of a thumb pausing mid-air above an illuminated phone screen in dim bedroom light. | `thumb hovering smartphone screen dark close up` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve |
| 04 | 10.8–14.2 | "and your chest tightens like a train is pulling away." | Nighttime metro train pulling out of an empty station platform, streaking amber window lights. | `night train departing subway platform blur` | Pull-out `189% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 05 | 14.2–18.0 | "Psychologists call it scarcity bias, though it feels much simpler in the dark at midnight." | Moody side profile of a person sitting on the edge of a bed lit by a warm desk lamp and phone glow. | `person sitting bed night phone lamp moody` | Slow push-in `182% → 189%`; skin-safe per-layer `Highlights -18` |
| 06 | 18.0–21.8 | "Our brains still confuse a missing sweater with a disappearing season of food." | Atmospheric shot of autumn leaves blowing across a dim street at dusk, cool shadows lengthening. | `autumn leaves wind dusk moody street` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 07 | 21.8–25.8 | "Half the time, a warehouse across town" | Wide symmetrical aisle of a towering fulfillment warehouse stacked ceiling-high with cardboard boxes. | `large warehouse shelves boxes symmetry` | Slow push-in `180% → 188%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 08 | 25.8–29.4 | "holds forty more folded in plastic." | Close-up of rows of identical neatly folded garments wrapped in clear plastic on a rack. | `folded clothes rack retail warehouse stock` | Pull-out `188% → 180%`; `0.2s` cross-dissolve |
| 09 | 29.4–33.0 | "We rarely buy the thing because we need it." | Quiet shot of an unopened brown cardboard delivery box sitting beside a front door in dim evening light. | `cardboard delivery box floor hallway evening` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 10 | 33.0–36.8 | "We buy it so a stranger we will never meet" | Silhouetted silhouettes of passersby walking past a lit clothing boutique window at night. | `people walking past lit shop window night` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 11 | 36.8–40.0 | "doesn't take it first." | Phone placed face-down on a wooden nightstand beside a warm glowing lamp; screen fades to black. | `placing phone down nightstand lamp dark` | Slow push-in `180% → 187%`; local halation glow on lamp |
| 12 | 40.0–43.5 | *(Outro End-Card)* | Charcoal fade (`#050608`) with soft amber aura and native blurry-reveal end-card. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `43.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.6s`)**: Native `Georgia` (`52 pt`) + gold hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 65%`) behind karaoke layer.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shots 04 (train windows), 07 (warehouse ceiling lamps), and 11 (bedside lamp). Keep Shots 01, 05, 10 completely free of glow over faces/skin.
- **Outro Amber Aura (`40.0s–43.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 20%`).
- **Visual QA (`see-frame`)**: Verify `1.8s` (intro), `16.0s` (Shot 05 phone-lit face skin tone), `23.5s` (Shot 07 bright warehouse + subtitle legibility), `38.2s` (Shot 11 lamp), and `41.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep03`)**: `0 dB`.
- **BGM (`BGM_Ep03`)**: Soft ticking muted piano + warm Rhodes pad in A minor, `78 BPM`.
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–39.5s`: Hold at `-15 dB`
  - `39.5s–42.0s`: Swell `-15 dB → -10 dB`
  - `42.0s–43.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `4.0s`: Subtle muffled digital notification ping (`-22 dB`)
  - `10.8s`: Distant train whoosh on blur transition (`-20 dB`)
  - `21.8s`: Soft air whoosh into warehouse reveal (`-20 dB`)
  - `37.2s`: Gentle wooden thud as phone sets down (`-20 dB`)
