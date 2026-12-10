# Production Plan — Ep 56: Why Diner Lights Stay Warm Past Midnight

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `City`

---

## 1. Visual & Color Direction

- **Palette**: Edward Hopper nocturnal contrast — cold twilight steel-blue & harsh white storefront LEDs outside (`5600K+`) contrasted sharply against deep amber-gold tungsten booths (`2700K`), red/brown vinyl seats, and steamy window glass inside.
- **Mood**: Nocturnal sanctuary, cinematic urban loneliness softened by unexpected warmth.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserves the natural cool-vs-warm contrast between exterior blue streets and interior tungsten without muddying skin)
  - `Contrast`: `6`
  - `Highlights`: `-34` (prevents bright diner neon/tungsten windows from blowing out)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `91`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over diner patrons or faces. Apply optical halation (`Threshold 85`, `Radius 75`, `Intensity 0.28`) ONLY to exterior diner window panes, hanging tungsten bulbs, and title layers.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | Walk down any street after midnight, and almost every storefront turns cold—white security LEDs, harsh blue screens. | Empty wet city street after midnight lined with cold blue-white closed storefronts and humming security lights. | `empty city street midnight cold storefront lights` | Scale `182% → 190%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.2–7.2 | Except the twenty-four-hour diner on the corner. | Wide exterior shot of a glowing warm corner diner at night, amber light spilling onto dark wet pavement. | `diner restaurant night warm window street` | `0.2s` cross-dissolve; Scale `190% → 183%` slow pull-out; practical glow on diner windows |
| 03 | 7.2–11.2 | Its booths glow amber through the steamed glass, warm enough to spot from three blocks away. | Closer shot through condensation-misted diner glass showing warm hanging pendant lamps and empty red/brown booths. | `warm restaurant window night rain steam glass` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in; practical glow on pendant lights |
| 04 | 11.2–15.4 | Restaurateurs discovered decades ago that cool fluorescent light makes late-night diners feel watched, rushed, exposed. | Stark, sterile overhead shot of a harsh cool-white fluorescent convenience store or empty fast-food counter at night. | `harsh fluorescent light convenience store night` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.2s`; Scale `108% → 102%` pull-out |
| 05 | 15.4–18.4 | Warm tungsten lowers your pulse. | Macro close-up of a warm vintage amber tungsten filament bulb glowing gently over a diner counter. | `warm tungsten filament bulb vintage cafe night` | `ADJ_Blur_Transitions` pulse at `15.4s`; Scale `102% → 108%` push-in; practical glow on filament |
| 06 | 18.4–22.6 | It turns a vinyl booth at two in the morning into a temporary living room | Interior tracking view along empty leather/vinyl diner booths bathed in low golden light, coffee pot steaming on the counter. | `vintage diner booth night warm lighting interior` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in |
| 07 | 22.6–26.4 | for night-shift nurses, truckers, and insomniacs. | Solitary patron sitting quietly in a window booth with a ceramic mug of coffee at night (side silhouette, skin-safe exposure). | `person sitting alone diner cafe night coffee` | `0.2s` cross-dissolve; Scale `189% → 182%` pull-out (check skin tone) |
| 08 | 26.4–29.8 | *(Quiet pour beat)* | Close-up of dark hot coffee being poured into a thick white diner mug under warm counter light. | `pouring coffee white diner mug night warm` | `0.2s` cross-dissolve; Scale `103% → 109%` push-in |
| 09 | 29.8–33.6 | A city sleeps in blue and gray. | Wide dark blue-hour skyline or silent residential block with dark windows and pale sodium streetlights. | `sleeping city buildings night blue dark windows` | `ADJ_Blur_Transitions` pulse at `29.8s`; Scale `190% → 183%` pull-out |
| 10 | 33.6–37.6 | But it leaves one yellow window burning for anyone who cannot. | Slow pull-back from a warm glowing diner window across a dark, quiet midnight street. | `glowing cafe window night dark street wide` | `0.2s` cross-dissolve; Scale `188% → 181%` pull-out; practical glow on yellow window |
| 11 | 37.6–40.4 | *(Breathing hold)* | Soft amber reflection of the diner window shimmering gently on a dark rain puddle on the sidewalk. | `warm window reflection wet street puddle night` | `0.2s` cross-dissolve; Scale `102% → 107%` push-in |
| 12 | 40.4–44.0 | *(Outro End-Card)* | Deep midnight charcoal fade with warm amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.4s`; fade out `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"Why Diner Lights Stay Warm"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 66%`) — slightly higher opacity to keep karaoke subtitles razor-clear over bright glowing diner windows.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 75`, `Intensity 0.28`) ONLY on Shot 02 (diner exterior windows), Shot 03 (pendant lamps), Shot 05 (filament bulb), and Shot 10 (yellow window from street). Zero glow on Shot 07 patron.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `11.2s`, `15.4s`, `29.8s`, and `40.4s`.
- **Outro Amber Aura (`40.4–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, rich nocturnal radio warmth, calm unhurried pacing.
- **BGM**: Slow late-night Rhodes + muted upright bass / brush ambient pad (cinematic noir warmth, ~62 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.2s`: `-15 dB` under narration
  - `40.2–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `11.2s`: Faint fluorescent hum cut cleanly into soft air whoosh
  - `15.4s`: Warm low-frequency swell into tungsten section
  - `26.6s`: Soft ceramic mug clink + coffee pour whisper
  - `40.2s`: Distant quiet city night air swell into outro
