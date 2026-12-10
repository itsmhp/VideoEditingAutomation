# Episode 42 — Production Plan: The Weight of an Unread Notification

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Psychology` (Everyday Psychology)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Crisp moody desk minimalism—deep matte charcoal shadows (`#12151C`), warm tungsten desk lamp (`#EBB163`), and cool cyan-white smartphone screen glow (`#BFD7EA`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (keep skin tones natural under desk lamp; avoid yellowing fingers/face)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (control phone screen glare and skin speculars)
  - `Whites`: `-12`
  - `Shadows`: `-6`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces or hands. Apply selective `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) **only** to the isolated desk lamp shot (Shot 05) and native title/subtitle layers.
- **Mood**: Quietly tense, tactile, modern—the hum of an evening workspace.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.5` | "A red dot on glass weighs nothing—not even a fraction of a gram—" | Macro shot of a smartphone screen briefly lighting up in a dim room, reflection on dark glass. | `smartphone screen lighting up dark desk` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.5–7.0` | "yet you can feel it sitting face-down across the desk." | Static-to-slow push on a phone placed face-down on a wooden desk beside a coffee cup and notebook. | `phone face down wooden desk lamp` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.0–10.0` | "You haven't opened it. You don't even know who it is." | Over-the-shoulder shot of a person typing at a laptop, glancing sideways toward their silent phone. *(Skin-safe check)* | `person working laptop glancing at phone night` | Scale `180% → 186%` (push-in), `0.2s` cross-dissolve |
| 04 | `10.0–13.5` | "Still, a corner of your mind stays stationed right beside the screen," | Shallow-DOF shot of a finger hovering near a phone edge, then pulling back without touching it. | `hand hovering over smartphone desk close up` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `13.5–16.5` | "waiting for the sentence to finish." | Close-up of a warm desk lamp glowing softly in a quiet study, dust motes drifting in the beam. | `warm desk lamp dark room bokeh` | Scale `186% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 06 | `16.5–20.5` | "Psychologists call it the Zeigarnik effect: the brain grips an unfinished loop" | Clean overhead shot of an open notebook with a half-written sentence and a resting fountain pen. | `open notebook pen desk moody light` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 07 | `20.5–23.5` | "far tighter than a completed one." | Close-up of a clock's second hand ticking steadily in low warm light. | `analog clock ticking moody close up` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 08 | `23.5–27.5` | "An unread badge is a half-opened door left rattling in the hallway." | Architectural shot of a dimly lit interior door slightly ajar, warm hallway light spilling through the crack. | `door slightly ajar warm hallway light dark` | Scale `182% → 190%` (slow push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 09 | `27.5–31.0` | "Half the time it's only a shipping update or a thumbs-up." | Person finally picking up phone in evening light, soft screen glow illuminating their hands. *(Skin-safe check)* | `hands holding smartphone night dim light` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 10 | `31.0–34.5` | "Yet we carry it all afternoon" | Medium shot of someone looking out a rain-speckled office or apartment window at dusk. *(Skin-safe check)* | `person looking out window dusk rain moody` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `34.5–37.5` | "like an unanswered knock" | Close-up of a quiet wooden apartment door and brass handle in dim evening light. | `apartment door brass handle dim hallway` | Scale `188% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `37.5–41.0` | "we are too tired to open." | Wide calm shot of a phone turned completely dark on a desk as the warm desk lamp softens the room. | `dark desk warm lamp minimal night` | Scale `180% → 186%` (gentle push-in), `ADJ_Blur_Transitions` pulse into outro |
| 13 | `41.0–44.0` | *(Outro silence / BGM swell)* | Deep charcoal backdrop with soft amber aura and native blurry-reveal end-card. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.4s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind karaoke subtitles so text remains crisp even over bright phone-screen reflections.
- **Skin-Safe Verification (`see-frame`)**: Mandatory check on Shots 03, 09, and 10 to confirm neutral skin tones and zero waxy highlights (`Highlights -32`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shot 05 (desk lamp) and Shot 08 (hallway light slit).
- **Outro Amber Aura (`41.0–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, intimate, calm, conversational pace.
- **BGM**: Minimalist muted Rhodes piano + soft rhythmic sub-pulse (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `40.5s`; fade to `-48 dB` at `43.8s`).
- **SFX (`-20 dB`)**:
  - `0.6s` — Extremely faint, muted phone vibration buzz on wood (not jarring)
  - `13.5s` — Soft whoosh on `ADJ_Blur_Transitions` pulse
  - `23.5s` — Subtle muffled wooden door-latch click + soft air swell
  - `37.5s` — Gentle breath-like reverse swell into outro
