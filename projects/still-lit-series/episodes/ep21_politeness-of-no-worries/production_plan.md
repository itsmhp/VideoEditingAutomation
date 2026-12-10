# Episode 21 — Production Plan: The Politeness of Saying "No Worries"

## 1. Visual & Color Direction
- **Palette**: Crisp moody minimalism — cool slate-blue phone-screen glow (`#7FA6C9`) balanced against warm tungsten desk/dining lamp pools (`#E8B56A`) and deep charcoal shadows (`#0C1017`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserve natural skin tones under cool screen glow without pushing yellow)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (smooth roll-off on phone glare, white shirts, and forehead highlights)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - Subtle `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 45`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or skin. Apply optical halation glow ONLY to practical lamps, bokeh streetlights, and title/subtitle layers.
- **Mood**: Quietly observant, intimate, late-evening stillness.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–3.8 | "Have you noticed how fast we type 'no worries' when it actually cost us something?" | Close-up of hands typing quickly on a smartphone in a dim room, cool screen light on fingertips | `close up typing smartphone night dark room` | Scale `184% → 190%` push-in; Intro Blurry-Reveal Title overlays at 0.4–3.2s |
| 2 | 3.8–7.2 | "Someone cancels an hour before dinner." | Two place settings at a quiet dining table, warm lamp overhead, one chair empty | `empty dining table two plates warm evening lamp` | `0.2s` cross-dissolve; Scale `188% → 182%` slow pull-out |
| 3 | 7.2–10.5 | "A coworker drops a Friday mess onto your desk." | Late afternoon office desk, stacks of papers and laptop glowing as rain hits the window | `office desk laptop evening rain window tired` | Hard cut; Scale `182% → 188%` push-in |
| 4 | 10.5–13.8 | "Your thumb is already moving before you even breathe." | Tight vertical shot of thumb hovering and tapping phone screen, shallow depth of field | `thumb texting phone screen close up moody` | `0.2s` cross-dissolve; Scale `104% → 109%` push-in |
| 5 | 13.8–16.6 | "'No worries at all.'" | Phone face-down on wooden table beside a cooling cup of tea; soft lamp light | `smartphone on wooden table tea cup warm light` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `186% → 182%` drift |
| 6 | 16.6–20.8 | "Psychologists call it preemptive softening—" | Person sitting quietly by a rain-streaked café window, looking out thoughtfully (profile, natural skin) | `person sitting cafe window evening rain pensive` | `0.2s` cross-dissolve; Scale `182% → 188%` push-in (exposure harmonized `-0.2 EV`) |
| 7 | 20.8–24.8 | "we shrink our own inconvenience so the other person never has to feel small." | Wide shot of two silhouettes parting on a twilight sidewalk under warm streetlamps | `two people walking away twilight city streetlamp` | `0.2s` cross-dissolve; Scale `190% → 184%` pull-out |
| 8 | 24.8–27.8 | "It’s a tiny, reflex mercy." | Macro shot of a warm desk lamp filament or amber cafe bulb softly glowing against dark shadows | `warm tungsten lamp bulb bokeh dark room` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 9 | 27.8–31.8 | "We trade a little quiet exhaustion just to keep the room warm." | Hands rubbing tired eyes briefly at a dimly lit desk, warm side lamp illuminating only the edge of the desk | `tired person desk night lamp quiet room` | `0.2s` cross-dissolve; Scale `185% → 191%` push-in |
| 10 | 31.8–35.8 | "And maybe that’s why it stings when someone takes us at our word—" | Phone screen lighting up briefly on a nightstand, unread notification fading back to black | `phone screen lighting up dark nightstand` | Hard cut; Scale `103% → 108%` push-in |
| 11 | 35.8–39.2 | "because 'no worries' rarely meant nothing happened." | Slow pan across an empty kitchen counter at night, single warm under-cabinet light left on | `empty kitchen counter night warm light` | `0.2s` cross-dissolve; Scale `188% → 183%` pull-out |
| 12 | 39.2–42.0 | "It just meant you mattered more than the bruise." | Soft bokeh of amber apartment windows glowing in the dark blue dusk | `warm glowing apartment windows night bokeh` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 13 | 42.0–45.0 | *[Outro End-Card — music swell]* | Dark minimalist end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.2s`)**: Native AE text (`Georgia` regular + `Georgia-Italic` for `"No Worries"`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), subtle `Scale` drift (`96% → 101%`), thin `#F5C77A` accent rule drawing from center (`Trim Paths`).
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid directly beneath karaoke text, elliptical mask (`create-mask`, `shape: "ellipse"`, `feather: 220`), `Opacity: 64%`, positioned across lower third (`y ≈ 1380–1620`).
- **Karaoke Subtitles**: White `#F5F3EE` base, `#F5C77A` gold highlight on emphasis words, soft `Drop Shadow` (`Opacity 65%`, `Distance 4`, `Softness 14`) + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) **only** on Shot 8 (tungsten lamp) and Shot 12 (apartment window bokeh). Never on Shot 6 or Shot 9 (human skin).
- **Outro Amber Aura (`42.0s–45.0s`)**: Full-comp `#F5A63B` solid with elliptical mask (`feather: 280`), `Opacity: 22%`, behind centered `Georgia` title and italic closing line.

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB` (clean de-ess + gentle high-pass at `85 Hz`).
- **BGM**: Sparse felt piano with soft Rhodes warmth (e.g., minimalist nocturnal piano, ~68 BPM).
  - `0.0s–1.2s`: Fade-in `-48 dB → -15 dB`
  - `1.2s–41.5s`: Hold at `-15 dB`
  - `41.5s–43.8s`: Swell smoothly `-15 dB → -10 dB` for outro end-card
  - `43.8s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `0.5s`: Soft phone-key tap texture (barely audible, tucked under hook)
  - `13.8s`: Soft air whoosh on blur transition into *"No worries at all."*
  - `24.8s`: Subtle warm room-tone swell / whoosh into *"It’s a tiny, reflex mercy."*
  - `39.2s`: Gentle low whoosh into closing shot / outro transition
