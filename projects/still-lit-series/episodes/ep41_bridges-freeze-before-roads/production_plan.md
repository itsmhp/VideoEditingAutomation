# Episode 41 — Production Plan: Why Bridges Freeze Before Roads

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `44.0s`
- **Pillar**: `City` (Hidden City)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Predawn twilight steel-blue (`#1B2B3E`) contrasted with warm sodium-vapor bridge lamps (`#F2B35A`) and reflective yellow roadside signage.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral—preserve cold slate steel without pushing global orange)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (smooth roll-off on headlights and frost reflections)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) on adjustment layers or over faces. Apply Optical Halation Glow (`Threshold 85`, `Radius 72`, `Intensity 0.26`) **only** on practical bridge lamps, headlights in fog, and native title/subtitle layers.
- **Mood**: Crisp, architectural, quietly philosophical—cold iron and headlights gliding through mist.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.5` | "You have passed that yellow sign a hundred times—" | Low-angle car windshield view approaching a misty highway bridge with yellow reflective warning sign. | `highway bridge winter fog driving night` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title overlay |
| 02 | `3.5–7.0` | "*Bridge May Be Icy*—even when the asphalt right behind your tires is completely dry." | Tight tracking shot of dry dark asphalt road with white dashed lane lines moving smoothly under headlights. | `car headlights dark asphalt road night` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.0–10.5` | "It isn't because the air gets colder over water." | Wide aerial or bank view of a suspension bridge crossing dark, slow-moving winter river mist. | `bridge over river winter mist twilight` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.5–14.0` | "It is because a road has the earth beneath it." | Ground-level cutaway feel: asphalt road edge meeting dark soil, gravel shoulder, and frosted grass. | `asphalt road edge soil winter frost` | Scale `186% → 180%` (pull-out), `0.2s` cross-dissolve |
| 05 | `14.0–17.5` | "Soil and bedrock hold yesterday's warmth like a slow, buried furnace," | Subtle steam rising off dark earth/pavement in early morning cold, backlit by low amber streetlights. | `steam rising dark pavement cold morning` | Scale `102% → 108%` (vertical clip push-in), `0.2s` cross-dissolve |
| 06 | `17.5–20.5` | "insulating the pavement from below." | Close-up of wet/dark road texture with gentle tire mist and steady taillights receding. | `taillights road texture cold morning` | Scale `182% → 190%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `20.5–24.0` | "A bridge has nothing under it except moving air." | Dramatic low-angle shot looking straight up at the underside of a highway overpass / steel bridge deck. | `underneath bridge steel structure sky` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 08 | `24.0–28.0` | "Steel girders and thin concrete lose their heat from above and underneath at the exact same time—" | Geometric architectural detail of riveted steel beams, concrete piers, and frost crystals forming on iron. | `steel bridge girders frost architecture` | Scale `180% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `28.0–31.5` | "exposed on both sides to the winter wind." | Wind-blown mist and snow flurries sweeping across a bridge railing and glowing amber streetlamp. | `winter wind snow bridge streetlight night` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 10 | `31.5–34.5` | "Anything suspended in open air freezes first." | Macro close-up of delicate ice rime / frost crystals clinging to a bridge cable or metal railing. | `ice frost crystals metal railing macro` | Scale `184% → 192%` (slow push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 11 | `34.5–38.0` | "Even cities know how much harder it is to stay warm" | Distant silhouette of a lone commuter or lone car crossing an illuminated bridge span at blue hour. | `single car crossing bridge blue hour` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 12 | `38.0–41.0` | "when nothing is holding you from beneath." | Wide calm shot of warm bridge lights reflecting in dark water below, hanging in stillness. | `bridge lights reflection dark river night` | Scale `180% → 186%` (gentle push-in), fade into outro card |
| 13 | `41.0–44.0` | *(Outro silence / BGM swell)* | Deep midnight slate backdrop with feathered amber aura and native blurry-reveal end-card typography. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, gold accent rule draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), slow scale drift (`97% → 103%`), subtle title `Glow` (`Threshold 82`, `Radius 40`, `Intensity 0.22`), accented by a thin `#F5C77A` horizontal hairline.
- **Subtitle Scrim**: Full-comp (`1080×1920`) dark solid (`#04060B`) with `create-mask` (`shape: "ellipse"`, `feather: 230`, `Opacity: 64%`) positioned behind the lower-third karaoke captions.
- **Karaoke Captions**: Clean serif/sans pairing with soft `Drop Shadow` (`Opacity 65%`, `Distance 4`, `Softness 14`) and gentle `Glow` on `#F5C77A` emphasized words.
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) applied ONLY to Shots 09 and 12 (bridge sodium lamps & reflections—no human faces in frame).
- **Outro Amber Aura (`41.0–44.0s`)**: Full-comp `#F5A63B` solid with elliptical mask (`feather: 280`, `Opacity: 22%`) behind Main Title + closing line.

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (VO)**: `0 dB`, intimate close-mic presence, gentle high-pass at `80 Hz`.
- **BGM**: Sparse ambient felt piano + cold bowed cello drone (`-48 dB → -15 dB` fade-in `0.0–1.5s`; steady `-15 dB` under narration; smooth swell to `-10 dB` at `40.5s`; fade-out to `-48 dB` at `43.8s`).
- **SFX (`-20 dB`)**:
  - `0.5s` — Distant low highway wind pass (sets atmosphere)
  - `7.0s` — Soft air-whoosh synced with first `ADJ_Blur_Transitions` pulse
  - `20.5s` — Subtle hollow metallic bridge resonance + soft whoosh
  - `34.5s` — Delicate crystalline wind-chime / frost shimmer transition
