# Production Plan — Episode 02: Why Escalators Always Break on the Right

## 1. Visual & Color Direction
- **Palette**: Twilight steel-blue transit tunnels (`#182635`), brushed aluminum step highlights, and warm sodium-vapor station signage (`#E8A84C`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (keep steel neutral and commuter skin natural)
  - `Contrast`: `6`
  - `Highlights`: `-30` (prevent clipping on fluorescent subway fixtures and brushed steel)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 70`, `Intensity 0.25`) **ONLY** on overhead subway fluorescent tubes, yellow safety edges, and title layers — **never** globally over commuters' faces.
- **Mood**: Crisp, rhythmic, architectural — urban choreography revealed through geometry and quiet mechanical tension.

---

## 2. Beat-Synced Shotlist (13 Shots | 44.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–3.8 | "Next time you step onto a subway escalator, look down at the grooves under your shoes." | High-angle POV stepping onto moving metallic escalator treads in a moody metro station. | `subway escalator steps shoes pov metro` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 3.8–7.2 | "On the right side, the metal teeth are worn smooth." | Tight macro pan of brushed steel escalator ridges catching overhead station reflection. | `escalator metal steps close up texture` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 03 | 7.2–10.0 | "On the left, they still catch the light." | Angled shot down the empty left lane of a steep subway escalator, sharp geometric symmetry. | `empty escalator steel reflections subway` | Slow push-in `180% → 188%`; clean hard cut on rhythmic beat |
| 04 | 10.0–13.8 | "For decades, cities taught us a polite little rule:" | Wide symmetrical shot of commuters neatly lined up on the right side of a deep metro escalator. | `commuters standing right side subway escalator` | Pull-out `188% → 180%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 05 | 13.8–16.8 | "stand on the right, walk on the left." | Fast-paced side angle of a lone commuter briskly climbing the left lane past still riders. | `person walking up escalator past commuters` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 06 | 16.8–20.4 | "It feels like perfect urban harmony—until you look underneath the stairs." | Overhead geometric shot of parallel escalators moving in opposite directions like clockwork. | `subway escalators symmetry architecture aerial` | Pull-out `190% → 182%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | 20.4–24.2 | "Ninety percent of the weight gathers on one side," | Low-angle crowd shot emphasizing the dense single-file column of coats and bags on the right rail. | `crowded metro escalator evening commuters` | Slow push-in `180% → 188%`; per-layer `Highlights -12` for overhead tube control |
| 08 | 24.2–27.8 | "grinding the right-hand rollers down twice as fast." | Macro mechanical footage of industrial steel gears, chains, or escalator comb plate in motion. | `industrial steel gears chain machinery close up` | Pull-out `189% → 181%`; `0.2s` cross-dissolve |
| 09 | 27.8–31.4 | "Transit engineers actually beg commuters to stand two abreast," | Metro platform signage and maintenance cone beside a halted escalator under fluorescent light. | `out of service escalator subway station` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 10 | 31.4–34.5 | "just to keep the gears alive." | Technician or maintenance light glowing near metal transit infrastructure, shallow depth of field. | `subway maintenance tunnel lights industrial` | Pull-out `188% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 11 | 34.5–38.0 | "Even a steel machine bends under the weight" | Dramatic slow-motion silhouette of commuters ascending toward bright sodium street exit light. | `commuters ascending escalator silhouette light` | Slow push-in `182% → 190%`; local halation glow on exit light |
| 12 | 38.0–41.0 | "of a habit nobody remembers agreeing to." | Quiet late-night shot of an empty escalator running steadily in an echoing tiled tunnel. | `empty subway escalator night cinematic` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 13 | 41.0–44.5 | *(Outro End-Card)* | Deep charcoal fade (`#050608`) with warm sodium-amber aura and native blurry-reveal typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `44.5s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.5s`)**: Native `Georgia` (`50 pt`) + gold hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2` (`Intensity 0.25`).
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 66%`) behind karaoke layer to keep text crisp over bright metallic steps.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shots 03, 11, and 12 (architectural/silhouette light sources). Never over commuter faces in Shots 04, 05, 07.
- **Outro Amber Aura (`41.0s–44.5s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 21%`).
- **Visual QA (`see-frame`)**: Check `1.8s` (intro), `15.2s` (Shot 05 commuter face), `22.5s` (Shot 07 crowd skin tones), `36.5s` (Shot 11 bright exit + subtitle contrast), and `42.8s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep02`)**: `0 dB`.
- **BGM (`BGM_Ep02`)**: Minimalist pulsing marimba + muted analog synth bass in C minor, `92 BPM`.
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–40.5s`: Hold at `-15 dB`
  - `40.5s–43.0s`: Swell `-15 dB → -10 dB`
  - `43.0s–44.5s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle mechanical escalator hum bed (`-24 dB`, fades out by `4.0s`)
  - `10.0s`: Crisp air whoosh on blur transition (`-20 dB`)
  - `16.8s`: Metallic low whoosh on "underneath the stairs" (`-20 dB`)
  - `31.4s`: Soft resonant pulse on transition into silhouette (`-20 dB`)
