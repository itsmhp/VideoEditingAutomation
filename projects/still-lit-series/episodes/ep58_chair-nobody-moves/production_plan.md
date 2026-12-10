# Production Plan — Ep 58: The Chair Nobody Moves Even Years Later

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Memory`

---

## 1. Visual & Color Direction

- **Palette**: Warm late-afternoon sunbeams through sheer curtains, rich walnut wood, faded woven fabric, quiet amber table lamps at dusk, soft dust motes floating in golden-gray shadow.
- **Mood**: Reverent, hushed, tender — like standing in a grandparents' living room when the house is finally quiet.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; lets natural afternoon warmth stay organic without yellowing walls or skin)
  - `Contrast`: `4` (soft, gentle tonal curve)
  - `Highlights`: `-32` (protects bright window curtains and sunlit wood grain)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over people or faces. Apply optical halation (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY to sunlit window shears, side-table lamps, and title graphics.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | Walk into certain homes, and you will notice an armchair angled toward a window that nobody ever sits in. | Quiet, composed medium-wide shot of an empty vintage armchair angled toward a tall sunlit window, sheer curtain stirring faintly. | `empty vintage armchair by window sunlight` | Scale `182% → 189%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s`; gentle glow on sunlit window |
| 02 | 4.2–7.8 | Its cushion still holds a faint dip from years of afternoon newspapers | Close-up of a worn fabric armchair cushion with soft creases and warm afternoon shadow falling across it. | `old fabric armchair cushion sunlight closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 03 | 7.8–11.2 | and folded glasses. | Still life of reading glasses resting beside a folded newspaper on a small wooden side table. | `reading glasses wooden side table warm light` | `0.2s` cross-dissolve; Scale `188% → 182%` slow pull-out |
| 04 | 11.2–14.8 | Guests perch on the sofa, even when the room is crowded. | Soft warm evening shot of family/friends seated together on a living room couch in low conversational light (wide/soft focus, skin-safe). | `family sitting sofa living room evening warm` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.2s`; Scale `183% → 189%` push-in (verify skin tones) |
| 05 | 14.8–18.8 | Nobody announces a rule; everyone simply leaves it untouched. | Slow pan away from a quiet living room toward the solitary empty armchair sitting calmly in its corner. | `empty chair corner living room quiet light` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 06 | 18.8–22.4 | Furniture is supposed to fill floor space. | Clean architectural detail of warm sunlight stretching across aged hardwood floorboards beneath wooden chair legs. | `sunlight wooden floor chair shadow home` | `ADJ_Blur_Transitions` pulse at `18.8s`; Scale `104% → 109%` push-in |
| 07 | 22.4–26.8 | Yet after someone is gone, a single wooden frame becomes a quiet boundary against forgetting. | Macro glide along a polished, slightly worn wooden armrest catching warm golden lamp light. | `wooden chair armrest worn warm light macro` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in |
| 08 | 26.8–30.8 | Moving it would give the living room three extra feet. | Quiet wide shot of a lived-in living room at dusk, soft lamp glowing beside the empty chair, framed photos faintly visible on a shelf. | `cozy living room dusk lamp empty armchair` | `ADJ_Blur_Transitions` pulse at `26.8s`; Scale `190% → 183%` pull-out; practical glow on side lamp |
| 09 | 30.8–34.8 | Leaving it there keeps a seat warm | Gentle close-up of a folded wool throw blanket draped neatly over the back of the empty armchair. | `knitted blanket draped on armchair warm light` | `0.2s` cross-dissolve; Scale `103% → 108%` push-in |
| 10 | 34.8–38.2 | for a voice the walls still remember. | Warm amber lamp light softly illuminating textured plaster wall and curtain shadows as evening deepens. | `warm lamp shadow wall evening quiet room` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in; practical glow on lamp |
| 11 | 38.2–40.6 | *(Stillness hold)* | Final wide frame of the empty armchair bathed in soft amber lamp glow against blue twilight outside the window. | `empty armchair evening lamp window twilight` | `0.2s` cross-dissolve; Scale `188% → 183%` pull-out; practical glow on lamp |
| 12 | 40.6–44.0 | *(Outro End-Card)* | Deep warm-charcoal fade with soft amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.6s`; fade out `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"The Chair Nobody Moves"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 63%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY on Shot 01 (sunlit window), Shot 08 (side lamp), Shot 10 (lamp shadow glow), and Shot 11 (evening lamp). Zero glow on Shot 04 guests.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.2s`, `18.8s`, `26.8s`, and `40.6s`.
- **Outro Amber Aura (`40.6–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, gentle, unhurried, deeply warm narration.
- **BGM**: Slow solo felt piano with delicate cello harmonics (nostalgic, reverent, ~60 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.4s`: `-15 dB` under narration
  - `40.4–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `11.2s`: Soft distant house-tone air whoosh
  - `18.8s`: Subtle creak of an old wooden floorboard + soft whoosh
  - `26.8s`: Faint warm clock-tick texture tucked briefly under transition
  - `40.4s`: Gentle low room-tone swell into outro
