# Production Plan — Episode 09: The Second Alarm You Never Meant to Wake Up To

## 1. Visual & Color Direction
- **Palette**: Quiet pre-dawn bedroom indigo (`#18202E`), soft linen cream, muted phone-screen glow (`#9CB7C9`), and pale golden blinds cracking open at sunrise (`#E4B46A`).
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral — preserve cool twilight bedroom shadows and natural morning skin)
  - `Contrast`: `5`
  - `Highlights`: `-30` (smooth roll-off on white cotton sheets, phone glass, and morning blinds)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `88`
  - `Film Grain`: `3.5` | `Vignette`: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`: `Threshold 85`, `Radius 72`, `Intensity 0.25`) **ONLY** on bedside lamp/dawn window blinds and title layers — **never** globally over sleeping or waking faces.
- **Mood**: Weightless, drowsy, tender minimalism — rumpled linen, soft blue light, slow breathing, quiet dawn solitude.

---

## 2. Beat-Synced Shotlist (13 Shots | 45.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 01 | 0.0–4.2 | "Look at the alarm screen on almost anyone's phone at midnight, and you will see a tiny staircase of numbers." | Close-up of a thumb toggling alarm switches on a smartphone resting on a dark bedside table. | `setting phone alarm night bed dark close up` | Slow push-in `182% → 190%`, `motionBlur: true`; intro blurry-reveal title |
| 02 | 4.2–7.4 | "Six thirty. Six thirty-eight. Six forty-five." | Minimalist macro of a glowing bedside digital clock or phone face in soft blue pre-dawn shadows. | `digital alarm clock night bedroom minimal` | Pull-out `190% → 182%`; rhythmic subtle pulse cuts |
| 03 | 7.4–10.8 | "We tell ourselves the extra rings are a safety net, in case we oversleep." | Dim bedroom wide shot showing soft blue dawn light creeping across a quiet unmade bed. | `quiet bedroom early morning blue light curtains` | Slow push-in `180% → 188%`; `0.2s` cross-dissolve |
| 04 | 10.8–14.2 | "Deep down, though, you never plan to get out of bed on the first one." | Soft close-up of a hand reaching lazily from under a duvet to silence a glowing nightstand phone. | `hand turning off phone alarm bed morning` | Pull-out `188% → 181%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 05 | 14.2–18.0 | "You set it early just to buy nine borrowed minutes" | Peaceful close-up of someone eyes closed, cheek pressed into a soft cotton pillow in pale blue light. | `person sleeping peaceful morning light pillow` | Slow push-in `182% → 189%`; skin-safe per-layer `Highlights -15`; NO glow |
| 06 | 18.0–21.6 | "of knowing you are still allowed to lie there." | Soft linen curtains swaying gently by a half-open bedroom window as dawn sky brightens. | `sheer bedroom curtains morning light breeze` | Pull-out `190% → 182%`; `0.2s` cross-dissolve |
| 07 | 21.6–25.4 | "Sleep scientists say those fractured naps" | Moody overhead shot of crumpled white sheets and quiet morning shadows across a mattress. | `rumpled white bed sheets morning shadows minimal` | Slow push-in `180% → 188%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f) |
| 08 | 25.4–29.0 | "actually leave us heavier than waking up once." | Person sitting slowly on the edge of the bed in quiet dawn light, rubbing their eyes gently. | `person waking up sitting edge of bed morning` | Pull-out `189% → 181%`; skin-safe check; NO glow |
| 09 | 29.0–32.4 | "Still, we keep setting them—" | Close-up of fingers pulling a warm duvet a little higher over a shoulder in quiet comfort. | `pulling blanket over shoulder morning bed cozy` | Slow push-in `182% → 189%`; `0.2s` cross-dissolve |
| 10 | 32.4–36.2 | "because the softest luxury of the morning" | Golden morning sunbeams slowly slicing through Venetian blinds onto a quiet plaster bedroom wall. | `morning sunlight blinds bedroom wall slow` | Pull-out `188% → 180%`; `ADJ_Blur_Transitions` pulse (`0 → 26 → 0`, 12f); local halation |
| 11 | 36.2–39.2 | "is ten minutes nobody can ask anything of." | Quiet wide shot of an empty, peaceful sunlit hallway or bedroom chair untouched before the day begins. | `quiet sunlit bedroom morning peaceful stillness` | Slow push-in `182% → 190%`; `0.2s` cross-dissolve |
| 12 | 39.2–41.5 | *(Breathing beat)* | Phone screen dimming quietly on a wooden nightstand beside a warm glass of water in soft dawn glow. | `phone nightstand morning sunlight glass water` | Pull-out `190% → 182%`; local halation glow on sunlit glass |
| 13 | 41.5–45.0 | *(Outro End-Card)* | Charcoal fade (`#050608`) with soft amber aura and native blurry-reveal typography. | `N/A — Native AE Outro Comp` | `0.5s` fade to end-card; subtle scale drift `100% → 103%` |

---

## 3. After Effects Stack Notes
- **Comp**: `1080×1920`, `30 fps`, `45.0s`, all B-roll `audioEnabled: false`.
- **Intro Blurry-Reveal Title (`0.4s–3.8s`)**: Native `Georgia` (`52 pt`) + gold hairline (`#F5C77A`). `Gaussian Blur 28 → 0 → 24`, `Opacity 0 → 100 → 0`, `Scale 96% → 102%`, gentle `ADBE Glo2`.
- **Feathered Ellipse Subtitle Scrim**: Full-comp `#04060B` solid + ellipse mask (`feather: 220`, `Opacity: 64%`) behind karaoke subtitles.
- **Practical Light Glow Targets**: `ADBE Glo2` (`Threshold 85`, `Radius 72`, `Intensity 0.25`) ONLY on Shots 10 (sunbeams through blinds) and 12 (sunlit glass). Keep Shots 05 and 08 (faces/skin) completely glow-free.
- **Outro Amber Aura (`41.5s–45.0s`)**: Full-comp `#F5A63B` solid + ellipse mask (`feather: 280`, `Opacity: 21%`).
- **Visual QA (`see-frame`)**: Verify `2.0s` (intro), `16.0s` (Shot 05 sleeping face skin tones), `27.0s` (Shot 08 waking face), `34.2s` (Shot 10 bright blinds + subtitle contrast), and `43.2s` (outro).

---

## 4. Audio Mix
- **Voiceover (`VO_Ep09`)**: `0 dB`.
- **BGM (`BGM_Ep09`)**: Warm lo-fi felt piano + soft tape-hiss pad in E♭ major, `60 BPM`.
  - `0.0s–1.5s`: Fade-in `-48 dB → -15 dB`
  - `1.5s–41.0s`: Hold at `-15 dB`
  - `41.0s–43.5s`: Swell `-15 dB → -10 dB`
  - `43.5s–45.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `4.2s`: Three ultra-soft muted smartphone UI clicks synced to the three times (`-22 dB`)
  - `10.8s`: Soft muffled phone alarm vibration + quick tap off (`-21 dB`)
  - `21.6s`: Gentle linen whoosh on blur transition (`-20 dB`)
  - `32.4s`: Subtle morning birdsong swell outside window (`-22 dB`)
