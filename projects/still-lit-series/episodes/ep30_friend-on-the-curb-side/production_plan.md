# Episode 30 — Production Plan: The Friend Who Always Walks on the Curb Side

## 1. Visual & Color Direction
- **Palette**: Warm golden streetlamps (`#F0B866`) cutting through deep dusk indigo sidewalks (`#121A29`), soft headlight amber trails, crisp evening shadows.
- **Skin-Safe Lumetri Baseline (`ADJ_Film_Grade`)**:
  - `Temperature`: `0` (neutral global baseline; preserve realistic faces and clothing under mixed sodium streetlamps and cool car headlights)
  - `Contrast`: `+5`
  - `Highlights`: `-32` (control headlight flare and wet curb highlights cleanly)
  - `Whites`: `-12`
  - `Shadows`: `-5`
  - `Saturation`: `90`
  - `Film Grain` (`amount: 3.5`) + soft `Vignette` (`amount: 46`).
  - **Strict Rule**: **NEVER** apply global `Glow` (`ADBE Glo2`) over faces or human subjects. Apply optical halation glow ONLY to streetlamps, distant passing headlights, shop window light, and title/subtitle layers.
- **Mood**: Warm, quietly moving, grounded in real human companionship.

---

## 2. Beat-Synced Shotlist (13 Shots | 46.0s Total)

| Shot # | Time (s) | Voiceover Line | Visual Description | Pexels/Pixabay Search Query | AE Motion / Transition |
|---|---|---|---|---|---|
| 1 | 0.0–4.0 | "Watch the way certain people quietly trade sides with you the moment you step onto a busy street." | Medium tracking shot from behind two friends stepping onto an evening city sidewalk beside passing traffic | `two friends walking city sidewalk night from behind` | Scale `184% → 191%` push-in; Intro Blurry-Reveal Title `0.4s–3.3s` (skin-safe, no glow) |
| 2 | 4.0–7.4 | "They don’t announce it. They don’t slow down the conversation." | Candid side-angle shot of two friends walking and talking warmly past lit storefront windows at dusk | `two friends walking talking evening storefront warm` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (exposure `-0.2 EV`, no glow) |
| 3 | 7.4–11.8 | "Just a small half-step behind your shoulder, and suddenly they’re the one closest to the passing headlights." | Low tracking shot of footsteps along a stone curb edge as warm car headlights sweep past on the asphalt | `footsteps walking sidewalk curb passing car lights night` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 188%` push-in |
| 4 | 11.8–16.0 | "Psychologists call it protective positioning—" | Wide silhouette of two people walking side by side along a streetlamp-lit avenue at twilight | `two silhouettes walking avenue streetlamps twilight` | `0.2s` cross-dissolve; Scale `188% → 182%` pull-out |
| 5 | 16.0–20.4 | "an old instinct that says, if something unexpected swings too wide, let it reach me first." | Slow-motion passing car headlights and amber taillights gliding past a quiet sidewalk curb at night | `car headlights passing sidewalk night slow motion` | `0.2s` cross-dissolve; Scale `183% → 190%` push-in (Optical Glow on headlights) |
| 6 | 20.4–24.8 | "Most of us never notice it happening" | Close-up of a warm streetlamp glowing softly through evening tree branches above a sidewalk | `warm streetlamp night tree branches sidewalk` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `182% → 189%` push-in (Optical Glow target) |
| 7 | 24.8–28.8 | "until we’re walking beside someone who doesn’t do it." | Solitary shot of a person walking alone near a busy street curb at dusk, headlights passing close | `person walking alone sidewalk night traffic` | `0.2s` cross-dissolve; Scale `189% → 183%` pull-out (skin-safe, no glow) |
| 8 | 28.8–32.0 | "It’s easy to spot loud loyalty." | Warm candid shot of friends laughing together under bright cafe lights in the evening | `friends laughing evening cafe warm lights` | Hard cut; Scale `182% → 188%` push-in (skin-safe, no glow) |
| 9 | 32.0–36.2 | "Harder to notice the quiet kind—" | Quiet golden shop window casting a warm square of light onto an evening sidewalk | `warm shop window light evening sidewalk quiet` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 182%` pull-out (Optical Glow target) |
| 10 | 36.2–40.4 | "the friend who puts their own body between you and the traffic," | Back-lit medium shot of two friends walking steadily down a warm lamp-lit street, one on the curb side | `two people walking night streetlamp sidewalk` | `0.2s` cross-dissolve; Scale `183% → 189%` push-in |
| 11 | 40.4–42.0 | "without ever asking" | Soft golden bokeh of distant city headlights and warm streetlamps receding down a calm avenue | `warm streetlamp headlights bokeh night avenue` | `0.2s` cross-dissolve; Scale `182% → 189%` push-in (Optical Glow target) |
| 12 | 42.0–43.2 | "you to look." | Still frame of an empty lamp-lit sidewalk curving gently into the warm night | `empty lamp lit sidewalk night warm aesthetic` | `ADJ_Blur_Transitions` blur pulse (12f); Scale `188% → 183%` pull-out (Optical Glow target) |
| 13 | 43.2–46.0 | *[Outro End-Card — music swell]* | Dark end-card with soft amber aura, title + closing line | *Native AE Solid + Amber Aura + Text* | `0.4s` dissolve to end-card; gentle scale `100% → 103%` |

---

## 3. After Effects Stack Notes (`1080×1920`, `30 fps`)
- **Intro Blurry-Reveal Title (`0.4s–3.3s`)**: Native AE text (`Georgia` + `Georgia-Italic`), `Gaussian Blur` (`24 → 0 → 18`), `Opacity` (`0 → 100 → 0`), `Scale` (`96% → 101%`), `#F5C77A` hairline accent rule.
- **Feathered Subtitle Scrim**: Full-comp `#04060B` solid + elliptical mask (`feather: 220`, `Opacity: 64%`) behind karaoke captions.
- **Karaoke Subtitles**: White `#F5F3EE` with `#F5C77A` gold highlights, `Drop Shadow` + light text `Glow` (`Threshold 80`, `Radius 24`, `Intensity 0.22`).
- **Practical Light Glow Targets**: Apply `ADBE Glo2` (`Threshold 85`, `Radius 74`, `Intensity 0.26`) ONLY on Shot 5 (headlights), Shot 6 (streetlamp), Shot 9 (shop window), Shot 11 (avenue bokeh), and Shot 12 (empty sidewalk lamp). Never on Shot 1, Shot 2, Shot 7, or Shot 8.
- **Outro Amber Aura (`43.2s–46.0s`)**: Full-comp `#F5A63B` solid + elliptical mask (`feather: 280`, `Opacity: 23%`).

---

## 4. Audio Mix
- **All B-roll Audio**: `audioEnabled: false`.
- **Voiceover (`VO`)**: `0 dB`.
- **BGM**: Warm cinematic acoustic piano with gentle swelling strings (~68 BPM, heartfelt and understated).
  - `0.0s–1.4s`: Fade-in `-48 dB → -15 dB`
  - `1.4s–42.6s`: Hold `-15 dB`
  - `42.6s–44.8s`: Swell `-15 dB → -10 dB`
  - `44.8s–46.0s`: Fade-out `-10 dB → -48 dB`
- **SFX (`-20 dB`)**:
  - `7.4s`: Subtle passing-car air whoosh on blur transition into Shot 3
  - `20.4s`: Soft air whoosh on blur transition into streetlamp shot
  - `32.0s`: Gentle warm whoosh into *"Harder to notice the quiet kind—"*
  - `42.0s`: Soft breathy whoosh into final sidewalk & outro
