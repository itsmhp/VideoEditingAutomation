# Production Plan — Episode 11: The Quiet Math of Elevator Mirrors

## 1. Visual & Color Direction
- **Pillar Palette**: Hidden City — twilight steel-blue exterior glass, brushed stainless steel, warm fluorescent/amber elevator lobby sconces, clean vertical architectural lines.
- **Mood**: Cool, observant, quietly clever — transitioning from brisk mid-century office hustle to calm, reflective stillness inside the cab.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (preserve natural skin tones under elevator fluorescent/tungsten mix)
  - `Contrast: +5`
  - `Highlights: -30` (tames specular glare on steel doors, mirrors, and foreheads)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 89`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.26`) ONLY on practical floor-indicator digits, ceiling light strips, lobby sconces, and native titles — **never** on a global Adjustment Layer over human faces.

---

## 2. Beat-Synced Shotlist (13 Shots — 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–3.8 | "Notice how almost every elevator has a mirror, even in buildings that can barely afford new carpet?" | Slow reveal of stainless-steel elevator doors sliding open to a softly lit mirrored cab with worn lobby carpet at the threshold. | `elevator doors opening mirror reflection` | Scale `182% → 190%` push-in; Intro blurry-reveal title over top third. |
| 02 | 3.8–7.2 | "It started in the nineteen-fifties, when office towers grew taller..." | Low-angle upward tilt along vintage stone-and-glass skyscrapers against a cool twilight sky. | `vintage skyscraper looking up city architecture` | Scale `190% → 182%` slow pull-out; `0.2s` cross-dissolve. |
| 03 | 7.2–10.5 | "...and people began complaining the lifts were too slow." | Impatient commuter in an overcoat glancing at a wristwatch in a marble lobby, tapping a foot. | `commuter checking watch waiting lobby` | Scale `180% → 188%` push-in; cut on beat. |
| 04 | 10.5–13.5 | "Engineers checked the cables. They checked the motors." | Macro detail of steel elevator cables and greased pulleys turning steadily in a dark machine shaft. | `industrial gears cables machinery closeup` | Scale `194% → 200%` tight push; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `10.5s`. |
| 05 | 13.5–16.0 | "Nothing was broken." | Crisp close-up of a glowing brass floor-indicator dial ticking smoothly from `4` to `5`. | `vintage elevator floor indicator numbers` | Scale `104% → 109%` slow drift; clean cut. |
| 06 | 16.0–19.8 | "Then someone realized the problem wasn't speed — it was boredom inside a metal box." | Wide shot of a lone commuter standing stiffly inside a brushed-metal elevator staring at closed doors. | `person standing alone inside elevator` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 07 | 19.8–22.6 | "So they hung a mirror by the doors." | Soft reflection of warm lobby light catching the beveled edge of a clean elevator mirror. | `elevator mirror reflection warm light` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse at `19.8s`. |
| 08 | 22.6–25.2 | "Overnight, the complaints vanished." | Dusk time-lapse of office tower windows lighting up across a steel-blue city skyline. | `office building windows dusk city night` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 09 | 25.2–29.0 | "People straightened their collars, checked their hair..." | Medium shot through an elevator mirror of a person subtly adjusting their coat collar (neutral skin tone check). | `person adjusting coat collar mirror elevator` | Scale `180% → 187%` push-in; per-layer `Highlights -20` for clean skin roll-off. |
| 10 | 29.0–32.4 | "...avoided each other's eyes — and forgot they were waiting." | Two commuters standing quietly in a dim elevator, soft reflections overlapping in glass, calm expressions. | `two people elevator quiet reflection` | Scale `187% → 180%` pull-out; `0.2s` cross-dissolve. |
| 11 | 32.4–36.2 | "Half of city design isn't about making life faster." | Overhead geometric shot of pedestrians flowing smoothly through a sunlit subway atrium or station concourse. | `aerial pedestrians train station architecture` | Scale `192% → 200%` push-in; `ADJ_Blur_Transitions` pulse at `32.4s`. |
| 12 | 36.2–40.8 | "It's just giving your mind somewhere gentle to stand until the doors open." | Elevator doors gliding open onto a warm, golden-lit corridor at dusk. | `elevator doors opening warm hallway light` | Scale `108% → 102%` gentle pull-out; `0.3s` cross-dissolve into outro. |
| 13 | 40.8–45.0 | *[Outro End-Card — BGM swell]* | Deep twilight obsidian backdrop with subtle amber glow behind native Georgia end-card typography. | *(Native AE Comp — no stock needed)* | Subtle scale drift `100% → 103%`; gentle fade out at `44.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.6s`)**: Native `Georgia` (`58 px`) + `Georgia-Italic` subtitle tag (`EP. 11 · HIDDEN CITY`), thin `#F5C77A` accent line (`120 px` width). Animate `Gaussian Blur 28 → 0 → 22`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, subtle `Glow` (`Intensity 0.22`).
- **Subtitle Scrim**: Full-comp `#04060B` solid with elliptical mask (`feather: 230`, `Opacity: 64%`) centered behind lower-third karaoke text so `#F5C77A` gold highlights stay crisp over bright steel/mirror highlights.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) ONLY to Shots 05 (floor indicator), 07 (mirror bevel light), 08 (city windows), and 12 (warm hallway doorway). Never apply to Shots 03, 09, or 10 (human faces).
- **Outro Amber Aura (`40.6s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) breathing softly behind `"The Quiet Math of Elevator Mirrors"` and `"Good design softens the wait, not the clock."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `27.0s` (Shot 09 skin tone), `30.5s` (Shot 10 faces + subtitle readability), `42.5s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep11`)**: `0 dB` (warm, measured cadence; light `-18 dB` room-tone floor).
- **BGM (`BGM_Minimal_FeltPiano_Pulse`)**: Minimalist felt piano with a soft ticking marimba pulse. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB` under VO, swell smoothly to `-10 dB` at `40.5s` for the outro, fade to `-48 dB` (`43.8–45.0s`).
- **SFX (`-20 dB`)**:
  - `0.3s`: Soft mechanical elevator door slide (`SFX_Elevator_Slide`).
  - `10.5s`: Subtle low whoosh into machinery beat (`SFX_Soft_Whoosh`).
  - `19.8s`: Delicate single brass elevator chime (`SFX_Elevator_Ding_Soft`).
  - `36.4s`: Gentle airy whoosh as final doors open (`SFX_Air_Whoosh`).
