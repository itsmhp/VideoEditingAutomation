# Production Plan — Ep 52: The Name Still Saved Under "Home"

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Memory`

---

## 1. Visual & Color Direction

- **Palette**: Warm tungsten interiors (`2700K–3000K`), deep navy twilight outside suburban windows, soft phone-screen glow against shadowed palms, glowing amber porch lights.
- **Mood**: Tender, quiet, aching without melodrama — the stillness of a late evening when you remember where you came from.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserve natural skin tones under warm practicals)
  - `Contrast`: `5`
  - `Highlights`: `-32` (tames bright smartphone screens and warm kitchen highlights)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER place `Glow` (`ADBE Glo2`) globally over hands or faces. Apply optical halation (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY to practical porch lights, kitchen lamps, and native titles.

---

## 2. Beat-Synced Shotlist (12 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | Scroll down your phone contacts, past the coworkers and delivery drivers, until you hit a single word: Home. | Close-up of a thumb slowly scrolling a smartphone screen in a dim room at night, screen light softly reflecting on fingertips. | `scrolling smartphone night dark room closeup` | Scale `103% → 109%` slow push-in; `motionBlur: true`; intro blurry-reveal title `0.4–3.8s` |
| 02 | 4.2–7.6 | Maybe the landline was disconnected years ago. | Static nostalgic close-up of a vintage coiled telephone cord hanging against a pale kitchen wall. | `vintage landline telephone cord wall indoor` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in |
| 03 | 7.6–11.4 | Maybe the house has new paint and someone else's porch light. | Wide dusk shot of a quiet suburban house exterior with a warm amber porch light glowing against twilight blue. | `house porch light night twilight neighborhood` | `0.2s` cross-dissolve; Scale `190% → 183%` slow pull-out; practical glow on porch lamp |
| 04 | 11.4–15.0 | Yet your thumb still hesitates over the edit button. | Extreme close-up of a thumb hovering just above a glowing phone screen, pausing without tapping. | `hand holding phone screen night pause` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `11.4s`; Scale `108% → 102%` pull-out |
| 05 | 15.0–18.4 | Because a phone number is never just ten digits. | Soft bokeh of warm evening city/street lights seen through a rain-speckled windowpane. | `warm bokeh lights window night rain` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in |
| 06 | 18.4–22.0 | It is a kitchen wall cord stretched around a doorframe, | Warm-lit empty hallway looking into a cozy older kitchen at night, doorway framing warm tungsten light. | `warm kitchen doorway night home interior` | `0.2s` cross-dissolve; Scale `185% → 192%` push-in; practical glow on kitchen lamp |
| 07 | 22.0–25.6 | a kettle whistling in the background, | Close-up of steam curling gently from a stovetop kettle under a warm range hood light. | `kettle steam stove warm kitchen light` | `0.2s` cross-dissolve; Scale `104% → 109%` push-in |
| 08 | 25.6–29.4 | a voice asking if you ate. | Warm shot of a single plate or teacup being set down on a wooden kitchen table, gentle hand motion. | `setting warm tea cup wooden kitchen table` | `0.2s` cross-dissolve; Scale `189% → 182%` pull-out (verify skin highlights) |
| 09 | 29.4–33.6 | You do not delete it because you might forget the number. | Person sitting quietly by a window at night, locking their phone and resting it face-down on their lap. | `person locking phone night window moody` | `ADJ_Blur_Transitions` pulse at `29.4s`; Scale `183% → 189%` push-in |
| 10 | 33.6–37.2 | You keep it because, somewhere inside your pocket, | Close-up of a hand slipping a phone gently into a wool coat pocket on a quiet evening street. | `putting phone in coat pocket evening street` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 11 | 37.2–40.4 | a door is still unlocked. | Slow shot of a warm house front door slightly ajar or warmly backlit through frosted glass at night. | `warm light front door glass night home` | `0.2s` cross-dissolve; Scale `184% → 191%` push-in; practical glow on doorway light |
| 12 | 40.4–44.0 | *(Outro End-Card)* | Deep night-black canvas with warm amber elliptical aura and serif title + closing line. | `AE dark solid + amber aura` | `ADJ_Blur_Transitions` pulse at `40.4s`; fade to black at `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.8s`)**: Native AE text (`Georgia` / `Georgia-Italic`), `"The Name Saved Under \"Home\""`, animated `Gaussian Blur (28 → 0 → 22)`, `Opacity (0 → 100 → 0)`, subtle `Scale` drift, soft text `Glow`, and gold `#F5C77A` underline rule.
- **Subtitle Scrim**: Full-comp solid (`#04060B`, `1080×1920`) with elliptical mask (`feather: 220`, `Opacity: 65%`) behind karaoke subtitles so phone glow and bright kitchen shots never compromise legibility.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) applied ONLY to Shot 03 (porch light), Shot 06 (kitchen doorway lamp), and Shot 11 (front door frosted glass light). Zero glow on hands or faces.
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: 12-frame `Gaussian Blur` (`0 → 26 → 0`, `Repeat Edge Pixels: true`) at `11.4s`, `29.4s`, and `40.4s`.
- **Outro Amber Aura (`40.4–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`) glowing softly behind the end-card.

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover**: `0 dB`, warm intimate narration, unhurried breath spacing.
- **BGM**: Slow solo acoustic guitar + warm cello pad (nostalgic, tender, ~62 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.2s`: `-15 dB` under narration
  - `40.2–42.8s`: Swell to `-10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out to `-48 dB`
- **SFX (`-20 dB`)**:
  - `11.4s`: Soft muffled air whoosh on chapter transition
  - `22.2s`: Distant, very soft kettle steam hiss tucked under VO
  - `29.4s`: Soft low-frequency swell whoosh
  - `37.4s`: Faint wooden door latch click before outro transition
