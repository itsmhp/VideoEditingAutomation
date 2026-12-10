# Production Plan — Episode 16: The Last Piece Nobody Takes

## 1. Visual & Color Direction
- **Pillar Palette**: Quiet Love & Memory — warm tungsten dining-room pendant light, ceramic plates, soft linen tablecloths, transitioning in the final third to cooler solitary apartment evening light before returning to a gentle amber close.
- **Mood**: Warm, nostalgic, quietly aching — grounded in real ceramic, cutlery, and hands around a table.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (prevents warm dining-table pendant bulbs from turning hands and faces yellow/waxy)
  - `Contrast: +5`
  - `Highlights: -32` (preserves detail on white ceramic plates and warm dining highlights)
  - `Whites: -13`, `Shadows: -5`, `Saturation: 90`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 74, Intensity 0.27`) ONLY on practical dining-room pendant lamp, distant candle/kitchen light, and native titles — **never** globally over family faces or hands.

---

## 2. Beat-Synced Shotlist (12 Shots — 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "At the end of almost every family dinner, one last piece of fruit or cake sits alone on the serving plate." | Overhead slow push-in on a ceramic serving plate with a single remaining slice of cake surrounded by half-empty tea cups. | `single slice cake plate dinner table warm` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.2–7.2 | "Everyone is full, or says they are." | Warm medium shot of family members leaning back comfortably around a cluttered wooden dining table after dinner (check skin tones). | `family talking dinner table warm evening` | Scale `188% → 180%` pull-out; per-layer `Highlights -22`; `0.2s` cross-dissolve. |
| 03 | 7.2–10.8 | "Your sister cuts it in half." | Close-up of a hand carefully slicing a small piece of dessert neatly in half with a silver dessert fork. | `cutting small piece cake fork closeup` | Scale `182% → 190%` push-in; clean cut. |
| 04 | 10.8–15.2 | "Your father cuts the half in half again, until only a shy sliver remains beside a stray fork." | Macro shot of a tiny leftover sliver resting on white porcelain beside a gleaming silver fork in soft tungsten light. | `leftover cake crumbs plate fork dinner` | Scale `192% → 200%` slow push; `0.2s` cross-dissolve. |
| 05 | 15.2–18.4 | "People joke that it's awkward politeness." | Soft candid laughter around a warm dining table, hands gesturing gently over tea glasses. | `people laughing warm dinner table hands` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `15.2s`. |
| 06 | 18.4–22.8 | "Really, it's the oldest kindness at a shared table — nobody wanting to be the one who closes the night..." | Wide atmospheric shot of a warmly lit dining room table seen through a doorway, pendant lamp glowing softly overhead. | `warm dining room pendant lamp night home` | Scale `180% → 188%` push-in; `0.25s` cross-dissolve. |
| 07 | 22.8–27.4 | "...everyone quietly saving a little sweetness for whoever might still be hungry." | Close-up of a warm hand gently covering a small plate of sliced fruit or pastries on a wooden kitchen counter. | `sliced fruit plate kitchen table warm light` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 08 | 27.4–32.2 | "Years later, you eat alone in a quiet apartment..." | Cooler, quieter wide shot of a single person seated at a small apartment table by a dark evening window with one plate and one glass. | `person eating dinner alone quiet apartment night` | Scale `182% → 189%` slow push; `ADJ_Blur_Transitions` pulse at `27.4s`; per-layer `Highlights -20`. |
| 09 | 32.2–36.2 | "...and finish the whole plate without thinking." | Overhead close-up of an empty ceramic plate and fork placed neatly down on a quiet wooden table. | `empty dinner plate fork table quiet` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 10 | 36.2–39.8 | "And suddenly you miss the tiny piece left behind." | Soft shallow-focus shot of an empty chair pulled slightly back from a warm dining table, golden light lingering on wood grain. | `empty dining chair warm light table nostalgic` | Scale `182% → 190%` slow push; `0.25s` cross-dissolve. |
| 11 | 39.8–41.5 | *[Emotional pause beat]* | Warm tungsten dining-room pendant bulb glowing softly against dusk shadows. | `warm pendant light bulb dining room night` | Scale `108% → 102%` slow drift; `0.35s` cross-dissolve to outro. |
| 12 | 41.5–45.5 | *[Outro End-Card — BGM swell]* | Deep warm charcoal backdrop with amber aura behind native Georgia end-card typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `45.0–45.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`58 px`) + `Georgia-Italic` tag (`EP. 16 · QUIET LOVE & MEMORY`) + `#F5C77A` hairline rule. Animate `Gaussian Blur 28 → 0 → 22`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 225`, `Opacity: 66%`) so white ceramic plates (Shots 01, 04, 09) never wash out lower-third karaoke text.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 74, Intensity 0.27`) ONLY to Shots 06 (dining pendant lamp), 10 (sunlit wood glow), and 11 (pendant bulb). Never apply to Shots 02, 05, or 08 (faces).
- **Outro Amber Aura (`41.3s–45.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 24%`) behind `"The Last Piece Nobody Takes"` and `"Leaving a sliver means someone still belongs here."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `5.8s` (Shot 02 family skin tone under warm tungsten), `29.5s` (Shot 08 solitary diner skin tone + subtitle legibility), `43.2s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep16`)**: `0 dB` (warm, tender, unhurried storytelling tone).
- **BGM (`BGM_Nostalgic_Piano_Strings`)**: Intimate solo piano with a quiet sustained violin harmonic entering at `27.4s`. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `41.2s`, fade to `-48 dB` (`44.3–45.5s`).
- **SFX (`-20 dB`)**:
  - `7.6s`: Delicate silver fork-on-porcelain clink (`SFX_Fork_Plate_Soft`).
  - `15.2s`: Soft warm whoosh (`SFX_Soft_Whoosh`).
  - `27.4s`: Gentle low-pass transition into quiet apartment (`SFX_Quiet_Room_Whoosh`).
  - `33.0s`: Single quiet clink of fork set on empty plate (`SFX_Plate_Set_Quiet`).
