# Production Plan — Episode 01: The Seat Nearest the Draft

## 1. Visual & Color Direction
- **Palette**: Warm tungsten dining interiors (`#E6A756` practical bulbs) contrasted against slate-blue winter street air (`#1C2B3A`) entering through a glass restaurant door.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve natural winter skin tones, never push orange globally)
  - `Contrast`: `5`
  - `Highlights`: `-30` (smooth roll-off on faces, silverware, and white tablecloths)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 72`, `Intensity 0.26`) applied **ONLY** to practical restaurant pendant lamps, frost-lit doorway glass, and native title layers — **never** on a global adjustment layer over human faces.
- **Mood**: Intimate, nostalgic, tactile — steam rising from soup, heavy wool coats, warm table lamps against rain-flecked winter glass.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–3.8 | "Ever notice who always takes the chair closest to the door?" | Moody close-up of an empty wooden chair near a fogged restaurant entrance at night; warm pendant light overhead. | `empty restaurant chair night window warm light` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title over top third |
| 02 | 3.8–7.4 | "In winter, every time someone walks in," | Glass café door swinging open into a dimly lit dining room, cold blue street light spilling in. | `cafe door opening night winter street` | Pull-out `190% → 182%`; `0.2s` cross-dissolve from Shot 01 |
| 03 | 7.4–10.8 | "a thin blade of cold air slides across the floor." | Low-angle shot of winter boots stepping across wooden floorboards, condensation near the threshold. | `winter boots wooden floor restaurant entrance` | Slow push-in `180% → 188%`; cut on door-close breath |
| 04 | 10.8–14.5 | "Most of us reach for the inner booth, where the heater hums" | Cozy upholstered corner booth bathed in amber sconce light, steam curling off a teacup. | `cozy restaurant booth warm lighting tea steam` | Pull-out `188% → 180%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 05 | 14.5–17.8 | "and the tablecloth stays warm." | Close-up of hands resting near a glowing table candle on a linen cloth, soft bokeh. | `hands warm candle restaurant table linen` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 06 | 17.8–21.5 | "Yet someone at the table always sets their coat down on the outer edge" | Medium shot of an older parent draping a wool coat over the back of the aisle-side chair. | `older man draping coat restaurant chair` | Pull-out `188% → 181%`; skin-safe per-layer `Highlights -15` if warm overhead cast |
| 07 | 21.5–24.2 | "without a word." | Tight shot of weathered hands folding a napkin calmly on the table edge. | `older hands folding napkin dinner table` | Slow push-in `180% → 187%`; `0.2s` cross-dissolve |
| 08 | 24.2–27.5 | "They say they like the legroom," | Casual family dinner angle from the outer chair looking inward toward laughing faces in soft focus. | `family dinner restaurant warm laughing bokeh` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 09 | 27.5–30.5 | "or that it is easier to flag down the waiter." | Subtle hand raised gently in warm restaurant ambiance, amber pendant bulbs glowing behind. | `restaurant dinner raising hand waiter warm` | Slow push-in `182% → 189%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | 30.5–34.2 | "Years later, you sit in that same corner" | Younger adult sitting alone in the outer chair by the window, coat draped behind them, night reflections. | `person sitting alone restaurant window night` | Pull-out `189% → 181%`; exposure harmonized (`-0.2 EV`) |
| 11 | 34.2–37.4 | "and feel the chill hit your shoulder." | Close-up of person pulling their collar slightly tighter as the door opens off-frame, cool rim light. | `person adjusting coat collar cold evening` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 12 | 37.4–41.5 | "And you finally realize they never liked the draft. They just wanted your back to stay warm." | Warm tungsten close-up of a glowing table lamp and two untouched chairs facing each other in quiet stillness. | `warm restaurant table lamp two chairs night` | Slow pull-out `190% → 182%`; `0.2s` cross-dissolve; local halation glow on lamp |
| 13 | 41.5–45.0 | *(Outro End-Card)* | Deep charcoal fade (`#050608`) with soft amber aura and native blurry-reveal end-card typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.0s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.6s`)**: Native `Georgia` (`54 pt`, tracking `+60`) + gold accent hairline (`#F5C77A`, `140×2 px`). Animate `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, subtle `ADBE Glo2` (`Threshold 80`, `Radius 45`, `Intensity 0.25`).
- **Feathered Ellipse Subtitle Scrim**: Full-comp solid (`1080×1920`, `#04060B`) positioned behind karaoke subtitle layer with `create-mask` (`shape: "ellipse"`, `feather: 220`, `Opacity: 64%`) centered over lower-third subtitle zone.
- **Karaoke Subtitles**: White base (`#F7F5F0`), active emphasis words in `#F5C77A`, subtle `Drop Shadow` (`Opacity 65%`, `Distance 4`, `Softness 18`) + gentle `Glow` (`Intensity 0.18`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY to Shots 01, 04, and 12 (non-face practical lamp/candle frames). Keep Shots 06, 08, 10, 11 completely free of glow.
- **Outro Amber Aura (`41.5s–45.0s`)**: Full-comp solid `#F5A63B` + elliptical mask (`feather: 280`, `Opacity: 22%`), behind `Georgia` Main Title and `Georgia-Italic` closing line.
- **Visual QA (`see-frame`)**: Verify `1.8s` (intro), `19.5s` (Shot 06 face/skin), `32.5s` (Shot 10 face/skin), `39.0s` (Shot 12 bright lamp + subtitle legibility), and `43.2s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep01`)**: `0 dB` (warm close-mic condenser EQ, gentle de-esser, high-pass at `80 Hz`).
- **BGM (`BGM_Ep01`)**: Minimalist felt piano & warm cello drone in D minor, `64 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–41.0s`: Hold at `-15 dB` under narration
  - `41.0s–43.5s`: Gentle swell `-15 dB → -10 dB` on outro reveal
  - `43.5s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `4.0s`: Soft wooden café door bell + faint winter wind brush (`-20 dB`)
  - `10.8s`: Soft air whoosh on blur transition into warm booth (`-20 dB`)
  - `27.5s`: Low resonant whoosh on memory-shift blur pulse (`-20 dB`)
  - `35.0s`: Subtle winter draft whisper (`-22 dB`)
