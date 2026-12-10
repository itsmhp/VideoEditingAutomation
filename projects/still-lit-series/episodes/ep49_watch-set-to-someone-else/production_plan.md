# Episode 49 — Production Plan: The Watch Still Set to Someone Else's Time

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `Memory` (Quiet Love & Memory)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Intimate twilight-to-night indigo (`#111926`) contrasted with warm brass/amber watch-dial highlights (`#E6AB5C`) and a brief, soft golden sunrise cutaway (`#F0C078`) representing the distant time zone.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral—preserve both cool evening rain and soft morning kitchen light naturally)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (control specular glints on watch crystal, stainless steel, and kettle steam)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces or hands. Apply Optical Halation Glow (`Threshold 85`, `Radius 74`, `Intensity 0.27`) **only** to Shot 07 (rain-streaked night window with amber streetlights) and Shot 12 (warm bedside lamp—no face), plus native title/subtitle layers.
- **Mood**: Wistful, tactile, tender—brass, leather, rain on glass, and soft morning steam across an ocean.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "Inside the top nightstand drawer, an old wristwatch has stopped ticking—" | Macro close-up of a vintage leather-strap analog wristwatch resting inside a dark wooden drawer in soft amber light. | `vintage analog wristwatch wooden table warm light` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.2` | "yet its hands still point to an hour seven time zones away." | Ultra-tight detail of motionless brass watch hands and worn glass crystal catching a soft glint. | `macro wristwatch dial hands close up` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.2–10.8` | "Or maybe it lives on your phone instead: a second city pinned beneath your own on the world clock," | Close-up of a hand holding a smartphone in dim bedroom light, soft glow illuminating fingers. *(Skin-safe check)* | `hand holding phone dark bedroom night light` | Scale `102% → 108%` (vertical push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.8–14.0` | "never quite deleted." | Quiet wide shot of a person sitting on the edge of a bed or armchair by a lamp at dusk. *(Skin-safe check)* | `person sitting quiet room evening lamp moody` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 05 | `14.0–17.2` | "Without even trying, you still do the quiet math." | Soft-focus shot of an airplane contrail or twilight clouds drifting across a deepening blue sky. | `twilight clouds blue hour sky calm` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `17.2–20.8` | "When rain hits your window at nine at night," | Raindrops sliding slowly down a dark apartment window with warm city streetlights blurred outside. | `raindrops apartment window night city lights` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `20.8–24.2` | "you know it is already sunrise on their street." | Soft golden dawn light spilling across an empty, peaceful tree-lined residential street. | `golden sunrise empty quiet city street` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 08 | `24.2–27.5` | "The kettle is probably boiling." | Warm morning kitchen close-up of white steam curling gently from a stovetop kettle in sunbeams. | `kettle steam morning sunlight kitchen` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `27.5–30.8` | "Their Tuesday has already begun." | Sunlit ceramic coffee mug resting on a wooden kitchen table beside an open window curtain. | `morning coffee cup sunlight wooden table curtains` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `30.8–34.5` | "Distance changes the calendar between two people, yet love keeps its own meridian—" | Back to night: wide moody shot of a quiet horizon where dusk meets city lights across water. | `city lights across dark water night calm` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `34.5–38.5` | "quietly carrying someone else's morning" | Gentle close-up of a hand resting a vintage wristwatch carefully back onto a wooden nightstand. | `hand placing wristwatch wooden table warm` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `38.5–42.0` | "in the dark of your pocket." | Calm detail of a warm bedside lamp glowing softly beside the resting watch in stillness. | `warm bedside lamp dark room night minimal` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `42.0–45.0` | *(Outro silence / BGM swell)* | Deep midnight indigo-umber backdrop with feathered amber aura and native blurry-reveal end-card. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.5s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 64%`) behind karaoke subtitles (especially helpful on sunlit sunrise Shots 07–09).
- **Skin-Safe Verification (`see-frame`)**: Check Shots 03 and 04 to ensure neutral, natural skin tones (`Highlights -30`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shot 06 (rainy window streetlights) and Shot 12 (bedside lamp).
- **Outro Amber Aura (`42.0–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, tender, unhurried, close-mic warmth.
- **BGM**: Sparse felt piano + melancholic solo violin harmonic (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `41.5s`; fade to `-48 dB` at `44.8s`).
- **SFX (`-20 dB`)**:
  - `0.5s` — Three faint, slow mechanical watch ticks fading out into silence
  - `17.2s` — Subtle soft rain on glass + blur-pulse whoosh
  - `24.5s` — Delicate distant kettle steam hiss (1.5s)
  - `30.8s` — Soft warm reverse-breath transition back to night
