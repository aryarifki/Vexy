#!/usr/bin/env python3
"""cues.tsv + VO.wav -> mix.wav (two-pass linear loudnorm, exact whole-word cue resolver).

Drop-in replacement for Vox-Documentary/skills/vox-doc-sound/scripts/mix.py.

Key fixes:
- Exact whole-word & multi-word phrase matching (case-insensitive, punctuation-stripped)
  in `Resolver`, eliminating false substring matches (e.g., "in" matching "Indonesia").
  Explicit `sub:<text>` opt-in available if substring matching is truly needed.
- `--tail` defaults to 0.0s so `mix.wav` matches `VO.wav` and `BEATS.tsv` duration.
- Two-pass linear EBU R128 `loudnorm` (I=-14 LUFS, TP=-1.5 dBTP, LRA=11).
"""
import argparse
import csv
import json
import os
import re
import subprocess
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUNCT_RE = re.compile(r"[^\w]+", flags=re.UNICODE)


def tsv(path):
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def norm_word(w: str) -> str:
    return PUNCT_RE.sub("", w).casefold()


class Resolver:
    """Turns an `at` value into seconds using exact whole-word / phrase matching."""

    def __init__(self, lines=None, words=None):
        self.lines = {r["id"]: float(r["start"]) for r in lines or []}
        self.words = [(float(r["start"]), norm_word(r["word"])) for r in words or []]
        self.pos = 0

    def __call__(self, at):
        at = at.strip()
        m = re.fullmatch(r"(.+?)([+-]\d+(?:\.\d+)?)?", at)
        base, off = m.group(1).strip(), float(m.group(2) or 0)

        if not base.startswith(("w:", "sub:", "@")):
            try:
                return max(0.0, float(base) + off)
            except ValueError:
                pass

        if base.startswith("@"):
            key = base[1:]
            if key not in self.lines:
                raise SystemExit(f"cue {at!r}: no VO line {key} (pass --lines VO.tsv)")
            return max(0.0, self.lines[key] + off)

        allow_sub = False
        if base.startswith("sub:"):
            allow_sub = True
            base = base[4:].strip()
        elif base.startswith("w:"):
            base = base[2:].strip()

        tokens = [norm_word(tok) for tok in base.split() if norm_word(tok)]
        if not tokens:
            raise SystemExit(f"cue {at!r}: empty word token after normalization")

        n_tok = len(tokens)
        limit = len(self.words) - n_tok + 1
        for k in range(self.pos, max(self.pos, limit)):
            if n_tok == 1:
                w = self.words[k][1]
                hit = (tokens[0] in w) if allow_sub else (w == tokens[0])
            else:
                window = [self.words[k + j][1] for j in range(n_tok)]
                hit = (
                    all(t in w for t, w in zip(tokens, window))
                    if allow_sub else (window == tokens)
                )
            if hit:
                self.pos = k + n_tok
                return max(0.0, self.words[k][0] + off)

        raise SystemExit(
            f"cue {at!r}: word/phrase not found after word #{self.pos} "
            f"(pass --words WORDS.tsv, keep cues in script order)"
        )


def catalog():
    p = os.path.join(KIT, "CATALOG.tsv")
    if not os.path.exists(p):
        return {}
    return {r["file"]: (float(r["peak"] or 0), float(r.get("level_offset") or 0)) for r in tsv(p)}


def media_len(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True,
    ).stdout
    return float(out.strip())


def parse_loudnorm_json(stderr: str) -> dict:
    blocks = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", stderr, flags=re.S)
    if not blocks:
        raise RuntimeError("Could not parse loudnorm pass-1 JSON from FFmpeg stderr")
    return json.loads(blocks[-1])


