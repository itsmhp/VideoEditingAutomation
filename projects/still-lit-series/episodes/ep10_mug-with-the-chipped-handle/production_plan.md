# Production Plan — Episode 10: The Mug With the Chipped Handle

## 1. Visual & Color Direction
- **Palette**: Quiet Sunday morning kitchen shadows (`#1A1B1E`), stoneware ceramic cream, warm amber kettle steam (`#E5A956`), and soft rain-washed window light.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve natural ceramic glazes and soft morning hand skin tones)
  - `Contrast`: `5`
  - `Highlights`: `-32` (tame specular reflections on glossy ceramic mugs and white porcelain stacks)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 74`, `Intensity 0.27`) **ONLY** on kitchen under-cabinet lights, sunlit window steam, and title layers — **never** globally over hands or human faces.
- **Mood**: Tactile, soulful, intimate — ceramic clinks, rising tea steam, quiet domestic nostalgia.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | "Open any kitchen cupboard, and behind the matching white dishes sits one stubborn old mug." | Hand opening a wooden kitchen cabinet door revealing neat stacks of white porcelain and one worn ceramic mug behind. | `opening kitchen cabinet ceramic mugs warm light` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.0–7.6 | "The glaze is spider-webbed with fine cracks, the handle has a small half-moon chip," | Macro close-up of a rustic, slightly weathered handmade ceramic mug resting on a dark wood counter. | `vintage rustic ceramic mug close up texture` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.6–10.8 | "and the color faded ten winters ago." | Soft window-lit shot of frost or rain beads outside a quiet kitchen window behind the mug. | `coffee mug window rain winter morning moody` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve |
| 04 | 10.8–14.6 | "Every time the shelves get cleaned out, someone holds it over the trash," | Medium close-up of hands pausing while sorting kitchenware, holding a single worn mug thoughtfully. | `hands holding old mug kitchen counter thoughtful` | Pull-out `188% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); NO glow |
| 05 | 14.6–18.4 | "hesitates, and quietly sets it back on the bottom rack." | Gentle slow-motion shot of a hand placing the mug carefully back onto a wooden cupboard shelf. | `placing ceramic mug wooden shelf kitchen` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 06 | 18.4–22.0 | "Guests always get the pristine cups." | Clean, bright table setting with matching white porcelain teacups and saucers being poured for company. | `pouring tea white porcelain cups table setting` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); exposure `-0.25 EV` |
| 07 | 22.0–25.2 | "Nobody would dream of serving company from the chipped one." | Overhead shot of a polite dinner table with clinking glassware and pristine matching dishes. | `neat dinner table white dishes warm gathering` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve |
| 08 | 25.2–29.2 | "Yet on lonely Sunday mornings," | Quiet dim kitchen at early dawn, a kettle softly steaming under a single warm under-cabinet light. | `kettle steaming quiet kitchen early morning dark` | Pull-out `189% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); local halation |
| 09 | 29.2–33.2 | "that is the only mug your fingers reach for in the dark." | Close-up of hot coffee or tea pouring slowly into the worn ceramic mug, rich steam curling upward. | `pouring coffee rustic mug steam morning dark` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 10 | 33.2–36.8 | "Because some things are kept long after they break—" | Person standing quietly by a sunlit kitchen window, cradling the warm mug with both hands against their chest. | `person holding warm mug window morning light` | Pull-out `188% → 181%`; skin-safe per-layer `Highlights -15`; NO glow |
| 11 | 36.8–39.8 | "simply because of whose hands" | Tight, tender close-up of two hands wrapped firmly around the warm ceramic body of the mug. | `two hands holding warm coffee mug close up` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 12 | 39.8–42.0 | "warmed them first." | Still shot of the worn mug steaming gently in a golden patch of Sunday morning sun on a wooden table. | `steaming coffee mug wooden table morning sunlight` | Pull-out `190% → 182%`; local halation glow on backlit steam |
| 13 | 42.0–45.5 | *(Outro End-Card)* | Charcoal fade (`#050608`) with warm amber aura and native blurry-reveal end-card typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`50 pt`) + gold accent hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shots 08 (under-cabinet light/kettle steam) and 12 (sunlit steam). Keep Shots 04, 10, 11 (hands/faces) completely glow-free.
- **Outro Amber Aura (`42.0s–45.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 24%`).
- **Visual QA (`see-frame`)**: Verify `2.0s` (intro), `34.8s` (Shot 10 person by window skin tones), `38.0s` (Shot 11 hands around mug), `40.8s` (Shot 12 sunlit steam + subtitle legibility), and `43.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep10`)**: `0 dB`.
- **BGM (`BGM_Ep10`)**: Warm solo cello + gentle felt piano chords in C major / A minor, `60 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–41.5s`: Hold at `-15 dB`
  - `41.5s–44.0s`: Swell `-15 dB → -10 dB`
  - `44.0s–45.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.6s`: Soft wooden cupboard hinge creak (`-22 dB`)
  - `16.5s`: Gentle ceramic clink on wooden shelf (`-20 dB`)
  - `25.2s`: Soft air whoosh into Sunday dawn kettle (`-20 dB`)
  - `29.6s`: Warm liquid pour into ceramic mug (`-21 dB`)
