# Production Plan — Episode 20: The Bench That Faces Away From the Road

## 1. Visual & Color Direction
- **Pillar Palette**: Hidden City — cool steel-blue downtown avenues and glass towers contrasting with deep cedar greens, weathered teak wood, soft late-afternoon park light, and warm dusk park lanterns.
- **Mood**: Serene, architectural, quietly restorative — shifting from urban motion to sheltered calm.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (keeps dappled foliage natural and prevents warm afternoon sun from turning faces yellow)
  - `Contrast: +5`
  - `Highlights: -30` (protects sky reflections on park ponds and sunlit leaves)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 89`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.25`) ONLY on practical dusk park lanterns, shimmering water highlights (no faces), and native titles — **never** globally over seated park visitors.

---

## 2. Beat-Synced Shotlist (13 Shots — 47.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.4 | "Next time you walk through a city park, notice which wooden benches face the passing traffic and which ones turn their backs to it." | Smooth slow approach along a tree-shaded park path revealing a wooden bench angled calmly away from distant city traffic. | `wooden park bench city trees peaceful` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.4–7.4 | "Urban planners rarely place a bench by accident." | Architectural overhead angle of curved stone park paths intersecting neatly with geometric wooden benches. | `aerial city park paths benches symmetry` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 7.4–11.2 | "The ones facing the avenue are built for brief pauses — tying a shoelace, waiting for a ride..." | Curbside city bench facing an active avenue; a commuter pauses briefly to tie a shoe or check the street. | `person sitting city street bench traffic` | Scale `180% → 188%` push-in; per-layer `Highlights -20`; clean cut. |
| 04 | 11.2–14.2 | "...watching the city rush past." | Motion-blurred buses and taxis gliding past a sidewalk bench at late afternoon. | `city traffic passing sidewalk bench dusk` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 05 | 14.2–18.4 | "The ones tucked slightly deeper, facing a pond, a cedar tree..." | Quiet park bench nestled beneath tall evergreen trees looking out over a calm, gently rippling pond. | `empty park bench facing pond trees calm` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `14.2s`. |
| 06 | 18.4–22.4 | "...or even a quiet brick wall, are built for something gentler." | Sun-dappled wooden bench facing an ivy-draped old brick garden wall in soft afternoon shade. | `wooden bench ivy brick wall sunlight quiet` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 07 | 22.4–26.4 | "They create what architects call prospect and refuge..." | Rear three-quarter angle of a lone person sitting peacefully on a wooden bench, framed by tall trees behind and open space ahead. | `person sitting park bench back view peaceful` | Scale `180% → 188%` push-in; `ADJ_Blur_Transitions` pulse at `22.4s`. |
| 08 | 26.4–29.8 | "...solid wood behind your shoulders..." | Tactile macro close-up of weathered wooden bench slats and cast-iron armrests catching soft golden light. | `wooden park bench texture sunlight closeup` | Scale `192% → 200%` tight push; `0.2s` cross-dissolve. |
| 09 | 29.8–33.4 | "...open stillness in front of your eyes." | Calm eye-level view looking across a quiet park pond as light breeze ripples the reflections of dusk trees. | `calm park pond water ripples evening light` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 10 | 33.4–37.6 | "Even in the loudest downtown, someone left a small wooden chair turned away from the noise..." | Wide twilight shot of a quiet lit park bench nestled under trees with glowing downtown skyscrapers rising softly in the distance. | `park bench twilight city skyline background` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse at `33.4s`. |
| 11 | 37.6–41.6 | "...just in case you needed to catch your breath." | Soft side-profile of a person exhaling gently on a dusk park bench under warm lantern light, shoulders relaxed (check skin tone). | `person relaxing park bench evening calm` | Scale `188% → 180%` pull-out; per-layer `Highlights -22`; `0.25s` cross-dissolve. |
| 12 | 41.6–43.0 | *[Breath beat before outro]* | Warm cast-iron park lamp glowing softly above an empty wooden bench at blue hour. | `park lamp glowing empty bench dusk` | Scale `108% → 102%` slow drift; `0.35s` cross-dissolve to outro. |
| 13 | 43.0–47.0 | *[Outro End-Card — BGM swell]* | Deep slate-charcoal backdrop with warm amber aura behind native Georgia typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `46.5–47.0s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`54 px`) + `Georgia-Italic` tag (`EP. 20 · HIDDEN CITY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 225`, `Opacity: 65%`) behind lower-third karaoke text to preserve contrast against sunlit foliage and pond reflections (Shots 01, 05, 09).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.25`) ONLY to Shots 09 (water specular glints), 10 (distant skyline/lanterns), and 12 (dusk park lamp). Never apply to Shots 03, 07, or 11 (people).
- **Outro Amber Aura (`42.8s–47.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`) behind `"The Bench That Faces Away From the Road"` and `"Good cities hide quiet chairs inside the noise."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `31.5s` (Shot 09 bright pond reflection + subtitle contrast), `39.5s` (Shot 11 skin tone under dusk light), `44.8s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep20`)**: `0 dB` (grounded, serene, observant cadence).
- **BGM (`BGM_Ambient_Piano_Park_Air`)**: Warm open-voicing felt piano with subtle airy pad. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `42.5s`, fade to `-48 dB` (`45.8–47.0s`).
- **SFX (`-20 dB`)**:
  - `11.2s`: Soft distant city bus/traffic pass (`SFX_Distant_Avenue_Traffic`, `11.2–14.2s`).
  - `14.2s`: Gentle breathy whoosh transitioning into quiet park stillness (`SFX_Air_Whoosh`).
  - `16.0s`: Soft leaves rustling in light park breeze (`SFX_Park_Breeze_Leaves`, `16.0–22.4s`).
  - `33.4s`: Subtle warm whoosh into twilight skyline (`SFX_Soft_Whoosh`).
