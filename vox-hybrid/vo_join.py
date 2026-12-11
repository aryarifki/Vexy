#!/usr/bin/env python3
"""takes/NN.wav + LINES.tsv -> VO.wav + VO.tsv (48 kHz, click-free, exact TSV duration).

Drop-in replacement for Vox-Documentary/skills/vox-doc-sound/scripts/vo_join.py.

Key fixes:
- 48,000 Hz output with polyphase resampling (scipy.signal.resample_poly / FFmpeg soxr).
- 8 ms Hann micro fade-in/out after silence trimming (click-free joins for Vexy G5).
- Gap is inserted ONLY between lines (never after the final line by default),
  so VO.wav duration matches `last_row.start + last_row.dur` in VO.tsv exactly.
"""
import argparse
import csv
import math
import subprocess
import re
import sys
import wave
from pathlib import Path
import numpy as np

SR = 48000
FLOOR = 0.004          # below this |amplitude| counts as silence
FADE_MS = 8.0          # micro-fade duration in ms to prevent click/pop at joins


def read_wav(path: Path):
    try:
        import soundfile as sf
        x, sr = sf.read(str(path), dtype="float32")
        if x.ndim > 1:
            x = x.mean(axis=1)
        return x, int(sr)
    except ImportError:
        with wave.open(str(path), "rb") as wf:
            sr = wf.getframerate()
            ch = wf.getnchannels()
            sw = wf.getsampwidth()
            raw = wf.readframes(wf.getnframes())
        if sw == 2:
            x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        elif sw == 4:
            x = np.frombuffer(raw, dtype=np.int32).astype(np.float32) / 2147483648.0
        else:
            raise ValueError(f"Unsupported WAV sample width {sw} in {path}; install soundfile")
        if ch > 1:
            x = x.reshape(-1, ch).mean(axis=1)
        return x, int(sr)


