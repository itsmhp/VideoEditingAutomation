# Production Plan — Ep 59: Why Corners of Old Steps Dip in the Middle

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `City`

---

## 1. Visual & Color Direction

- **Palette**: Cool slate-blue marble and rain-darkened granite, aged brass handrails, twilight sodium streetlamps reflecting in shallow rainwater pools on worn stone steps.
- **Mood**: Monumental yet intimate, contemplative, timeless — revealing human softness carved into the hardest materials of the city.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserves cool stone gray against warm amber reflections)
  - `Contrast`: `5`
  - `Highlights`: `-32` (keeps wet stone reflections and pale marble highlights detailed without clipping)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88` (clean architectural restraint)
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over pedestrians or faces. Apply optical halation (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY to architectural lamps, rain-puddle light reflections, and title graphics.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | Next time you climb an old library or subway staircase, look down at the center of each marble step. | Low-angle steady glide looking up a historic stone/marble staircase in soft moody evening light. | `old stone staircase marble library architecture` | Scale `182% → 190%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.2–7.6 | Notice how the stone dips gently inward like a shallow spoon. | Close-up side profile of visibly worn, concave old stone steps showing the subtle downward curve in raking light. | `worn stone steps curve architecture closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 03 | 7.6–11.2 | No single pair of shoes is heavy enough to carve solid granite. | Slow-motion low-angle close-up of a single pair of leather shoes stepping quietly up granite steps. | `shoes walking up stone stairs slow motion` | `0.2s` cross-dissolve; Scale `189% → 182%` slow pull-out |
| 04 | 11.2–14.8 | It takes decades of ordinary mornings—commuters chasing trains, | Soft motion-blurred montage of commuters climbing subway entrance stairs at cool blue-hour dusk (wide/silhouetted, skin-safe). | `commuters walking subway stairs morning rush` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.2s`; Scale `183% → 190%` push-in |
| 05 | 14.8–18.0 | students late for exams, | Classic university or library exterior steps with students carrying backpacks climbing in soft overcast light (back/wide view). | `students walking university stone stairs` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 06 | 18.0–21.4 | lovers lingering near the handrail— | Close-up of a hand resting softly along a polished aged brass staircase handrail in warm dusk light. | `hand on old brass handrail stairs warm` | `0.2s` cross-dissolve; Scale `103% → 109%` push-in |
| 07 | 21.4–25.0 | all placing their weight in almost the exact same spot. | Overhead top-down shot of footsteps crossing the exact center line of worn stone steps one after another. | `top down footsteps climbing stone stairs` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in |
| 08 | 25.0–29.2 | Rain settles in those hollows after a storm, | Macro shot of gentle rain droplets rippling in a thin puddle gathered inside the dip of an old stone step. | `rain water puddle stone steps closeup` | `ADJ_Blur_Transitions` pulse at `25.0s`; Scale `102% → 108%` push-in |
| 09 | 29.2–33.6 | turning a hundred thousand forgotten errands into small mirrors. | Warm golden streetlamp light shimmering inside a wet hollow on dark evening stone steps. | `wet stone stairs night streetlamp reflection` | `0.2s` cross-dissolve; Scale `189% → 182%` pull-out; practical glow on water reflections |
| 10 | 33.6–37.0 | Cities rarely remember our names. | Wide twilight shot of an imposing historic city building facade and quiet empty street beneath sodium lights. | `historic city building night street empty` | `ADJ_Blur_Transitions` pulse at `33.6s`; Scale `182% → 189%` push-in; practical glow on streetlamps |
| 11 | 37.0–41.2 | Yet even stone bends when enough people pass through quietly. | Serene low-angle twilight shot of empty wet marble steps gleaming softly beneath a single warm entrance lamp. | `empty wet stone stairs warm lamp night` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out; practical glow on entrance lamp |
| 12 | 41.2–45.0 | *(Outro End-Card)* | Deep slate-charcoal fade with soft amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `41.2s`; fade out `44.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"Why Old Steps Dip in the Middle"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shot 09 (wet stone lamp reflection), Shot 10 (streetlamps), and Shot 11 (entrance lamp). Never global over commuters.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.2s`, `25.0s`, `33.6s`, and `41.2s`.
- **Outro Amber Aura (`41.2–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, measured, architectural poise with quiet emotional resonance.
- **BGM**: Resonant ambient piano + slow sustained string fifths (timeless, reflective, ~64 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–41.0s`: `-15 dB` under narration
  - `41.0–43.6s`: Swell to `-10 dB` for outro end-card
  - `43.6–45.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `7.8s`: Two soft distant footsteps on marble
  - `11.2s`: Subtle reverberant air whoosh on chapter blur
  - `25.0s`: Soft rain-on-stone ambience swell + low whoosh
  - `41.0s`: Quiet atmospheric swell into outro
