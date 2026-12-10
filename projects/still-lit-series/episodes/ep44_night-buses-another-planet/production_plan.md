# Episode 44 — Production Plan: Why Night Buses Feel Like Another Planet

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `City` (Hidden City)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Deep midnight indigo (`#0D1624`) outside, cool interior transit teal-white overhead lighting, punctuated by sodium streetlights (`#F3B258`) and crimson taillight streaks (`#D94B4B`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (preserve cool bus interior without turning faces green or waxy orange)
  - `Contrast`: `+6`
  - `Highlights`: `-34` (tame harsh overhead bus fluorescent fixtures and window glare)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over passenger faces. Apply Optical Halation Glow (`Threshold 85`, `Radius 72`, `Intensity 0.26`) **only** to exterior streetlamp bokeh / brake-light streak shots (Shots 04, 12) and native title/subtitle layers.
- **Mood**: Dreamlike, nocturnal, quietly communal—Wong Kar-wai meets modern urban documentary.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "Step onto a city bus after eleven at night, and the same route you ride every morning" | Illuminated city bus pulling up to an empty rain-slicked bus stop at night, doors folding open. | `city bus stop night rain headlights` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.0` | "stops obeying the laws of daylight." | Interior view down the empty aisle of a moving night bus, yellow handrails vibrating gently. | `inside empty city bus night aisle` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.0–10.8` | "Once the streets go dark, the bright ceiling lights turn every window into a black mirror." | Reflection of interior bus seats and overhead lights shimmering against dark nighttime window glass. | `bus window reflection night lights` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.8–14.5` | "The city outside dissolves into streaks of amber and brake-light red," | Out-of-focus streetlamps and red brake lights streaking past a rain-beaded bus window. | `city night lights bokeh moving window` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `14.5–18.5` | "until you feel less like a commuter and more like a passenger in a drifting submarine." | Slow exterior tracking shot of a warmly lit bus gliding alone down a dark urban avenue. | `lit bus driving empty city street night` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `18.5–21.5` | "Nobody pushes for the aisle." | Calm wide interior frame of spaced-out passengers sitting quietly in their own pockets of light. *(Skin-safe check)* | `passengers sitting quiet bus night` | Scale `180% → 186%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `21.5–25.0` | "A night-shift nurse rests her forehead against cool glass." | Side profile of a tired woman resting her head lightly against a dark bus window at night. *(Skin-safe check)* | `woman resting head bus window night` | Scale `108% → 102%` (gentle pull-out), `0.2s` cross-dissolve |
| 08 | `25.0–29.0` | "A line cook stares past his own reflection, headphones still humming." | Close-up of a young man wearing headphones on night transit, city lights drifting across the glass. *(Skin-safe check)* | `man headphones bus night window reflection` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `29.0–32.5` | "For twenty quiet minutes, strangers share a warm, rattling capsule—" | Close-up of a hanging transit strap gently swaying with the rhythm of the road. | `bus handrail strap swaying night` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `32.5–36.0` | "gliding together through a sleeping world" | Passing empty shuttered storefronts and glowing convenience-store awnings seen from a moving vehicle. | `empty city storefronts night moving car view` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `36.0–39.0` | "that forgot to turn off its lights." | High-angle view of an illuminated bus crossing a quiet intersection under glowing amber streetlamps. | `bus crossing empty intersection night aerial` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `39.0–42.0` | *(Breath before outro)* | Soft bokeh of receding red taillights and warm streetlights on dark asphalt. | `red taillights bokeh dark street night` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `42.0–45.0` | *(Outro silence / BGM swell)* | Midnight slate backdrop with feathered amber aura and native blurry-reveal end-card. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.5s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 66%`) so subtitles stay effortlessly readable against bright transit interiors and streetlamp bokeh.
- **Skin-Safe Verification (`see-frame`)**: Mandatory check on Shots 06, 07, and 08 to ensure bus lighting does not clip foreheads or create waxy highlights (`Highlights -34`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 04 (bokeh streaks) and Shot 12 (taillights/streetlamps).
- **Outro Amber Aura (`42.0–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, calm, hushed, late-night storytelling tone.
- **BGM**: Warm analog synth pad + sparse lo-fi electric piano (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` under narration; swell to `-10 dB` at `41.5s`; fade to `-48 dB` at `44.8s`).
- **SFX (`-20 dB`)**:
  - `0.5s` — Soft pneumatic bus-door hiss (subtle, low-passed)
  - `7.0s` — Gentle air whoosh synced with blur pulse
  - `18.5s` — Low muffled diesel engine hum swell (1.5s)
  - `29.0s` — Soft transitional whoosh into final act
