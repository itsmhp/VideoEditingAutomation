# Production Plan — Episode 17: Why Streetlamps Hum Before Rain

## 1. Visual & Color Direction
- **Pillar Palette**: Hidden City — deep twilight slate-blue storm clouds contrasted against rich warm sodium-vapor amber streetlamps and dark wet asphalt reflections.
- **Mood**: Electric, atmospheric, hushed anticipation — the quiet stillness five minutes before a summer downpour.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (keeps twilight sky genuinely cool slate-blue while allowing practical sodium lamps to glow warm amber naturally)
  - `Contrast: +6`
  - `Highlights: -30` (prevents streetlamp bulbs from blowing out into harsh white circles)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 90`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 75, Intensity 0.28`) ONLY on practical streetlamps, misty halos, and native titles — **never** globally over walkers or hands.

---

## 2. Beat-Synced Shotlist (12 Shots — 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.4 | "Have you ever walked under an old sodium streetlamp on a humid night and heard it buzz slightly louder right before the rain starts?" | Low-angle slow push-in toward a solitary glowing amber streetlamp surrounded by faint evening mist against dark clouds. | `amber streetlamp night mist fog dark sky` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.4–6.8 | "You aren't imagining it." | Wide moody view down a quiet residential street lined with warm sodium streetlamps under heavy indigo clouds. | `quiet street warm streetlights night evening` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 6.8–11.2 | "Inside those older glass hoods sit heavy metal coils that vibrate sixty times a second." | Tight close-up looking up at a vintage ribbed-glass streetlamp fixture humming softly in the dusk. | `vintage streetlight bulb closeup glowing night` | Scale `184% → 194%` tight push; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `6.8s`. |
| 04 | 11.2–15.4 | "When the air thickens with moisture and pressure drops, sound travels differently..." | Time-lapse of heavy steel-blue storm clouds rolling swiftly over city rooftops at twilight. | `dark storm clouds rolling city dusk` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 05 | 15.4–19.8 | "...and tiny beads of mist cling to the warm housing..." | Atmospheric macro of fine mist and condensation drifting slowly through a beam of golden streetlight. | `mist floating streetlight beam night bokeh` | Scale `182% → 190%` push-in; `0.25s` cross-dissolve. |
| 06 | 19.8–24.2 | "...turning the whole pole into a quiet tuning fork for the storm." | Minimalist vertical silhouette of a lone streetlamp pole standing tall against bruised purple-blue sky. | `single streetlamp pole twilight sky minimal` | Scale `190% → 182%` pull-out; clean cut. |
| 07 | 24.2–28.0 | "Most of us check our phones for the weather." | Close-up of a person on a dim sidewalk glancing down at a glowing smartphone screen (check neutral skin tone). | `person checking phone street night sidewalk` | Scale `180% → 188%` push-in; `ADJ_Blur_Transitions` pulse at `24.2s`; per-layer `Highlights -22`. |
| 08 | 28.0–32.4 | "Yet every evening, the amber lamps along your street have already heard the clouds coming..." | Long perspective shot down an empty tree-lined street as amber streetlamps reflect off damp pavement. | `empty street amber lights evening moody` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 09 | 32.4–36.8 | "...humming a low warning before the first drop ever touches asphalt." | Macro slow-motion shot of the very first dark raindrops splashing gently onto dry gray asphalt under golden light. | `first raindrops hitting asphalt street closeup` | Scale `184% → 192%` push-in; `0.2s` cross-dissolve. |
| 10 | 36.8–40.0 | *[Breath beat — rain begins]* | Rain streaks illuminated in a warm cone of golden streetlamp light at night. | `rain falling under streetlamp light night` | Scale `190% → 182%` slow pull-out; `0.25s` cross-dissolve. |
| 11 | 40.0–41.5 | *[Transition breath]* | Soft amber puddle reflection shimmering with falling raindrops. | `puddle reflection streetlight rain night` | Scale `108% → 102%` gentle drift; `0.35s` cross-dissolve to outro. |
| 12 | 41.5–45.5 | *[Outro End-Card — BGM swell]* | Deep slate-charcoal backdrop with warm sodium-amber aura behind native Georgia typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; fade out `45.0–45.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`56 px`) + `Georgia-Italic` tag (`EP. 17 · HIDDEN CITY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 62%`) behind lower-third karaoke subtitles — natural dark asphalt and twilight skies already give strong contrast.
- **Practical Light Glow Targets**: Apply Optical Halation `ADBE Glo2` (`Threshold 85, Radius 75, Intensity 0.28`) to Shots 01, 03, 05, 08, 10, and 11 (pure streetlamp/mist/reflection shots with zero faces). Strictly omit from Shot 07 (person checking phone).
- **Outro Amber Aura (`41.3s–45.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`) echoing sodium-vapor warmth behind `"Why Streetlamps Hum Before Rain"` and `"The city listens to weather before we do."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `17.5s` (Shot 05 mist glow + subtitle contrast), `26.0s` (Shot 07 skin tone), `43.2s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep17`)**: `0 dB` (quietly wondrous, measured cadence).
- **BGM (`BGM_Ambient_Rain_Piano_Drone`)**: Deep warm analog drone with sparse distant piano notes. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `41.2s`, fade to `-48 dB` (`44.3–45.5s`).
- **SFX (`-20 dB`)**:
  - `1.0s`: Very soft 60 Hz electrical streetlamp hum (`SFX_Lamp_Hum_60Hz`, `1.0–4.4s` & `6.8–11.2s`).
  - `11.2s`: Distant low thunder rumble / barometric swell (`SFX_Distant_Thunder_Soft`).
  - `24.2s`: Soft airy whoosh (`SFX_Soft_Whoosh`).
  - `34.0s`: Delicate first raindrop taps on asphalt (`SFX_First_Raindrops_Light`, `34.0–41.5s`).
