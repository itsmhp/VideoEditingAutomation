# Production Plan — Ep 53: Why Park Paths Curve When Straight Lines Are Shorter

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `City`

---

## 1. Visual & Color Direction

- **Palette**: Twilight steel-blue city avenues contrasting with muted mossy greens, damp gravel, iron gates, and warm golden-hour / sodium-amber park lamps.
- **Mood**: Architectural, observant, quietly decompressing — shifting visually from rigid urban geometry to soft organic curves.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; avoids muddy yellow foliage or waxy skin on passersby)
  - `Contrast`: `5`
  - `Highlights`: `-30` (controls bright sky gaps through tree canopies)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89` (restrained greens and steel-blues)
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over pedestrians or faces. Use optical halation (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on evening park lamps and title graphics.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | Look down at any city park from above, and you will notice almost nothing runs in a straight line. | Top-down drone shot of a lush city park with sweeping curved footpaths winding through trees at dusk. | `aerial city park curved path trees drone` | Scale `182% → 190%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.0–7.4 | Every avenue outside the iron fence is a grid built for speed. | High-angle shot of rigid, straight city intersections and evening traffic lines moving in strict geometry. | `city street grid traffic evening aerial` | `0.2s` cross-dissolve; Scale `190% → 182%` pull-out |
| 03 | 7.4–11.2 | Yet the moment you step onto gravel, the walkway begins to bend. | Low-angle POV following footsteps stepping from concrete sidewalk onto a curving gravel park trail beside wrought-iron fencing. | `walking on gravel park path shoes closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 04 | 11.2–14.6 | Landscape architects call it a gentle detour. | Wide steady shot of a sweeping stone-edged path curving gently around a grassy knoll under soft twilight light. | `curved walkway city park trees twilight` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.2s`; Scale `183% → 189%` push-in |
| 05 | 14.6–18.4 | A straight path shows you the exit before you even arrive, | Symmetrical one-point perspective looking straight down a long concrete corridor or rigid urban boulevard toward distant traffic. | `long straight city street perspective evening` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 06 | 18.4–21.8 | pulling your eyes toward the next errand. | Fast-walking commuters in dark coats crossing a rigid crosswalk at dusk (silhouetted/wide, skin-safe). | `commuters walking fast city crosswalk dusk` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in |
| 07 | 21.8–25.6 | A curve hides what comes next behind a cluster of oaks, | Slow gliding shot along a winding tree-lined park trail disappearing gracefully behind dark oak trunks. | `winding park path oak trees autumn dusk` | `ADJ_Blur_Transitions` pulse at `21.8s`; Scale `103% → 109%` push-in |
| 08 | 25.6–29.4 | forcing your stride to soften without asking. | Back-profile shot of a solitary walker slowing down along a curved, lamp-lit park path. | `person walking slowly park path evening` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 09 | 29.4–33.2 | The city builds straight lines to move your body. | Clean architectural shot of glowing skyscraper grids and straight subway lines at blue hour. | `city skyline grid lights blue hour` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in |
| 10 | 33.2–37.0 | It curves the park so your mind can finally catch up. | Warm amber park streetlamps illuminating a gently bending wet pathway at twilight, leaves drifting softly. | `park streetlamp curved path night warm light` | `0.2s` cross-dissolve; Scale `104% → 109%` push-in; practical glow on park lamps |
| 11 | 37.0–40.4 | *(Breathing beat)* | Quiet bench nestled in the bend of a tree-lined park path, warm lamp glow pooling on empty gravel. | `empty park bench lamp light dusk` | `0.2s` cross-dissolve; Scale `188% → 183%` slow pull-out; practical glow on lamp |
| 12 | 40.4–44.0 | *(Outro End-Card)* | Deep twilight charcoal fade with warm amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.4s`; fade out `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"Why Park Paths Curve"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, subtle `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 62%`) behind karaoke subtitles for crisp readability over pale gravel and dappled foliage.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shot 10 and Shot 11 (park streetlamps). Never global over pedestrians.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.2s`, `21.8s`, and `40.4s`.
- **Outro Amber Aura (`40.4–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, crisp, unhurried documentary-poetic delivery.
- **BGM**: Subtle ambient neoclassical piano + gentle muted strings (reflective, breathing rhythm, ~70 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.2s`: `-15 dB` under VO
  - `40.2–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `7.6s`: Soft crunch of two footsteps on gravel
  - `11.2s`: Gentle breeze whoosh on blur transition
  - `21.8s`: Soft rustling oak leaves + subtle low whoosh
  - `40.2s`: Quiet air swell into outro
