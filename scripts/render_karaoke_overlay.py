import json
import math
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(r"c:\Users\muham\OneDrive\Documents\Coding\VideoEditingAutomation")
DATA_PATH = ROOT / "projects/the-light-left-on/assets/karaoke_compact.json"
OUT_MOV = ROOT / "projects/the-light-left-on/assets/subtitles_karaoke_overlay.mov"
PREVIEW_PNG = ROOT / "projects/the-light-left-on/assets/subtitle_preview_frame.png"

W, H = 1080, 1920
FPS = 30
DURATION = 43.1
TOTAL_FRAMES = int(round(DURATION * FPS))

FONT_MAIN_PATH = r"C:\Windows\Fonts\georgiab.ttf"
FONT_TITLE_PATH = r"C:\Windows\Fonts\seguisb.ttf"

FONT_SIZE = 66
FONT_ACTIVE_SIZE = 71
LINE_GAP = 16
MAX_TEXT_W = 860
SUB_Y_CENTER = 1320  # TikTok 9:16 safe lower-middle zone


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1.0 - (1.0 - t) ** 3


def split_words_with_spans(text: str):
    words = []
    i = 0
    n = len(text)
    while i < n:
        while i < n and text[i].isspace():
            i += 1
        if i >= n:
            break
        j = i
        while j < n and not text[j].isspace():
            j += 1
        words.append((text[i:j], i, j))
        i = j
    return words


def layout_lines(words, font, space_w):
    # Greedy balanced wrapping into 1 or 2 lines
    widths = [font.getlength(w[0]) for w in words]
    total_w = sum(widths) + space_w * max(0, len(words) - 1)
    if total_w <= MAX_TEXT_W or len(words) <= 2:
        return [words]
    # Find split point minimizing max line width
    best_split = 1
    best_max = 1e9
    for k in range(1, len(words)):
        w1 = sum(widths[:k]) + space_w * (k - 1)
        w2 = sum(widths[k:]) + space_w * (len(words) - k - 1)
        m = max(w1, w2)
        if m < best_max:
            best_max = m
            best_split = k
    return [words[:best_split], words[best_split:]]


def render_title_strip(alpha_factor: float, title_font) -> Image.Image:
    strip_w, strip_h = 900, 140
    layer = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    if alpha_factor <= 0.005:
        return layer

    title = "THE LIGHT LEFT ON"
    tracking = 10
    chars = list(title)
    char_widths = [title_font.getlength(c) for c in chars]
    total_w = sum(char_widths) + tracking * (len(chars) - 1)
    x = (strip_w - total_w) / 2.0
    y = 32

    # Soft shadow
    sh = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    sh_d = ImageDraw.Draw(sh)
    cx = x
    for c, cw in zip(chars, char_widths):
        sh_d.text((cx, y + 3), c, font=title_font, fill=(0, 0, 0, int(190 * alpha_factor)))
        cx += cw + tracking
    sh = sh.filter(ImageFilter.GaussianBlur(radius=6))
    layer = Image.alpha_composite(layer, sh)

    # Text + hairline
    fg = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    fg_d = ImageDraw.Draw(fg)
    cx = x
    gold_a = int(240 * alpha_factor)
    for c, cw in zip(chars, char_widths):
        fg_d.text((cx, y), c, font=title_font, fill=(246, 212, 134, gold_a))
        cx += cw + tracking

    line_w = int(140 * ease_out_cubic(alpha_factor))
    lx0 = (strip_w - line_w) // 2
    ly = 76
    fg_d.rectangle([lx0, ly, lx0 + line_w, ly + 2], fill=(246, 212, 134, int(190 * alpha_factor)))
    layer = Image.alpha_composite(layer, fg)
    return layer


