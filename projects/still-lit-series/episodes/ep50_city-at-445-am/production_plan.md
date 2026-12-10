# Episode 50 — Production Plan: The Sound of a City at 4:45 AM

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `46.0s`
- **Pillar**: `City` (Hidden City)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Deep predawn cobalt blue (`#111E32`) gradually warming into amber bakery glass (`#F0AD56`), sodium streetlamps, and the first pale peach-gold horizon strip at the close.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (preserve crisp predawn steel-blue without tinting faces yellow or muddy)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (control wet-street lamp reflections, bakery oven windows, and headlight blooms)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces (e.g., baker or early worker shots). Apply Optical Halation Glow (`Threshold 85`, `Radius 74`, `Intensity 0.27`) **only** to Shots 01, 04, and 12 (empty predawn streetlamps, fogged bakery window, streetlights switching off—no faces) and native title/subtitle layers.
- **Mood**: Cinematic, grateful, quietly majestic—a love letter to the invisible predawn city.

---

## 2. Beat-Synced Shotlist (14 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "At 4:45 in the morning, a city drops its performance—" | Wide, still predawn city avenue under glowing sodium streetlamps, completely empty of cars. | `empty city street predawn streetlights blue hour` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.2` | "and you can finally hear the backstage crew building the day." | Delivery van hazard lights blinking gently in a misty early-morning alleyway beside stacked crates. | `delivery truck early morning misty city alley` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.2–10.8` | "The sirens and rush-hour horns haven't arrived yet. In the quiet blue dark," | Still traffic light changing silently from red to green over an empty wet intersection. | `traffic light empty wet street night morning` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.8–14.2` | "a street sweeper hisses slowly around the corner." | Municipal street sweeper or wet pavement glistening under amber headlights in predawn haze. | `street sweeper wet road early morning lights` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `14.2–17.5` | "Bakery ovens hum behind fogged glass." | Warm golden glow radiating through a steamed-up bakery window onto a dark sidewalk. | `warm bakery window fogged glass early morning` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `17.5–20.8` | "Steel shutters roll up one by one," | Shopkeeper's silhouette opening a metal storefront shutter into the blue predawn air. | `opening metal shop shutter early morning street` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 07 | `20.8–24.5` | "and the first commuter train sighs across an iron bridge." | Glowing early-morning train gliding steadily across a steel bridge against a deep indigo sky. | `commuter train crossing bridge dawn blue hour` | Scale `108% → 102%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 08 | `24.5–28.0` | "By eight o'clock, a million people will step outside" | Soft-focus daylight rush of footsteps and coats crossing a sunlit downtown crosswalk. | `morning commuters crossing city street sunlight` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `28.0–31.2` | "assuming the city simply woke up ready." | Clean wide shot of sunlit cafés and freshly swept sidewalks bustling with morning calm. | `clean city sidewalk morning cafe sunlight` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `31.2–34.5` | "They will never meet the early shift—" | Respectful medium shot of an early-morning baker or barista working calmly in warm interior light. *(Skin-safe check)* | `baker barista working early morning warm light` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `34.5–37.2` | "the hands that swept the avenues," | Low-angle shot of a broom or clean wet cobblestones glistening in soft dawn light. | `sweeping empty street dawn morning light` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `37.2–40.0` | "brewed the first pot," | Close-up of dark fresh coffee pouring into a glass carafe in a quiet, dimly lit diner or café. | `pouring fresh coffee pot quiet morning cafe` | Scale `182% → 188%` (push-in), `0.2s` cross-dissolve |
| 13 | `40.0–43.0` | "and turned the streetlights off so morning could begin." | Wide horizon shot of a city skyline as amber streetlamps soften against the first pale gold of sunrise. | `city skyline sunrise streetlamps dawn calm` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 14 | `43.0–46.0` | *(Outro silence / BGM swell)* | Deep predawn navy backdrop with feathered amber aura and native blurry-reveal typography. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.5s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 65%`) behind karaoke subtitles to maintain clean contrast across both predawn shadows and bright sunlit Shots 08–09.
- **Skin-Safe Verification (`see-frame`)**: Mandatory check on Shot 10 (early-shift baker/barista) to verify neutral skin tones and zero waxy lamp highlights (`Highlights -32`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shot 01 (empty streetlamps), Shot 05 (fogged bakery window), and Shot 13 (skyline streetlamps).
- **Outro Amber Aura (`43.0–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, quiet awe, intimate documentary warmth.
- **BGM**: Atmospheric ambient piano + warm slow-rising string pad (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` under narration; graceful swell to `-10 dB` at `42.5s`; fade to `-48 dB` at `45.8s`).
- **SFX (`-20 dB`)**:
  - `7.2s` — Soft air whoosh synced with blur pulse
  - `17.6s` — Faint, muffled metallic roll-up shutter sound (low-passed, tactile)
  - `21.2s` — Distant, soft train-on-rails sigh (2s tail)
  - `37.4s` — Subtle soft coffee-pour trickle blending into the final warm swell
