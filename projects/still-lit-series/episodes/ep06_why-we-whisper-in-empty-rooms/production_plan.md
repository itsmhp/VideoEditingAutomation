# Production Plan — Episode 06: Why We Whisper in Empty Rooms

## 1. Visual & Color Direction
- **Palette**: Vaulted sandstone & walnut shadows (`#1C1917`), dusty golden sunbeams (`#DFB472`), muted slate stone, and quiet green banker's lamp accents.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve natural stone tones and calm skin highlights)
  - `Contrast`: `5`
  - `Highlights`: `-32` (tame high-contrast stained glass and tall library windows)
  - `Whites`: `-12`
  - `Shadows`: `-6`
  - `Saturation`: `88`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 75`, `Intensity 0.27`) **ONLY** on cathedral sunbeams, library desk lamps, and title layers — **never** globally over human faces.
- **Mood**: Reverent, spacious, hushed — floating dust motes, slow architectural tilts, tactile stillness.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Step inside an empty library or a quiet cathedral, and notice what happens to your voice before you even think." | Heavy wooden door opening slowly into a vast, sunlit, completely empty historic library hall. | `empty old library interior sunlight quiet` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.2–7.2 | "Nobody is shushing you." | Wide symmetrical shot of empty wooden reading tables with warm green lamps glowing softly. | `empty library reading tables lamps moody` | Pull-out `190% → 182%`; `0.2s` cross-dissolve; local halation on lamps |
| 03 | 7.2–10.4 | "There isn't a single person left in the pews to disturb." | Quiet stone aisle of an empty cathedral, rows of dark wooden pews bathed in muted light. | `empty cathedral wooden pews quiet light` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve |
| 04 | 10.4–14.2 | "Still, your throat softens, your coat rustles louder," | Close-up side profile of a visitor standing still inside a vaulted room, gazing upward in quiet awe. | `person standing quiet museum cathedral looking up` | Pull-out `188% → 181%`; skin-safe per-layer `Highlights -14`; NO glow |
| 05 | 14.2–17.4 | "and your footsteps grow strangely careful." | Low-angle slow-motion shot of shoes stepping softly across polished stone tiles. | `footsteps stone floor slow motion quiet` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 06 | 17.4–21.4 | "Acoustic psychologists say our ears measure the echo of a room in milliseconds." | Slow upward pan across soaring stone arches and vaulted ceiling ribs in soft shadow. | `cathedral vaulted ceiling stone arches light` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | 21.4–25.6 | "When high walls throw sound back cleanly, the brain reads that stillness as something fragile." | Dust motes drifting lazily through a sharp diagonal shaft of afternoon sunlight in a quiet hall. | `dust motes sunbeam dark room cinematic` | Slow push-in `180% → 188%`; local halation glow on sunbeam |
| 08 | 25.6–29.4 | "Lowering your voice isn't really about obeying a sign taped to the door." | Close-up of rows of aged leather-bound books on tall wooden shelves in hushed light. | `old library books shelves warm moody` | Pull-out `189% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 09 | 29.4–33.6 | "It is an ancient instinct to leave the silence unbroken," | Calm silhouette of a solitary person standing by a tall arched window looking out. | `silhouette person tall arched window quiet` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 10 | 33.6–37.6 | "as if the air itself were sleeping." | Still wide shot of an empty sunlit gallery room with long afternoon shadows across the floor. | `empty sunlit room long shadows peaceful` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 11 | 37.6–41.0 | *(Breathing beat — lingering stillness)* | Macro close-up of a single warm candle or desk lamp glowing steadily against deep architectural shadow. | `single warm lamp dark library stillness` | Slow push-in `180% → 186%`; local halation glow on lamp |
| 12 | 41.0–44.5 | *(Outro End-Card)* | Charcoal fade (`#050608`) with soft amber aura and native blurry-reveal typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `44.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`50 pt`) + gold hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 62%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 75`, `Intensity 0.27`) ONLY on Shots 02 (desk lamps), 07 (sunbeam dust), and 11 (single lamp). Keep Shot 04 (human face) completely glow-free.
- **Outro Amber Aura (`41.0s–44.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 21%`).
- **Visual QA (`see-frame`)**: Verify `1.9s` (intro), `12.0s` (Shot 04 face skin tones), `23.5s` (Shot 07 bright sunbeam + subtitle legibility), `39.0s` (Shot 11 lamp), and `42.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep06`)**: `0 dB` (intimate, slightly softer breathy delivery with natural 10% warm room reverb tail).
- **BGM (`BGM_Ep06`)**: Sparse ambient bowed glass + solitary felt piano notes in F# minor, `56 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–40.5s`: Hold at `-15 dB`
  - `40.5s–43.0s`: Swell `-15 dB → -10 dB`
  - `43.0s–44.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.4s`: Soft heavy wooden door closing with a long gentle cathedral tail (`-21 dB`)
  - `14.5s`: Two quiet muffled footsteps on stone (`-22 dB`)
  - `17.4s`: Airy breath-like whoosh on blur transition (`-20 dB`)
  - `25.6s`: Soft low-frequency swell into book stacks (`-20 dB`)
