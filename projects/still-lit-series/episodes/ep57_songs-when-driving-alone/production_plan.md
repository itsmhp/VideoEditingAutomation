# Production Plan — Ep 57: The Songs We Only Play When Driving Alone

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Psychology`

---

## 1. Visual & Color Direction

- **Palette**: Moody dashboard minimalism — deep obsidian car interiors, warm amber speedometer/instrument gauges, passing sodium-orange highway streetlights streaking across rain-beaded glass, cool midnight asphalt ahead.
- **Mood**: Private, kinetic yet hushed, cathartic — the suspended solitude of a night drive where nobody can see your face.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; prevents passing orange streetlights from oversaturating hands on the wheel)
  - `Contrast`: `6`
  - `Highlights`: `-32` (tames oncoming headlights and glowing infotainment screens)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) over drivers' faces or hands. Apply optical halation (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY to highway streetlights, distant taillights, dashboard dials, and title layers.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | Almost everyone has a playlist that vanishes the second someone opens the passenger door. | Night interior close-up of a finger tapping pause or switching a track on a dim car dashboard screen as interior dome light flickers. | `car dashboard screen night driving interior` | Scale `103% → 109%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.6s` |
| 02 | 4.0–7.4 | Not because the songs are embarrassing, or badly written. | Moody close-up of a car side mirror at night reflecting streaking amber streetlights and dark road. | `car side mirror night streetlights driving` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in; practical glow on mirror lights |
| 03 | 7.4–10.8 | Because they are too honest for company. | Empty passenger seat inside a moving car at night, faint streetlight shadows sweeping rhythmically across the dark upholstery. | `empty car passenger seat night shadows` | `0.2s` cross-dissolve; Scale `189% → 182%` slow pull-out |
| 04 | 10.8–15.0 | When you share a car, you curate an atmosphere—something agreeable, easy to talk over. | Soft blurred shot through car window of two silhouettes riding together through warm evening city traffic (distant/out-of-focus, skin-safe). | `people driving car city evening bokeh` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `10.8s`; Scale `182% → 188%` push-in |
| 05 | 15.0–19.2 | Alone on a dark highway, the windshield becomes a confessional. | POV through a night windshield looking down an open, nearly empty highway lined with warm amber overhead lamps. | `driving night highway windshield pov lights` | `ADJ_Blur_Transitions` pulse at `15.0s`; Scale `104% → 109%` push-in; practical glow on overhead lamps |
| 06 | 19.2–23.0 | You queue the track from a winter you barely survived, | Close-up of a hand resting calmly on the steering wheel as cold mist or faint rain streaks across the windshield glass. | `hands on steering wheel night rain driving` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out (verify skin tone) |
| 07 | 23.0–26.8 | turn the volume past polite, | Macro close-up of fingers turning a backlit car stereo volume dial clockwise in the dark. | `turning car radio volume knob night closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 08 | 26.8–30.8 | and let the chorus say what you never typed out loud. | Soft bokeh of red taillights and golden highway lamps melting across a wet windshield at night. | `night traffic taillights rain windshield bokeh` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in; practical glow on bokeh lights |
| 09 | 30.8–34.2 | Some music is meant for speakers. | Clean close-up of a glowing home speaker or vinyl record spinning calmly in a dim minimalist room. | `vinyl record player dark room warm light` | `ADJ_Blur_Transitions` pulse at `30.8s`; Scale `189% → 182%` pull-out |
| 10 | 34.2–38.0 | The songs we guard are meant for the dark between exits. | Wide rear-view or drone shot of a single pair of red taillights gliding smoothly down a dark, empty night highway. | `single car night highway taillights aerial` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in; practical glow on taillights |
| 11 | 38.0–40.4 | *(Breathing hold)* | Quiet shot of a passing highway exit sign glowing softly in green/amber against midnight sky. | `highway exit sign night dark road` | `0.2s` cross-dissolve; Scale `108% → 102%` slow pull-out |
| 12 | 40.4–44.0 | *(Outro End-Card)* | Deep asphalt-black fade with warm amber elliptical aura and native serif end-card. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.4s`; fade out `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"Songs for Driving Alone"`, `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale` drift, soft text `Glow`, gold `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind karaoke subtitles so passing headlights never wash out the text.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shot 02 (mirror lights), Shot 05 (highway lamps), Shot 08 (bokeh taillights), and Shot 10 (distant taillights). Never on skin/hands.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur (0 → 26 → 0, Repeat Edge Pixels: true)` at `10.8s`, `15.0s`, `30.8s`, and `40.4s`.
- **Outro Amber Aura (`40.4–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all clips.
- **Voiceover**: `0 dB`, close-mic confessional intimacy.
- **BGM**: Atmospheric nocturnal synth pad + soft reverberant electric guitar swells (wide, cinematic night-drive feeling, ~72 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.2s`: `-15 dB` under VO
  - `40.2–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `15.0s`: Soft low-passed highway tire hum + gentle air whoosh
  - `23.2s`: Subtle tactile click of car stereo knob
  - `30.8s`: Warm filtered whoosh on chapter transition
  - `40.2s`: Soft Doppler night-air swell into outro
