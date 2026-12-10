"""
Exact Word-Level Subtitle Alignment for Concat (using faster-whisper on GPU/CPU)

Usage:
  .venv-tts\Scripts\python.exe scripts\align_captions.py --audio projects\the-light-left-on\assets\voiceover.mp3 --offset 0.4 --out projects\the-light-left-on\assets\captions_synced.json
"""

import argparse
import json
import pathlib
from faster_whisper import WhisperModel


def group_words(words: list[dict], max_words: int = 5, max_chars: int = 34, offset: float = 0.0) -> list[dict]:
    cues: list[dict] = []
    buf: list[dict] = []

    def flush():
        if not buf:
            return
        text = " ".join(w["word"] for w in buf).strip()
        start = round(buf[0]["start"] + offset, 3)
        end = round(buf[-1]["end"] + offset, 3)
        if end <= start:
            end = round(start + 0.25, 3)
        cues.append({"start": start, "end": end, "text": text})
        buf.clear()

    for w in words:
        # Flush if there's a noticeable pause (> 0.35s) before this word
        if buf and (w["start"] - buf[-1]["end"]) > 0.35:
            flush()
        candidate_len = sum(len(x["word"]) + 1 for x in buf) + len(w["word"])
        if buf and (len(buf) >= max_words or candidate_len > max_chars):
            flush()
        buf.append(w)
        # Flush cleanly on strong punctuation if >= 2 words (or standalone dramatic word like "Maybe.")
        if w["word"][-1:] in ".?!" or (w["word"][-1:] in ",;:" and len(buf) >= 3):
            flush()
    flush()

    # Smooth tiny gaps (< 0.15s) between consecutive cues so captions don't flicker
    for i in range(len(cues) - 1):
        gap = cues[i + 1]["start"] - cues[i]["end"]
        if 0 < gap < 0.15:
            cues[i]["end"] = cues[i + 1]["start"]
    return cues


def main():
    parser = argparse.ArgumentParser(description="Extract exact word-synced captions for Concat")
    parser.add_argument("--audio", required=True, help="Path to voiceover MP3/WAV")
    parser.add_argument("--offset", type=float, default=0.4, help="Timeline start offset in seconds")
    parser.add_argument("--max-words", type=int, default=5, help="Max words per caption line")
    parser.add_argument("--max-chars", type=int, default=34, help="Max characters per caption line")
    parser.add_argument("--model", default="base.en", help="Whisper model size (base.en, small.en)")
    parser.add_argument("--out", required=True, help="Output JSON path")
    args = parser.parse_args()

    try:
        model = WhisperModel(args.model, device="cuda", compute_type="float16")
    except Exception:
        model = WhisperModel(args.model, device="cpu", compute_type="int8")

    segments, _ = model.transcribe(args.audio, word_timestamps=True)
    words = []
    for seg in segments:
        for w in seg.words:
            txt = w.word.strip()
            if txt:
                words.append({"word": txt, "start": round(w.start, 3), "end": round(w.end, 3)})

    cues = group_words(words, max_words=args.max_words, max_chars=args.max_chars, offset=args.offset)

    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(cues, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OK | words={len(words)} | cues={len(cues)} -> {out_path}")
    for i, c in enumerate(cues, 1):
        print(f"  {i:02d} [{c['start']:5.2f} -> {c['end']:5.2f}] {c['text']}")


if __name__ == "__main__":
    main()
