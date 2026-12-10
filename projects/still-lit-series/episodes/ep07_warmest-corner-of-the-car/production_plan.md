# Production Plan — Episode 07: The Warmest Corner of the Car

## 1. Visual & Color Direction
- **Palette**: Pre-dawn frost blue (`#192838`) outside the windshield contrasted against warm amber dashboard gauges (`#E59D4B`) and soft interior cabin shadows.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve cold dawn blue outside without making skin look sickly or overly orange)
  - `Contrast`: `5`
  - `Highlights`: `-30` (smooth roll-off on frosty windshields, headlights, and dashboard reflections)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 72`, `Intensity 0.26`) **ONLY** on glowing amber dashboard dials, headlights in frost/fog, and title layers — **never** globally over faces or bare hands.
- **Mood**: Hushed, pre-dawn intimacy — frost crystals on glass, glowing speedometer needles, quiet windshield wipers, tender stillness.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "On freezing mornings, before the engine even had time to warm up, the dashboard vents blew nothing but ice." | Macro shot of a frost-covered car windshield at dawn with amber dashboard lights glowing softly inside. | `frost car windshield winter morning dawn` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.2–7.6 | "Yet the passenger seat always seemed to thaw" | Interior angle from the passenger side looking out at foggy pre-dawn streetlights through misty glass. | `car passenger window winter morning fog lights` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.6–10.6 | "ten minutes before the driver's side." | Warm orange dashboard instrument cluster illuminating gently in a dark car cabin. | `car dashboard amber lights night morning close up` | Slow push-in `180% → 188%`; local halation glow on gauges |
| 04 | 10.6–14.2 | "Half asleep against the window," | Soft side profile of a young passenger resting their head lightly against a fogged car window. | `person resting head car window winter morning` | Pull-out `188% → 181%`; skin-safe per-layer `Highlights -15`; NO glow |
| 05 | 14.2–17.8 | "you never noticed the quiet click of the vent louvers turning away from the wheel." | Extreme close-up of fingers gently adjusting a car dashboard air vent angle in dim cabin light. | `hand adjusting car air vent dashboard close up` | Slow push-in `182% → 190%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 06 | 17.8–21.4 | "You only felt the heat pooling around your knees" | Cozy shot of a wool coat or blanket tucked over knees in a dimly lit car seat, passing streetlights. | `winter coat car seat warm streetlights bokeh` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 07 | 21.4–25.2 | "while someone else gripped a freezing steering wheel with bare fingers." | Tight close-up of weathered bare hands holding a dark steering wheel firmly in cold dawn light. | `hands gripping steering wheel winter driving morning` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve; NO glow |
| 08 | 25.2–28.8 | "They kept their eyes on the frosted windshield" | Subtle reflection of a calm driver's eyes in the rearview mirror, soft dawn road ahead. | `driver eyes rearview mirror dawn moody` | Pull-out `189% → 181%`; skin-safe check; `0.2s` cross-dissolve |
| 09 | 28.8–32.0 | "and never mentioned their hands." | Headlights cutting quietly through an empty, misty winter residential street before sunrise. | `car headlights misty winter street early morning` | Slow push-in `182% → 190%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); local halation |
| 10 | 32.0–35.8 | "Years later, you start your own car in January," | Turning a key / pushing start in a cold morning cabin as dashboard needles sweep awake. | `starting car engine cold morning dashboard` | Pull-out `188% → 180%`; `0.2s` cross-dissolve |
| 11 | 35.8–39.2 | "angle the vent toward the empty seat beside you," | Quiet wide cabin shot showing the empty passenger seat bathed in soft early-morning golden light. | `empty car passenger seat morning sunlight quiet` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 12 | 39.2–42.0 | "and finally know why." | Warm golden sunrise breaking over the frost-edged hood of a parked car, breath/exhaust rising gently. | `car sunrise winter frost warm light` | Pull-out `190% → 182%`; local halation glow on sunrise rim |
| 13 | 42.0–45.5 | *(Outro End-Card)* | Charcoal fade (`#050608`) with soft amber aura and native blurry-reveal end-card typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`50 pt`) + gold accent hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 65%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shots 03 (dashboard gauges), 09 (headlights in mist), and 12 (sunrise rim). Keep Shots 04, 07, 08 completely glow-free over skin/hands.
- **Outro Amber Aura (`42.0s–45.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 23%`).
- **Visual QA (`see-frame`)**: Verify `2.0s` (intro), `12.5s` (Shot 04 passenger face), `23.0s` (Shot 07 hands on wheel), `30.2s` (Shot 09 bright headlights + subtitle legibility), and `43.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep07`)**: `0 dB`.
- **BGM (`BGM_Ep07`)**: Intimate solo piano + warm muted strings in B♭ major, `62 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–41.5s`: Hold at `-15 dB`
  - `41.5s–44.0s`: Swell `-15 dB → -10 dB`
  - `44.0s–45.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.5s`: Soft muffled car heater fan hum (`-24 dB`, fades out by `4.2s`)
  - `14.5s`: Crisp plastic click of a dashboard vent turning (`-20 dB`)
  - `28.8s`: Soft air whoosh on blur transition (`-20 dB`)
  - `32.4s`: Gentle engine ignition murmur (`-21 dB`)
