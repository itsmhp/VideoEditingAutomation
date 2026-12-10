# Production Plan — Episode 13: The Coat Too Big for Winter

## 1. Visual & Color Direction
- **Pillar Palette**: Quiet Love & Memory — frosted pale-blue morning light outside, warm tungsten kitchen lamp indoors, textured wool, brass zippers, soft woolen cuffs.
- **Mood**: Nostalgic, tender, tactile — contrasting cold winter air with warm domestic care.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (neutral base so cold outdoor snow/frost and warm indoor tungsten read honestly without yellowing faces)
  - `Contrast: +5`
  - `Highlights: -30` (protects snow reflections and cheek highlights on child/mother faces)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 90`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 74, Intensity 0.27`) ONLY on practical kitchen lamp, frost-lit windowpanes, and native titles — **never** on a global Adjustment Layer over human faces.

---

## 2. Beat-Synced Shotlist (13 Shots — 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "When you were eight, your mother bought your winter coat two sizes too big, and you hated how the sleeves swallowed your hands." | Close-up of a child in a heavy oversized wool coat standing by a frosty doorway, sleeves drooping past tiny fingers. | `child winter coat oversized snow morning` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title in top third. |
| 02 | 4.2–7.8 | "Every morning she folded the cuffs back twice, tucked your chin behind the zipper..." | Intimate close-up of a mother's hands gently folding back coat sleeves and pulling up a child's zipper. | `mother zipping child winter jacket hands` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 7.8–11.0 | "...and promised you'd grow into it by spring." | Soft shot of mother smiling lightly at a child in warm hallway light before opening the front door (check skin tones). | `mother child hallway winter morning warm` | Scale `180% → 188%` push-in; per-layer `Highlights -22`. |
| 04 | 11.0–14.8 | "You only saw the kids in neat jackets that actually fit their shoulders." | Wide overcast morning shot of children walking to school along a frost-dusted sidewalk in winter coats. | `children walking school winter morning sidewalk` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `11.0s`. |
| 05 | 14.8–18.6 | "You didn't see the quiet arithmetic she did by the kitchen lamp..." | Low-lit evening kitchen table: a woman's hands resting beside a paper notebook, pen, and folded receipts under a single warm lamp. | `person writing notebook kitchen table night lamp` | Scale `182% → 190%` push-in; `0.25s` cross-dissolve. |
| 06 | 18.6–22.4 | "...stretching one paycheck across two winters..." | Macro detail of a warm tungsten table lamp casting a quiet amber pool over handwritten numbers and a ceramic cup. | `warm table lamp notebook pen night closeup` | Scale `192% → 200%` tight push; clean cut. |
| 07 | 22.4–25.8 | "...hoping the wind wouldn't notice." | Bare winter branches swaying outside a fogged kitchen windowpane as snow drifts past a distant streetlamp. | `winter window snow falling night streetlamp` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 08 | 25.8–29.4 | "Years later, you still roll your sleeves when the air turns cold." | Close-up of adult hands calmly folding back the cuffs of a dark wool coat on a crisp autumn/winter morning. | `adult hands rolling wool coat sleeves closeup` | Scale `180% → 188%` push-in; `ADJ_Blur_Transitions` pulse at `25.8s`. |
| 09 | 29.4–33.0 | "And you finally realize that oversized wool wasn't clumsiness." | Slow tracking shot of an adult walking alone down a quiet tree-lined winter street, coat collar turned up. | `person walking winter street wool coat calm` | Scale `188% → 180%` pull-out; `0.2s` cross-dissolve. |
| 10 | 33.0–36.8 | "It was someone building a little extra room..." | Warm indoor shot of an empty coat hook by a wooden front door with a heavy wool coat hanging in golden late-afternoon light. | `wool coat hanging wooden hook warm light` | Scale `182% → 190%` push-in; `0.2s` cross-dissolve. |
| 11 | 36.8–40.4 | "...for the future you hadn't reached yet." | Gentle golden winter sunlight streaming across a frosted windowpane onto woven wool fabric. | `winter sunlight window frost warm indoor` | Scale `108% → 102%` slow pull-out; `0.25s` cross-dissolve. |
| 12 | 40.4–42.0 | *[Breath beat before end-card]* | Soft bokeh of warm porch light glowing against twilight blue winter air. | `warm porch light twilight winter bokeh` | Scale `184% → 190%` drift; `0.35s` cross-dissolve into outro. |
| 13 | 42.0–46.0 | *[Outro End-Card — BGM swell]* | Deep warm charcoal backdrop with amber aura behind native Georgia typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `45.5–46.0s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`58 px`) + `Georgia-Italic` tag (`EP. 13 · QUIET LOVE & MEMORY`) + `#F5C77A` accent line. Animate `Gaussian Blur 28 → 0 → 22`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 225`, `Opacity: 66%`) so `#F5C77A` karaoke highlights stay legible even over bright winter snow/daylight frames (Shots 01, 04, 11).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 74, Intensity 0.27`) ONLY to Shots 06 (table lamp), 07 (snowy streetlamp through glass), 11 (frosted window sun), and 12 (porch bokeh). Never apply over Shots 01, 02, 03, 05, or 09.
- **Outro Amber Aura (`41.8s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`) behind `"The Coat Too Big for Winter"` and `"Love measures twice so tomorrow stays warm."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `9.2s` (Shot 03 mother/child skin tone), `19.5s` (Shot 06 lamp + subtitle contrast), `43.8s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep13`)**: `0 dB` (intimate, gentle warmth; preserve natural breath pauses).
- **BGM (`BGM_Solo_Cello_And_FeltPiano`)**: Tender felt piano joined by a quiet low cello pad in the second half. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB` under narration, swell to `-10 dB` at `41.5s`, fade out `-48 dB` (`44.8–46.0s`).
- **SFX (`-20 dB`)**:
  - `6.0s`: Soft metallic coat zipper pull (`SFX_Zipper_Soft`).
  - `11.0s`: Light breathy whoosh into school-walk transition (`SFX_Soft_Whoosh`).
  - `22.6s`: Faint distant winter wind against window glass (`SFX_Window_Wind_Soft`).
  - `25.8s`: Subtle fabric rustle + soft whoosh into adult hands (`SFX_Wool_Whoosh`).
