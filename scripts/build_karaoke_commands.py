"""
Build Concat Karaoke Word-by-Word Highlight Commands from any Voiceover (via faster-whisper).

Every phrase (3-5 words) stays centered on screen while each word lights up in gold (#f5c84c)
at the exact millisecond it is spoken!

Usage:
  .venv-tts\Scripts\python.exe scripts\build_karaoke_commands.py --audio projects\the-light-left-on\assets\voiceover.mp3 --offset 0.4 --out projects\the-light-left-on\assets\karaoke_commands.json
"""

import argparse
import json
import pathlib
from faster_whisper import WhisperModel


def group_lines(words: list[dict], max_words: int = 5, max_chars: int = 30) -> list[list[dict]]:
    lines: list[list[dict]] = []
    buf: list[dict] = []

    def flush():
        if buf:
            lines.append(list(buf))
            buf.clear()

    for w in words:
        if buf and (w["start"] - buf[-1]["end"]) > 0.35:
            flush()
        cand_len = sum(len(x["word"]) + 1 for x in buf) + len(w["word"])
        if buf and (len(buf) >= max_words or cand_len > max_chars):
            flush()
        buf.append(w)
        if w["word"][-1:] in ".?!" or (w["word"][-1:] in ",;:" and len(buf) >= 3):
            flush()
    flush()
    return lines


def build_karaoke_cues(lines: list[list[dict]], offset: float = 0.4, track_id: str = "t5") -> list[dict]:
    commands: list[dict] = []

    for line_idx, line_words in enumerate(lines):
        # Build full text and exact character span for each word
        full_text = ""
        spans: list[tuple[int, int]] = []
        for i, w in enumerate(line_words):
            if i > 0:
                full_text += " "
            s_idx = len(full_text)
            full_text += w["word"]
            e_idx = len(full_text)
            spans.append((s_idx, e_idx))

        next_line_start = (
            lines[line_idx + 1][0]["start"] + offset
            if line_idx + 1 < len(lines)
            else None
        )

        for i, w in enumerate(line_words):
            st = round(w["start"] + offset, 3)
            if i + 1 < len(line_words):
                # Hold seamlessly until the exact start of the next word in the same line
                en = round(line_words[i + 1]["start"] + offset, 3)
            else:
                # Last word of the line: hold slightly (up to +0.25s) unless next line starts sooner
                en = round(w["end"] + offset + 0.22, 3)
                if next_line_start is not None and en > next_line_start:
                    en = round(next_line_start, 3)

            dur = round(en - st, 3)
            if dur < 0.05:
                dur = 0.05

            char_s, char_e = spans[i]
            commands.append({
                "op": "addTextClip",
                "trackId": track_id,
                "start": st,
                "duration": dur,
                "offsetY": 0.0,
                "style": {
                    "content": full_text,
                    "fontFamily": "Cinzel",
                    "fontSize": 0.020,
                    "fontWeight": 700,
                    "color": "#ffffff",
                    "align": "center",
                    "textCase": "upper",
                    "tracking": 0.0014,
                    "lineHeight": 1.38,
                    "maxWidth": 0.86,
                    "shadow": True,
                    "strokeWidth": 0,
                    "runs": [
                        {
                            "start": char_s,
                            "end": char_e,
                            "color": "#f5c84c",
                            "fontScale": 1.10,
                        }
                    ],
                },
            })
    return commands


def main():
    parser = argparse.ArgumentParser(description="Generate Concat karaoke word-by-word highlight batch JSON")
    parser.add_argument("--audio", required=True)
    parser.add_argument("--offset", type=float, default=0.4)
    parser.add_argument("--track-id", default="t5")
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    try:
        model = WhisperModel("base.en", device="cuda", compute_type="float16")
    except Exception:
        model = WhisperModel("base.en", device="cpu", compute_type="int8")

    segments, _ = model.transcribe(args.audio, word_timestamps=True)
    words = []
    for seg in segments:
        for w in seg.words:
            txt = w.word.strip()
            if txt:
                # Fix Whisper "2" -> "two" for literary polish
                if txt == "2":
                    txt = "two"
                words.append({"word": txt, "start": round(w.start, 3), "end": round(w.end, 3)})

    lines = group_lines(words, max_words=5, max_chars=30)
    cmds = build_karaoke_cues(lines, offset=args.offset, track_id=args.track_id)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cmds, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OK | words={len(words)} | lines={len(lines)} | karaoke_clips={len(cmds)} -> {out_path}")


if __name__ == "__main__":
    main()
