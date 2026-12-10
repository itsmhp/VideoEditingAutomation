# Production Plan — Episode 18: Why Five Minutes Feels Longer Standing Still

## 1. Visual & Color Direction
- **Pillar Palette**: Everyday Psychology — crisp moody minimalism contrasting cool blue phone-screen glow in bed against twilight amber bus-stop glass and slow-moving headlights.
- **Mood**: Focused, hypnotic, quietly arresting — rhythmic pacing shifts from quick digital motion to lingering stillness.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (neutral anchor between cool indoor screen light and dusk outdoor streetlamps)
  - `Contrast: +5`
  - `Highlights: -30` (protects passing headlights, phone screen glare, and face highlights at the bus shelter)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 89`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.25`) ONLY on practical bus-shelter light box, distant traffic headlights, wristwatch/clock reflections, and native titles — **never** globally over faces.

---

## 2. Beat-Synced Shotlist (12 Shots — 43.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–2.4 | "Five minutes scrolling in bed disappears before you blink..." | Close-up of a thumb rapidly swiping upward on a glowing smartphone screen in a dim bedroom. | `scrolling phone in bed dark room night` | Scale `182% → 190%` brisk push-in; Intro blurry-reveal title over top third. |
| 02 | 2.4–5.4 | "...yet five minutes at a quiet bus stop feels like an hour." | Wide stillness: a lone commuter standing under a softly lit glass bus shelter at dusk, hands in coat pockets. | `person waiting bus stop night moody` | Scale `190% → 182%` slow pull-out; hard rhythmic cut at `2.4s`. |
| 03 | 5.4–8.8 | "The clock didn't slow down. Your attention just ran out of places to hide." | Macro shot of a minimalist analog watch or station clock second-hand sweeping steadily across a dark dial. | `analog watch second hand closeup dark` | Scale `192% → 200%` tight push; `0.2s` cross-dissolve. |
| 04 | 8.8–12.0 | "Psychologists call it occupied versus unoccupied time." | Clean architectural frame of an empty modern waiting bench beside a tall glass window with long dusk shadows. | `empty bench waiting room minimalist light` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `8.8s`. |
| 05 | 12.0–15.6 | "When your hands are busy, your brain stops counting the seconds." | Crisp close-up of fingers typing rapidly on a laptop keyboard bathed in warm desk-lamp light. | `hands typing laptop fast desk evening` | Scale `180% → 188%` push-in; `0.2s` cross-dissolve. |
| 06 | 15.6–19.4 | "When you stand still with nowhere to look..." | Medium profile of a person standing calmly at a quiet transit stop looking out into twilight (check skin tones). | `person standing still twilight city profile` | Scale `188% → 180%` slow pull-out; per-layer `Highlights -22`; `0.2s` cross-dissolve. |
| 07 | 19.4–22.6 | "...your mind begins measuring every breath..." | Quiet close-up of soft white breath rising faintly into cool evening air near a collar. | `cold air breath evening winter light` | Scale `182% → 190%` push-in; `0.2s` cross-dissolve. |
| 08 | 22.6–26.4 | "...every passing headlight, every creak in the wind." | Slow-motion golden headlights sweeping across glass panels of an empty bus shelter and swaying tree branches. | `car headlights passing glass bus stop night` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 09 | 26.4–30.8 | "That's why modern life feels both rushed and strangely short." | Time-lapse of dusk city commuters streaming quickly across an intersection under glowing streetlights. | `city commuters timelapse evening rush` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse at `26.4s`. |
| 10 | 30.8–35.4 | "We filled every empty five minutes with noise..." | Close-up of a glowing phone screen held in hand at a crowded station, reflections flickering over glass. | `holding phone train station night lights` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 11 | 35.4–39.4 | "...and then wondered where the whole year went." | Quiet slow-motion shot of golden autumn leaves drifting slowly across an empty bench at sunset. | `autumn leaves falling empty bench sunset` | Scale `108% → 102%` slow pull-out; `0.3s` cross-dissolve into outro. |
| 12 | 39.4–43.5 | *[Outro End-Card — BGM swell]* | Deep midnight-charcoal backdrop with warm amber aura behind native Georgia typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `43.0–43.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`54 px`) + `Georgia-Italic` tag (`EP. 18 · EVERYDAY PSYCHOLOGY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind lower-third karaoke text to hold legibility across passing headlight flares (Shot 08) and sunset glow (Shot 11).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.25`) ONLY to Shots 03 (watch crystal highlight), 08 (passing headlights), 09 (dusk streetlamps), and 11 (sunset backlight). Never apply to Shots 02, 06, or 07 (human faces).
- **Outro Amber Aura (`39.2s–43.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind `"Why Five Minutes Feels Longer Standing Still"` and `"Stillness stretches time back to its real size."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `17.5s` (Shot 06 skin tone), `24.5s` (Shot 08 headlight glare + subtitle readability), `41.2s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep18`)**: `0 dB` (clean, calm, reflective cadence).
- **BGM (`BGM_Pulse_To_Stillness_Piano`)**: Subtle metronomic felt-piano arpeggio that drops into long open chords at `15.6s`. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `39.2s`, fade to `-48 dB` (`42.3–43.5s`).
- **SFX (`-20 dB`)**:
  - `5.6s`: Soft mechanical watch tick (`SFX_Watch_Tick_Subtle`, `5.6–8.8s`).
  - `8.8s`: Soft airy whoosh (`SFX_Air_Whoosh`).
  - `22.8s`: Distant muffled car pass in twilight air (`SFX_Distant_Car_Pass`).
  - `26.4s`: Soft whoosh into city time-lapse (`SFX_Soft_Whoosh`).
