# Production Plan — Episode 05: The Invisible Border on Every Sidewalk

## 1. Visual & Color Direction
- **Palette**: Dusk steel-blue pavement (`#1E2C3A`), wet asphalt reflections, warm storefront tungsten spill (`#E8A652`), and crisp architectural shadows.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve natural commuter skin tones against cool concrete)
  - `Contrast`: `5`
  - `Highlights`: `-30` (control bright storefront signage and wet pavement speculars)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 70`, `Intensity 0.25`) **ONLY** on streetlamps, distant crosswalk lights, and title layers — **never** globally over pedestrian faces.
- **Mood**: Flowing, observant, cinematic street photography in motion — top-down geometry meeting eye-level human grace.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–3.9 | "Stand on a busy city sidewalk and watch two strangers walk straight toward each other." | Eye-level dusk shot down a bustling city sidewalk, warm storefront lights lining the curb. | `busy city sidewalk evening pedestrians walking` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 3.9–7.6 | "There are no painted lanes, no traffic lights," | Top-down overhead shot of concrete sidewalk tiles with footsteps crossing in steady streams. | `overhead sidewalk pedestrians walking city aerial` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.6–10.6 | "and no signs telling anyone where to step." | Low-angle tracking shot of shoes moving effortlessly in opposite directions across wet pavement. | `shoes walking city sidewalk evening close up` | Slow push-in `180% → 188%`; clean rhythmic cut |
| 04 | 10.6–14.2 | "Yet ten feet apart, both shoulders tilt slightly," | Slow-motion medium shot of two commuters gracefully angling past each other in twilight light. | `commuters passing each other city street slow motion` | Pull-out `188% → 180%`; skin-safe per-layer `Highlights -12` |
| 05 | 14.2–17.2 | "and they slip past without a single brush." | Shallow-focus street shot of coats gliding past one another in fluid motion. | `people walking past each other blur city evening` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 06 | 17.2–21.4 | "Urban planners call it the sidewalk ballet—an unspoken grammar we learn without ever reading a rulebook." | Elevated architectural angle of a wide city plaza showing natural organic pedestrian streams. | `city plaza crowd walking aerial twilight` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | 21.4–25.2 | "Notice how pedestrians mirror the way their country drives," | Split-motion evening avenue with car headlights flowing in crisp lanes alongside sidewalk traffic. | `city street traffic lights pedestrians evening` | Slow push-in `180% → 188%`; local halation glow on distant streetlights |
| 08 | 25.2–28.6 | "drifting gently to the right or the left." | Symmetrical crosswalk shot showing two clean opposing streams parting effortlessly. | `pedestrians crossing crosswalk two directions aerial` | Pull-out `189% → 181%`; `0.2s` cross-dissolve |
| 09 | 28.6–32.4 | "Only tourists break the rhythm, pausing in the current" | Person stopping mid-sidewalk looking up at tall buildings while commuters weave smoothly around them. | `person looking up buildings busy city sidewalk` | Slow push-in `182% → 189%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | 32.4–35.4 | "like stones in a river." | Time-lapse or slow-shutter flow of pedestrians streaming smoothly around a stationary streetlamp. | `crowd flowing motion blur city street night` | Pull-out `188% → 180%`; `0.2s` cross-dissolve |
| 11 | 35.4–38.8 | "Every block holds a quiet agreement" | Wide golden-dusk canyon shot of a city avenue with glowing amber streetlamps coming on. | `city avenue streetlamps twilight architecture` | Slow push-in `182% → 190%`; local halation glow on streetlamps |
| 12 | 38.8–41.5 | "among thousands of strangers trying not to collide." | Quiet silhouetted pedestrians walking into warm twilight haze down an endless sidewalk. | `silhouettes walking city sidewalk evening warm` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 13 | 41.5–45.0 | *(Outro End-Card)* | Charcoal fade (`#050608`) with warm sodium-amber aura and native blurry-reveal end-card. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.0s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.6s`)**: Native `Georgia` (`48 pt`) + gold hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shots 07 (traffic/streetlights), 11 (avenue lamps), and 12 (silhouettes). Keep Shots 01, 04, 09 glow-free over faces.
- **Outro Amber Aura (`41.5s–45.0s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 21%`).
- **Visual QA (`see-frame`)**: Verify `1.8s` (intro), `12.5s` (Shot 04 commuters' faces), `30.5s` (Shot 09 person looking up), `37.0s` (Shot 11 bright streetlamps + subtitle legibility), and `43.2s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep05`)**: `0 dB`.
- **BGM (`BGM_Ep05`)**: Minimalist pizzicato strings + light brushed percussion in E minor, `88 BPM`.
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.0s`: Hold at `-15 dB`
  - `41.0s–43.5s`: Swell `-15 dB → -10 dB`
  - `43.5s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.5s`: Soft distant city footsteps & low traffic murmur (`-24 dB`, fades out by `4.2s`)
  - `17.2s`: Clean air whoosh on blur transition (`-20 dB`)
  - `28.6s`: Soft whoosh into tourist pause (`-20 dB`)
  - `35.4s`: Warm resonant swell cue into final avenue shot (`-20 dB`)
