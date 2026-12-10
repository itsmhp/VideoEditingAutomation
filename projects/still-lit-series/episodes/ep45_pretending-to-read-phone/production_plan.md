# Episode 45 — Production Plan: The Art of Pretending to Read Your Phone

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Psychology` (Everyday Psychology)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Moody café/lobby minimalism—cool architectural stone & elevator brushed steel (`#232A34`), warm café pendant tungsten (`#E6AA5A`), soft blue-white phone reflection.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral—crucial since multiple shots feature faces lit by phones and café lamps)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (prevent specular blowouts on foreheads and glossy phone screens)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces. Apply selective `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) **only** to Shot 06 (empty café pendant lamps—no faces) and native title/subtitle layers.
- **Mood**: Wry, tender, observant—quiet self-awareness in everyday public spaces.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "You unlock your phone, open the weather app you checked four minutes ago, stare at the forecast, and lock it again." | Close-up of a thumb unlocking a smartphone screen, swiping aimlessly across icons, then clicking it dark. | `thumb scrolling smartphone locking screen close up` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.2` | "You aren't actually checking the rain." | Moody window view of a dry twilight city street reflected in café glass. | `cafe window city street evening reflection` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.2–10.5` | "You are standing alone in a quiet elevator," | Person standing quietly in a brushed-metal elevator, eyes lowered to their phone. *(Skin-safe check)* | `person standing alone elevator looking phone` | Scale `102% → 108%` (vertical push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.5–14.0` | "or waiting ten minutes early at a corner table." | Medium shot of someone sitting alone at a small wooden café table with two chairs, one empty. *(Skin-safe check)* | `person sitting alone cafe table waiting` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 05 | `14.0–17.5` | "In public, empty hands can feel strangely exposed—like stepping onstage without a prop." | Tight shot of resting hands folded quietly on a wooden table beside a water glass. | `hands resting wooden table cafe close up` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `17.5–21.0` | "A glowing screen gives you an instant posture of belonging:" | Soft architectural shot of warm café pendant lights glowing over blurred evening silhouettes. | `warm cafe pendant lights evening bokeh` | Scale `182% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `21.0–24.5` | "*I am expected somewhere. I am already in a conversation.*" | Over-the-shoulder shot of a commuter at a bus stop or station platform calmly holding a lit phone. *(Skin-safe check)* | `commuter holding phone evening station platform` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 08 | `24.5–28.0` | "We blame the phone for stealing our attention, and often it does." | Silhouette of several commuters on a train or lobby, each illuminated by a separate rectangle of light. | `commuters on phones evening train silhouette` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 09 | `28.0–31.5` | "Yet half the time we aren't hiding inside the screen—" | Close-up of a person slowly lowering their phone onto the table and looking up. *(Skin-safe check)* | `person putting phone down looking up cafe` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `31.5–35.0` | "we are only holding up a small glass shield" | Macro profile of a dark smartphone glass edge catching a warm reflection of the room. | `smartphone dark glass edge reflection warm light` | Scale `182% → 190%` (slow push-in), `0.2s` cross-dissolve |
| 11 | `35.0–38.5` | "so nobody notices we are waiting." | Quiet wide shot of a solo figure sitting calmly by a rain-streaked café window, phone resting beside their cup. *(Skin-safe check)* | `solo person cafe window night warm light` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `38.5–41.0` | *(Quiet beat before outro)* | Calm detail of steam rising gently from a ceramic mug next to a dark, face-down phone. | `coffee cup steam phone dark table warm` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `41.0–44.0` | *(Outro silence / BGM swell)* | Deep slate-charcoal backdrop with feathered amber aura and native blurry-reveal typography. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.4s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 225`, `Opacity: 64%`) behind lower-third karaoke captions.
- **Skin-Safe Verification (`see-frame`)**: Mandatory check on Shots 03, 04, 07, 09, and 11 to guarantee natural skin tones and zero phone-light highlight clipping (`Highlights -32`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shot 06 (café pendant lamps).
- **Outro Amber Aura (`41.0–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, intimate, lightly wry, conversational cadence.
- **BGM**: Gentle plucked muted guitar + soft Rhodes chord bed (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `40.5s`; fade to `-48 dB` at `43.8s`).
- **SFX (`-20 dB`)**:
  - `0.8s` — Soft, tactile phone screen lock click
  - `7.2s` — Subtle soft whoosh on blur pulse (elevator transition)
  - `17.5s` — Faint café porcelain cup clink + air transition
  - `28.0s` — Gentle reverse-breath swell into final reflection
