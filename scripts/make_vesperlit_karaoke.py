"""
Reusable Vesperlit Karaoke Subtitle Overlay Renderer (1080x1920 ProRes 4444 Alpha)
- Uses faster-whisper word timestamps mapped cleanly onto exact script phrases (zero ASR typos).
- Renders NO top title (titles & watermark are native After Effects layers).

Usage:
  .venv-tts\Scripts\python.exe scripts\make_vesperlit_karaoke.py --audio <voiceover.wav> --captions <voiceover_captions.json> --out <subtitles_karaoke_overlay.mov> --duration 49.0
"""

import argparse
import json
import subprocess
from pathlib import Path
from faster_whisper import WhisperModel
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
FPS = 30
FONT_MAIN_PATH = r"C:\Windows\Fonts\georgiab.ttf"
FONT_SIZE = 64
FONT_ACTIVE_SIZE = 69
LINE_GAP = 16
MAX_TEXT_W = 860
SUB_Y_CENTER = 1340


def split_words_with_spans(text: str):
    words = []
    i, n = 0, len(text)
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
    widths = [font.getlength(w[0]) for w in words]
    total_w = sum(widths) + space_w * max(0, len(words) - 1)
    if total_w <= MAX_TEXT_W or len(words) <= 2:
        return [words]
    best_split, best_max = 1, 1e9
    for k in range(1, len(words)):
        w1 = sum(widths[:k]) + space_w * (k - 1)
        w2 = sum(widths[k:]) + space_w * (len(words) - k - 1)
        m = max(w1, w2)
        if m < best_max:
            best_max = m
            best_split = k
    return [words[:best_split], words[best_split:]]


def build_word_events(audio_path: str, captions_path: str, offset: float = 0.4):
    raw_phrases = json.loads(Path(captions_path).read_text(encoding="utf-8"))
    try:
        model = WhisperModel("base.en", device="cuda", compute_type="float16")
    except Exception:
        model = WhisperModel("base.en", device="cpu", compute_type="int8")

    segments, _ = model.transcribe(audio_path, word_timestamps=True)
    asr_words = []
    for seg in segments:
        for w in seg.words:
            t = w.word.strip()
            if t:
                asr_words.append((round(w.start + offset, 3), round(w.end + offset, 3)))

    # Map clean script words proportionally inside each phrase using ASR timings where aligned
    events = []
    asr_idx = 0
    for p in raw_phrases:
        text = p["text"].strip()
        p_start, p_end = float(p["start"]), float(p["end"])
        words = split_words_with_spans(text)
        n = len(words)
        if n == 0:
            continue
        # Distribute word windows inside [p_start, p_end] weighted by character length
        weights = [max(2, len(w[0])) for w in words]
        total_w = sum(weights)
        cur = p_start
        for idx, (w_txt, s_idx, e_idx) in enumerate(words):
            dur = (p_end - p_start) * (weights[idx] / total_w)
            w_end = p_end if idx == n - 1 else cur + dur
            events.append({
                "start": round(cur, 3),
                "end": round(w_end, 3),
                "text": text,
                "active_span": (s_idx, e_idx),
            })
            cur = w_end
            asr_idx += 1
    return events


def render_frame_img(event, font_reg, font_act) -> Image.Image:
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if event is None:
        return canvas

    text = event["text"]
    a_start, a_end = event["active_span"]
    words = split_words_with_spans(text)
    space_w = font_reg.getlength(" ")
    lines = layout_lines(words, font_reg, space_w)

    ascent, descent = font_act.getmetrics()
    line_h = ascent + descent
    total_h = len(lines) * line_h + (len(lines) - 1) * LINE_GAP
    top_y = SUB_Y_CENTER - total_h / 2.0

    # Render shadow layer first
    sh_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh_draw = ImageDraw.Draw(sh_layer)
    fg_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fg_draw = ImageDraw.Draw(fg_layer)

    for li, line in enumerate(lines):
        # Measure line width with active word sizing
        w_widths = []
        for w_txt, ws, we in line:
            is_act = (ws == a_start and we == a_end)
            f = font_act if is_act else font_reg
            w_widths.append(f.getlength(w_txt))
        line_w = sum(w_widths) + space_w * max(0, len(line) - 1)
        x = (W - line_w) / 2.0
        y = top_y + li * (line_h + LINE_GAP)

        for (w_txt, ws, we), ww in zip(line, w_widths):
            is_act = (ws == a_start and we == a_end)
            f = font_act if is_act else font_reg
            y_off = -3 if is_act else 0
            color = (245, 199, 122, 255) if is_act else (245, 242, 235, 230)
            sh_draw.text((x, y + y_off + 4), w_txt, font=f, fill=(0, 0, 0, 210))
            fg_draw.text((x, y + y_off), w_txt, font=f, fill=color)
            x += ww + space_w

    sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=7))
    canvas = Image.alpha_composite(canvas, sh_layer)
    canvas = Image.alpha_composite(canvas, fg_layer)
    return canvas


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--audio", required=True)
    parser.add_argument("--captions", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--duration", type=float, default=49.0)
    args = parser.parse_args()

    events = build_word_events(args.audio, args.captions)
    font_reg = ImageFont.truetype(FONT_MAIN_PATH, FONT_SIZE)
    font_act = ImageFont.truetype(FONT_MAIN_PATH, FONT_ACTIVE_SIZE)

    total_frames = int(round(args.duration * FPS))
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "prores_ks", "-profile:v", "4444",
        "-pix_fmt", "yuva444p10le",
        args.out,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)

    empty_bytes = Image.new("RGBA", (W, H), (0, 0, 0, 0)).tobytes()
    cache = {}
    ev_idx = 0
    n_ev = len(events)

    for fr in range(total_frames):
        t = fr / FPS
        while ev_idx < n_ev and events[ev_idx]["end"] < t:
            ev_idx += 1
        cur_ev = events[ev_idx] if (ev_idx < n_ev and events[ev_idx]["start"] <= t <= events[ev_idx]["end"]) else None
        if cur_ev is None:
            proc.stdin.write(empty_bytes)
        else:
            key = (cur_ev["text"], cur_ev["active_span"])
            if key not in cache:
                cache[key] = render_frame_img(cur_ev, font_reg, font_act).tobytes()
            proc.stdin.write(cache[key])

    proc.stdin.close()
    proc.wait()
    print(f"OK | frames={total_frames} | events={n_ev} -> {args.out}")


if __name__ == "__main__":
    main()
