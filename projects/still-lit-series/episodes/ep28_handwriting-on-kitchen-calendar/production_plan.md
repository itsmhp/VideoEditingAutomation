# Episode 28 — Production Plan: The Handwriting on the Kitchen Calendar

## 1. Visual & Color Direction
- **Palette**: Golden-hour amber kitchen sunlight (`#EAB56E`), cream paper stock (`#F3ECE1`), faded ballpoint ink blue (`#3A5476`), warm timber and cozy evening shadows.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; preserve realistic ink tones and warm hands without oversaturating yellows)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (smooth highlight roll-off on sunlit paper calendar squares and ceramic tiles)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 46`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over hands or faces. Apply optical halation glow ONLY to kitchen window light beams, pendant lamps, and title/subtitle layers.
- **Mood**: Warm, tender, tactile, quietly reverent of domestic care.

---

## 2. Beat-Synced Shotlist (13 Shots | 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "You can tell the entire history of a house by the tiny ink squares hanging on the kitchen wall." | Slow push-in on a paper wall calendar with handwritten notes bathed in warm afternoon kitchen light | `paper wall calendar handwritten notes warm light` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.3s` |
| 2 | 4.0–7.8 | "Dentist at three. Car inspection. Soccer jersey—wash Tuesday." | Macro close-ups gliding over handwritten ink notes inside calendar date boxes | `close up handwriting calendar pen notes` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 3 | 7.8–11.8 | "Before every phone synced to the cloud," | Quiet kitchen counter with a resting smartphone beside a vintage paper notebook and pen | `kitchen counter notebook pen coffee warm light` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in |
| 4 | 11.8–16.0 | "one person in the family kept the whole household from colliding—" | Warm silhouette of a parent standing at a kitchen counter in morning light, organizing keys and notes | `parent morning kitchen warm sunlight quiet` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `183% → 189%` push-in (exposure `-0.2 EV`, no glow) |
| 5 | 16.0–20.2 | "in blue ballpoint pen, slanted slightly to the right." | Close-up of a hand writing neatly with a blue ballpoint pen on paper in warm natural side light | `hand writing blue ballpoint pen paper close up` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out (skin-safe, no glow) |
| 6 | 20.2–23.8 | "Arrows drawn from one week to the next." | Macro shot of a pen drawing a gentle line across calendar squares | `pen marking calendar dates paper close up` | Hard cut; Scale `183% → 189%` push-in |
| 7 | 23.8–27.8 | "Birthdays circled twice so nobody could forget." | Hand gently circling a date on a paper calendar, warm sunlit dust motes in background | `circling date on calendar pen warm light` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out (skin-safe, no glow) |
| 8 | 27.8–32.2 | "When we finally take down an old wall calendar," | Hands gently lifting a worn paper calendar off a small wall nail and folding it carefully | `hands holding old paper notebook vintage memory` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in |
| 9 | 32.2–35.4 | "we rarely throw it out right away." | Old folded notebooks and keepsake papers tucked neatly inside a wooden kitchen drawer | `old letters notebooks wooden drawer keepsake` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 10 | 35.4–39.2 | "Because inside those crowded little boxes is the quiet proof" | Warm golden sunlight streaming through a quiet kitchen window across an empty wooden table | `golden sunlight kitchen window empty wooden table` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow target) |
| 11 | 39.2–41.6 | "that someone was paying attention" | Soft close-up of a warm kitchen pendant lamp glowing as evening settles outside the window | `warm kitchen pendant light dusk window` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out (Optical Glow target) |
| 12 | 41.6–43.0 | "to every single day we lived." | Still evening shot of a cozy home kitchen lit softly from within | `cozy lit kitchen evening warm shadows` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in (Optical Glow target) |
| 13 | 43.0–46.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.3s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` accent rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke captions.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.26`) ONLY on Shot 10 (sunlit window), Shot 11 (kitchen pendant), and Shot 12 (evening kitchen lamp). Never on Shot 4, Shot 5, or Shot 7.
- **Outro Amber Aura (`43.0s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Warm nostalgic upright piano with soft acoustic cello sustain (~66 BPM).
  - `0.0s–1.4s`: Fade-in `-48 dB → -15 dB`
  - `1.4s–42.5s`: Hold `-15 dB`
  - `42.5s–44.8s`: Swell `-15 dB → -10 dB`
  - `44.8s–46.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `11.8s`: Soft air whoosh on blur transition into *"one person in the family..."*
  - `16.2s`: Subtle ballpoint pen click & gentle ink scratch tucked under Shot 5
  - `27.8s`: Soft paper rustle + low air whoosh into *"When we finally take down..."*
  - `39.2s`: Gentle breathy whoosh into evening kitchen lamp & outro
