# Production Plan — Ep 51: Why We Keep Boxes for Electronics We Already Own

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `Psychology`

---

## 1. Visual & Color Direction

- **Palette**: Crisp moody minimalism — matte white/charcoal packaging, cool shadow blues in closet recesses, warm tungsten desk lamp (`3200K`) cutting across wood shelves and worn phone screens.
- **Mood**: Quietly forensic, intimate, slightly nostalgic — like examining small domestic artifacts in late afternoon light.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; never push global yellow/orange)
  - `Contrast`: `5`
  - `Highlights`: `-30` (preserves matte white box texture and skin highlights without clipping)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: NEVER apply global `Glow` (`ADBE Glo2`) on `ADJ_Film_Grade` over hands or faces. Restrict optical halation (`Threshold 85`, `Radius 72`, `Intensity 0.26`) strictly to practical desk lamps, closet bulbs, and title/subtitle layers.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–3.8 | Open the top shelf of almost any closet, and you will find a graveyard of immaculate cardboard. | Slow tilt-up toward stacked minimalist white/black tech boxes on a high closet shelf, soft dust motes in a sliver of warm hall light. | `closet shelf cardboard boxes stack indoor` | Scale `182% → 190%` slow push-in; `motionBlur: true`; intro blurry-reveal title over `0.4–3.6s` |
| 02 | 3.8–6.6 | The phone you bought three years ago. | Close-up of a slightly scuffed smartphone resting on a wooden desk beside its pristine original box. | `old smartphone on desk moody lighting` | `0.2s` cross-dissolve; Scale `108% → 102%` slow pull-out |
| 03 | 6.6–9.8 | The headphones whose warranty expired last winter. | Macro shot of worn earcup leather on headphones sitting near a warm desk lamp. | `headphones on wooden desk warm lamp` | `0.2s` cross-dissolve; Scale `184% → 192%` push-in |
| 04 | 9.8–13.4 | Even the tiny molded tray that once held a charging cable. | Top-down close-up of fingers lifting an empty white molded packaging insert from a small box. | `unboxing empty white box hands closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` gentle push-in |
| 05 | 13.4–17.0 | We tell ourselves it is for resale, or moving day. | Wide moody shot of neatly taped moving boxes in a quiet apartment corner at dusk. | `moving boxes apartment dusk window light` | `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) at `13.4s`; Scale `188% → 181%` pull-out |
| 06 | 17.0–20.4 | But look closer at the smooth matte lid, the clean corners, | Extreme macro glide along the crisp 90-degree edge of a matte white box under soft directional light. | `minimalist white box closeup macro shadow` | `0.2s` cross-dissolve; slow horizontal drift + Scale `104% → 109%` |
| 07 | 20.4–23.6 | the faint scent of factory glue. | Hands slowly sliding a tight-fitting box lid upward, air resistance visible in the slow lift. | `hands opening minimalist packaging slow motion` | `0.2s` cross-dissolve; Scale `185% → 191%` push-in |
| 08 | 23.6–27.2 | An empty box is a fossil of the exact afternoon | Golden late-afternoon sunbeams cutting across a quiet bedroom desk, dust suspended in air. | `afternoon sunlight window shadow bedroom desk` | `ADJ_Blur_Transitions` pulse at `23.6s`; Scale `190% → 183%` pull-out |
| 09 | 27.2–30.8 | something was still new, unscratched, full of promise. | Clean reflection on a brand-new dark glass screen catching warm window light, untouched. | `glass reflection warm sunlight minimal closeup` | `0.2s` cross-dissolve; Scale `102% → 108%` push-in |
| 10 | 30.8–34.2 | We do not keep the cardboard for the object. | Person standing by an open closet, hand resting briefly on a stacked box before stepping back (back/side profile, soft exposure). | `person organizing closet shelf soft light` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (skin-safe exposure check) |
| 11 | 34.2–37.8 | We keep it for the version of us | Quiet silhouette of someone sitting at a desk by a single warm amber lamp at twilight. | `person sitting desk warm lamp twilight window` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 12 | 37.8–40.6 | who believed it would stay unbroken. | Close-up of closet door gently closing, narrowing the strip of warm light across the stacked boxes to darkness. | `closing closet door dim light shadow` | `0.2s` cross-dissolve; Scale `103% → 109%` push-in |
| 13 | 40.6–44.0 | *(Outro End-Card)* | Deep charcoal-black fade with soft amber elliptical aura and native serif end-card. | `dark minimal texture subtle warm glow` (or AE solid + amber aura) | `ADJ_Blur_Transitions` pulse at `40.6s`; hold & gentle fade out at `43.6s` |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.6s`)**: Native AE text (`Georgia` / `Georgia-Italic`), title `"Why We Keep Empty Boxes"`, animated `Gaussian Blur (28 → 0 → 24)`, `Opacity (0 → 100 → 0)`, slow `Scale (98% → 102%)`, soft text `Glow`, and a 2px gold accent rule (`#F5C77A`) wiping symmetrically from center.
- **Subtitle Scrim**: Full-comp solid (`1080×1920`, `#04060B`) behind the karaoke text layer with `create-mask` (`shape: "ellipse"`, `feather: 220`), `Opacity: 64%`. Never use a small blurred solid.
- **Karaoke Subtitles**: Clean centered lower-third safe zone, white `#F4F4F2` base, active emphasis words highlighted in `#F5C77A`, soft `Drop Shadow` + light `Glow` (`Threshold 85`, `Radius 40`, `Intensity 0.20`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY to Shot 03 (desk lamp filament), Shot 08 (window sunbeam), and Shot 11 (masked lamp highlight — excluding skin).
- **Chapter Transitions (`ADJ_Blur_Transitions`)**: Adjustment layer with `Gaussian Blur` (`0 → 26 → 0` over 12 frames, `Repeat Edge Pixels: true`) at `13.4s`, `23.6s`, and `40.6s`.
- **Outro Amber Aura (`40.6–44.0s`)**: Full-comp solid (`#F5A63B`) with elliptical mask (`feather: 280`), `Opacity: 22%`, fading in smoothly beneath the outro title and closing line.

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all 13 video layers.
- **Voiceover**: `0 dB`, intimate close-mic presence, light de-esser, warm low-mid body.
- **BGM**: Minimalist felt piano + subtle analog tape hiss (introspective, unhurried, ~68 BPM).
  - `0.0–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5–40.4s`: Hold `-15 dB` under narration
  - `40.4–42.8s`: Swell smoothly `-15 dB → -10 dB` for outro end-card
  - `42.8–44.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.2s`: Soft matte cardboard slide / air suction
  - `13.4s`: Subtle low-passed cloth whoosh on chapter blur pulse
  - `23.6s`: Soft warm room-tone swell + gentle air whoosh
  - `40.4s`: Quiet wooden closet latch click + soft low whoosh into outro
