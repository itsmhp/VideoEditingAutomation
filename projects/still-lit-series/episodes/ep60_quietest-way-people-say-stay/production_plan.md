# Production Plan — Ep 60: The Quietest Way People Say Stay *(Series Finale)*

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `46.0s`
- **Pillar**: `Memory`

---

## 1. Visual & Color Direction

- **Palette**: Signature **STILL LIT** finale look — warm amber tungsten interiors (`2700K`), peeled citrus warmth on wooden kitchen counters, cool indigo night driveways, glowing red taillights receding in dark mist, and a single golden window burning in a quiet house after midnight.
- **Mood**: Unhurried, luminous, deeply intimate — closing the 60-episode arc with quiet grace and zero melodrama.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keeps skin tones natural on hands peeling fruit and figures in doorway light)
  - `Contrast`: `5`
  - `Highlights`: `-32` (gentle roll-off on kitchen lamps, car headlights, and bright porch bulbs)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over faces or hands. Apply optical halation (`Threshold 85`, `Radius 75`, `Intensity 0.28`) ONLY to porch bulbs, distant taillights, the final glowing dark-house window, and native title layers.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | People almost never say "please don't go" in the moments they mean it most. | Quiet evening shot of a warm home doorway seen from the dim hallway, soft golden kitchen light spilling across wooden floorboards. | `warm doorway light dark hallway home night` | Scale `182% → 189%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.8s`; practical glow on doorway light |
| 02 | 4.2–7.8 | Instead, they ask if you want half a peeled orange. | Warm close-up of gentle hands peeling a fresh orange and placing segments onto a small ceramic saucer on a wooden table. | `hands peeling orange wooden kitchen table warm` | `0.2s` cross-dissolve; Scale `103% → 109%` push-in (verify skin tone) |
| 03 | 7.8–11.6 | They put the kettle back on after you already stood up. | Close-up of a hand setting a kettle back onto a warm stovetop flame, soft steam beginning to rise in dim evening light. | `kettle stove gas flame warm kitchen evening` | `0.2s` cross-dissolve; Scale `189% → 182%` slow pull-out |
| 04 | 11.6–15.8 | They walk you all the way to the driveway in thin slippers, | Low-angle night shot of someone stepping carefully onto cool porch concrete or a quiet driveway in house slippers beneath warm porch light. | `walking driveway night porch light footsteps` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.6s`; Scale `183% → 190%` push-in |
| 05 | 15.8–19.8 | talking about the weather, stretching two minutes into ten. | Wide silhouette of two figures lingering by a parked car in a quiet residential driveway at night, warm house lights behind them (distant/silhouette, skin-safe). | `two people talking night driveway car silhouette` | `0.2s` cross-dissolve; Scale `190% → 183%` slow pull-out |
| 06 | 19.8–24.2 | And when your taillights finally disappear around the corner, | Slow shot down a quiet tree-lined night street as red car taillights gently curve out of sight into dark mist. | `car taillights disappearing night quiet street` | `ADJ_Blur_Transitions` pulse at `19.8s`; Scale `102% → 108%` push-in; practical glow on taillights |
| 07 | 24.2–28.6 | they leave the porch light on until your text arrives. | Steady, tender shot of a glowing warm amber porch lamp illuminating an empty front stoop and moths drifting in night air. | `warm porch light glowing night empty house` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in; practical glow on porch lamp |
| 08 | 28.6–32.4 | Love rarely speaks in grand speeches. | Quiet close-up of a smartphone lighting up briefly on a wooden bedside table with a single soft message glow, then resting still. | `phone glowing dark nightstand warm bedroom` | `ADJ_Blur_Transitions` pulse at `28.6s`; Scale `108% → 102%` slow pull-out |
| 09 | 32.4–36.8 | Most of the time, it is just a warm lamp left burning in a dark window— | Wide nocturnal shot of a quiet house surrounded by deep midnight blue trees, one single upstairs or kitchen window glowing warm gold. | `single glowing window dark house midnight night` | `0.2s` cross-dissolve; Scale `188% → 181%` very slow pull-out; practical glow on golden window |
| 10 | 36.8–40.4 | still lit, long after midnight. | Closer, steady frame of a warm shaded table lamp glowing softly through rain-kissed or quiet dark glass at midnight. | `warm table lamp glowing window midnight dark` | `0.2s` cross-dissolve; Scale `103% → 108%` ultra-slow push-in; practical glow on lamp |
| 11 | 40.4–42.2 | *(Series finale breathing hold)* | Slow dissolve from the glowing window into warm out-of-focus amber bokeh orbs floating against deep night black. | `warm golden bokeh dark night slow motion` | `0.4s` slow cross-dissolve; Scale `182% → 186%` |
| 12 | 42.2–46.0 | *(Finale Outro End-Card)* | Deep midnight black with luminous amber elliptical aura, native serif `"STILL LIT"` title + closing line holding gracefully. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `42.2s`; gentle fade to black `45.4–46.0s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.8s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"The Quietest Way People Say Stay"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 75`, `Intensity 0.28`) ONLY on Shot 01 (doorway spill), Shot 06 (receding taillights), Shot 07 (porch lamp), Shot 09 (single glowing house window), and Shot 10 (midnight window lamp). Zero glow on Shot 02 hands or Shot 05 figures.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.6s`, `19.8s`, `28.6s`, and `42.2s`.
- **Finale Outro Amber Aura (`42.2–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`), breathing gently behind the series title `STILL LIT` and closing line.

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, warmest, most intimate unhurried pacing of the entire series; let the `[pause 0.4s]` before `"still lit, long after midnight"` land cleanly.
- **BGM**: Signature **STILL LIT** finale theme — intimate felt piano + warm solo cello + faint tape warmth (~58 BPM, resolving on a warm open major-7th chord at the outro).
  - `0.0–1.8s`: Fade-in `-48 dB → -15 dB`
  - `1.8–41.8s`: `-15 dB` under narration
  - `41.8–44.6s`: Emotional swell `-15 dB → -10 dB` for the `STILL LIT` finale end-card
  - `44.6–46.0s`: Gentle fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `8.0s`: Soft gas burner ignition whisper + faint kettle warmth
  - `11.6s`: Soft night-air whoosh on driveway chapter transition
  - `19.8s`: Distant quiet car door close / receding tires fade + low whoosh
  - `42.0s`: Warm low-frequency swell into the series finale end-card
