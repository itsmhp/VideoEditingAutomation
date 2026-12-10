# Episode 27 — Production Plan: The Illusion of "I'll Do It on Monday"

## 1. Visual & Color Direction
- **Palette**: Crisp minimalist contrast — Sunday night warm desk lamp amber (`#E9B56A`) paired with Monday dawn cool pale slate (`#7890A8`) and deep charcoal shadows (`#0F131A`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; let the shift from Sunday lamp to Monday window light tell the story naturally without tinting skin)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (control glare on white notebook pages, laptop screen, and morning coffee mug)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 45`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or hands. Apply optical halation glow ONLY to the desk lamp, digital alarm clock digits, early morning window light, and title/subtitle layers.
- **Mood**: Crisp, wry, gently self-aware, quiet domestic realism.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Notice how Sunday night turns Monday morning into a stranger who has unlimited energy." | Overhead shot of a clean notebook opening under a warm evening desk lamp with a fountain pen | `open notebook pen warm desk lamp night` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.2s` |
| 2 | 4.0–8.2 | "By 9 PM, you’re convinced that tomorrow’s version of you will wake up early, answer every email," | Hand neatly writing a to-do checklist on cream paper in warm tungsten desk light | `writing checklist notebook pen desk lamp evening` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (skin-safe, no glow) |
| 3 | 8.2–12.0 | "clean the desk, and finally start the hard thing." | Tidy minimalist workspace at night, laptop closed cleanly, warm lamp glowing over empty desk | `minimalist clean desk closed laptop night lamp` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (Optical Glow on lamp shade) |
| 4 | 12.0–16.0 | "Psychologists call it the fresh-start effect—" | Close-up of a crisp paper wall or desk calendar page turning cleanly to a fresh week | `turning calendar page close up minimal` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `184% → 190%` push-in |
| 5 | 16.0–20.4 | "our brains treat calendar boundaries like a clean slate that erases who we were twelve hours ago." | Blank crisp sheet of notebook paper catching quiet window light, minimalist shadows | `blank notebook page window shadow minimal` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 6 | 20.4–24.2 | "So we borrow peace from Sunday" | Person relaxing peacefully on a sofa in soft Sunday evening light with a warm cup of tea | `person relaxing sofa evening tea warm lamp` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (exposure `-0.2 EV`, no glow) |
| 7 | 24.2–27.8 | "by handing Monday an impossible invoice." | Close-up of a dense, crowded to-do list filled with ink lines sitting beside a closed laptop | `long handwritten to do list notebook desk` | Hard cut; Scale `188% → 182%` pull-out |
| 8 | 27.8–31.8 | "Then the alarm rings, and it’s just you again—" | Close-up of a bedside alarm clock or phone screen lighting up at 6:30 AM in cool dawn blue light | `alarm clock morning dark bedroom blue light` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `104% → 109%` push-in (Optical Glow on clock digits) |
| 9 | 31.8–35.6 | "same tired shoulders, same coffee mug." | Steam rising slowly from a plain ceramic coffee mug beside a cool overcast morning window | `steaming coffee mug morning window overcast` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in |
| 10 | 35.6–38.6 | "Monday isn’t a new person." | Silhouette of a person pausing quietly by a morning window before opening their laptop | `person standing morning window silhouette quiet` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (skin-safe, no glow) |
| 11 | 38.6–41.0 | "It’s just Tuesday’s promise" | Close-up of a crisp collared shirt hanging on a closet hook in pale dawn light | `collared shirt hanger morning light minimal` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in |
| 12 | 41.0–42.4 | "wearing a sharper collar." | Quiet desk lamp switching off as cool natural morning daylight fills the workspace | `desk lamp morning light window workspace` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out (Optical Glow target) |
| 13 | 42.4–45.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` + `Georgia-Italic` for `"I'll Do It on Monday"`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke text.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 70`, `Intensity 0.25`) ONLY on Shot 3 (desk lamp), Shot 8 (alarm clock digits), and Shot 12 (morning desk lamp). Never on Shot 2, Shot 6, or Shot 10.
- **Outro Amber Aura (`42.4s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 21%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Crisp minimalist piano with subtle ticking clock-like pizzicato pulse (~74 BPM, light intellectual warmth).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.8s`: Hold `-15 dB`
  - `41.8s–43.9s`: Swell `-15 dB → -10 dB`
  - `43.9s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `4.2s`: Subtle pen-on-paper scratch texture under Shot 2
  - `12.0s`: Clean air whoosh + soft paper page turn on blur transition
  - `27.8s`: Gentle muted alarm chime / whoosh into Monday morning
  - `41.0s`: Soft breathy whoosh into closing shot & outro
