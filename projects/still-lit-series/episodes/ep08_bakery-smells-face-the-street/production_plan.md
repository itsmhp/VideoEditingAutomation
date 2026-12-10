# Production Plan — Episode 08: Why Bakery Smells Always Face the Street

## 1. Visual & Color Direction
- **Palette**: Crisp early-morning slate-blue street (`#22303D`) colliding with golden bakery window glow (`#EAA84C`), toasted sourdough amber, and drifting white steam.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — let the natural warm interior vs. cool morning street contrast carry the emotion)
  - `Contrast`: `5`
  - `Highlights`: `-32` (control white flour clouds, bright window glass, and bakery oven reflections)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 74`, `Intensity 0.27`) **ONLY** on glowing bakery shopfronts, warm oven interiors, and title layers — **never** globally over bakers' or pedestrians' faces.
- **Mood**: Cozy, architectural, appetizing — cool crisp dawn air suddenly warmed by artisan craft and street-level geometry.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Ever walk past a quiet street corner at seven in the morning and suddenly smell warm butter and toasted crust?" | Quiet European or city street corner at early dawn with a glowing warm bakery window illuminating the pavement. | `bakery storefront early morning street warm light` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title; local halation |
| 02 | 4.2–7.4 | "You haven't even seen the sign yet," | Close-up of a pedestrian's boots slowing gently along a cool morning sidewalk past brick walls. | `person walking morning sidewalk street slow` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.4–10.4 | "but your feet already slow down." | Soft candid shot of a commuter turning their head subtly toward a warm lit doorway in morning mist. | `person looking bakery window morning street` | Slow push-in `180% → 188%`; skin-safe per-layer `Highlights -14`; NO glow |
| 04 | 10.4–13.6 | "That drift isn't an accident of open windows." | Atmospheric close-up of warm steam drifting upward from a metal street-level exhaust grate into cool air. | `steam rising street vent cold morning air` | Pull-out `189% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 05 | 13.6–17.4 | "For generations, neighborhood bakeries have angled their exhaust vents" | Architectural exterior shot of a vintage brick bakery facade, brass details, and morning light. | `vintage brick bakery facade street architecture` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 06 | 17.4–20.8 | "straight toward the sidewalk at nose level." | Eye-level tracking shot gliding past fogged bakery glass packed with golden croissants and loaves. | `bakery window pastries croissants glass morning` | Pull-out `188% → 180%`; `0.2s` cross-dissolve |
| 07 | 20.8–24.6 | "No billboard can compete with the scent of bread cooling in cold morning air." | Macro slow-motion shot of steam curling off a freshly baked crusty sourdough loaf on a wooden rack. | `fresh bread steam rising bakery close up` | Slow push-in `180% → 188%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 08 | 24.6–28.2 | "Long before anyone invented targeted ads," | Wide moody shot of modern city neon signs and glowing digital billboards at twilight. | `city neon billboards street architecture dusk` | Pull-out `190% → 182%`; `0.2s` cross-dissolve; local halation on neon |
| 09 | 28.2–32.0 | "bakers knew that memory travels faster through the nose than the eyes." | Warm interior shot of a baker's flour-dusted hands sliding loaves from a glowing deck oven. | `baker hands bread oven flour warm light` | Slow push-in `182% → 190%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); NO glow over face |
| 10 | 32.0–35.4 | "A city doesn't just speak in neon and concrete." | Atmospheric street shot of quiet concrete buildings waking up under soft early-morning blue light. | `quiet city street concrete buildings dawn` | Pull-out `188% → 181%`; `0.2s` cross-dissolve |
| 11 | 35.4–38.6 | "Sometimes it calls you in" | Brass door handle turning gently as a bakery door opens into golden interior light. | `opening cafe bakery door warm interior` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 12 | 38.6–41.5 | "with flour and heat." | Slow-motion dusting of fine flour floating through a golden shaft of morning light inside the bakery. | `flour floating golden sunlight bakery slow motion` | Pull-out `190% → 182%`; local halation glow on backlit dust |
| 13 | 41.5–45.0 | *(Outro End-Card)* | Charcoal fade (`#050608`) with warm amber aura and native blurry-reveal end-card typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.0s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`50 pt`) + gold accent hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shots 01 (bakery window), 08 (neon signs), and 12 (backlit flour sunbeam). Keep Shots 03 and 09 glow-free over human skin.
- **Outro Amber Aura (`41.5s–45.0s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 23%`).
- **Visual QA (`see-frame`)**: Verify `2.0s` (intro), `9.0s` (Shot 03 pedestrian face), `30.0s` (Shot 09 baker hands/skin), `40.0s` (Shot 12 backlit flour + subtitle legibility), and `43.2s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep08`)**: `0 dB`.
- **BGM (`BGM_Ep08`)**: Warm acoustic nylon guitar + soft brushed snare & accordion drone in D major, `76 BPM`.
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.0s`: Hold at `-15 dB`
  - `41.0s–43.5s`: Swell `-15 dB → -10 dB`
  - `43.5s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `10.4s`: Soft warm air-vent whoosh on blur transition (`-20 dB`)
  - `20.8s`: Subtle crisp bread-crust crackle + air pulse (`-20 dB`)
  - `28.2s`: Soft whoosh into bakery oven (`-20 dB`)
  - `35.8s`: Gentle wooden shop door chime (`-21 dB`)
