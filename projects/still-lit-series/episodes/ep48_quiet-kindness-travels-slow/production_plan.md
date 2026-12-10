# Episode 48 — Production Plan: Why Bad News Travels Faster Than Quiet Kindness

- **Format**: `1080×1920` (9:16), `30 fps`, Duration `45.0s`
- **Pillar**: `Psychology` (Everyday Psychology)

---

## 1. Visual & Color Direction

- **Lighting Palette**: Cool blue-slate phone/screen glare (`#1B2738`) juxtaposed against soft, grounded early-morning daylight and warm porch-lamp amber (`#EAA955`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral—ensures both cool screen scenes and warm neighborly moments keep natural skin tones)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (prevents bright snow/frost steps and phone screens from blowing out)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `89`
  - `Film Grain`: `3.5` | `Vignette`: `45`
- **Glow Rule**: **NEVER** apply global `Glow` over faces or daylight skin. Apply Optical Halation Glow (`Threshold 85`, `Radius 72`, `Intensity 0.26`) **only** to Shot 10 (warm porch light at dusk—no face) and native title/subtitle layers.
- **Mood**: Grounded, lucid, quietly restorative—shifting from frantic screen glow to calm human gestures.

---

## 2. Beat-Synced Shotlist (13 Shots)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | `0.0–3.8` | "A cruel headline crosses ten time zones before your coffee cools," | Close-up of a thumb rapidly scrolling through a dark smartphone news feed beside a steaming mug. | `scrolling news phone morning coffee cup dark` | Scale `182% → 190%` (push-in), `motionBlur: true`, intro blurry-reveal title |
| 02 | `3.8–7.5` | "while the neighbor who salted the icy steps at dawn is never mentioned once." | Quiet early-morning shot of frosted stone front steps being swept or cleared in soft blue dawn light. | `frosty stone steps winter morning quiet` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 03 | `7.5–11.0` | "Our minds were never built to keep a fair ledger." | Moody profile of a person sitting by a window at dusk, soft screen light reflecting faintly in their eyes. *(Skin-safe check)* | `person looking at phone dusk window moody` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 04 | `11.0–14.5` | "Psychologists call it negativity bias: a threat demands immediate attention," | Blurred red/blue city traffic reflections flashing across wet nighttime pavement. | `city traffic lights wet asphalt night bokeh` | Scale `102% → 108%` (vertical push-in), `0.2s` cross-dissolve |
| 05 | `14.5–18.0` | "while safety blends quietly into the wallpaper." | Peaceful, sunlit corner of a quiet kitchen—warm light resting softly on a plain plaster wall and kettle. | `quiet morning kitchen sunlight wall peaceful` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 06 | `18.0–21.5` | "So anger arrives with sirens and breaking banners." | Fast-paced night city intersection with bright neon billboards and rushing headlights. | `busy city night neon lights traffic fast` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 07 | `21.5–24.5` | "Kindness arrives in slippers—" | Slow, gentle low-angle shot of soft footsteps walking quietly across warm morning floorboards. | `morning sunlight wooden floor quiet home` | Scale `108% → 102%` (pull-out), `0.2s` cross-dissolve |
| 08 | `24.5–27.5` | "holding an elevator door," | Close-up of a hand gently pressing open an elevator door for someone stepping inside. | `hand holding elevator door open polite` | Scale `182% → 189%` (push-in), `0.2s` cross-dissolve |
| 09 | `27.5–30.5` | "returning a dropped glove," | Two hands briefly meeting outdoors in autumn/winter coats, handing over a small woolen glove or scarf. | `hands passing winter glove scarf street` | Scale `188% → 180%` (pull-out), `0.2s` cross-dissolve |
| 10 | `30.5–34.0` | "leaving the porch light on." | Warm amber porch light glowing steadily over an evening front doorstep against twilight blue. | `warm porch light evening doorway house` | Scale `180% → 188%` (push-in), `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 11 | `34.0–38.0` | "The world looks harsher through a screen only because alarms are loud" | Wide shot of a person setting their phone down on a café table and looking out at calm street life. *(Skin-safe check)* | `person putting phone down looking street cafe` | Scale `190% → 182%` (pull-out), `0.2s` cross-dissolve |
| 12 | `38.0–42.0` | "and ordinary decency rarely asks for a microphone." | Quiet golden-hour sidewalk where a stranger steps aside gently on a tree-lined street, warm and unhurried. | `quiet neighborhood street golden hour walking` | Scale `180% → 186%` (gentle push-in), fade into outro |
| 13 | `42.0–45.0` | *(Outro silence / BGM swell)* | Deep midnight slate backdrop with feathered amber aura and native blurry-reveal typography. | *(Native AE solid + aura mask)* | Text blur `18 → 0`, scale `98% → 102%`, `#F5C77A` hairline draw-on |

---

## 3. After Effects Stack Notes

- **Intro Blurry-Reveal Title (`0.4–3.4s`)**: `Georgia` / `Georgia-Italic`, `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), scale drift `97% → 103%`, subtle title `Glow` + `#F5C77A` accent line.
- **Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 230`, `Opacity: 65%`) behind karaoke subtitles to guarantee readability on Shots 02, 05, and 06.
- **Skin-Safe Verification (`see-frame`)**: Check Shots 03 and 11 for clean, balanced skin tones (`Highlights -32`, `Temp 0`).
- **Practical Light Glow Targets**: Selective `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.26`) ONLY on Shot 10 (porch light) and Shot 04 (abstract traffic bokeh).
- **Outro Amber Aura (`42.0–45.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`).

---

## 4. Audio Mix

- **B-Roll Audio**: `audioEnabled: false` on all video clips.
- **Voiceover (VO)**: `0 dB`, calm, steady, grounded tone.
- **BGM**: Warm minimalist piano + subtle strings that open up gently in the second half (`-48 → -15 dB` fade-in `0.0–1.5s`; `-15 dB` during narration; swell to `-10 dB` at `41.5s`; fade to `-48 dB` at `44.8s`).
- **SFX (`-20 dB`)**:
  - `7.5s` — Soft whoosh on first `ADJ_Blur_Transitions` pulse
  - `18.0s` — Distant, heavily low-passed city traffic rush (1.5s, subtle)
  - `21.5s` — Soft calming reverse-swell into the "kindness" montage
  - `30.5s` — Gentle warm transition whoosh at porch light reveal
