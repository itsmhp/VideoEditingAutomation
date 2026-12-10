"""
F5-TTS Local Zero-Shot Voice Cloning + Concat Caption Generator (GPU — 100% Free & Unlimited)

Generates natural, connected narration per paragraph (never chopped per word) using a clean
5-7s reference audio + verbatim reference transcript.

Usage (use .venv-tts):
  .venv-tts\Scripts\python.exe scripts\tts_f5.py --file script.txt --speed 1.08 --out projects\episode-02\voiceover
"""

import argparse
import json
import pathlib
import re
import numpy as np
import soundfile as sf
from f5_tts.api import F5TTS

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_REF_WAV = ROOT / "projects" / "the-light-left-on" / "assets" / "voice_samples" / "ref_hw_mid_6s.wav"
DEFAULT_REF_TEXT = "Think about the quiet ways people say I care about you, without ever using the words."


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def split_paragraphs(raw_text: str) -> list[str]:
    """Split on blank lines so each 2-4 sentence paragraph renders in one connected flow."""
    blocks = [b.strip() for b in re.split(r"\n\s*\n", raw_text.strip()) if b.strip()]
    return [re.sub(r"\s+", " ", b) for b in blocks]


def split_caption_phrases(paragraph: str, max_words: int = 7) -> list[str]:
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", paragraph) if s.strip()]
    out: list[str] = []
    for sent in sentences:
        if len(sent.split()) <= max_words:
            out.append(sent)
            continue
        parts = [p.strip() for p in re.split(r"(?<=[,;—])\s+|\.{3}\s*", sent) if p.strip()]
        for p in parts:
            pw = p.split()
            if len(pw) <= max_words:
                out.append(p)
            else:
                for i in range(0, len(pw), max_words):
                    out.append(" ".join(pw[i : i + max_words]))
    return out


def generate(
    raw_text: str,
    ref_wav: str,
    ref_text: str,
    speed: float,
    para_pause: float,
    offset: float,
    out_prefix: pathlib.Path,
):
    f5 = F5TTS(device="cuda")
    paragraphs = split_paragraphs(raw_text)

    audio_chunks: list[np.ndarray] = []
    captions: list[dict] = []
    sr = 24000
    cursor = 0.0

    for idx, para in enumerate(paragraphs, 1):
        print(f"  [{idx}/{len(paragraphs)}] {para[:80]}...")
        wav, sr, _ = f5.infer(
            ref_file=ref_wav,
            ref_text=ref_text,
            gen_text=para,
            speed=speed,
            nfe_step=32,
            cfg_strength=2.0,
            remove_silence=False,
        )
        samples = wav.astype(np.float32)
        dur = len(samples) / sr

        phrases = split_caption_phrases(para)
        total_chars = max(sum(len(x) for x in phrases), 1)
        sub_cursor = cursor
        for ph in phrases:
            sub_dur = dur * (len(ph) / total_chars)
            captions.append({
                "start": round(sub_cursor + offset, 3),
                "end": round(sub_cursor + sub_dur + offset, 3),
                "text": ph,
            })
            sub_cursor += sub_dur

        audio_chunks.append(samples)
        cursor += dur

        if para_pause > 0 and idx < len(paragraphs):
            audio_chunks.append(np.zeros(int(sr * para_pause), dtype=np.float32))
            cursor += para_pause

    full_audio = np.concatenate(audio_chunks) if audio_chunks else np.zeros(1, dtype=np.float32)

    out_prefix.parent.mkdir(parents=True, exist_ok=True)
    wav_path = out_prefix.with_suffix(".wav")
    srt_path = out_prefix.with_suffix(".srt")
    json_path = out_prefix.parent / f"{out_prefix.stem}_captions.json"

    sf.write(str(wav_path), full_audio, sr)

    srt_lines = []
    for i, cap in enumerate(captions, 1):
        srt_lines.append(f"{i}\n{format_srt_time(cap['start'])} --> {format_srt_time(cap['end'])}\n{cap['text']}\n")
    srt_path.write_text("\n".join(srt_lines), encoding="utf-8")
    json_path.write_text(json.dumps(captions, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"OK | speed={speed} | duration={cursor:.2f}s | paragraphs={len(paragraphs)} | captions={len(captions)}")
    print(f"Audio:  {wav_path}")
    print(f"SRT:    {srt_path}")
    print(f"Concat: {json_path}")


def main():
    parser = argparse.ArgumentParser(description="F5-TTS Whole-Paragraph GPU Voice Cloning + Concat Captions")
    parser.add_argument("--text", help="Script text directly (blank line separates paragraphs)")
    parser.add_argument("--file", help="Path to UTF-8 script text file")
    parser.add_argument("--ref-wav", default=str(DEFAULT_REF_WAV), help="Clean 5-8s reference WAV")
    parser.add_argument("--ref-text", default=DEFAULT_REF_TEXT, help="Exact verbatim transcript of reference WAV")
    parser.add_argument("--speed", type=float, default=1.08, help="Speaking speed (default 1.08)")
    parser.add_argument("--para-pause", type=float, default=0.75, help="Pause between paragraphs (seconds)")
    parser.add_argument("--offset", type=float, default=0.4, help="Timeline start offset in seconds for captions")
    parser.add_argument("--out", default="output/voiceover", help="Output path prefix (without extension)")
    args = parser.parse_args()

    if args.file:
        text = pathlib.Path(args.file).read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    else:
        raise SystemExit("Provide --text or --file")

    generate(text, args.ref_wav, args.ref_text, args.speed, args.para_pause, args.offset, pathlib.Path(args.out))


if __name__ == "__main__":
    main()
