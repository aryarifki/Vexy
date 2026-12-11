#!/usr/bin/env python3
"""Unified, accurate word-level aligner (VO.wav + VO.tsv -> WORDS.tsv).

Replaces BOTH diverged copies:
  - skills/vox-doc/scripts/align.py
  - skills/vox-doc-sound/scripts/align.py

Key improvements:
- Default model kept at `medium` (preserves full ASR timestamp accuracy).
- Real Needleman-Wunsch sequence alignment with character-similarity scoring
  between script tokens and Whisper words: matched words lock onto their exact
  Whisper timestamps; missing/extra words interpolate ONLY within local anchor
  gaps instead of shifting the rest of the sentence.
- Decodes VO.wav to 16 kHz mono float32 ONCE in memory (eliminates N FFmpeg spawns).
"""
import argparse
import csv
import difflib
import os
import re
import subprocess
import numpy as np

SR = 16000
PUNCT_RE = re.compile(r"[^\w]+", flags=re.UNICODE)


def norm_token(w: str) -> str:
    return PUNCT_RE.sub("", w).casefold()


def load_pcm_16k(vo_path: str) -> np.ndarray:
    p = subprocess.run(
        [
            "ffmpeg", "-v", "error", "-i", vo_path,
            "-ac", "1", "-ar", str(SR), "-f", "f32le", "-",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return np.frombuffer(p.stdout, dtype=np.float32)


def _sim(a: str, b: str) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def align_words(script_words, hits, t0, t1, min_sim=0.55):
    """Align script_words to Whisper hits=[(start, end, word), ...] via DP.

    Matched words inherit exact Whisper (start, end). Unmatched script words
    between matched anchors are distributed by character length strictly inside
    the local [anchor_prev_end, anchor_next_start] gap, preventing downstream drift.
    """
    n = len(script_words)
    if n == 0:
        return []
    m = len(hits)
    if m == 0:
        lengths = [max(1, len(w)) + 1 for w in script_words]
        c = np.cumsum([0] + lengths) / sum(lengths)
        return [(t0 + (t1 - t0) * c[i], t0 + (t1 - t0) * c[i + 1]) for i in range(n)]

    s_norm = [norm_token(w) for w in script_words]
    h_norm = [norm_token(h[2]) for h in hits]

    # Needleman-Wunsch global alignment (gap penalty = -0.35, match score in [-0.5, +1.0])
    gap = -0.35
    dp = [[0.0] * (m + 1) for _ in range(n + 1)]
    bt = [[0] * (m + 1) for _ in range(n + 1)]  # 1=diag, 2=up (skip script), 3=left (skip hit)
    for i in range(1, n + 1):
        dp[i][0] = i * gap
        bt[i][0] = 2
    for j in range(1, m + 1):
        dp[0][j] = j * gap
        bt[0][j] = 3

    for i in range(1, n + 1):
        si = s_norm[i - 1]
        for j in range(1, m + 1):
            sim = _sim(si, h_norm[j - 1])
            sub_score = (2.0 * sim - 1.0)  # +1.0 for exact, +0.1 for 0.55, -1.0 for 0.0
            d_val = dp[i - 1][j - 1] + sub_score
            u_val = dp[i - 1][j] + gap
            l_val = dp[i][j - 1] + gap
            if d_val >= u_val and d_val >= l_val:
                dp[i][j], bt[i][j] = d_val, 1
            elif u_val >= l_val:
                dp[i][j], bt[i][j] = u_val, 2
            else:
                dp[i][j], bt[i][j] = l_val, 3

    # Backtrack to find confident anchors: script_idx -> hit_idx
    anchors = {}
    i, j = n, m
    while i > 0 or j > 0:
        move = bt[i][j]
        if move == 1:
            if _sim(s_norm[i - 1], h_norm[j - 1]) >= min_sim:
                anchors[i - 1] = j - 1
            i -= 1
            j -= 1
        elif move == 2:
            i -= 1
        else:
            j -= 1

    # Assign exact timestamps to anchored words and interpolate gaps locally.
    result = [None] * n
    for si, hi in anchors.items():
        ws = max(t0, min(t1, float(hits[hi][0])))
        we = max(ws, min(t1, float(hits[hi][1])))
        result[si] = (ws, we)

    idx = 0
    while idx < n:
        if result[idx] is not None:
            idx += 1
            continue
        run_start = idx
        while idx < n and result[idx] is None:
            idx += 1
        run_end = idx  # exclusive

        left_t = result[run_start - 1][1] if run_start > 0 else t0
        right_t = result[run_end][0] if run_end < n else t1
        if right_t < left_t:
            right_t = left_t

        span_words = script_words[run_start:run_end]
        lengths = [max(1, len(w)) + 1 for w in span_words]
        c = np.cumsum([0] + lengths) / sum(lengths)
        for k in range(run_end - run_start):
            ws = left_t + (right_t - left_t) * float(c[k])
            we = left_t + (right_t - left_t) * float(c[k + 1])
            result[run_start + k] = (ws, we)

    # Final monotonicity guard
    prev_s = t0
    cleaned = []
    for ws, we in result:
        ws = max(prev_s, ws)
        we = max(ws, we)
        cleaned.append((ws, we))
        prev_s = ws
    return cleaned


def selfcheck():
    # 1. Empty Whisper hits -> proportional fallback within [t0, t1]
    r0 = align_words(["satu", "dua"], [], 0.0, 2.0)
    assert abs(r0[0][0] - 0.0) < 1e-6 and abs(r0[1][1] - 2.0) < 1e-6

    # 2. Missing word in Whisper (missed "besar"): downstream "letusan" stays locked at 2.0-2.5
    hits_missing = [(0.0, 0.5, "tahun"), (0.5, 1.0, "1815"), (2.0, 2.5, "letusan")]
    r1 = align_words(["Tahun", "1815", "besar", "letusan."], hits_missing, 0.0, 2.6)
    assert r1[0] == (0.0, 0.5)
    assert r1[1] == (0.5, 1.0)
    assert r1[2] == (1.0, 2.0)          # interpolated strictly in local gap [1.0, 2.0]
    assert r1[3] == (2.0, 2.5)          # NOT shifted!

    # 3. Extra/hallucinated Whisper word ("eh"): downstream "Tambora" stays locked at 1.4-2.0
    hits_extra = [(0.0, 0.6, "gunung"), (0.7, 0.9, "eh"), (1.4, 2.0, "tambora")]
    r2 = align_words(["Gunung", "Tambora"], hits_extra, 0.0, 2.0)
    assert r2[0] == (0.0, 0.6)
    assert r2[1] == (1.4, 2.0)
    print("align selfcheck ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--vo", default="VO.wav", help="narration wav (default VO.wav)")
    ap.add_argument("--lines", default="VO.tsv", help="VO.tsv: id, start, dur, text")
    ap.add_argument("--out", default="WORDS.tsv", help="output TSV (default WORDS.tsv)")
    ap.add_argument("--lang", default="id", help="ISO language code: id, hi, en, ...")
    ap.add_argument("--model", default="medium", help="Whisper model (default medium for high accuracy)")
    ap.add_argument("--device", default="cpu", choices=("cpu", "cuda", "auto"))
    ap.add_argument("--compute-type", default="int8")
    ap.add_argument("--threads", type=int, default=2, help="CPU threads (default 2 for VM quota)")
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()

    if a.selfcheck:
        return selfcheck()

    from faster_whisper import WhisperModel
    model = WhisperModel(a.model, device=a.device, compute_type=a.compute_type, cpu_threads=a.threads)

    full_audio = load_pcm_16k(a.vo)
    total_samples = len(full_audio)

    with open(a.lines, encoding="utf-8-sig") as f:
        lines = list(csv.DictReader(f, delimiter="\t"))

    rows = []
    for ln in lines:
        s, d = float(ln["start"]), float(ln["dur"])
        win_start = max(0.0, s - 0.1)
        i0 = int(round(win_start * SR))
        i1 = min(total_samples, int(round((win_start + d + 0.2) * SR)))
        chunk = full_audio[i0:i1]

        segs, _ = model.transcribe(
            chunk,
            language=a.lang,
            word_timestamps=True,
            initial_prompt=ln["text"],
            beam_size=5,
            condition_on_previous_text=False,
        )
        hits = [
            (win_start + w.start, win_start + w.end, w.word)
            for g in segs for w in (g.words or [])
        ]
        words = ln["text"].split()
        aligned = align_words(words, hits, s, s + d)
        for i, (ws, we) in enumerate(aligned):
            rows.append((ln["id"], i, round(ws, 3), round(we, 3), words[i]))
        print(f"line {ln['id']}: {len(words)} script / {len(hits)} heard", flush=True)

    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["line", "i", "start", "end", "word"])
        w.writerows(rows)
    print(f"wrote {a.out} ({len(rows)} words)")


if __name__ == "__main__":
    main()