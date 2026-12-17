"""Clone a voice on CPU and narrate a script (for GitHub Actions / this machine).

usage:
  python scripts/tts_clone.py --script projects/<p>/script.txt --ref voice/ref.wav \
      --out out/narration.wav [--engine xtts] [--language en] [--max-chars N] [--ref-seconds 15]

- Splits the script into sentences, synthesises each with the reference voice, and
  concatenates with a short pause so the timing stays natural.
- XTTS-v2 is CPU-capable but has a per-call text limit, hence the sentence split.
- Output is the bare voice (like projects/*/audio/narration.wav); mix_audio.py
  normalises loudness later, so raw level here does not matter.

License: XTTS-v2 weights are under the Coqui Public Model License (non-commercial).
Use OpenVoice (MIT) instead if the videos are monetised.
"""
import argparse
import os
import re
import subprocess
import tempfile
import wave

SENT_MAX = 220  # characters; XTTS truncates long prompts


def split_sentences(text: str, max_chars: int) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if max_chars and max_chars > 0:
        text = text[:max_chars]
    out: list[str] = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        s = s.strip()
        while len(s) > SENT_MAX:  # break a very long sentence on a comma/space
            cut = s.rfind(", ", 0, SENT_MAX)
            if cut < 40:
                cut = s.rfind(" ", 0, SENT_MAX)
            if cut < 40:
                cut = SENT_MAX
            out.append(s[:cut].strip())
            s = s[cut:].lstrip(", ")
        if s:
            out.append(s)
    return out


def trim_wav(src: str, seconds: float) -> str:
    """Return a path to the first `seconds` of a wav, or the original if it isn't wav."""
    try:
        with wave.open(src) as w:
            if w.getnframes() / w.getframerate() <= seconds:
                return src
            params = w.getparams()
            frames = w.readframes(int(seconds * w.getframerate()))
        fd, tmp = tempfile.mkstemp(suffix=".wav")
        os.close(fd)
        with wave.open(tmp, "wb") as o:
            o.setnchannels(params.nchannels)
            o.setsampwidth(params.sampwidth)
            o.setframerate(params.framerate)
            o.writeframes(frames)
        print(f"reference trimmed to {seconds:.0f}s -> {tmp}")
        return tmp
    except (wave.Error, EOFError):
        print("reference is not a plain wav; passing it through as-is")
        return src


def concat_wavs(paths: list[str], out: str, gap_ms: int = 280) -> None:
    with wave.open(paths[0]) as w:
        ch, sw, fr = w.getnchannels(), w.getsampwidth(), w.getframerate()
    silence = b"\x00" * (int(fr * gap_ms / 1000) * sw * ch)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with wave.open(out, "wb") as o:
        o.setnchannels(ch)
        o.setsampwidth(sw)
        o.setframerate(fr)
        for i, p in enumerate(paths):
            with wave.open(p) as w:
                o.writeframes(w.readframes(w.getnframes()))
            if i != len(paths) - 1:
                o.writeframes(silence)
    total = os.path.getsize(out) / max(1, fr * sw * ch)
    print(f"wrote {out}  (~{total:.1f}s)")


def time_compress(path: str, speed: float) -> None:
    """Speed the whole file up without changing pitch (FFmpeg atempo, chained if needed).

    XTTS narrates slower than the reference (~129 wpm vs 188), so a speed around 1.2-1.3
    brings pace and pauses to target. Run align.py again afterwards.
    """
    if abs(speed - 1.0) < 1e-3:
        return
    factors, s = [], speed
    while s > 2.0:  # atempo accepts 0.5-2.0 per stage
        factors.append(2.0); s /= 2.0
    while s < 0.5:
        factors.append(0.5); s /= 0.5
    factors.append(s)
    chain = ",".join(f"atempo={f:g}" for f in factors)
    tmp = path + ".speed.wav"
    subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", path, "-filter:a", chain, tmp], check=True)
    os.replace(tmp, path)
    with wave.open(path) as w:
        print(f"speed x{speed:g} ({chain}) -> {w.getnframes() / w.getframerate():.1f}s")


def synth_xtts(chunks: list[str], ref: str, language: str, tmp: str) -> list[str]:
    from TTS.api import TTS

    print("loading xtts_v2 (downloads ~1.8 GB on first run)...", flush=True)
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2", progress_bar=False)
    tts.to("cpu")
    paths = []
    for i, text in enumerate(chunks):
        p = os.path.join(tmp, f"{i:03d}.wav")
        tts.tts_to_file(text=text, speaker_wav=ref, language=language, file_path=p)
        print(f"  [{i + 1}/{len(chunks)}] {text[:70]}", flush=True)
        paths.append(p)
    return paths


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--engine", default="xtts", choices=["xtts"])
    ap.add_argument("--language", default="en")
    ap.add_argument("--max-chars", type=int, default=0, help="0 = whole script (use small N for a test)")
    ap.add_argument("--ref-seconds", type=float, default=15.0)
    ap.add_argument("--speed", type=float, default=1.0, help="pitch-preserving speed-up (XTTS is ~129 wpm; ~1.25 targets 188)")
    a = ap.parse_args()

    if not os.path.exists(a.ref):
        raise SystemExit(f"reference not found: {a.ref}")
    chunks = split_sentences(open(a.script, encoding="utf-8").read(), a.max_chars)
    if not chunks:
        raise SystemExit("script is empty")
    print(f"{len(chunks)} sentence(s), {sum(map(len, chunks))} chars, engine={a.engine}")

    ref = trim_wav(a.ref, a.ref_seconds)
    tmp = tempfile.mkdtemp(prefix="tts-")
    paths = synth_xtts(chunks, ref, a.language, tmp)
    concat_wavs(paths, a.out)
    time_compress(a.out, a.speed)


if __name__ == "__main__":
    main()