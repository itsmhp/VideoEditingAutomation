# Production Plan — Episode 19: The Shortcut Only Your Father Knew

## 1. Visual & Color Direction
- **Pillar Palette**: Quiet Love & Memory — late Sunday-afternoon golden hour filtering through tree-lined roads, warm amber dashboard gauges, worn leather steering wheel, nostalgic car-window reflections.
- **Mood**: Warm, wryly affectionate, deeply bittersweet — moving from fond amusement to quiet lump-in-the-throat clarity.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (critical for golden-hour car interiors — lets real sunset light warm the frame without pushing faces orange)
  - `Contrast: +5`
  - `Highlights: -34` (tames bright sky through windshields and low-angle sun flares on hoods/windows)
  - `Whites: -14`, `Shadows: -5`, `Saturation: 90`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 74, Intensity 0.27`) ONLY on warm dashboard dials, golden sunlight filtering through trees (no faces in frame), dusk headlights, and native titles — **never** globally over driver or passenger faces.

---

## 2. Beat-Synced Shotlist (12 Shots — 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Every father has a secret backroad he swears saves ten minutes, even when it clearly takes fifteen." | POV from passenger seat looking ahead down a sunlit tree-lined country/neighborhood lane as the car turns gently off a main road. | `driving tree lined road sunset car pov` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.2–8.4 | "He'd turn off the highway past the old brick bakery, down two narrow lanes lined with plane trees..." | Golden afternoon light flickering through overhead tree branches onto a quiet brick storefront and narrow street. | `quiet neighborhood brick street trees sunset` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 8.4–12.8 | "...nodding quietly at the dashboard as if he'd outsmarted the whole city." | Close-up of an older man's weathered hands resting calmly on a steering wheel, subtle satisfied nod visible in rearview mirror (check skin tone). | `older man hands steering wheel driving car` | Scale `180% → 188%` push-in; per-layer `Highlights -22`; `0.2s` cross-dissolve. |
| 04 | 12.8–16.8 | "From the back seat, you'd check the map on your phone and bite your tongue." | Back-seat shot looking past the headrest at a passenger glancing quietly down at a phone map, smiling faintly. | `passenger back seat car window looking phone` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `12.8s`. |
| 05 | 16.8–21.4 | "You only understood it years later, driving that same quiet stretch by yourself on a Sunday evening." | Slow side-window shot of an adult driving alone down a golden-hour tree-lined road, calm contemplative gaze (check skin tones). | `person driving alone sunset calm car interior` | Scale `182% → 190%` push-in; per-layer `Highlights -24`; `0.25s` cross-dissolve. |
| 06 | 21.4–25.0 | "There were no red lights there. No horns." | Wide open view of an empty winding road bathed in long amber Sunday-evening sun with zero traffic ahead. | `empty road golden hour sunset peaceful` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 07 | 25.0–29.4 | "Just long golden shadows and the radio turned low." | Macro close-up of warm vintage amber car dashboard gauges and radio dial glowing softly at dusk. | `car dashboard warm amber lights night closeup` | Scale `192% → 200%` tight push; `ADJ_Blur_Transitions` pulse at `25.0s`. |
| 08 | 29.4–32.8 | "It was never about saving time." | Soft light streaming through a car side window onto an empty passenger seat as golden tree shadows glide across the upholstery. | `empty car passenger seat sunset shadows` | Scale `188% → 180%` pull-out; `0.25s` cross-dissolve. |
| 09 | 32.8–37.4 | "It was about keeping you in the car a little longer." | Gentle rear-window view of golden tree-lined road receding slowly behind the car in warm twilight haze. | `car rearview sunset road trees nostalgic` | Scale `182% → 190%` slow push; `0.25s` cross-dissolve. |
| 10 | 37.4–40.0 | *[Emotional breath beat]* | Warm car headlights softly illuminating a quiet suburban driveway at dusk. | `car headlights quiet street evening warm` | Scale `190% → 182%` slow pull-out; `0.25s` cross-dissolve. |
| 11 | 40.0–41.5 | *[Transition breath]* | Soft bokeh of amber dashboard and dusk streetlights seen through windshield glass. | `car windshield bokeh twilight amber lights` | Scale `108% → 102%` slow drift; `0.35s` cross-dissolve to outro. |
| 12 | 41.5–45.5 | *[Outro End-Card — BGM swell]* | Deep warm charcoal backdrop with amber aura behind native Georgia typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `45.0–45.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`56 px`) + `Georgia-Italic` tag (`EP. 19 · QUIET LOVE & MEMORY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 22`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 225`, `Opacity: 66%`) to protect `#F5C77A` karaoke legibility during golden-hour road shots (Shots 01, 02, 06).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 74, Intensity 0.27`) ONLY to Shots 07 (amber dashboard gauges), 10 (dusk headlights), and 11 (windshield bokeh). Never apply over Shots 03, 04, or 05 (human hands/faces).
- **Outro Amber Aura (`41.3s–45.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`) behind `"The Shortcut Only Your Father Knew"` and `"Some detours are built to hold you longer."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `10.5s` (Shot 03 hands/mirror skin tone), `19.0s` (Shot 05 adult driver skin tone), `27.0s` (Shot 07 dashboard glow + subtitle legibility), `43.2s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep19`)**: `0 dB` (warm, fond, unhurried storytelling tone).
- **BGM (`BGM_Warm_Acoustic_Guitar_Strings`)**: Fingerpicked nylon guitar with soft cello warmth entering at `29.4s`. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `41.2s`, fade to `-48 dB` (`44.3–45.5s`).
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle soft car turn-signal click (`SFX_Turn_Signal_Soft`, 3 quiet clicks).
  - `12.8s`: Soft airy whoosh (`SFX_Soft_Whoosh`).
  - `25.0s`: Very faint warm car cabin hum + distant low radio static warmth (`SFX_Car_Cabin_Warm`, `25.0–32.8s`).
  - `32.8s`: Gentle velvet transition whoosh (`SFX_Velvet_Whoosh`).
