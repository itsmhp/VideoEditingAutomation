# Episode 23 — Production Plan: Why Airport Carpets Are Always Ugly

## 1. Visual & Color Direction
- **Palette**: Twilight steel-blue terminal glass (`#1B2A3D`), crisp sodium runway amber (`#E5A84B`), muted teal and slate shadows, clean architectural geometry.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global grade; keep cool terminal architecture honest without yellowing travelers' faces)
  - `Contrast`: `+6`
  - `Highlights`: `-30` (control overhead fluorescent reflections and glossy terminal glass)
  - `Whites`: `-14`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 45`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or human subjects. Apply optical halation glow ONLY to terminal window twilight lights, gate signs, and title/subtitle layers.
- **Mood**: Observational, architectural, calm inside urban transit motion.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Look down the next time you’re rushing to a gate—that loud, tangled carpet pattern isn’t bad taste." | Low-angle shot of footsteps and suitcase wheels rolling across patterned airport terminal carpet | `rolling suitcase airport floor feet walking` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.2s` |
| 2 | 4.0–7.2 | "It’s quiet psychology woven under your wheels." | Top-down close-up of textured patterned carpet fibers and subtle geometric lines | `patterned carpet texture geometric floor close up` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 3 | 7.2–11.2 | "Airports are machines built out of echo, fluorescent glare, and low-grade panic." | Wide architectural shot of a vast airport terminal concourse with long lines of overhead lights and moving travelers | `airport terminal interior wide architecture lights` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in (Optical Glow on ceiling fixtures) |
| 4 | 11.2–14.8 | "A plain floor shows every coffee drip, every scuffed wheel mark," | Polished bare airport tile reflecting harsh overhead glare with streaks of footprints | `shiny airport floor reflection lights footsteps` | Hard cut; Scale `188% → 182%` pull-out |
| 5 | 14.8–17.6 | "every sign of exhaustion." | Traveler seated in a quiet gate row at dusk, resting near carry-on bag (silhouette/side profile, natural skin) | `traveler waiting airport gate evening window` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in (exposure `-0.2 EV`, no glow) |
| 6 | 17.6–21.8 | "Busy geometric swirls hide the wear of ten thousand strangers a day—" | Time-lapse or slow-motion crowd feet crossing a concourse floor in motion blur | `crowd feet walking airport station slow motion` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in |
| 7 | 21.8–26.0 | "while soft pile absorbs the clatter of rolling suitcases" | Close-up of carry-on suitcase wheels gliding smoothly over carpeted walkway | `luggage wheels rolling carpet close up` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 8 | 26.0–29.4 | "and slows your pulse down by a fraction." | Quiet silhouette of a passenger standing still looking out floor-to-ceiling terminal glass at dusk | `person looking out airport window sunset plane` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in |
| 9 | 29.4–32.8 | "Nobody ever frames an airport carpet." | Clean architectural shot of empty boarding gate seating lined up symmetrically under twilight light | `empty airport gate chairs evening twilight` | Hard cut; Scale `189% → 183%` pull-out |
| 10 | 32.8–36.6 | "Yet beneath our loudest goodbyes and hurried sprints," | Warm backlit shot of two travelers embracing briefly near a terminal corridor | `airport goodbye hug silhouette terminal` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (skin-safe, no glow) |
| 11 | 36.6–39.8 | "it quietly absorbs the noise" | Aircraft wing lights and amber runway beacons glowing through blue-hour rain outside terminal glass | `airport runway lights night rain blue hour` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 12 | 39.8–42.0 | "so we don’t have to." | Wide still shot of a quiet concourse corridor glowing amber and steel-blue after boarding closes | `empty airport corridor night warm lights` | `0.2s` cross-dissolve; Scale `188% → 183%` pull-out (Optical Glow target) |
| 13 | 42.0–45.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid with elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke captions.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + subtle text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 3 (ceiling lights), Shot 11 (runway beacons), and Shot 12 (empty concourse lights). Zero glow on Shot 5 or Shot 10.
- **Outro Amber Aura (`42.0s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Ambient electronic-acoustic pulse — muted marimba, warm synth pad, gentle rhythmic tick (~76 BPM, subtle urban motion).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.5s`: Hold `-15 dB`
  - `41.5s–43.8s`: Swell `-15 dB → -10 dB`
  - `43.8s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.4s`: Soft muffled rolling-wheel rumble fading out cleanly by `2.5s`
  - `7.2s`: Clean air whoosh on blur transition into *"Airports are machines..."*
  - `17.6s`: Soft whoosh on crowd-feet blur pulse
  - `36.6s`: Gentle low whoosh into runway twilight shot