def write_wav(path: Path, data: np.ndarray, sr: int):
    clipped = np.clip(data, -1.0, 1.0)
    try:
        import soundfile as sf
        sf.write(str(path), clipped, sr, subtype="PCM_16")
    except ImportError:
        pcm16 = (clipped * 32767.0).astype(np.int16)
        with wave.open(str(path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sr)
            wf.writeframes(pcm16.tobytes())


def resample_audio(x: np.ndarray, src_sr: int, dst_sr: int) -> np.ndarray:
    if src_sr == dst_sr or len(x) == 0:
        return x.astype(np.float32, copy=False)
    try:
        from scipy.signal import resample_poly
        g = math.gcd(src_sr, dst_sr)
        return resample_poly(x, dst_sr // g, src_sr // g).astype(np.float32)
    except ImportError:
        p = subprocess.run(
            [
                "ffmpeg", "-v", "error",
                "-f", "f32le", "-ar", str(src_sr), "-ac", "1", "-i", "-",
                "-af", f"aresample={dst_sr}:resampler=soxr",
                "-f", "f32le", "-ar", str(dst_sr), "-ac", "1", "-",
            ],
            input=x.astype(np.float32).tobytes(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True,
        )
        return np.frombuffer(p.stdout, dtype=np.float32).copy()


def trim_and_fade(a: np.ndarray, sr: int = SR, fade_ms: float = FADE_MS) -> np.ndarray:
    loud = np.abs(a) > FLOOR
    if not loud.any():
        return a[:0]
    out = a[np.argmax(loud):len(a) - np.argmax(loud[::-1])].copy()
    n_fade = min(int(round(sr * fade_ms / 1000.0)), len(out) // 2)
    if n_fade > 1:
        ramp = 0.5 * (1.0 - np.cos(np.linspace(0.0, np.pi, n_fade, dtype=np.float32)))
        out[:n_fade] *= ramp
        out[-n_fade:] *= ramp[::-1]
    return out


def join_tracks(items, sr=SR, fade_ms=FADE_MS, trailing_gap=0.0):
    """Join list of (id, text, gap, audio_array, src_sr) -> (joined_audio, tsv_rows, total_sec)."""
    track, out, t = [], [], 0.0
    n = len(items)
    for idx, (lid, text, gap, x, src_sr) in enumerate(items):
        x = resample_audio(x, src_sr, sr)
        x = trim_and_fade(x, sr=sr, fade_ms=fade_ms)
        dur = len(x) / sr
        if dur == 0:
            print(f"WARNING: take {lid!r} is silent after trim (dur=0); check recording/TTS take", file=sys.stderr)
        out.append((lid, round(t, 3), round(dur, 3), text))
        track.append(x)
        t += dur
        # Insert gap ONLY between lines (not after final line unless trailing_gap > 0).
        if idx < n - 1:
            gap_samples = int(round(max(0.0, gap) * sr))
        else:
            gap_samples = int(round(max(0.0, trailing_gap) * sr))
        if gap_samples > 0:
            track.append(np.zeros(gap_samples, np.float32))
            t += gap_samples / sr
    joined = np.concatenate(track) if track else np.zeros(0, np.float32)
    return joined, out, t


def selfcheck():
    z = np.zeros(200, np.float32)
    sig = np.ones(48000, np.float32) * 0.5  # 1.0s at 48 kHz
    trimmed = trim_and_fade(np.concatenate([z, sig, z]), sr=48000, fade_ms=8.0)
    assert len(trimmed) == 48000
    assert trimmed[0] == 0.0 and trimmed[-1] == 0.0
    rs = resample_audio(sig[:24000], 24000, 48000)
    assert abs(len(rs) - 48000) <= 2
    joined, rows, total = join_tracks([
        ("01", "satu", 0.5, sig, 48000),
        ("02", "dua", 0.5, sig, 48000),
    ], sr=48000, trailing_gap=0.0)
    # 1.0s + 0.5s gap + 1.0s = 2.5s exact; last row end = 1.5 + 1.0 = 2.5s
    assert abs(len(joined) / 48000 - 2.5) < 1e-6
    assert abs((rows[-1][1] + rows[-1][2]) - total) < 1e-3
    _, rows_s, _ = join_tracks([("01","hening",0.5,np.zeros(4800,np.float32),48000)], sr=48000)
    assert rows_s[0][2] == 0.0
    print("vo_join selfcheck ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("takes", nargs="?", help="folder with one wav per line, named by id (01.wav ...)")
    ap.add_argument("lines", nargs="?", help="LINES.tsv: id, text, gap")
    ap.add_argument("--out", default="VO", help="writes <out>.wav and <out>.tsv")
    ap.add_argument("--sr", type=int, default=SR, help="output sample rate (default 48000)")
    ap.add_argument("--fade-ms", type=float, default=FADE_MS, help="micro fade-in/out ms (default 8.0)")
    ap.add_argument("--trailing-gap", type=float, default=0.0,
                    help="optional silence after final line (default 0.0 so VO.wav matches VO.tsv end)")
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()

    if a.selfcheck:
        return selfcheck()
    if not a.takes or not a.lines:
        ap.error("takes and lines arguments are required")

    with open(a.lines, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))

    items = []
    for r in rows:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", r["id"] or ""):
            raise SystemExit(f"unsafe line id {r['id']!r}")
        x, sr = read_wav(Path(a.takes) / f"{r['id']}.wav")
        gap = float(r.get("gap") or 0.4)
        items.append((r["id"], r["text"], gap, x, sr))

    joined, out, t = join_tracks(items, sr=a.sr, fade_ms=a.fade_ms, trailing_gap=a.trailing_gap)
    write_wav(Path(f"{a.out}.wav"), joined, a.sr)
    with open(f"{a.out}.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "start", "dur", "text"])
        w.writerows(out)
    print(f"wrote {a.out}.wav ({t:.3f}s, {a.sr}Hz, {len(out)} lines) and {a.out}.tsv")


if __name__ == "__main__":
    main()