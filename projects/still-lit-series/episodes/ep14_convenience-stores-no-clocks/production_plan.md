# Production Plan — Episode 14: Why Convenience Stores Never Have Clocks

## 1. Visual & Color Direction
- **Pillar Palette**: Hidden City — crisp cool-white/mint fluorescent store interiors glowing like a lantern against deep navy midnight asphalt, warm amber coffee-warmer accents.
- **Mood**: Nocturnal, cinematic, quietly hypnotic — evoking the strange sanctuary of a 2 AM corner store.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (prevents green/yellow fluorescent cast from tainting skin on clerks or shoppers)
  - `Contrast: +6`
  - `Highlights: -34` (essential for taming overhead fluorescent tubes and backlit drink coolers)
  - `Whites: -14`, `Shadows: -5`, `Saturation: 89`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.26`) ONLY on exterior neon/storefront signs, backlit refrigerator shelves, ceiling tubes (no faces in frame), and native titles — **never** globally over shoppers or cashiers.

---

## 2. Beat-Synced Shotlist (13 Shots — 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.0 | "Walk into any late-night convenience store at two in the morning and try to find a clock on the wall." | Exterior wide shot of a brightly lit 24-hour convenience store glowing on a dark empty rain-slicked corner. | `convenience store night glowing street neon` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.0–7.4 | "You won't find one above the register." | Quiet interior view of an empty checkout counter, scanner light, and neat shelves behind the register. | `convenience store counter night interior` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 7.4–10.6 | "You won't find one by the humming drink coolers." | Symmetrical tracking view down a row of brightly backlit glass beverage refrigerators. | `convenience store drink fridge aisle night` | Scale `182% → 190%` push-in; clean cut. |
| 04 | 10.6–14.8 | "Even the windows are half-covered in posters, hiding how dark the street has grown outside." | Inside-looking-out shot of glass storefront partially covered in colorful promo decals, dark street barely visible beyond. | `convenience store window night inside view` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `10.6s`. |
| 05 | 14.8–17.2 | "It isn't an accident." | Crisp overhead symmetrical shot of glowing fluorescent light strips running down an empty aisle ceiling. | `fluorescent lights ceiling store aisle` | Scale `194% → 200%` tight push; clean cut. |
| 06 | 17.2–21.4 | "Retail planners learned that the moment you see the hour, you hurry back to tomorrow." | Fast-paced urban crosswalk at night with commuters glancing at phones and rushing past blurred headlights. | `people walking fast city night crosswalk` | Scale `180% → 188%` push-in; `0.2s` cross-dissolve. |
| 07 | 21.4–26.4 | "Without time on the wall, fluorescent aisles feel like a bright little island where midnight never quite arrives." | Wide cinematic shot of a lone shopper standing unhurriedly in a luminous convenience store aisle. | `person shopping alone convenience store night` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse at `21.4s`; per-layer `Highlights -24` for skin safety. |
| 08 | 26.4–30.2 | "So you wander one row further, linger over warm cans of coffee..." | Close-up of a hand reaching into a warm amber-lit beverage case and lifting a canned coffee. | `hand grabbing drink convenience store fridge` | Scale `182% → 190%` push-in; `0.2s` cross-dissolve. |
| 09 | 30.2–33.6 | "...and breathe inside the hum." | Soft side profile of a late-night shopper pausing calmly near the glowing aisles, unhurried (check neutral skin tone). | `person night convenience store reflection calm` | Scale `190% → 182%` pull-out; per-layer `Highlights -22`. |
| 10 | 33.6–37.2 | "Cities rush you everywhere else." | Long-exposure streaks of red and white taillights streaming past a dark city avenue. | `city traffic light trails night street` | Scale `182% → 190%` push-in; `ADJ_Blur_Transitions` pulse at `33.6s`. |
| 11 | 37.2–41.6 | "Only the corner store quietly takes the clock away." | Slow pull-back through automatic glass doors looking back at the glowing corner store shining warmly in the night. | `convenience store exterior night quiet street` | Scale `109% → 102%` slow pull-out; `0.3s` cross-dissolve into outro. |
| 12 | 41.6–46.0 | *[Outro End-Card — BGM swell]* | Deep midnight backdrop with soft amber aura behind native Georgia end-card typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `45.5–46.0s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`54 px`) + `Georgia-Italic` tag (`EP. 14 · HIDDEN CITY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 68%`) — bumped slightly to `68%` because fluorescent aisles and backlit coolers are high-luminance backgrounds.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) ONLY to Shots 01 (storefront sign), 03 (drink coolers), 05 (ceiling tubes), 10 (taillights), and 11 (exterior store glow). Never apply to Shots 07, 08, or 09.
- **Outro Amber Aura (`41.4s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind `"Why Convenience Stores Never Have Clocks"` and `"At 2 AM, fluorescent light suspends the clock."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `8.5s` (Shot 03 bright cooler + subtitle legibility), `31.8s` (Shot 09 skin tone under fluorescent light), `43.8s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep14`)**: `0 dB` (cool, nocturnal, slightly hushed).
- **BGM (`BGM_LateNight_LoFi_SynthPad`)**: Warm analog synth pad with subtle lo-fi electric piano notes. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `41.5s`, fade to `-48 dB` (`44.8–46.0s`).
- **SFX (`-20 dB`)**:
  - `0.4s`: Classic two-tone convenience store door chime (`SFX_Store_Chime_Soft`).
  - `7.6s`: Barely audible refrigerator compressor hum (`SFX_Cooler_Hum_Bed`, `7.6–10.6s`).
  - `21.4s`: Soft airy whoosh (`SFX_Soft_Whoosh`).
  - `33.6s`: Distant passing night car whoosh (`SFX_Distant_Traffic_Pass`).
