# Episode 43 — Production Plan: The Shoe Rack That Tells Who Is Home

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `Memory` (Quiet Love & Memory)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Warm hallway tungsten (`#E6A85C`), worn honey-oak wood tones, soft rainy-evening slate outside the entryway glass.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral—let practical hallway bulbs provide warmth without yellowing skin)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (gentle roll-off on brass doorknobs, hallway walls, and faces)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` on adjustment layers or over faces. Apply Optical Halation Glow (`Threshold 85`, `Radius 74`, `Intensity 0.27`) **only** to the warm porch/hallway pendant light (Shot 02, Shot 11) and native title/subtitle layers.
- **Mood**: Nostalgic, domestic, tender—quiet wood grain and evening rain outside.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "Before you ever called out 'I'm home,' your eyes already dropped to the floor beside the front door." | Hand turning a brass front-door key and gently pushing open a wooden home entryway at dusk. | `opening wooden front door evening warm light` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.2` | "You didn't need to check the hallway or listen for voices." | Low-angle look down a quiet, warmly lit home hallway with a soft pendant lamp glowing ahead. | `warm home hallway evening lamp quiet` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.2–10.5` | "The shoe rack kept the whole house's attendance." | Medium close-up of a wooden entryway shoe rack lined with several pairs of family shoes. | `shoes neatly arranged wooden entryway rack` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `10.5–13.5` | "Worn leather work shoes parked neatly at the end." | Tight close-up of classic worn brown leather shoes resting side by side on a wooden floor. | `worn brown leather shoes wooden floor close up` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 05 | `13.5–16.5` | "Mud-flecked sneakers kicked off half-sideways." | Casual canvas sneakers slightly angled on a woven doormat near the door frame. | `sneakers on doormat near front door` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 06 | `16.5–19.5` | "House slippers waiting by the bottom step." | Soft knit/felt house slippers resting peacefully beside wooden stairs in warm light. | `cozy house slippers wooden stairs warm light` | Scale `186% → 180%` (pull-out), `0.2s` cross-dissolve |
| 07 | `19.5–23.5` | "One glance told you who had already made it back safely before the rain started." | Raindrops sliding down a frosted front-door glass pane with warm interior light behind it. | `raindrops front door window warm interior night` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 08 | `23.5–27.5` | "Years later, you visit on a quiet Sunday, open the door," | Person stepping slowly into a sunlit/softly lit quiet living entryway, coat over arm. *(Skin-safe check)* | `person entering quiet home hallway afternoon` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 09 | `27.5–31.5` | "and notice how much empty wood shows between the remaining pairs." | Still, understated shot of just one or two pairs of shoes with wide empty space on the wooden floor/rack. | `two pairs shoes empty wooden entryway floor` | Scale `182% → 190%` (slow push-in), `0.2s` cross-dissolve |
| 10 | `31.5–35.0` | "Nothing in the room has moved—" | Quiet detail of coats hanging on a wall hook and a small dish of keys on a console table. | `keys bowl wooden console table hallway` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 11 | `35.0–38.5` | "yet the entryway feels twice as wide" | Wide symmetrical shot of a calm, empty wooden foyer bathed in late-afternoon amber light. | `empty wooden hallway warm afternoon light` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 12 | `38.5–42.0` | "as it used to." | Soft focus on dust motes floating in a warm sunbeam across the quiet wooden floorboards. | `sunbeam dust motes wooden floor quiet home` | Scale `186% → 180%` (gentle pull-out), fade into outro |
| 13 | `42.0–45.0` | *(Outro silence / BGM swell)* | Deep warm espresso-charcoal backdrop with feathered amber aura and native blurry-reveal typography. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.5s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 62%`) behind lower-third karaoke captions.
- **Skin-Safe Verification (`see-frame`)**: Check Shot 08 (person entering home) to verify neutral skin tones (`Temp 0`, `Highlights -30`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.27`) ONLY on Shot 02 (hallway pendant lamp) and Shot 07 (rainy glass warm glow).
- **Outro Amber Aura (`42.0–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, warm, unhurried, intimate delivery.
- **BGM**: Soft acoustic felt piano + gentle cello sustain (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` under narration; swell to `-10 dB` at `41.5s`; fade to `-48 dB` at `44.8s`).
- **SFX (`-20 dB`)**:
  - `0.4s` — Soft front-door latch click & gentle creak
  - `7.2s` — Subtle warm air whoosh on blur pulse
  - `19.8s` — Faint soft rain pattering on window glass (3s tail)
  - `35.0s` — Delicate reverse piano breath transition
