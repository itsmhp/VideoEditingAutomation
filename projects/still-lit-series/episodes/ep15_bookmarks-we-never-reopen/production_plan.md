# Production Plan — Episode 15: The Bookmarks We Never Reopen

## 1. Visual & Color Direction
- **Pillar Palette**: Everyday Psychology — crisp dark-desk minimalism, warm brass desk lamp, soft laptop/phone screen glow, warm paper & autumn wood accents for the "aspirational weekend" montage.
- **Mood**: Reflective, gently wry, cozy — moving from cool digital clutter to warm analog longing.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature: 0` (balanced neutral base across cool screens and warm kitchen/book scenes)
  - `Contrast: +5`
  - `Highlights: -30` (keeps laptop displays and sunlit sourdough/book pages from clipping)
  - `Whites: -12`, `Shadows: -5`, `Saturation: 90`
  - `Film Grain: 3.5`, `Vignette: 45`
  - **Strict Glow Rule**: `Glow` (`ADBE Glo2`, `Threshold 85, Radius 72, Intensity 0.25`) ONLY on practical desk lamps, warm café window lights, and native titles — **never** globally over hands or faces.

---

## 2. Beat-Synced Shotlist (13 Shots — 45.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Open your saved folder right now and count how many recipes, essays, and cities you swore you'd come back to." | Overhead close-up of a thumb scrolling rapidly through a long saved grid on a phone resting on a dark wooden desk. | `scrolling smartphone saved posts desk night` | Scale `182% → 190%` slow push-in; Intro blurry-reveal title over top third. |
| 02 | 4.2–7.2 | "Hundreds of tiny folded corners waiting in the dark." | Macro shot of a stack of thick paperbacks with dog-eared corners and faded paper bookmarks in dim lamplight. | `stack of books bookmarks warm lamp dark` | Scale `190% → 182%` pull-out; `0.2s` cross-dissolve. |
| 03 | 7.2–10.6 | "We tell ourselves we're hoarding useful things for later." | Close-up of fingers tapping a bookmark icon on a glowing laptop screen in a minimalist evening study. | `person clicking laptop screen evening desk` | Scale `180% → 188%` push-in; clean cut. |
| 04 | 10.6–14.8 | "Look closer, and they're actually portraits of the person we hoped to become on a quieter weekend..." | Soft morning sunlight falling across an empty wooden desk with an open journal and steaming tea. | `morning sunlight empty desk notebook tea` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse (`0→26→0`, 12f) at `10.6s`. |
| 05 | 14.8–17.6 | "...the one who bakes sourdough..." | Warm tactile close-up of flour dusting a rustic loaf of freshly baked sourdough on a kitchen board. | `fresh sourdough bread flour rustic kitchen` | Scale `184% → 192%` push-in; `0.2s` cross-dissolve. |
| 06 | 17.6–20.4 | "...reads long biographies..." | Quiet shot of a reader turning a thick hardcover page beside a sunlit window (check skin tones). | `person reading hardcover book window light` | Scale `190% → 182%` pull-out; per-layer `Highlights -20`. |
| 07 | 20.4–23.4 | "...and learns Italian in November." | Golden autumn alleyway in an Italian town, warm stone walls and quiet café tables in late sun. | `quiet autumn street italy cafe warm light` | Scale `182% → 190%` push-in; `0.2s` cross-dissolve. |
| 08 | 23.4–27.4 | "Bookmarking feels almost like beginning, without the risk of failing." | Back to evening desk: person closing a laptop lid gently, warm desk lamp casting long calm shadows. | `closing laptop dark desk warm lamp` | Scale `188% → 180%` pull-out; `ADJ_Blur_Transitions` pulse at `23.4s`. |
| 09 | 27.4–31.4 | "So the list grows heavier, and we scroll right past it." | Soft focus close-up of a phone screen lighting up with a quick thumb swipe before being set aside. | `person scrolling phone night sofa calm` | Scale `180% → 188%` push-in; `0.2s` cross-dissolve. |
| 10 | 31.4–35.4 | "Still, don't be too hard on that crowded folder." | Warm close-up of a brass desk lamp glowing steadily in a quiet room at dusk. | `warm brass desk lamp glowing night room` | Scale `190% → 182%` pull-out; `ADJ_Blur_Transitions` pulse at `31.4s`. |
| 11 | 35.4–39.2 | "It's just a museum of every version of you..." | Sunlight illuminating dust motes drifting softly inside a quiet library or gallery corridor. | `sunlight dust motes quiet library interior` | Scale `182% → 190%` push-in; `0.2s` cross-dissolve. |
| 12 | 39.2–41.4 | "...that still wants to try." | Clean close-up of a hand gently opening a fresh notebook under warm lamplight. | `hand opening notebook warm lamp desk` | Scale `108% → 102%` slow pull-out; `0.3s` cross-dissolve into outro. |
| 13 | 41.4–45.5 | *[Outro End-Card — BGM swell]* | Deep warm charcoal backdrop with amber aura behind native Georgia end-card typography. | *(Native AE Comp)* | Subtle scale `100% → 103%`; gentle fade out `45.0–45.5s`. |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`56 px`) + `Georgia-Italic` tag (`EP. 15 · EVERYDAY PSYCHOLOGY`) + `#F5C77A` accent rule. Animate `Gaussian Blur 28 → 0 → 20`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 65%`) behind lower-third karaoke layer so bright daylight shots (04, 05, 07, 11) keep gold highlights crisp.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.25`) ONLY to Shots 02 (warm lamp on books), 04 (morning window beam), 10 (brass desk lamp), and 11 (library sunbeams). Never apply to Shots 03, 06, 08, 09, or 12.
- **Outro Amber Aura (`41.2s–45.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind `"The Bookmarks We Never Reopen"` and `"Every saved link holds a quieter version of you."`
- **Mandatory `see-frame` Checks**: `1.8s` (intro title), `19.0s` (Shot 06 reader skin tone), `33.2s` (Shot 10 lamp brightness + subtitle contrast), `43.2s` (outro end-card).

---

## 4. Audio Mix
- **B-Roll Footage Audio**: `audioEnabled: false` on all video layers.
- **Voiceover (`VO_Ep15`)**: `0 dB` (warm, conversational, gently knowing).
- **BGM (`BGM_Warm_Acoustic_Pluck_Piano`)**: Delicate muted acoustic guitar harmonics paired with soft felt piano. Fade-in `-48 → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell to `-10 dB` at `41.2s`, fade to `-48 dB` (`44.3–45.5s`).
- **SFX (`-20 dB`)**:
  - `7.4s`: Soft single mouse click (`SFX_Soft_Click`).
  - `10.6s`: Airy whoosh into weekend montage (`SFX_Air_Whoosh`).
  - `18.2s`: Crisp paper page turn (`SFX_Book_Page_Turn`).
  - `23.4s`: Subtle whoosh + soft laptop lid close (`SFX_Laptop_Close_Soft`).
