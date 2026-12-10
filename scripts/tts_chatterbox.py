"""
Chatterbox Pro-Directed TTS (GPU Local — Free, Unlimited, Beat-Directed Prosody + Voice Cloning)

Supports beat-level storytelling scripts with exact pause & tone tags:
  [calm] Have you ever walked past a house at two in the morning, and noticed a single porch light still burning? [pause:0.92]
  [calm] Most people assume someone just forgot to flip the switch. [pause:0.42]
  [soft] Maybe. [pause:0.72]
  [warm] Or maybe, someone inside couldn't sleep until a key turned in the lock. [pause:0.90]

Tone presets:
  [calm]     -> exaggeration=0.35, cfg_weight=0.75, gain=1.00
  [soft]     -> exaggeration=0.25, cfg_weight=0.78, gain=0.88
  [warm]     -> exaggeration=0.48, cfg_weight=0.75, gain=1.05
  [emphasis] -> exaggeration=0.58, cfg_weight=0.72, gain=1.08

Usage (use .venv-tts):
  .venv-tts\Scripts\python.exe scripts\tts_chatterbox.py --file script.txt --ref projects\the-light-left-on\assets\voice_samples\ref_hidden_wonders_clean.wav --out projects\episode-02\voiceover
"""

import argparse
import json
import pathlib
import re
import numpy as np
import soundfile as sf
import torch
from chatterbox.tts import ChatterboxTTS

TONE_PROFILES = {
    "calm":     {"exaggeration": 0.35, "cfg_weight": 0.75, "temperature": 0.62, "gain": 1.00},
    "soft":     {"exaggeration": 0.25, "cfg_weight": 0.78, "temperature": 0.58, "gain": 0.88},
    "warm":     {"exaggeration": 0.48, "cfg_weight": 0.75, "temperature": 0.65, "gain": 1.04},
    "emphasis": {"exaggeration": 0.58, "cfg_weight": 0.72, "temperature": 0.68, "gain": 1.08},
}


