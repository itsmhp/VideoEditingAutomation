# Episode 29 — Production Plan: Why Crosswalk Buttons Sometimes Do Nothing

## 1. Visual & Color Direction
- **Palette**: Twilight steel-blue asphalt (`#131D2B`), sodium amber crosswalk signals (`#F0A848`), muted crimson brake lights (`#B83B3B`), wet street reflections.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; preserve cool twilight steel and honest skin tones under urban streetlights)
  - `Contrast`: `+6`
  - `Highlights`: `-30` (smooth roll-off on glowing walk/don't-walk LED signs and wet asphalt glare)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 45`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or pedestrians. Apply optical halation glow ONLY to crosswalk signal lights, traffic lamps, and title/subtitle layers.
- **Mood**: Cinematic urban night, quietly empathetic, clean street geometry.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Next time you tap a metal crosswalk button three times in a row, know that it might not be wired to anything." | Close-up of a hand pressing a weathered metal pedestrian crosswalk button at dusk, traffic bokeh behind | `hand pressing pedestrian crosswalk button night city` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.2s` (skin-safe, no glow) |
| 2 | 4.0–8.0 | "In dense city centers, traffic signals are already timed by central computers" | High-angle wide shot of a twilight city intersection with synchronized traffic streams and glowing crosswalks | `city intersection night traffic lights aerial twilight` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (Optical Glow on traffic lights) |
| 3 | 8.0–11.2 | "that never wait for a single thumb." | Close-up of a glowing orange "Don't Walk" pedestrian signal against a deep blue evening sky | `pedestrian traffic signal dont walk night street` | Hard cut; Scale `182% → 188%` push-in (Optical Glow target) |
| 4 | 11.2–14.8 | "Engineers call those old switches placebo buttons." | Static macro shot of a rain-speckled crosswalk button box mounted on a dark steel pole | `crosswalk push button metal pole rain city` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out |
| 5 | 14.8–18.8 | "They leave them bolted to the pole for one quiet reason:" | Silhouette of a lone commuter standing at a curb edge waiting for traffic to pass at dusk | `person waiting crosswalk evening city street` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in (exposure `-0.2 EV`, no glow) |
| 6 | 18.8–23.4 | "waiting feels twice as long when you think nobody knows you’re standing there." | Slow-motion cars streaking past a rain-wet street corner in front of waiting pedestrians' shoes | `cars passing night rain street feet waiting` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 7 | 23.4–27.4 | "Pressing metal gives your impatience somewhere to land." | Tight shot of fingers resting briefly on a metal street pole as amber headlights glide past | `hand on metal pole night city lights bokeh` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in (skin-safe, no glow) |
| 8 | 27.4–31.4 | "Even a city of steel and concrete understands—" | Architectural upward tilt of towering evening glass and steel buildings with warm scattered office lights | `tall city buildings twilight warm windows architecture` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out (Optical Glow on windows) |
| 9 | 31.4–35.2 | "sometimes people don’t need the light to change faster." | Pedestrian walk signal switching gently from amber hand to crisp white walking figure at night | `pedestrian walk signal changing green white night` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow target) |
| 10 | 35.2–38.8 | "They just need to feel heard" | People stepping calmly across white zebra stripes on wet evening asphalt under warm streetlamps | `people crossing zebra crosswalk night streetlamps` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 11 | 38.8–41.0 | "while they" | Soft out-of-focus amber and white city streetlamp reflections shimmering on dark pavement | `city streetlamp reflections wet asphalt night bokeh` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 12 | 41.0–42.2 | "wait." | Quiet wide shot of an empty crosswalk glowing softly under a single amber streetlamp | `empty crosswalk night streetlamp quiet city` | `0.2s` cross-dissolve; Scale `186% → 191%` push-in (Optical Glow target) |
| 13 | 42.2–45.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind karaoke text.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 2 (intersection lights), Shot 3 & Shot 9 (crosswalk signals), Shot 8 (building windows), Shot 11 (pavement bokeh), and Shot 12 (streetlamp). Never on Shot 1, Shot 5, or Shot 7.
- **Outro Amber Aura (`42.2s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Nocturnal urban ambient — soft pulsing muted synth bass, warm Rhodes chords, subtle brushed hi-hat (~76 BPM).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.6s`: Hold `-15 dB`
  - `41.6s–43.8s`: Swell `-15 dB → -10 dB`
  - `43.8s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.6s`: Crisp, muted metallic button click under Shot 1
  - `11.2s`: Soft air whoosh on blur transition into *"Engineers call those old switches..."*
  - `23.4s`: Subtle low whoosh + distant passing car wash under Shot 7
  - `38.8s`: Gentle breathy whoosh into final crosswalk & outro
