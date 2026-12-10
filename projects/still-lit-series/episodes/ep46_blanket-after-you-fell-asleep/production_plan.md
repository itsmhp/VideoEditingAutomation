# Episode 46 — Production Plan: The Blanket Draped After You Fell Asleep

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `46.0s`
- **Pillar**: `Memory` (Quiet Love & Memory)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Warm living-room amber lamp (`#E5A254`), soft deep-night slate shadows (`#10151F`), muted wool/linen earth tones.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (keep skin soft and natural under low tungsten; never push orange globally)
  - `Contrast`: `+4` (softer roll-off for intimate nighttime texture)
  - `Highlights`: `-30` (protect lamp shades and soft cheek highlights)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over sleeping faces or hands. Apply Optical Halation Glow (`Threshold 85`, `Radius 74`, `Intensity 0.27`) **only** to the isolated table lamp / dimmed hallway lamp shots (Shots 04, 08) and native title/subtitle layers.
- **Mood**: Hushed, tender, deeply comforting—like a house breathing softly at 3:00 AM.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "You remember falling asleep on the sofa in just a t-shirt," | Soft medium shot of a person dozing peacefully on a living room couch in dim evening light. *(Skin-safe check)* | `person sleeping on couch dim living room night` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.2` | "the late movie still murmuring in the corner." | Subtle blue-grey flicker of a distant TV glow across a quiet living room wall and coffee table. | `living room night dark tv glow quiet` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.2–10.8` | "You remember waking up at three in the morning—the screen dark," | Quiet detail of a bedside or mantel clock / dark living room window with faint moonlight outside. | `quiet living room window night moonlight curtains` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.8–14.2` | "the hallway light dimmed," | Warm, softly glowing hallway lamp seen through a half-open living room doorway. | `dim warm hallway lamp doorway night home` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `14.2–18.0` | "and a heavy knit blanket tucked neatly up to your shoulder." | Close-up tactile texture of a cozy chunky-knit wool blanket draped softly over a sleeping shoulder. *(Skin-safe check)* | `cozy knit wool blanket tucked sleeping warm light` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `18.0–21.5` | "You never heard the footsteps cross the rug." | Low-angle slow shot of an empty patterned living-room rug in warm dim shadows. | `living room rug warm dim night shadows` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `21.5–25.5` | "You never heard the soft rustle of fabric unfolding in the dark," | Gentle slow-motion close-up of hands carefully lifting and draping a soft woven throw blanket. | `hands folding draping cozy blanket warm light` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 08 | `25.5–29.5` | "or the gentle click of the lamp switching off so it wouldn't wake you." | Hand gently reaching for a vintage table lamp pull-chain or switch in warm night light. | `hand turning off warm table lamp night` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `29.5–33.5` | "We spend so much of life looking for love that announces itself." | Soft out-of-focus city night lights seen through a quiet home window, distant and busy. | `city lights through quiet apartment window night` | Scale `188% → 180%` (pull-out), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 10 | `33.5–37.0` | "Yet the gentlest kind happens completely off-camera—" | Serene silhouette of a quiet living room sofa with a folded blanket resting over its arm in soft amber glow. | `cozy sofa folded blanket warm lamp night` | Scale `180% → 188%` (push-in), `0.2s` cross-dissolve |
| 11 | `37.0–40.0` | "while your eyes are closed," | Intimate close-up of peaceful closed eyes resting against a soft cushion in low warm light. *(Skin-safe check)* | `person sleeping peacefully soft pillow warm dim` | Scale `188% → 182%` (gentle pull-out), `0.2s` cross-dissolve |
| 12 | `40.0–43.0` | "asking for neither witness nor thank-you." | Wide calm shot of a single warm amber lamp still glowing softly in an otherwise sleeping house. | `single warm lamp dark living room night` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `43.0–46.0` | *(Outro silence / BGM swell)* | Deep midnight-umber backdrop with feathered amber aura and native blurry-reveal end-card. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.5s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 62%`) behind lower-third karaoke captions.
- **Skin-Safe Verification (`see-frame`)**: Mandatory check on Shots 01, 05, and 11 to guarantee warm, natural skin tones without amber highlight clipping (`Highlights -30`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shot 04 (hallway lamp), Shot 08 (table lamp), and Shot 12 (lone living-room lamp).
- **Outro Amber Aura (`43.0–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, hushed, intimate, slow nocturnal cadence.
- **BGM**: Delicate solo felt piano lullaby with warm cello harmonic (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `42.5s`; fade to `-48 dB` at `45.8s`).
- **SFX (`-20 dB`)**:
  - `7.2s` — Very soft air whoosh on blur pulse
  - `22.0s` — Subtle soft fabric rustle (blanket unfolding)
  - `26.2s` — Delicate brass lamp switch click
  - `33.5s` — Warm breath-like swell into final reflection
