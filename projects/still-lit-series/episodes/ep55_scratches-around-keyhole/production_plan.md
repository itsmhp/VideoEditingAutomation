# Production Plan — Ep 55: The Scratches Around a Front Door Keyhole

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Memory`

---

## 1. Visual & Color Direction

- **Palette**: Aged brushed brass, weathered painted wood, wet midnight asphalt outside, warm amber porch and foyer tungsten light spilling across dark thresholds.
- **Mood**: Tactile, weathered, quietly resilient — celebrating the unglamorous endurance of coming home night after night.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keeps skin tones natural on hands holding keys)
  - `Contrast`: `5`
  - `Highlights`: `-32` (tames specular glints on brass locks and wet raincoats)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over hands or faces. Use optical halation (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on porch bulbs, hallway lights, and title graphics.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | Look closely at the brass plate of an old front door, and you will see dozens of silver crescent scratches circling the lock. | Macro close-up of a weathered brass door lock and keyhole catching warm angled porch light, fine key scratches glinting. | `old brass door lock keyhole closeup macro` | Scale `102% → 109%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.2–7.6 | Every single one is a night somebody came home tired. | Wide night shot of a lone figure walking up wet front steps toward a softly lit house entrance (back view). | `person walking home night porch steps` | `0.2s` cross-dissolve; Scale `189% → 182%` slow pull-out; practical glow on porch light |
| 03 | 7.6–10.6 | Hands full of groceries in the rain. | Close-up of wet hands juggling a paper grocery bag and keys under falling evening rain. | `carrying grocery bag rain night hands` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in |
| 04 | 10.6–13.6 | Fingers stiff from December wind. | Breath misting faintly in cold night air as gloved or cold hands pull keys from a heavy winter coat pocket. | `cold night winter coat keys pocket` | `0.2s` cross-dissolve; Scale `104% → 109%` push-in |
| 05 | 13.6–17.8 | Fumbling in the dark after a shift that ran two hours too long. | Close-up of a key tapping slightly off-center against a dark brass keyhole before sliding home. | `unlocking front door key night dark closeup` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `13.6s`; Scale `184% → 191%` push-in |
| 06 | 17.8–21.6 | Landlords paint over the walls and polish the hinges, | Soft daylight or warm indoor shot of freshly painted hallway trim and gleaming brass door hinges. | `fresh painted door frame brass hinge indoor` | `0.2s` cross-dissolve; Scale `189% → 182%` pull-out |
| 07 | 21.6–25.0 | yet those tiny arcs always come back. | Macro detail of worn metal keys resting on a wooden entryway dish beside a dim lamp. | `metal house keys wooden bowl warm light` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 08 | 25.0–29.2 | They are the quietest proof of survival a house can hold— | Slow pan across a warm, lived-in entryway with coats on hooks and a single warm foyer bulb burning. | `warm hallway entryway coat rack night light` | `ADJ_Blur_Transitions` pulse at `25.0s`; Scale `182% → 189%` push-in; practical glow on foyer bulb |
| 09 | 29.2–33.6 | a map of every time someone missed the lock in the dark, | Close-up of a hand turning the brass deadbolt from the inside, safe and deliberate. | `locking front door deadbolt inside hand` | `0.2s` cross-dissolve; Scale `108% → 102%` pull-out |
| 10 | 33.6–37.4 | and still made it inside. | Warm interior shot of a front door swinging gently shut, sealing out the cool blue rain outside. | `closing front door warm home interior night` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in |
| 11 | 37.4–40.4 | *(Quiet hold)* | Soft amber porch light glowing steadily above a quiet closed front door in the rain. | `porch light rain night house door` | `0.2s` cross-dissolve; Scale `188% → 183%` pull-out; practical glow on porch bulb |
| 12 | 40.4–44.0 | *(Outro End-Card)* | Deep night-charcoal fade with soft amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.4s`; fade out `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"The Scratches Around the Keyhole"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.26`) ONLY on Shot 02 (porch lamp), Shot 08 (foyer bulb), and Shot 11 (porch light in rain). Never global over hands/skin.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `13.6s`, `25.0s`, and `40.4s`.
- **Outro Amber Aura (`40.4–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, intimate, grounded, slightly husky warmth.
- **BGM**: Sparse acoustic piano + subtle warm bowed cello harmonic (steady, reassuring, ~64 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.2s`: `-15 dB` under narration
  - `40.2–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `13.8s`: Delicate metallic key clink against brass plate + soft whoosh
  - `25.0s`: Low warm air whoosh on chapter transition
  - `33.8s`: Satisfying, soft wooden door close + deadbolt click
  - `40.2s`: Gentle rain wash into outro