def format_srt_time(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def parse_beats(raw_text: str, default_pause: float = 0.45) -> list[dict]:
    """
    Parse either:
      - Beat-directed lines with optional [tone] and [pause:X.XX] tags, OR
      - Plain prose (auto-split into sentences with smart documentary pauses).
    """
    lines = [ln.strip() for ln in raw_text.strip().splitlines() if ln.strip()]
    has_tags = any(re.search(r"\[(calm|soft|warm|emphasis|pause:[0-9.]+)\]", ln, re.I) for ln in lines)

    beats: list[dict] = []
    if has_tags:
        for ln in lines:
            tone = "calm"
            m_tone = re.match(r"^\[(calm|soft|warm|emphasis)\]\s*", ln, re.I)
            if m_tone:
                tone = m_tone.group(1).lower()
                ln = ln[m_tone.end():].strip()

            pause = default_pause
            m_pause = re.search(r"\s*\[pause:([0-9.]+)\]\s*$", ln, re.I)
            if m_pause:
                pause = float(m_pause.group(1))
                ln = ln[:m_pause.start()].strip()

            if ln:
                beats.append({"text": ln, "tone": tone, "pause": pause})
        return beats

    # Plain text auto-direction: split sentences and assign smart pauses
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", " ".join(lines)) if s.strip()]
    for i, s in enumerate(sentences):
        words = s.split()
        if len(words) <= 2:
            # Dramatic short pivot (e.g. "Maybe.")
            beats.append({"text": s, "tone": "soft", "pause": 0.72})
        elif s.endswith("?"):
            # Reflective hook question
            beats.append({"text": s, "tone": "calm", "pause": 0.88})
        elif i == len(sentences) - 1:
            # Final emotional line
            beats.append({"text": s, "tone": "warm", "pause": 0.0})
        else:
            beats.append({"text": s, "tone": "calm", "pause": default_pause})
    return beats


def split_caption_lines(sentence: str, max_words: int = 7) -> list[str]:
    words = sentence.split()
    if len(words) <= max_words:
        return [sentence]
    parts = [p.strip() for p in re.split(r"(?<=[,;—])\s+", sentence) if p.strip()]
    out: list[str] = []
    for p in parts:
        pw = p.split()
        if len(pw) <= max_words:
            out.append(p)
        else:
            for i in range(0, len(pw), max_words):
                out.append(" ".join(pw[i : i + max_words]))
    return out


def polish_segment(samples: np.ndarray, sr: int, target_rms: float = 0.135, gain: float = 1.0) -> np.ndarray:
    """Trim dead tail silence, match consistent RMS loudness, and apply 15ms micro-fades."""
    # Gentle trim of trailing/leading near-silence
    abs_s = np.abs(samples)
    peak = float(abs_s.max()) if len(abs_s) else 0.0
    if peak > 1e-4:
        mask = abs_s > peak * 0.015
        if np.any(mask):
            idx = np.where(mask)[0]
            pad = int(sr * 0.03)
            s0 = max(0, idx[0] - pad)
            s1 = min(len(samples), idx[-1] + pad)
            samples = samples[s0:s1]

    # Normalize RMS cleanly
    rms = float(np.sqrt(np.mean(samples ** 2))) if len(samples) else 0.0
    if rms > 1e-4:
        samples = samples * (target_rms / rms) * gain
    samples = np.clip(samples, -0.96, 0.96)

    # 15ms smooth edge fade to eliminate clicks
    fade_n = min(int(sr * 0.015), len(samples) // 4)
    if fade_n > 1:
        ramp = np.linspace(0.0, 1.0, fade_n, dtype=np.float32)
        samples[:fade_n] *= ramp
        samples[-fade_n:] *= ramp[::-1]
    return samples.astype(np.float32)


def generate(
    raw_text: str,
    ref_audio: str | None,
    default_pause: float,
    offset: float,
    out_prefix: pathlib.Path,
):
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Loading ChatterboxTTS on {device}...")
    model = ChatterboxTTS.from_pretrained(device=device)

    beats = parse_beats(raw_text, default_pause=default_pause)
    audio_chunks: list[np.ndarray] = []
    captions: list[dict] = []
    sr = model.sr
    cursor = 0.0

    for idx, beat in enumerate(beats, 1):
        prof = TONE_PROFILES.get(beat["tone"], TONE_PROFILES["calm"])
        print(f"  [{idx}/{len(beats)}] [{beat['tone']}] {beat['text']} (pause={beat['pause']}s)")
        kwargs = {
            "exaggeration": prof["exaggeration"],
            "cfg_weight": prof["cfg_weight"],
            "temperature": prof["temperature"],
        }
        if ref_audio:
            kwargs["audio_prompt_path"] = ref_audio

        wav_tensor = model.generate(beat["text"], **kwargs)
        raw_samples = wav_tensor.squeeze().detach().cpu().numpy().astype(np.float32)
        samples = polish_segment(raw_samples, sr, gain=prof["gain"])
        dur = len(samples) / sr

        sublines = split_caption_lines(beat["text"])
        total_chars = max(sum(len(x) for x in sublines), 1)
        sub_cursor = cursor
        for sub in sublines:
            sub_dur = dur * (len(sub) / total_chars)
            captions.append({
                "start": round(sub_cursor + offset, 3),
                "end": round(sub_cursor + sub_dur + offset, 3),
                "text": sub,
            })
            sub_cursor += sub_dur

        audio_chunks.append(samples)
        cursor += dur

        if beat["pause"] > 0 and idx < len(beats):
            audio_chunks.append(np.zeros(int(sr * beat["pause"]), dtype=np.float32))
            cursor += beat["pause"]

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

    print(f"OK | device={device} | duration={cursor:.2f}s | beats={len(beats)} | captions={len(captions)}")
    print(f"Audio:  {wav_path}")
    print(f"SRT:    {srt_path}")
    print(f"Concat: {json_path}")


def main():
    parser = argparse.ArgumentParser(description="Chatterbox Pro-Directed GPU TTS + Voice Cloning")
    parser.add_argument("--text", help="Script text directly")
    parser.add_argument("--file", help="Path to UTF-8 script file (supports [calm]/[soft]/[warm]/[emphasis] and [pause:X])")
    parser.add_argument("--ref", default=None, help="Clean 10-15s WAV reference audio path for voice cloning")
    parser.add_argument("--pause", type=float, default=0.45, help="Default pause between sentences (seconds)")
    parser.add_argument("--offset", type=float, default=0.4, help="Timeline start offset in seconds for captions")
    parser.add_argument("--out", default="output/voiceover", help="Output path prefix (without extension)")
    args = parser.parse_args()

    if args.file:
        text = pathlib.Path(args.file).read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    else:
        raise SystemExit("Provide --text or --file")

    generate(text, args.ref, args.pause, args.offset, pathlib.Path(args.out))


if __name__ == "__main__":
    main()
