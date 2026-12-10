# Production Plan — Episode 37: The Radio Station Left On in the Garage

## 1. Visual & Color Direction
- **Mood**: Dusty late-afternoon sunlight slanting through a garage window, warm amber workbench lamp, tactile nostalgia of wood shavings and steel tools.
- **Lighting Palette**: Warm golden afternoon shafts (`3400K`) cutting through cool shadowed concrete and pegboards (`5200K` shadow fill), accented by a tiny emerald/amber vintage radio dial glow.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral; preserve natural skin tones on weathered working hands)
  - `Contrast`: `+5`
  - `Highlights`: `-30` (control bright afternoon window shafts and metallic wrench glare)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - **Film Grain**: `3.5` | **Vignette**: `45`
  - **Glow Rule**: Optical Halation Glow (`ADBE Glo2`, `Threshold 85`, `Radius 72`, `Intensity 0.26`) applied **ONLY** to the vintage radio dial glow, dusty sunbeam window, and overhead workshop bulb without faces (Shots 1, 4, 11, 12) and title layers—never globally over hands/faces.

---

## 2. Beat-Synced Shotlist (12 Shots | 44.5s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | `0.0–4.0` | "Walk into an old garage on a Sunday afternoon, and from somewhere behind the paint cans..." | Wide shot of a quiet cluttered home garage workshop with late-afternoon sunlight slanting through a dusty window. | `old garage workshop afternoon sunbeam dust moody` | Ken Burns push-in `182% → 190%`, `motionBlur: true`, intro title overlay |
| 2 | `4.0–7.8` | "...comes a faint crackle of AM radio—too soft to catch the score, too steady to turn off." | Medium close-up of a worn vintage tabletop radio sitting on a wooden workbench beside paint tins and rags. | `vintage old radio wooden workbench moody` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 3 | `7.8–11.2` | "The tuning dial hasn’t moved since the nineties." | Extreme macro of an analog radio frequency dial and worn plastic tuning knob coated in fine workshop dust. | `vintage radio tuning dial close up macro` | Slow push-in `184% → 193%`, `0.2s` cross-dissolve |
| 4 | `11.2–15.2` | "Dust sits on the speaker grille like gray velvet, yet the small green power light still burns." | Tight low-light shot of a glowing vintage radio indicator LED/dial light shining steadily in warm workshop shadow. | `retro radio glowing light dark workshop close up` | Subtle pull-out `190% → 182%`, `ADJ_Blur_Transitions` pulse (`0→25→0`, 12f) at `11.2s` |
| 5 | `15.2–18.8` | "He never really listened to the voices." | Quiet shot of neatly hung wrenches, screwdrivers, and a worn canvas apron on a wooden pegboard. | `vintage tools hanging pegboard garage warm light` | Gentle push-in `180% → 188%`, `0.2s` cross-dissolve |
| 6 | `18.8–22.8` | "He left it on so the cement floor wouldn’t feel quite so empty..." | Wide low-angle shot of an empty oil-stained concrete garage floor catching warm light from a single overhead work bulb. | `empty concrete garage floor warm light moody` | Slow pull-out `190% → 182%`, `0.2s` cross-dissolve |
| 7 | `22.8–26.8` | "...while he worked with his hands." | Close-up of weathered hands carefully sanding a piece of timber or tightening a bolt under a warm workbench lamp. | `older man hands woodworking workbench warm light` | Gentle push-in `182% → 190%`, `0.2s` cross-dissolve |
| 8 | `26.8–30.8` | "Even after the tools go quiet..." | Still life of a wooden workbench at dusk—sawdust settled, hammer resting flat, no movement in the frame. | `quiet woodworking bench tools dust evening` | Slow pull-out `190% → 182%`, `ADJ_Blur_Transitions` pulse at `26.8s` |
| 9 | `30.8–35.0` | "...a familiar voice still keeps the room company." | Slow drift across the glowing vintage radio in the twilight garage as the last amber light fades outside the window. | `vintage radio glowing evening dark room` | Slow push-in `182% → 191%`, `0.2s` cross-dissolve |
| 10 | `35.0–38.2` | *(breathing pause)* | Dust motes floating lazily in a warm amber cone of light beneath a hanging workshop lamp. | `dust particles floating warm light dark room` | Slow pull-out `192% → 184%`, `0.2s` cross-dissolve |
| 11 | `38.2–41.0` | *(musical swell)* | Tranquil wide shot of the darkened garage with only the workbench lamp and tiny radio light glowing warmly. | `warm lamp light dark garage evening` | Hold-drift push-in `180% → 186%`, `0.3s` cross-dissolve |
| 12 | `41.0–44.5` | *(Outro End-Card)* | Soft golden bokeh of a tungsten bulb over deep charcoal, transitioning into the amber end-card aura. | `warm amber light bokeh dark background` | `ADJ_Blur_Transitions` pulse at `41.0s`, slow scale `102% → 107%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.4s`)**: Native AE text (`Georgia` + `Georgia-Italic` tag `STILL LIT · EP 37`), `Gaussian Blur` (`32 → 0 → 28`), `Opacity` (`0 → 100 → 0`), `Scale` drift (`96% → 101%`), soft `Glow` (`Intensity 0.25`), `#F5C77A` gold accent rule.
- **Subtitle Scrim**: Full-comp `#04060B` solid + `create-mask` (`shape: "ellipse"`, `feather: 225`, `Opacity: 64%`) behind lower-third karaoke captions.
- **Karaoke Layer**: `Drop Shadow` (`Opacity 45%`, `Distance 4`, `Softness 14`) + light `Glow` (`Intensity 0.20`) keeping `#F5C77A` emphasis words crisp over concrete and sunlit dust.
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85, Radius 72, Intensity 0.26`) strictly on Shot 1 (window sunbeam), Shot 4 (radio dial light), Shot 11 (hanging bulb), and Shot 12 (bokeh). Keep Shot 7 (hands woodworking) completely glow-free.
- **Outro Amber Aura (`41.0s–44.5s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 22%`) behind native end-card text.

---

## 4. Audio Mix
- **B-Roll Audio**: `audioEnabled: false` on all 12 video layers.
- **Voiceover (`VO_Ep37`)**: `0 dB` (warm, unhurried, storytelling intimacy).
- **BGM (`BGM_Ep37`)**: Warm acoustic slide guitar + soft upright piano (nostalgic Sunday warmth). Fade-in `-48 dB → -15 dB` (`0.0–1.5s`), hold `-15 dB`, swell `-15 dB → -10 dB` at `38.2s`, fade-out `-10 dB → -48 dB` (`42.7–44.5s`).
- **SFX (`-20 dB`)**:
  - `0.5s`: Subtle band-passed AM radio static & faint unintelligible broadcast murmur (`-25 dB` gentle room bed)
  - `11.2s`: Soft air-whoosh synced to `ADJ_Blur_Transitions` (`-20 dB`)
  - `26.8s`: Soft air-whoosh + subtle click of a metal tool laid gently on wood (`-20 dB`)
  - `41.0s`: Warm swell whoosh into end-card (`-20 dB`)
