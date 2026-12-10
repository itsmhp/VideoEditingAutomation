# Production Plan — Episode 12: The Draft You Typed and Never Sent

## 1. Visual & Color Direction
- **Pillar Palette**: Everyday Psychology — cool midnight phone-screen blue contrasted against a warm bedside tungsten lamp, dark bedroom shadows, soft linen textures.
- **Mood**: Quiet, confessional, late-night stillness — intimate macro framing with gentle breathing room.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (keeps blue phone glow from turning skin gray and bedside lamp from turning skin orange)
  - `Contrast: +5`
  - `Highlights: -32` (protects blown-out smartphone screens and forehead highlights)
  - `Whites: -14`, `Shadows: -5`, `Saturation: 88`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.25`) ONLY on practical bedside lamp shots, out-of-focus bokeh streetlights, and native titles — **never** globally over hands or faces.

---

## 2. Beat-Synced Shotlist (12 Shots — 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Somewhere in your phone sits a paragraph you rewrote four times at midnight and never pressed send on." | Overhead close-up of a smartphone glowing softly on dark bedsheets in a dim room, thumb resting near the keyboard. | `smartphone dark room night bed hands` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over upper third. |
| 02 | 4.2–7.6 | "You softened the first sentence so it wouldn't sound bitter." | Tight macro of fingers typing slowly, pausing, then tapping backspace on a lit glass screen. | `closeup typing phone screen night` | Scale `192% → 200%` push-in; `0.2s` cross-dissolve. |
| 03 | 7.6–10.8 | "You deleted the third because it sounded too needy." | Side profile of a person sitting on the edge of a bed illuminated only by soft screen light, lowering their gaze. | `person looking at phone dark bedroom night` | Scale `188% → 180%` pull-out; per-layer `Highlights -22` for skin roll-off. |
| 04 | 10.8–14.8 | "Then you stared at the blinking cursor, thumb hovering over the blue arrow..." | Extreme close-up of a thumb poised motionless half a centimeter above a glowing phone screen. | `thumb hovering smartphone screen dark` | Scale `182% → 189%` slow push; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `10.8s`. |
| 05 | 14.8–18.0 | "...until the screen dimmed on its own." | Phone resting face-up on a wooden nightstand as its screen brightness fades down into shadow. | `phone screen turning off nightstand dark` | Scale `190% → 182%` pull-out; `0.25s` cross-dissolve. |
| 06 | 18.0–21.6 | "We think an unsent message is a failure of courage." | Quiet shot of rain-flecked apartment window overlooking distant amber streetlights at midnight. | `night apartment window city lights moody` | Scale `180% → 188%` push-in; clean cut. |
| 07 | 21.6–26.0 | "Most of the time, it's just honesty finding a safer room to live in." | Warm amber bedside lamp glowing beside a closed notebook and a half-finished glass of water. | `warm bedside lamp night table minimalist` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse at `21.6s`. |
| 08 | 26.0–30.5 | "Because once the words leave your chest and sit in glass..." | Soft focus close-up of someone exhaling slowly near a dark window, shoulders visibly dropping. | `person breathing calmly night window silhouette` | Scale `182% → 189%` push-in; `0.2s` cross-dissolve. |
| 09 | 30.5–34.2 | "...half the ache has already been answered." | Gentle shot of hands placing a phone face-down on a wooden desk beside warm lamplight. | `placing phone face down table night` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 10 | 34.2–37.8 | "Some truths were never meant to arrive." | Empty nocturnal street seen through sheer curtains swaying faintly in cool night air. | `curtains blowing night window quiet room` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse at `34.2s`. |
| 11 | 37.8–41.2 | "They only needed to be written down." | Warm close-up of a bedside lamp switching softly into golden stillness as shadows settle across the wall. | `warm lamp light shadow bedroom wall night` | Scale `108% → 102%` slow pull-out; `0.3s` cross-dissolve to outro. |
| 12 | 41.2–45.5 | *[Outro End-Card — BGM swell]* | Deep charcoal canvas with warm amber aura behind native Georgia end-card typography. | *(Native AE Comp)* | Subtle scale drift `100% → 103%`; fade out `45.0–45.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`56 px`) + `Georgia-Italic` tag (`EP. 12 · EVERYDAY PSYCHOLOGY`) + `#F5C77A` hairline rule. Animate `Gaussian Blur 26 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind lower-third karaoke layer, plus `Drop Shadow` + subtle `Glow` on the karaoke text layer.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) ONLY to Shots 06 (distant city lights), 07 (bedside lamp), and 11 (wall lamp glow). Never apply to Shots 01, 02, 03, 04, 08, or 09.
- **Outro Amber Aura (`41.0s–45.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`) behind `"The Draft You Typed and Never Sent"` and `"Not every truth asks to be delivered."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `9.0s` (Shot 03 face skin tone under screen light), `23.5s` (Shot 07 lamp brightness + subtitle contrast), `43.0s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep12`)**: `0 dB` (close-mic, unhurried, quiet breath kept natural).
- **BGM (`BGM_Nocturne_Ambient_Piano`)**: Sparse reverb-washed Rhodes/piano chords in minor key. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB` under narration, swell to `-10 dB` at `41.0s`, fade out `-48 dB` (`44.2–45.5s`).
- **SFX (`-20 dB`)**:
  - `4.3s`: Two barely audible phone glass taps (`SFX_Soft_Screen_Tap`).
  - `10.8s`: Soft velvet whoosh (`SFX_Velvet_Whoosh`).
  - `21.6s`: Gentle room-air swell into lamp beat (`SFX_Warm_Whoosh`).
  - `31.0s`: Soft wooden tap of phone placed face-down (`SFX_Phone_Table_Set`).
