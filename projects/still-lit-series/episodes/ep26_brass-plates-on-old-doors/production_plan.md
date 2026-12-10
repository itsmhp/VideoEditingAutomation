# Episode 26 — Production Plan: Why Old Doors Have Brass Plates at the Bottom

## 1. Visual & Color Direction
- **Palette**: Twilight steel-blue stonework (`#1E2B3A`), aged burnished brass (`#D9A44B`), rich dark walnut timber (`#231A14`), wet cobblestone reflections.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global grade; let weathered brass catch natural warm reflections against cool stone without shifting skin tones)
  - `Contrast`: `+6`
  - `Highlights`: `-30` (preserve metallic texture on polished brass and wet pavement without clipping)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 45`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or pedestrians. Apply optical halation glow ONLY to vintage entryway lanterns, streetlamps, and title/subtitle layers.
- **Mood**: Tactile, architectural, quietly reverent of old urban craftsmanship.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Look down at the bottom of an old wooden doorway—that strip of scratched brass isn’t decoration." | Low-angle slow push-in on a heavy historic wooden door with a weathered brass plate at the bottom | `old wooden door brass hardware architecture close up` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.2s` |
| 2 | 4.0–6.8 | "Architects call it a kick plate." | Macro detail of scratched antique brass metal surface catching warm streetlamp light | `scratched antique brass metal texture close up` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out |
| 3 | 6.8–11.4 | "A century ago, people walked through these doors with arms full of groceries, mailbags, and winter coats," | Pedestrians in wool coats walking past classic brick and stone storefronts at dusk | `people winter coats historic city street dusk` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in (skin-safe, no glow) |
| 4 | 11.4–15.4 | "nudging the wood open with the toe of a muddy boot." | Low shot of leather boots stepping across worn stone steps toward a heavy wooden doorway | `leather boots walking old stone steps rain` | Hard cut; Scale `188% → 182%` pull-out |
| 5 | 15.4–19.6 | "Without that metal shield, the timber would have splintered in a single decade." | Close-up of deeply weathered, cracked old oak wood grain on a vintage city building | `weathered old oak wood grain door texture` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in |
| 6 | 19.6–23.8 | "Instead, the brass took every scuff" | Hand pushing open a heavy historic wooden door with brass handle and fittings | `hand opening heavy vintage wooden door brass` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out (skin-safe, no glow) |
| 7 | 23.8–27.8 | "and turned it into a dull golden polish." | Warm golden reflection gliding across antique brushed brass under a soft entryway lantern | `antique brass door handle warm lantern light` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in |
| 8 | 27.8–32.0 | "The oldest buildings in a city survive the same way people do—" | Wide twilight tilt up a historic stone facade with glowing warm arched windows | `historic stone building facade twilight warm windows` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out (Optical Glow on windows) |
| 9 | 32.0–35.6 | "by putting something durable" | Close-up of a warm brass wall lantern mounted beside an old stone archway at dusk | `vintage brass wall lantern stone building night` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in (Optical Glow target) |
| 10 | 35.6–38.6 | "right where the world" | Quiet wet cobblestone city street at dusk with golden reflections stretching from shop doors | `wet cobblestone street evening warm reflections` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (Optical Glow target) |
| 11 | 38.6–41.0 | "hits hardest." | Symmetrical still frame of an old dark wooden doorway softly lit from above by a single amber lamp | `historic wooden doorway warm lamp night` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in (Optical Glow target) |
| 12 | 41.0–44.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` accent rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke text.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 8 (arched windows), Shot 9 (wall lantern), Shot 10 (cobblestone reflections), and Shot 11 (doorway lamp). Never on Shot 3 or Shot 6.
- **Outro Amber Aura (`41.0s–44.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Warm neo-classical strings and muted upright bass with subtle brushed percussion (~72 BPM, timeless architectural poise).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–40.5s`: Hold `-15 dB`
  - `40.5s–42.8s`: Swell `-15 dB → -10 dB`
  - `42.8s–44.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `6.8s`: Soft air whoosh on blur transition into *"A century ago..."*
  - `19.6s`: Subtle heavy wooden door creak / latch click tucked softly under Shot 6
  - `23.8s`: Gentle warm whoosh on blur transition into *"and turned it into a dull golden polish."*
  - `38.6s`: Low breathy whoosh into final doorway & outro