def render_subtitle_strip(
    text: str,
    run_start: int,
    run_end: int,
    phrase_age: float,
    word_age: float,
    font_main,
    font_active,
) -> Image.Image:
    strip_w, strip_h = 1000, 320
    alpha_in = ease_out_cubic(phrase_age / 0.12) if phrase_age < 0.12 else 1.0
    slide_y = int(round((1.0 - alpha_in) * 14))

    words = split_words_with_spans(text)
    space_w = font_main.getlength(" ")
    lines = layout_lines(words, font_main, space_w)

    ascent, descent = font_main.getmetrics()
    line_h = ascent + descent
    total_h = len(lines) * line_h + (len(lines) - 1) * LINE_GAP
    start_y = (strip_h - total_h) / 2.0 + slide_y

    # Word pop progress (first 100ms of active word)
    pop_t = ease_out_cubic(word_age / 0.10) if word_age < 0.10 else 1.0
    active_lift = -4.0 * pop_t

    shadow_big = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    shadow_tight = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    glow_layer = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))
    text_layer = Image.new("RGBA", (strip_w, strip_h), (0, 0, 0, 0))

    d_sb = ImageDraw.Draw(shadow_big)
    d_st = ImageDraw.Draw(shadow_tight)
    d_gl = ImageDraw.Draw(glow_layer)
    d_tx = ImageDraw.Draw(text_layer)

    cur_y = start_y
    for line in lines:
        # Compute line width with active word slightly wider if present
        word_specs = []
        line_w = 0.0
        for idx, (w_str, ws, we) in enumerate(line):
            is_active = (ws <= run_start < we) or (ws < run_end <= we) or (run_start <= ws and we <= run_end)
            fnt = font_active if is_active else font_main
            ww = fnt.getlength(w_str)
            word_specs.append((w_str, ws, we, is_active, fnt, ww))
            line_w += ww
            if idx < len(line) - 1:
                line_w += space_w

        cur_x = (strip_w - line_w) / 2.0
        for w_str, ws, we, is_active, fnt, ww in word_specs:
            # Vertical baseline align between active and normal font
            y_off = active_lift - 2.5 if is_active else 0.0
            wy = cur_y + y_off

            if is_active:
                fill = (255, 212, 120, int(255 * alpha_in))
                d_gl.text((cur_x, wy), w_str, font=fnt, fill=(255, 192, 74, int(115 * alpha_in)))
            elif we <= run_start:
                fill = (245, 242, 236, int(238 * alpha_in))
            else:
                fill = (224, 221, 214, int(155 * alpha_in))

            d_sb.text((cur_x, wy + 7), w_str, font=fnt, fill=(0, 0, 0, int(175 * alpha_in)))
            d_st.text((cur_x, wy + 3), w_str, font=fnt, fill=(0, 0, 0, int(215 * alpha_in)))
            d_tx.text((cur_x, wy), w_str, font=fnt, fill=fill)

            cur_x += ww + space_w
        cur_y += line_h + LINE_GAP

    shadow_big = shadow_big.filter(ImageFilter.GaussianBlur(radius=14))
    shadow_tight = shadow_tight.filter(ImageFilter.GaussianBlur(radius=3))
    glow_layer = glow_layer.filter(ImageFilter.GaussianBlur(radius=12))

    out = Image.alpha_composite(shadow_big, shadow_tight)
    out = Image.alpha_composite(out, glow_layer)
    out = Image.alpha_composite(out, text_layer)
    return out


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    captions = data["captions"]
    runs = data["runs"]

    # Determine phrase start time for each caption cue
    phrase_starts = []
    cur_text = None
    cur_start = 0.0
    for c in captions:
        if c["text"] != cur_text:
            cur_text = c["text"]
            cur_start = c["start"]
        phrase_starts.append(cur_start)

    font_main = ImageFont.truetype(FONT_MAIN_PATH, FONT_SIZE)
    font_active = ImageFont.truetype(FONT_MAIN_PATH, FONT_ACTIVE_SIZE)
    font_title = ImageFont.truetype(FONT_TITLE_PATH, 26)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-pix_fmt", "rgba",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "prores_ks",
        "-profile:v", "4444",
        "-pix_fmt", "yuva444p10le",
        "-vendor", "apl0",
        str(OUT_MOV),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)

    blank_bytes = bytes(W * H * 4)
    prev_key = None
    prev_bytes = blank_bytes
    saved_preview = False

    cue_idx = 0
    n_cues = len(captions)

    for f in range(TOTAL_FRAMES):
        t = f / FPS

        # Advance cue pointer
        while cue_idx < n_cues and t >= captions[cue_idx]["end"]:
            cue_idx += 1

        active_cue = None
        if cue_idx < n_cues and captions[cue_idx]["start"] <= t < captions[cue_idx]["end"]:
            active_cue = cue_idx

        # Title card envelope: 0.15s - 2.65s
        title_alpha = 0.0
        if 0.15 <= t <= 2.65:
            if t < 0.65:
                title_alpha = ease_out_cubic((t - 0.15) / 0.50)
            elif t > 2.10:
                title_alpha = 1.0 - ease_out_cubic((t - 2.10) / 0.55)
            else:
                title_alpha = 1.0

        # Quantize animation states to avoid redundant re-renders when static
        if active_cue is not None:
            p_age = t - phrase_starts[active_cue]
            w_age = t - captions[active_cue]["start"]
            p_bucket = round(p_age, 3) if p_age < 0.13 else 1.0
            w_bucket = round(w_age, 3) if w_age < 0.11 else 1.0
            sub_key = (active_cue, p_bucket, w_bucket)
        else:
            sub_key = None

        t_bucket = round(title_alpha, 3)
        frame_key = (sub_key, t_bucket)

        if frame_key == prev_key:
            proc.stdin.write(prev_bytes)
            continue

        if sub_key is None and t_bucket == 0.0:
            prev_key = frame_key
            prev_bytes = blank_bytes
            proc.stdin.write(blank_bytes)
            continue

        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if t_bucket > 0.0:
            t_strip = render_title_strip(t_bucket, font_title)
            canvas.paste(t_strip, ((W - t_strip.width) // 2, 230), t_strip)

        if sub_key is not None:
            c = captions[active_cue]
            r = runs[active_cue]
            s_strip = render_subtitle_strip(
                c["text"],
                r["start"],
                r["end"],
                t - phrase_starts[active_cue],
                t - c["start"],
                font_main,
                font_active,
            )
            canvas.paste(s_strip, ((W - s_strip.width) // 2, SUB_Y_CENTER - s_strip.height // 2), s_strip)

            if not saved_preview and t >= 1.15:
                bg = Image.new("RGBA", (W, H), (14, 18, 26, 255))
                comp = Image.alpha_composite(bg, canvas).convert("RGB")
                comp.save(PREVIEW_PNG)
                saved_preview = True

        raw = canvas.tobytes()
        prev_key = frame_key
        prev_bytes = raw
        proc.stdin.write(raw)

    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="ignore")
    rc = proc.wait()
    if rc != 0:
        raise RuntimeError(f"FFmpeg failed ({rc}):\n{err[-1500:]}")
    print(f"OK! Rendered {OUT_MOV} ({OUT_MOV.stat().st_size / (1024*1024):.2f} MB)")


if __name__ == "__main__":
    main()