def build_filter_graph(cues, vo, dur, dip, loudnorm_spec):
    cmd, parts, sfx = ["ffmpeg", "-y", "-hide_banner"], [], []
    labels = [c["label"] for c in cues]
    for i, c in enumerate(cues):
        path = c["file"] if os.path.isabs(c["file"]) else os.path.join(KIT, c["file"])
        assert os.path.exists(path), f"cue {c['label']}: file missing {path}"
        gain, fi, fo = float(c["gain_db"]), float(c["fade_in"] or 0), float(c["fade_out"] or 0)
        if c["kind"] == "loop":
            d = dur - c["t"] if c["dur"] in ("all", "") else float(c["dur"])
            cmd += ["-stream_loop", "-1", "-i", path]
            f = [f"atrim=0:{d:.3f}", "asetpts=N/SR/TB"]
            if fi:
                f.append(f"afade=t=in:st=0:d={fi}")
            if fo:
                f.append(f"afade=t=out:st={max(0, d - fo):.3f}:d={fo}")
        else:
            cmd += ["-i", path]
            f = []
        f += ["aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo", f"volume={gain}dB"]
        if c["label"] == "bed" and dip is not None:
            f.append(f"volume='1-0.62*exp(-pow((t-{dip})/0.85,2))':eval=frame")
        if c["t"] > 0:
            f.append(f"adelay={int(round(c['t'] * 1000))}:all=1")
        parts.append(f"[{i}:a]" + ",".join(f) + f"[a{i}]")
        if c["label"] != "bed":
            sfx.append(f"[a{i}]")

    n = len(cues)
    if "bed" in labels and sfx:
        bed = f"[a{labels.index('bed')}]"
        parts.append("".join(sfx) + f"amix=inputs={len(sfx)}:normalize=0:dropout_transition=0[sfx]")
        parts.append("[sfx]asplit=2[sfxmix][key]")
        parts.append(f"{bed}[key]sidechaincompress=threshold=0.04:ratio=4:attack=25:release=450[duck]")
        parts.append("[duck][sfxmix]amix=inputs=2:normalize=0[world]")
    else:
        parts.append("".join(f"[a{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0[world]")

    tail = f"apad=whole_dur={dur:.3f},atrim=0:{dur:.3f},{loudnorm_spec},aresample=48000[out]"
    if vo:
        cmd += ["-i", vo]
        parts.append(
            f"[{n}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,"
            "loudnorm=I=-22:TP=-2:LRA=11,aresample=48000,volume=2dB,asplit=2[vomix][vokey]"
        )
        parts.append("[world][vokey]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=380[wd]")
        parts.append(f"[vomix][wd]amix=inputs=2:normalize=0,{tail}")
    else:
        parts.append(f"[world]{tail}")
    return cmd, ";".join(parts)


def build(cues, vo, out, dur, dip, fast_1pass=False):
    if fast_1pass:
        cmd, graph = build_filter_graph(cues, vo, dur, dip, "loudnorm=I=-14:TP=-1.5:LRA=11")
        r = subprocess.run(
            cmd + ["-loglevel", "error", "-filter_complex", graph, "-map", "[out]",
                   "-c:a", "pcm_s16le", "-ar", "48000", out],
            capture_output=True, text=True,
        )
        if r.returncode:
            sys.exit(f"ffmpeg failed:\n{r.stderr[-2000:]}")
    else:
        cmd1, graph1 = build_filter_graph(
            cues, vo, dur, dip, "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json"
        )
        p1 = subprocess.run(
            cmd1 + ["-loglevel", "info", "-filter_complex", graph1, "-map", "[out]", "-f", "null", "-"],
            capture_output=True, text=True,
        )
        if p1.returncode:
            sys.exit(f"ffmpeg pass-1 failed:\n{p1.stderr[-2000:]}")
        m = parse_loudnorm_json(p1.stderr)
        def _finite(v):
            try:
                import math; return math.isfinite(float(v))
            except Exception:
                return False
        if not all(_finite(m[k]) for k in ("input_i","input_tp","input_lra","input_thresh","target_offset")):
            print("WARNING: silent/near-silent mix (loudnorm measured non-finite); falling back to 1-pass loudnorm", file=sys.stderr)
            return build(cues, vo, out, dur, dip, fast_1pass=True)
        ln2 = (
            f"loudnorm=I=-14:TP=-1.5:LRA=11:"
            f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
            f"offset={m['target_offset']}:linear=true"
        )
        cmd2, graph2 = build_filter_graph(cues, vo, dur, dip, ln2)
        p2 = subprocess.run(
            cmd2 + ["-loglevel", "error", "-filter_complex", graph2, "-map", "[out]",
                    "-c:a", "pcm_s16le", "-ar", "48000", out],
            capture_output=True, text=True,
        )
        if p2.returncode:
            sys.exit(f"ffmpeg pass-2 failed:\n{p2.stderr[-2000:]}")

    mode = "1-pass" if fast_1pass else "2-pass linear"
    print(f"wrote {out} ({dur:.3f}s, {len(cues)} cues, {mode}{', with voice' if vo else ''})")


def selfcheck():
    lines = [{"id": "01", "start": "0.0"}, {"id": "02", "start": "4.5"}]
    words = [
        {"start": "0.1", "word": "Indonesia"},
        {"start": "0.8", "word": "di"},
        {"start": "1.0", "word": "1906,"},
        {"start": "2.0", "word": "Perang"},
        {"start": "2.5", "word": "Dunia"},
        {"start": "5.0", "word": "1906."},
    ]
    r = Resolver(lines, words)
    assert r("12.5") == 12.5 and r("@02") == 4.5 and r("@02-0.2") == 4.3
    # Whole-word check: "in" must NOT match "Indonesia"
    try:
        Resolver(lines, words)("in")
        raise AssertionError("substring 'in' must not false-match 'Indonesia'")
    except SystemExit:
        pass
    assert Resolver(lines, words)("sub:indo") == 0.1
    assert r("indonesia") == 0.1
    assert r("w:1906") == 1.0
    assert r("Perang Dunia+0.2") == 2.2
    assert r("w:1906") == 5.0
    r2 = Resolver(lines, words); assert r2("w:1906") == 1.0
    words2 = words + [{"start": "6.0", "word": "1906"}]
    r3 = Resolver(lines, words2); assert r3("w:1906") == 1.0; assert r3("w:1906") == 5.0; assert r3("w:1906") == 6.0
    print("mix selfcheck ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cues", nargs="?")
    ap.add_argument("--vo", help="narration wav")
    ap.add_argument("--lines", help="VO.tsv (id, start, dur, text) for @NN cues")
    ap.add_argument("--words", help="WORDS.tsv from align.py, for word cues")
    ap.add_argument("--out", default="mix.wav")
    ap.add_argument("--dur", type=float, help="override mix length in seconds")
    ap.add_argument("--tail", type=float, default=0.0,
                    help="extra seconds after VO (default 0.0 so mix.wav matches BEATS.tsv)")
    ap.add_argument("--dip", help="seconds or a cue: dip the bed here for a held breath")
    ap.add_argument("--fast-1pass", action="store_true", help="skip two-pass linear loudnorm")
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()

    if a.selfcheck:
        return selfcheck()
    if not a.cues:
        ap.error("cues.tsv is required")

    res = Resolver(tsv(a.lines) if a.lines else None, tsv(a.words) if a.words else None)
    cues = tsv(a.cues)
    cat = catalog()
    for c in cues:
        c["t"] = res(c["at"])
        peak, offset = cat.get(c["file"].replace("\\", "/"), (0.0, 0.0))
        c["gain_db"] = str(float(c["gain_db"]) + offset)
        if c["kind"] == "one":
            c["t"] = max(0.0, c["t"] - peak)

    dur = a.dur or ((media_len(a.vo) + a.tail) if a.vo else max(c["t"] for c in cues) + 5.0)
    dip = Resolver(tsv(a.lines) if a.lines else None, tsv(a.words) if a.words else None)(a.dip) if a.dip else None
    build(cues, a.vo, a.out, dur, dip, fast_1pass=a.fast_1pass)


if __name__ == "__main__":
    main()