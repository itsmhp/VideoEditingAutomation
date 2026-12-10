# Episode 25 — Production Plan: The Extra Bowl Set Without Asking

## 1. Visual & Color Direction
- **Palette**: Warm amber tungsten (`#F0B76A`), deep espresso wood (`#1A130F`), ceramic cream, gentle steam highlights, soft blue night window background.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; let natural tungsten lamps warm the kitchen without pushing hands or faces yellow)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (soft roll-off on ceramic glaze, rising steam, and stainless spoon)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 46`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or hands. Apply optical halation glow ONLY to kitchen pendant bulbs, stove pilot/flame glow, porch light, and title/subtitle layers.
- **Mood**: Intimate, nostalgic, deeply comforting, quiet family warmth.

---

## 2. Beat-Synced Shotlist (13 Shots | 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Watch the kitchen table when you walk in late—there’s already a bowl waiting beside the stove." | Warm evening shot of a single ceramic bowl waiting on a wooden table under a soft kitchen pendant lamp | `ceramic bowl wooden table warm kitchen night` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.3s` |
| 2 | 4.0–7.2 | "Not because you called ahead. Not because you said you were hungry." | Quiet front entryway at night as shoes are slipped off beside a warm lit hallway | `front door shoes entryway evening warm light` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 3 | 7.2–11.0 | "Some people don’t know how to say 'I missed you' out loud." | Soft-focus shot of an older parent's hands gently wiping a kitchen counter or setting a cup down (natural skin) | `older hands kitchen counter warm evening light` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (skin-safe, no glow) |
| 4 | 11.0–15.0 | "Their vocabulary is steam under an upside-down plate," | Close-up of warm steam curling gently from a covered dish on a dark stovetop | `steam rising hot soup bowl dark kitchen` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `184% → 190%` push-in |
| 5 | 15.0–18.8 | "a spoon tucked neatly beside a folded napkin," | Macro top-down shot of a spoon resting cleanly on a linen napkin next to a ceramic bowl | `spoon folded linen napkin ceramic bowl moody` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 6 | 18.8–22.6 | "a pot kept low on the back burner just in case." | Low blue-amber gas flame simmering under a heavy pot on a quiet evening stove | `simmering pot low flame gas stove night` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow on stove flame) |
| 7 | 22.6–26.0 | "When you’re young, you think it’s just dinner." | Warm nostalgic shot of steamy soup being ladled into a bowl at a family table | `ladling hot soup into bowl warm light` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out |
| 8 | 26.0–30.2 | "Years later, standing in your own quiet kitchen after a long shift," | Silhouette of a person standing alone by a sink or counter in a dimly lit modern apartment kitchen at night | `person standing alone dim kitchen night window` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (exposure `-0.2 EV`, no glow) |
| 9 | 30.2–34.4 | "you realize what that extra bowl really was—" | Close-up of a single warm kitchen pendant lamp glowing softly in a silent room | `warm kitchen pendant light night cozy` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in (Optical Glow target) |
| 10 | 34.4–38.6 | "a seat held open in someone else’s heart" | Empty wooden dining chair pulled slightly near a warmly lit table, soft amber shadows | `empty wooden dining chair warm lamp night` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 11 | 38.6–41.2 | "before you even reached" | Warm amber porch light glowing outside a front door in the evening blue hour | `warm porch light front door night dusk` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 12 | 41.2–43.0 | "the door." | Gentle push-in on a warm lit kitchen window seen from outside in the quiet dark | `warm lit kitchen window night exterior` | `0.2s` cross-dissolve; Scale `184% → 190%` push-in (Optical Glow target) |
| 13 | 43.0–46.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.3s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline divider.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke text.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.26`) ONLY on Shot 6 (stove flame), Shot 9 (kitchen pendant), Shot 11 (porch light), and Shot 12 (lit window). Never on Shot 3 or Shot 8.
- **Outro Amber Aura (`43.0s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Warm felt piano and soft string pad (tender, nostalgic, ~66 BPM).
  - `0.0s–1.4s`: Fade-in `-48 dB → -15 dB`
  - `1.4s–42.5s`: Hold `-15 dB`
  - `42.5s–44.8s`: Swell `-15 dB → -10 dB`
  - `44.8s–46.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `11.0s`: Soft air whoosh + faint simmer texture under Shot 4
  - `22.6s`: Gentle whoosh on blur transition into *"When you’re young..."*
  - `38.6s`: Soft warm whoosh into porch light / window outro sequence
