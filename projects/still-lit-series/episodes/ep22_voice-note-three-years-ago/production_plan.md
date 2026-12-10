# Episode 22 — Production Plan: The Voice Note Saved From Three Years Ago

## 1. Visual & Color Direction
- **Palette**: Warm tungsten amber (`#F2B86B`), deep midnight navy (`#0A0F1A`), soft rain-washed window light, tactile kitchen wood and ceramic surfaces.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; let practical lamps carry warmth without tinting skin orange)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (gentle roll-off on kettle steam, phone screen, and hands)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 46`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or hands. Restrict optical halation glow strictly to practical kitchen bulbs, rain-streaked window lamps, and title/subtitle layers.
- **Mood**: Tender, hushed, nostalgic, unhurried.

---

## 2. Beat-Synced Shotlist (13 Shots | 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.2 | "There is an audio file on your phone you haven’t played in months, yet you would never delete." | Close-up of a person holding a phone in a dim bedroom, soft light on thumb pausing over screen | `holding smartphone dark bedroom close up hands` | Scale `184% → 191%` slow push-in; Intro Blurry-Reveal Title `0.4s–3.4s` |
| 2 | 4.2–6.8 | "Forty-two seconds long." | Minimalist macro visual of a warm glowing audio waveform or phone screen reflection on glass | `audio waveform dark minimalist glow` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 3 | 6.8–10.8 | "Recorded from a kitchen with a kettle humming in the background." | Warm evening kitchen, steam rising slowly from a stovetop kettle under a single pendant light | `kettle steam warm kitchen evening lamp` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (Optical Glow on pendant lamp) |
| 4 | 10.8–14.5 | "Nothing historic is inside it—just a grocery list, a half-told joke," | Handwritten grocery list on a kitchen counter beside a pen and ceramic mug in warm light | `handwritten note kitchen table mug warm light` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 5 | 14.5–18.0 | "a distracted 'call me when you land.'" | Raindrops sliding down an airplane or car window at night, amber runway/streetlights blurred outside | `night rain window amber lights bokeh travel` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `183% → 190%` push-in |
| 6 | 18.0–22.0 | "You don’t press play every day," | Phone resting face-up on a dark linen blanket beside a warm bedside lamp | `phone on bed dark room warm bedside lamp` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 7 | 22.0–26.4 | "because hearing it too often feels like spending something that can’t be refilled." | Close-up of fingers resting gently near an old ceramic cup or glass of water catching warm side light | `hands holding warm mug dim room slow motion` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in (skin-safe, no glow) |
| 8 | 26.4–30.2 | "So you keep it starred in the dark of your storage." | Silhouette of a phone screen dimming gently in a dark room as night settles | `smartphone screen fading dark room night` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `104% → 109%` push-in |
| 9 | 30.2–34.2 | "Just knowing the waveform is still there—" | Soft out-of-focus amber bokeh through a rain-speckled window at night | `amber night rain window bokeh cinematic` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow target) |
| 10 | 34.2–38.6 | "that a voice you loved is still one tap away from filling a quiet room—" | Empty cozy living room at dusk, one warm floor lamp illuminating an armchair | `empty living room armchair warm floor lamp night` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 11 | 38.6–41.2 | "is enough to keep the night" | Slow tilt toward a warm lit hallway doorway from a dark room | `warm light doorway dark hallway night` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (Optical Glow target) |
| 12 | 41.2–43.0 | "from closing in." | Gentle close-up of a warm bedside lamp glowing steadily in the quiet dark | `warm bedside lamp dark bedroom cozy night` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `186% → 192%` push-in |
| 13 | 43.0–46.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`97% → 101%`), `#F5C77A` hairline accent divider.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid with elliptical mask (`feather: 220`, `Opacity: 65%`) behind the karaoke subtitle zone.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + subtle text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.26`) ONLY on Shot 3 (kitchen pendant), Shot 9 (rain window bokeh), Shot 11 (warm doorway), and Shot 12 (bedside lamp). Zero glow on Shot 1 or Shot 7 (hands/skin).
- **Outro Amber Aura (`43.0s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Intimate solo cello & soft upright piano (warm, unhurried, ~64 BPM).
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–42.5s`: Hold `-15 dB`
  - `42.5s–44.8s`: Swell `-15 dB → -10 dB`
  - `44.8s–46.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `6.8s`: Very faint kettle hum / kitchen room tone tucked under Shot 3
  - `14.5s`: Soft air whoosh on blur transition into *"a distracted 'call me when you land.'"*
  - `26.4s`: Subtle low whoosh on transition into *"So you keep it starred..."*
  - `41.2s`: Gentle breathy transition whoosh into final lamp & outro
