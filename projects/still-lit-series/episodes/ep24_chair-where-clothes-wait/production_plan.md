# Episode 24 — Production Plan: The Chair Where Clothes Go to Wait

## 1. Visual & Color Direction
- **Palette**: Warm linen shadows (`#1D1A18`), muted wool grays, soft bedside tungsten amber (`#EBB971`), and late-dusk blue window light (`#394B63`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; preserve realistic fabric tones and skin warmth without orange wash)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (smooth highlight roll-off on linen bedding and bedside lampshade)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 46`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or hands. Apply optical halation glow ONLY to the bedside lamp, dusk window light, and title/subtitle layers.
- **Mood**: Wry, gentle, deeply relatable, late-night domestic quiet.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–3.8 | "Almost every bedroom has one chair that nobody actually sits in anymore." | Medium shot of a wooden bedroom chair in a dimly lit corner with clothes draped over the backrest | `bedroom chair clothes draped warm evening light` | Scale `184% → 190%` slow push-in; Intro Blurry-Reveal Title `0.4s–3.2s` |
| 2 | 3.8–7.8 | "Draped over its back is a sweater worn for three hours, jeans too clean for the hamper," | Close-up texture of a knitted wool sweater and denim resting over a wooden chair edge | `knit sweater denim folded wooden chair close up` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 3 | 7.8–11.2 | "a jacket you aren’t quite done with." | Hand gently laying a coat over the back of a chair as dusk light fades through a bedroom window | `hanging jacket on chair evening bedroom` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (skin-safe, no glow) |
| 4 | 11.2–14.2 | "We joke that it’s laziness." | Slow tilt across an unmade bed and quiet bedroom floor in soft evening light | `cozy messy bedroom evening soft light` | Hard cut; Scale `188% → 182%` pull-out |
| 5 | 14.2–18.0 | "Really, it’s a holding room for unfinished decisions." | Still composition of an open closet door halfway ajar, neat hangers catching dim hallway light | `open wooden closet hangers moody lighting` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `183% → 189%` push-in |
| 6 | 18.0–22.2 | "Putting something away means closing a chapter on the day—" | Hands slowly folding a clean shirt on a bed in warm natural light | `hands folding clothes neatly bedroom warm light` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (exposure `-0.2 EV`, no glow) |
| 7 | 22.2–25.6 | "washing it, folding it, starting over." | Laundry basket in a quiet hallway beside soft window shadows | `laundry basket minimal bedroom shadows` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in |
| 8 | 25.6–29.6 | "Leaving it on the chair is a small compromise with fatigue." | Person sitting on the edge of a bed at night, unlacing shoes slowly after a long day | `tired person sitting edge of bed night shoes` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `184% → 190%` push-in (skin-safe, no glow) |
| 9 | 29.6–32.2 | "It’s not a mess." | Warm close-up of a bedside lamp glowing against a textured bedroom wall | `warm bedside lamp wall glow night bedroom` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow target) |
| 10 | 32.2–36.2 | "It’s a soft monument to the days you came home with just enough energy" | Quiet hallway entryway at night, keys set down on a small wooden tray | `keys on wooden tray entryway night warm light` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 11 | 36.2–39.4 | "to step out of your armor," | Coat resting peacefully over the chair in silhouette against a softly lit bedroom wall | `coat over chair silhouette warm bedroom light` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in |
| 12 | 39.4–42.0 | "and let tomorrow handle the rest." | Bedroom window at dusk/night, sheer curtain moving barely in the cool air, warm lamp reflection on glass | `bedroom window night sheer curtain warm light` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out (Optical Glow target) |
| 13 | 42.0–45.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline divider.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 62%`) behind karaoke text.
- **Karaoke Subtitles**: White `#F5F3EE`, `#F5C77A` gold highlight on emphasis words, soft `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY on Shot 9 (bedside lamp) and Shot 12 (window lamp reflection). Never on Shot 3, Shot 6, or Shot 8.
- **Outro Amber Aura (`42.0s–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Gentle acoustic guitar fingerpicking with warm muted piano chords (~70 BPM, cozy domestic warmth).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.5s`: Hold `-15 dB`
  - `41.5s–43.8s`: Swell `-15 dB → -10 dB`
  - `43.8s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `7.8s`: Faint soft fabric rustle under coat draping shot
  - `14.2s`: Soft air whoosh on blur transition into *"Really, it’s a holding room..."*
  - `25.6s`: Gentle low whoosh on transition into *"Leaving it on the chair..."*
  - `39.4s`: Soft breathy whoosh into dusk window & outro
