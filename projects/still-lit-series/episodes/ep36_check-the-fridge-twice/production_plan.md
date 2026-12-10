# Production Plan — Episode 36: Why We Check the Fridge Twice

## 1. Visual & Color Direction
- **Mood**: Late-night kitchen hush, crisp cool refrigerator light spilling across dark floorboards, quiet modern restlessness.
- **Lighting Palette**: Stark cool-white fridge interior glow (`6200K`) cutting into a shadowy charcoal kitchen with one faint amber under-cabinet or stove clock accent (`2800K`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; keep cold fridge light natural on face without turning skin cyan or waxy)
  - `Contrast`: `+5`
  - `Highlights`: `-35` (essential to tame the bright interior bulb of the open refrigerator)
  - `Whites`: `-15`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 70`, `Intensity 0.25`) applied **ONLY** to empty kitchen/fridge-light spill shots without faces (Shots 1, 7, 12) and title layers—never globally or over faces illuminated by the fridge.

---

## 2. Beat-Synced Shotlist (12 Shots | 43.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "You open the refrigerator at eleven at night, stare at the same three half-empty shelves..." | Wide shot of a dark kitchen as a refrigerator door swings open, throwing a crisp beam of cool white light onto the floor. | `opening refrigerator dark kitchen night light` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–7.5` | "...close the door—and ten minutes later, walk back and open it again." | Close-up of a hand releasing a matte fridge handle, door sealing shut into darkness, then cutting to footsteps on tile. | `hand closing refrigerator door night kitchen` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.5–11.0` | "You know nothing new has quietly appeared inside." | Interior fridge-POV looking across minimalist glass shelves with a few jars, milk bottle, and quiet stillness. | `inside refrigerator shelves minimal night light` | Subtle push-in `180% → 188%`, `0.2s` cross-dissolve |
| 4 | `11.0–14.5` | "Psychologists know you aren’t hunting for food." | Silhouette of a person standing barefoot in a quiet apartment kitchen at night, hands in hoodie pockets. | `person standing dark kitchen night silhouette` | Slow pull-out `189% → 182%`, `ADJ_Blur_Transitions` pulse (`0→25→0`, 12f) at `11.0s` |
| 5 | `14.5–18.2` | "You’re either lowering your standards, or searching for a small, effortless reward..." | Close-up of a glowing smartphone screen left face-up on a dark kitchen counter beside an empty glass. | `phone glowing dark kitchen counter night` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 6 | `18.2–22.0` | "...to interrupt a restless mind." | Quiet window view of dark apartment buildings across the street, only two distant windows still lit past midnight. | `apartment windows night city lights quiet` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 7 | `22.0–26.0` | "That sudden wash of cold white light acts like a miniature pause button on the evening." | Side profile of the open fridge door casting a clean vertical rectangle of bright white light across dark cabinetry. | `open fridge light beam dark kitchen minimalist` | Slow push-in `184% → 192%`, `ADJ_Blur_Transitions` pulse at `22.0s` |
| 8 | `26.0–29.5` | "Most nights, we aren’t actually hungry." | Softly lit medium shot of a person leaning lightly against a kitchen counter in calm stillness, eyes unfocused. | `person leaning kitchen counter night moody` | Slow pull-out `188% → 182%`, `0.2s` cross-dissolve |
| 9 | `29.5–33.5` | "We’re just standing in the kitchen..." | Slow-motion shot of water pouring gently into a clear glass under a dim warm range-hood light. | `pouring water glass dark kitchen night warm light` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 10 | `33.5–37.5` | "...hoping something simple might finally feel like enough." | Close-up of a single warm amber stove/under-cabinet lamp glowing softly over a clean empty counter. | `dim warm kitchen lamp night cozy minimal` | Slow pull-out `190% → 183%`, `0.2s` cross-dissolve |
| 11 | `37.5–40.0` | *(breathing pause / musical swell)* | Quiet wide shot of the darkened kitchen settling into peace as the refrigerator door clicks gently closed. | `quiet dark apartment kitchen night minimal` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `40.0–43.5` | *(Outro End-Card)* | Soft amber kitchen-lamp bokeh over deep charcoal, blending cleanly into the warm end-card aura. | `warm amber bokeh dark background night` | `ADJ_Blur_Transitions` pulse at `40.0s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 36`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold divider.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 64%`) behind lower-third karaoke text.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) so `#F5C77A` emphasis words pop over both cool fridge light and dark shadows.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 70, Intensity 0.25`) strictly on Shot 1 (floor light spill), Shot 7 (open fridge light beam), and Shot 10 (warm stove lamp). Keep Shots 2, 4, 8 (person/hand) completely glow-free.
- **Outro Amber Aura (`40.0s–43.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep36`)**: `0 dB` (intimate, slightly wry, late-night conversational cadence).
- **BGM (`BGM_Ep36`)**: Minimalist muted piano + soft ambient tape pad (quiet midnight stillness). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `37.5s`, fade-out `-10 dB → -48 dB` (`41.8–43.5s`).
- **SFX (`-20 dB`)**:
  - `0.4s`: Soft rubber-seal suction of a refrigerator door opening + faint low appliance hum (`-24 dB`)
  - `11.0s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `22.0s`: Soft air-whoosh synced to chapter shift (`-20 dB`)
  - `37.6s`: Gentle dull thud of fridge door closing (`-20 dB`)
  - `40.0s`: Warm swell whoosh into end-card (`-20 dB`)
