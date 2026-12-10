# Production Plan — Ep 54: The Relief of Cancelled Plans

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `43.0s`
- **Pillar**: `Psychology`

---

## 1. Visual & Color Direction

- **Palette**: Crisp moody minimalism transitioning from cool blue-hour dusk outside the window to warm, low-contrast amber apartment lamps, soft knit textures, and muted phone-screen glow.
- **Mood**: Exhale, decompression, cozy solitude — visually releasing tension from stiff coats/shoes to warm mugs and quiet rooms.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; prevents warm apartment lamps from turning skin orange)
  - `Contrast`: `5`
  - `Highlights`: `-30` (smooth roll-off on phone screen glare and white ceramic mugs)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over faces or hands. Restrict optical halation (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY to practical floor/table lamps and title graphics.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | Your phone buzzes at six-fifteen: "Hey, so sorry, can we raincheck tonight?" | Close-up of a smartphone lighting up face-up on a dark wooden table at dusk, soft notification glow. | `smartphone notification screen dark table dusk` | Scale `103% → 109%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.0–7.6 | You type back "Of course, no worries at all"— | Thumbs casually typing a short message on a phone in dim evening light. | `hands texting smartphone evening indoor` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in |
| 03 | 7.6–11.2 | while a quiet wave of euphoria washes down your shoulders. | Someone standing by a dim apartment window, slowly slipping off a jacket and letting their shoulders drop (side/back angle, soft exposure). | `person taking off jacket home evening window` | `0.2s` cross-dissolve; Scale `189% → 182%` slow pull-out (check skin tone) |
| 04 | 11.2–14.8 | It is not that you dislike your friends. You meant it when you said yes on Tuesday. | Warm distant bokeh of a lively evening cafe window seen from outside, friends laughing through glass. | `friends cafe window night warm bokeh` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.2s`; Scale `182% → 188%` push-in |
| 05 | 14.8–18.8 | But Tuesday-you was spending energy that Friday-you had not earned yet. | Quiet shot of a tired hand resting beside a closed laptop and empty coffee mug on a desk as evening shadows lengthen. | `closed laptop desk evening shadow tired` | `0.2s` cross-dissolve; Scale `108% → 102%` pull-out |
| 06 | 18.8–22.8 | When plans fall through, you are handed an unscheduled evening | Soft hand clicking on a warm amber bedside or living room floor lamp as twilight settles outside. | `turning on warm lamp cozy apartment dusk` | `ADJ_Blur_Transitions` pulse at `18.8s`; Scale `183% → 190%` push-in; practical glow on lamp |
| 07 | 22.8–25.8 | with zero guilt attached. | Close-up of someone kicking off dress shoes or boots by the entryway mat in slow motion. | `taking off shoes doorway home indoor` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 08 | 25.8–28.4 | No shoes by the door. | Static, peaceful frame of a locked front door with a coat hanging calmly on a hook. | `apartment front door coat hook evening` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 09 | 28.4–31.4 | No small talk over loud plates. | Brief moody bokeh of clinking restaurant glassware and crowded blurred tables at night. | `busy restaurant tables night bokeh moody` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in |
| 10 | 31.4–35.8 | Sometimes the purest luxury in adult life | Close-up of hot tea or broth pouring slowly into a stoneware mug under soft warm kitchen light. | `pouring hot tea mug cozy evening light` | `ADJ_Blur_Transitions` pulse at `31.4s`; Scale `104% → 109%` push-in |
| 11 | 35.8–39.4 | is an hour you no longer have to perform. | Cozy wide shot of an empty sofa corner with a soft blanket, warm floor lamp glowing, rain or dusk outside the window. | `cozy living room lamp evening window quiet` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out; practical glow on lamp |
| 12 | 39.4–43.0 | *(Outro End-Card)* | Deep charcoal fade with soft amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `39.4s`; fade out `42.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"The Relief of Cancelled Plans"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY on Shot 06 (lamp shade) and Shot 11 (living room floor lamp). Zero global glow over faces or hands.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.2s`, `18.8s`, `31.4s`, and `39.4s`.
- **Outro Amber Aura (`39.4–43.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video layers.
- **Voiceover**: `0 dB`, warm, slightly wry, intimate conversational cadence.
- **BGM**: Warm lo-fi Rhodes electric piano + soft brushed vinyl texture (cozy, unhurried, ~66 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–39.2s`: `-15 dB` under narration
  - `39.2–41.8s`: Swell to `-10 dB` for outro end-card
  - `41.8–43.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `0.2s`: Single muted phone vibration on wood table
  - `18.8s`: Soft lamp switch click + gentle air whoosh
  - `31.4s`: Soft pouring liquid whisper + low whoosh on chapter blur
  - `39.2s`: Quiet room-tone swell into outro
