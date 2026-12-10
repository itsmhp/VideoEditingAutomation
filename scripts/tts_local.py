"""
Offline Neural TTS + Exact Concat Caption Generator (Kokoro-ONNX — 100% Free, Offline & Unlimited)

Usage:
  python scripts/tts_local.py --text "Your story here." --voice british-doc --out projects/demo/voiceover
  python scripts/tts_local.py --file script.txt --voice us-warm --speed 0.94 --offset 0.4 --out projects/demo/voiceover
  python scripts/tts_local.py --list-presets
"""

import argparse
import json
import pathlib
import re
import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

ROOT = pathlib.Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT / "models" / "kokoro" / "kokoro-v1.0.onnx"
VOICES_PATH = ROOT / "models" / "kokoro" / "voices-v1.0.bin"

PRESETS = {
    "british-doc": ("bm_george", "en-gb"),    # British male, refined documentary (closest to Hidden Wonders)
    "british-calm": ("bm_lewis", "en-gb"),    # British male, deep & reflective
    "british-female": ("bf_emma", "en-gb"),   # British female, clear & expressive
    "us-warm": ("am_michael", "en-us"),       # US male, warm storyteller
    "us-deep": ("am_fenrir", "en-us"),        # US male, deep cinematic
    "us-female": ("af_heart", "en-us"),       # US female, warm & natural
}


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def split_phrases(text: str, max_words: int = 8) -> list[tuple[str, float]]:
    """Split text into natural spoken phrases with trailing pause duration (seconds)."""
    # Split on sentence-ending punctuation first, keeping punctuation
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text.strip()) if s.strip()]
    phrases: list[tuple[str, float]] = []

    for sent in sentences:
        # Further split long sentences at commas/dashes
        subparts = [p.strip() for p in re.split(r"(?<=[,;—])\s+", sent) if p.strip()]
        for i, part in enumerate(subparts):
            words = part.split()
            is_last_sub = i == len(subparts) - 1
            if len(words) <= max_words:
                pause = 0.40 if is_last_sub else 0.18
                phrases.append((part, pause))
            else:
                # Balance into chunks of <= max_words
                for j in range(0, len(words), max_words):
                    chunk = " ".join(words[j : j + max_words])
                    is_last_chunk = (j + max_words >= len(words)) and is_last_sub
                    pause = 0.40 if is_last_chunk else 0.08
                    phrases.append((chunk, pause))
    return phrases


def generate(text: str, preset_or_voice: str, speed: float, offset: float, max_words: int, out_prefix: pathlib.Path):
    if not MODEL_PATH.exists() or not VOICES_PATH.exists():
        raise SystemExit(f"Kokoro model files missing in {MODEL_PATH.parent}")

    if preset_or_voice in PRESETS:
        voice, lang = PRESETS[preset_or_voice]
    else:
        voice = preset_or_voice
        lang = "en-gb" if voice.startswith(("bm_", "bf_")) else "en-us"

    kokoro = Kokoro(str(MODEL_PATH), str(VOICES_PATH))
    phrases = split_phrases(text, max_words=max_words)

    audio_chunks: list[np.ndarray] = []
    captions: list[dict] = []
    sample_rate = 24000
    cursor = 0.0

    for phrase, pause_s in phrases:
        samples, sr = kokoro.create(phrase, voice=voice, speed=speed, lang=lang)
        sample_rate = sr
        dur = len(samples) / sr
        captions.append({
            "start": round(cursor + offset, 3),
            "end": round(cursor + dur + offset, 3),
            "text": phrase,
        })
        audio_chunks.append(samples.astype(np.float32))
        cursor += dur

        if pause_s > 0:
            silence = np.zeros(int(sr * pause_s), dtype=np.float32)
            audio_chunks.append(silence)
            cursor += pause_s

    full_audio = np.concatenate(audio_chunks) if audio_chunks else np.zeros(1, dtype=np.float32)

    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    wav_path = out_prefix.with_suffix(".wav")
    srt_path = out_prefix.with_suffix(".srt")
    json_path = out_prefix.parent / f"{out_prefix.stem}_captions.json"

    sf.write(str(wav_path), full_audio, sample_rate)

    srt_lines = []
    for idx, cap in enumerate(captions, 1):
        srt_lines.append(f"{idx}\n{format_srt_time(cap['start'])} --> {format_srt_time(cap['end'])}\n{cap['text']}\n")
    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
    json_path.write_text(json.dumps(captions, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"OK | voice={voice} ({lang}) | duration={cursor:.2f}s | captions={len(captions)}")
    print(f"Audio:  {wav_path}")
    print(f"SRT:    {srt_path}")
    print(f"Concat: {json_path}")


def main():
    parser = argparse.ArgumentParser(description="Offline Kokoro-ONNX Neural TTS + Concat Caption Generator")
    parser.add_argument("--text", help="Script text directly")
    parser.add_argument("--file", help="Path to UTF-8 script text file")
    parser.add_argument("--voice", default="british-doc", help="Preset name or Kokoro voice ID (e.g. bm_george)")
    parser.add_argument("--speed", type=float, default=0.94, help="Speaking speed (default 0.94 for calm pacing)")
    parser.add_argument("--offset", type=float, default=0.4, help="Timeline start offset in seconds for captions")
    parser.add_argument("--max-words", type=int, default=8, help="Max words per caption phrase")
    parser.add_argument("--out", default="output/voiceover", help="Output path prefix (without extension)")
    parser.add_argument("--list-presets", action="store_true", help="List built-in voice presets")
    args = parser.parse_args()

    if args.list_presets:
        for k, (v, l) in PRESETS.items():
            print(f"{k:16s} -> {v:12s} ({l})")
        return

    if args.file:
        text = pathlib.Path(args.file).read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    else:
        raise SystemExit("Provide --text or --file")

    generate(text, args.voice, args.speed, args.offset, args.max_words, pathlib.Path(args.out))


if __name__ == "__main__":
    main()
