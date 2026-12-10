# Episode 47 — Production Plan: Why Bookstore Aisles Are Narrower Than Supermarkets

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `City` (Hidden City)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Brief cool fluorescent supermarket slate (`#C8D6E0` on Shots 01 & 03) transitioning into warm library mahogany, aged paper cream, and brass shelf-lamp tungsten (`#E6A756`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (preserve cool-to-warm contrast naturally without pushing orange over hands/faces)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (control supermarket overhead glare and bookstore brass lamp hotspots)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces or hands. Apply Optical Halation Glow (`Threshold 85`, `Radius 72`, `Intensity 0.26`) **only** to isolated bookstore brass shelf lamps (Shot 05, Shot 12) and native title/subtitle layers.
- **Mood**: Tactile, scholarly, quietly reverent—architectural contrast between rush and sanctuary.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.5` | "Walk into a supermarket and the aisles are built for speed;" | Fast smooth dolly down a wide, bright fluorescent supermarket aisle with clean floor reflections. | `wide supermarket aisle bright lights cart` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.5–7.2` | "step into an old bookstore and you have to turn your shoulders to pass a stranger." | Intimate shot down a narrow, towering wooden bookstore aisle lined floor-to-ceiling with books. | `narrow old bookstore wooden shelves aisle` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 03 | `7.2–10.8` | "It isn't only about saving rent. Wide, bright corridors tell your legs to keep moving—" | Wide modern retail corridor with shoppers walking briskly past geometric shelves. | `modern bright store corridor people walking` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 04 | `10.8–13.5` | "grab, scan, exit." | Quick rhythmic detail of a hand lifting a packaged box off a clean metal shelf. | `hand grabbing product supermarket shelf` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `13.5–17.2` | "Tall wooden shelves set close together do the opposite." | Looking up between towering timber bookshelves illuminated by warm vintage brass lamps. | `tall wooden bookshelves vintage brass lamp` | Scale `190% → 182%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 06 | `17.2–20.5` | "Narrow geometry physically slows your stride." | Slow-motion medium shot of a reader strolling unhurriedly through a cozy bookshop aisle. *(Skin-safe check)* | `person walking slowly cozy bookstore aisle` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 07 | `20.5–24.0` | "Paper absorbs the echo of your footsteps," | Macro pan along rows of worn clothbound book spines and textured paper edges. | `vintage book spines close up library warm` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 08 | `24.0–27.5` | "your voice drops without being asked," | Quiet shot of two people browsing softly in warm light, absorbed in open pages. *(Skin-safe check)* | `person reading book quiet bookstore warm light` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `27.5–31.0` | "and spines sit just inches from your fingertips." | Close-up of fingertips lightly brushing across lined-up book spines, pulling one slightly out. | `hand touching book spines shelf close up` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `31.0–34.8` | "Architecture quietly decides how fast you live inside it." | Clean architectural framing of a sunlit library archway / wooden reading nook. | `classic library architecture wood arches light` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `34.8–38.5` | "Some rooms are engineered to move you through—" | Time-lapse or brisk wide shot of commuters moving through a bright glass concourse. | `people walking fast modern glass hall` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `38.5–42.0` | "and a rare few are built narrow enough to make you stay." | Warm glowing evening bookstore window seen from a quiet cobblestone street, inviting and still. | `cozy bookstore warm window light evening` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `42.0–45.0` | *(Outro silence / BGM swell)* | Deep mahogany-charcoal backdrop with feathered amber aura and native blurry-reveal end-card. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.4s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 64%`) behind karaoke subtitles (critical on bright supermarket Shots 01 & 03).
- **Skin-Safe Verification (`see-frame`)**: Check Shots 06 and 08 to verify balanced skin tones under warm bookstore lighting (`Highlights -30`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 05 (brass shelf lamps) and Shot 12 (evening bookstore window).
- **Outro Amber Aura (`42.0–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, crisp, unhurried, observant cadence.
- **BGM**: Warm upright piano + subtle pizzicato cello (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `41.5s`; fade to `-48 dB` at `44.8s`).
- **SFX (`-20 dB`)**:
  - `3.5s` — Soft whoosh on supermarket-to-bookstore `ADJ_Blur_Transitions` pulse
  - `13.5s` — Gentle wooden creak + air swell
  - `27.8s` — Soft tactile paper page-brush / spine-slide sound
  - `38.5s` — Subtle warm breath swell into final shot
