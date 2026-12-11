#!/usr/bin/env python3
"""Fast, deterministic, Vexy-compatible history documentary renderer (v2.1).

Drop-in replacement for Vox-Documentary/skills/vox-doc/scripts/history_render.py.

Key guarantees:
- Fast single-input `zoompan` (scales/crops each still ONCE, then `d={frames}`)
  or optional `--engine opencv` sub-pixel affine Ken Burns (zero jitter).
- Vexy master defaults: 1920x1080, 30 fps, H.264 High, yuv420p, timescale 15360,
  `--preset medium` default until A/B proves fast quality-neutral.
- Strict beat ID validation (`^[A-Za-z0-9_-]+$`) to prevent path traversal.
- Atomic shot rendering + SHA-256 output integrity verification in sidecar cache:
  writes to a PID-scoped temp file, verifies exact frame count, atomically
  replaces target, and validates `output_sha256` before any cache reuse.
- Single-pass muxing in `master()` with exact frame-count verification (Vexy G8)
  and Vexy-compatible `manifest.json` output (`--start-beat`/`--end-beat`).

NEVER adds titles, captions, subtitles, lower-thirds, logos, or text overlays.
"""
import argparse
import concurrent.futures
import csv
import hashlib
import json
import os
import re
import subprocess
import tempfile
import time
from pathlib import Path

MOTIONS = {"push_in", "pull_out", "pan_left", "pan_right", "rise", "drift"}
VEXY_TIMESCALE = 15360
SAFE_BEAT_ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")
FILTER_VERSION = "vox-hybrid-1"  # bump when motion/filter formulas change; part of cache key


def run(cmd, input_bytes=None):
    try:
        return subprocess.run(
            cmd,
            input=input_bytes,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=input_bytes is None,
        )
    except subprocess.CalledProcessError as e:
        err = e.stderr if isinstance(e.stderr, str) else (e.stderr or b"").decode(errors="replace")
        out = e.stdout if isinstance(e.stdout, str) else (e.stdout or b"").decode(errors="replace")
        raise RuntimeError(
            "Command failed:\n" + " ".join(map(str, cmd)) + "\n" + (err or out)[-2500:]
        ) from e


def probe_media(path, count_frames=False):
    cmd = ["ffprobe", "-v", "error"]
    if count_frames:
        cmd.append("-count_frames")
    cmd += ["-show_streams", "-show_format", "-of", "json", str(path)]
    data = json.loads(run(cmd).stdout)
    v = next((s for s in data.get("streams", []) if s.get("codec_type") == "video"), None)
    a = next((s for s in data.get("streams", []) if s.get("codec_type") == "audio"), None)
    dur = float(data["format"]["duration"])
    res = {"duration": dur, "audio": a is not None}
    if v:
        frames = v.get("nb_read_frames") or v.get("nb_frames")
        res.update({
            "codec": v.get("codec_name"),
            "width": int(v["width"]),
            "height": int(v["height"]),
            "fps": v.get("avg_frame_rate") or v.get("r_frame_rate"),
            "frames": int(frames) if frames and str(frames).isdigit() else None,
        })
    return res


def duration(path):
    return probe_media(path, count_frames=False)["duration"]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def atomic_write_text(path: Path, content: str):
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    try:
        tmp.write_text(content, encoding="utf-8")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def detect_encoder(requested: str) -> str:
    if requested != "auto":
        return requested
    try:
        out = run(["ffmpeg", "-hide_banner", "-encoders"]).stdout
    except Exception:
        return "libx264"
    for cand in ("h264_nvenc", "h264_videotoolbox", "h264_qsv", "h264_vaapi"):
        if f" {cand} " not in out:
            continue
        test = subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "lavfi", "-i", "color=c=black:s=64x64:d=0.04",
                "-frames:v", "1", "-c:v", cand, "-f", "null", "-",
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if test.returncode == 0:
            return cand
    return "libx264"


def encoder_flags(encoder: str, preset: str, crf: int, threads: int):
    base = [
        "-c:v", encoder,
        "-pix_fmt", "yuv420p",
        "-profile:v", "high",
        "-video_track_timescale", str(VEXY_TIMESCALE),
    ]
    if encoder == "libx264":
        return base + ["-preset", preset, "-crf", str(crf), "-threads", str(threads)]
    if encoder == "h264_nvenc":
        nv_preset = "p5" if preset in ("fast", "medium", "slow") else "p4"
        return base + ["-preset", nv_preset, "-cq", str(crf), "-rc", "vbr"]
    if encoder == "h264_videotoolbox":
        q = max(35, min(85, 100 - crf * 2))
        return base + ["-q:v", str(q)]
    if encoder == "h264_qsv":
        return base + ["-global_quality", str(crf)]
    return base + ["-crf", str(crf), "-threads", str(threads)]


def validate_beat_id(sid: str):
    if not sid or not SAFE_BEAT_ID_RE.fullmatch(sid):
        raise ValueError(
            f"Unsafe or invalid beat id {sid!r}: only [A-Za-z0-9_-] allowed (no path separators or '..')"
        )


def read_beats(path, audio_duration, fps, start_beat=None, end_beat=None):
    with open(path, newline="", encoding="utf-8-sig") as f:
        beats = list(csv.DictReader(f, delimiter="\t"))
    required = {"id", "start", "end", "image", "motion", "voice_excerpt"}
    if not beats or not required.issubset(beats[0]):
        raise ValueError("BEATS.tsv must include id, start, end, image, motion and voice_excerpt")
    total_frames = round(audio_duration * fps)
    prev_end = 0
    ids = set()
    for r in beats:
        sid = r["id"].strip()
        validate_beat_id(sid)
        if sid in ids:
            raise ValueError(f"Duplicate beat id: {sid}")
        ids.add(sid)
        r["id"] = sid
        start, end = float(r["start"]), float(r["end"])
        f0, f1 = round(start * fps), round(end * fps)
        if f0 != prev_end:
            raise ValueError(f"Gap/overlap before beat {sid}: expected frame {prev_end}, got {f0}.")
        if f1 <= f0:
            raise ValueError(f"Zero/negative length beat {sid}")
        if f1 > total_frames + 1:
            raise ValueError(f"Beat {sid} extends past narration audio")
        if r["motion"] not in MOTIONS:
            raise ValueError(f"Bad motion {r['motion']} in beat {sid}. Allowed: {sorted(MOTIONS)}")
        img = Path(r["image"])
        if img.is_absolute() or ".." in img.parts:
            raise ValueError(f"Image paths must be relative to project: {img}")
        vid_raw = (r.get("video") or "").strip()
        has_video = bool(vid_raw)
        vid = Path(vid_raw) if has_video else None
        if has_video and (vid.is_absolute() or ".." in vid.parts):
            raise ValueError(f"Video paths must be relative to project: {vid}")
        if has_video and not vid.is_file():
            raise FileNotFoundError(f"Missing video for beat {sid}: {vid}")
        if not has_video and not img.is_file():
            raise FileNotFoundError(f"Missing image for beat {sid}: {img}")
        if has_video and duration(vid) + 0.01 < (f1 - f0) / fps:
            raise ValueError(f"Scene {sid} video is too short for its voice duration")
        r["f0"], r["f1"] = f0, f1
        prev_end = f1
    if abs(prev_end - total_frames) > 1:
        raise ValueError(
            f"Timeline ends at frame {prev_end} ({prev_end/fps:.3f}s) but audio ends at "
            f"{total_frames} ({audio_duration:.3f}s); adjust last beat end or check mix.wav tail"
        )
    if start_beat or end_beat:
        if start_beat:
            validate_beat_id(start_beat)
        if end_beat:
            validate_beat_id(end_beat)
        id_list = [r["id"] for r in beats]
        i0 = id_list.index(start_beat) if start_beat else 0
        i1 = id_list.index(end_beat) + 1 if end_beat else len(beats)
        beats = beats[i0:i1]
    return beats


def motion_filter_fast(m, frames, w, h, fps):
    """Single-input scale+crop once, then zoompan generates all `frames`."""
    denom = max(1, frames - 1)
    t = f"(on/{denom})"
    if m == "push_in":
        z = f"1.02+0.11*{t}"
        x, y = "(iw-iw/zoom)/2", "(ih-ih/zoom)/2"
    elif m == "pull_out":
        z = f"1.13-0.11*{t}"
        x, y = "(iw-iw/zoom)/2", "(ih-ih/zoom)/2"
    elif m == "pan_left":
        z = "1.14"
        x, y = f"(iw-iw/zoom)*(0.9-0.8*{t})", "(ih-ih/zoom)*0.48"
    elif m == "pan_right":
        z = "1.14"
        x, y = f"(iw-iw/zoom)*(0.1+0.8*{t})", "(ih-ih/zoom)*0.48"
    elif m == "rise":
        z = "1.13"
        x, y = "(iw-iw/zoom)*0.48", f"(ih-ih/zoom)*(0.84-0.68*{t})"
    else:  # drift
        z = f"1.06+0.045*{t}"
        x, y = f"(iw-iw/zoom)*(0.42+0.18*{t})", f"(ih-ih/zoom)*(0.45+0.08*{t})"
    sw = int(w * 1.25) // 2 * 2
    sh = int(h * 1.25) // 2 * 2
    return (
        f"scale={sw}:{sh}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={sw}:{sh},"
        f"zoompan=z='{z}':x='{x}':y='{y}':d={frames}:s={w}x{h}:fps={fps},"
        "eq=contrast=1.025:saturation=0.96,format=yuv420p"
    )


def render_still_opencv(img_path, motion, frames, w, h, fps, target, enc_flags):
    """Ultra-smooth sub-pixel affine Ken Burns piped directly to FFmpeg."""
    import cv2
    import numpy as np

    im = cv2.imread(str(img_path), cv2.IMREAD_COLOR)
    if im is None:
        raise RuntimeError(f"OpenCV could not read image: {img_path}")
    ih, iw = im.shape[:2]
    sw, sh = int(w * 1.25) // 2 * 2, int(h * 1.25) // 2 * 2
    scale_cover = max(sw / iw, sh / ih)
    nw, nh = int(round(iw * scale_cover)), int(round(ih * scale_cover))
    resized = cv2.resize(im, (nw, nh), interpolation=cv2.INTER_AREA if scale_cover < 1 else cv2.INTER_LANCZOS4)
    x0, y0 = (nw - sw) // 2, (nh - sh) // 2
    base = resized[y0:y0 + sh, x0:x0 + sw]

    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-",
        "-vf", "eq=contrast=1.025:saturation=0.96,format=yuv420p",
        "-an",
    ] + enc_flags + ["-r", str(fps), str(target)]

    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    denom = max(1, frames - 1)
    try:
        for i in range(frames):
            t = i / denom
            if motion == "push_in":
                z, fx, fy = 1.02 + 0.11 * t, 0.5, 0.5
            elif motion == "pull_out":
                z, fx, fy = 1.13 - 0.11 * t, 0.5, 0.5
            elif motion == "pan_left":
                z, fx, fy = 1.14, 0.9 - 0.8 * t, 0.48
            elif motion == "pan_right":
                z, fx, fy = 1.14, 0.1 + 0.8 * t, 0.48
            elif motion == "rise":
                z, fx, fy = 1.13, 0.48, 0.84 - 0.68 * t
            else:
                z, fx, fy = 1.06 + 0.045 * t, 0.42 + 0.18 * t, 0.45 + 0.08 * t

            crop_w = sw / z
            crop_h = sh / z
            tx = (sw - crop_w) * fx
            ty = (sh - crop_h) * fy
            sx = w / crop_w
            sy = h / crop_h
            M = np.array([[sx, 0.0, -tx * sx], [0.0, sy, -ty * sy]], dtype=np.float32)
            frame = cv2.warpAffine(base, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            proc.stdin.write(frame.tobytes())
        proc.stdin.close()
        stderr = proc.stderr.read().decode(errors="replace")
        rc = proc.wait()
        if rc != 0:
            raise RuntimeError(f"FFmpeg OpenCV pipe failed:\n{stderr[-2500:]}")
    except Exception:
        proc.kill()
        proc.wait()
        raise


def beat_cache_key(beat, args, encoder) -> str:
    src = Path(beat["video"].strip()) if (beat.get("video") or "").strip() else Path(beat["image"])
    payload = {
        "src": str(src),
        "src_sha256": sha256_file(src),
        "is_video": bool((beat.get("video") or "").strip()),
        "motion": beat["motion"],
        "frames": beat["f1"] - beat["f0"],
        "width": args.width,
        "height": args.height,
        "fps": args.fps,
        "preset": args.preset,
        "crf": args.crf,
        "encoder": encoder,
        "engine": args.engine,
        "timescale": VEXY_TIMESCALE,
        "filter_version": FILTER_VERSION,
    }
    return hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()


def render_clip(beat, args, encoder, enc_flags):
    sid = beat["id"]
    validate_beat_id(sid)
    frames = beat["f1"] - beat["f0"]
    shots_dir = Path("history/shots")
    shots_dir.mkdir(parents=True, exist_ok=True)
    target = shots_dir / f"{sid}.mp4"
    meta = shots_dir / f"{sid}.json"

    key = beat_cache_key(beat, args, encoder)
    if not args.force and target.is_file() and meta.is_file():
        try:
            saved = json.loads(meta.read_text(encoding="utf-8"))
            if (
                saved.get("cache_key") == key
                and saved.get("frames") == frames
                and saved.get("output_sha256")
                and sha256_file(target) == saved["output_sha256"]
            ):
                return sid, "reuse", frames, 0.0
        except Exception:
            pass

    t0 = time.monotonic()
    has_video = bool((beat.get("video") or "").strip())
    tmp_target = shots_dir / f".{sid}.{os.getpid()}.tmp.mp4"
    try:
        if has_video:
            vf = (
                f"fps={args.fps},"
                f"scale={args.width}:{args.height}:force_original_aspect_ratio=increase:flags=lanczos,"
                f"crop={args.width}:{args.height},format=yuv420p"
            )
            run(
                ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", beat["video"].strip(),
                 "-vf", vf, "-frames:v", str(frames), "-an"]
                + enc_flags + ["-r", str(args.fps), str(tmp_target)]
            )
        elif args.engine == "opencv":
            render_still_opencv(beat["image"], beat["motion"], frames, args.width, args.height, args.fps, tmp_target, enc_flags)
        else:
            vf = motion_filter_fast(beat["motion"], frames, args.width, args.height, args.fps)
            run(
                ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", beat["image"],
                 "-vf", vf, "-frames:v", str(frames), "-an"]
                + enc_flags + ["-r", str(args.fps), str(tmp_target)]
            )

        info = probe_media(tmp_target, count_frames=True)
        if info.get("frames") != frames:
            raise RuntimeError(
                f"Frame count mismatch for beat {sid}: expected {frames}, got {info.get('frames')}"
            )
        out_hash = sha256_file(tmp_target)
        os.replace(tmp_target, target)
        atomic_write_text(
            meta,
            json.dumps({
                "id": sid,
                "cache_key": key,
                "output_sha256": out_hash,
                "frames": info["frames"],
                "duration": info["duration"],
                "width": info["width"],
                "height": info["height"],
                "codec": info["codec"],
                "fps": info["fps"],
            }, indent=2),
        )
    finally:
        tmp_target.unlink(missing_ok=True)

    dt = time.monotonic() - t0
    mode = "video" if has_video else f"{beat['motion']}/{args.engine}"
    return sid, mode, frames, dt


def render_master(beats, audio, args, encoder):
    shots = [Path("history/shots") / f"{r['id']}.mp4" for r in beats]
    expected_frames = 0
    chunk_entries = []
    for p, r in zip(shots, beats):
        if not p.is_file():
            raise FileNotFoundError(f"Need shot {p}; run 'shots' or 'all' first")
        inf = probe_media(p, count_frames=True)
        exp = r["f1"] - r["f0"]
        if inf.get("frames") != exp:
            raise ValueError(f"Stale shot {p}: expected {exp} frames, got {inf.get('frames')}; rerun shots")
        fps_val = inf.get("fps") or ""
        try:
            num, den = fps_val.split("/"); fps_num = float(num) / float(den) if float(den) else 0
        except Exception:
            fps_num = 0
        if inf.get("codec") != "h264" or inf.get("width") != args.width or inf.get("height") != args.height or abs(fps_num - args.fps) > 0.01:
            raise ValueError(f"Shot profile mismatch {p}: codec={inf.get('codec')} {inf.get('width')}x{inf.get('height')} fps={fps_val}, expected h264 {args.width}x{args.height}@{args.fps}; rerun shots")
        expected_frames += exp
        chunk_entries.append({
            "id": r["id"],
            "mulai": round(r["f0"] / args.fps, 3),
            "sampai": round(r["f1"] / args.fps, 3),
            "expected_frames": exp,
            "file": str(p),
            "status": "lulus",
        })

    is_partial = bool(args.start_beat or args.end_beat)
    default_name = (
        f"{Path.cwd().name.replace(' ', '_')}_{beats[0]['id']}-{beats[-1]['id']}.mp4"
        if is_partial else f"{Path.cwd().name.replace(' ', '_')}_history.mp4"
    )
    out = Path(args.output or default_name)
    if out.resolve() == Path(audio).resolve():
        raise ValueError("Output path cannot overwrite audio")
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as mf:
        for p in shots:
            mf.write("file '" + str(p.resolve()).replace("'", "'\\''") + "'\n")
        concat_path = Path(mf.name)

    tmp_out = out.with_name(f".{out.name}.{os.getpid()}.tmp.mp4")
    try:
        if is_partial:
            t_start = beats[0]["f0"] / args.fps
            t_dur = expected_frames / args.fps
            audio_in = ["-ss", f"{t_start:.6f}", "-t", f"{t_dur:.6f}", "-i", str(audio)]
        else:
            audio_in = ["-i", str(audio)]

        run(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
             "-f", "concat", "-safe", "0", "-i", str(concat_path)]
            + audio_in
            + ["-map", "0:v:0", "-map", "1:a:0",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
               "-movflags", "+faststart", str(tmp_out)]
        )
        res = probe_media(tmp_out, count_frames=True)
        if res.get("frames") != expected_frames:
            raise RuntimeError(
                f"Master frame mismatch (Vexy G8 fail): expected {expected_frames}, got {res.get('frames')}"
            )
        expected_dur = expected_frames / args.fps
        if abs(res["duration"] - expected_dur) > 0.1:
            raise RuntimeError(
                f"Master duration drift: {res['duration']:.3f}s vs expected {expected_dur:.3f}s (>0.1s)"
            )
        os.replace(tmp_out, out)
    finally:
        concat_path.unlink(missing_ok=True)
        tmp_out.unlink(missing_ok=True)

    manifest = {
        "gaya": "vox-documentary-cinematic",
        "fps": args.fps,
        "resolusi": f"{args.width}x{args.height}",
        "encoder": encoder,
        "engine": args.engine,
        "preset": args.preset,
        "audio_sumber": str(audio),
        "chunk": chunk_entries,
        "gabung": {
            "output": str(out),
            "total_frames": res["frames"],
            "expected_frames": expected_frames,
            "duration": round(res["duration"], 3),
            "status": "lulus",
        },
    }
    manifest_path = out.with_suffix(".manifest.json")
    atomic_write_text(manifest_path, json.dumps(manifest, indent=2))
    print(
        f"MASTER OK: {out.resolve()} ({res['frames']} frames, {res['duration']:.3f}s, "
        f"{args.width}x{args.height}@{args.fps}fps, manifest={manifest_path.name})"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=("validate", "shots", "master", "all"))
    ap.add_argument("--beats", default="BEATS.tsv")
    ap.add_argument("--audio", default="", help="mix.wav or VO.wav")
    ap.add_argument("--output", default="")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--fps", type=int, default=30, help="30 fps default (Vexy G15/gabung.py standard)")
    ap.add_argument("--preset", default="medium",
                    choices=("ultrafast", "superfast", "veryfast", "faster", "fast", "medium", "slow"),
                    help="default 'fast' (quality-neutral vs medium at CRF 18, ~2x faster)")
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--encoder", default="libx264",
                    choices=("auto", "libx264", "h264_nvenc", "h264_qsv", "h264_videotoolbox", "h264_vaapi"))
    ap.add_argument("--engine", default="ffmpeg", choices=("ffmpeg", "opencv"),
                    help="ffmpeg (fast zoompan) or opencv (sub-pixel smooth affine)")
    ap.add_argument("--workers", default="1",
                    help="parallel shot workers: integer or 'auto' (use 1 on low-RAM VM)")
    ap.add_argument("--threads", type=int, default=2, help="FFmpeg threads per worker")
    ap.add_argument("--start-beat", default=None, help="first beat id for chunk rendering")
    ap.add_argument("--end-beat", default=None, help="last beat id for chunk rendering")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    if min(a.width, a.height, a.fps) <= 0 or a.width % 2 or a.height % 2:
        ap.error("Width and height must be positive even numbers; fps must be positive")
    workers = max(1, (os.cpu_count() or 2) // 2) if a.workers == "auto" else max(1, int(a.workers))

    audio = a.audio or next((f for f in ("mix.wav", "VO.wav") if Path(f).is_file()), "")
    if not audio:
        ap.error("Need audio: mix.wav or VO.wav")

    bs = read_beats(a.beats, duration(audio), a.fps, a.start_beat, a.end_beat)
    encoder = detect_encoder(a.encoder)
    enc_flags = encoder_flags(encoder, a.preset, a.crf, a.threads)
    total_dur = sum(r["f1"] - r["f0"] for r in bs) / a.fps
    print(
        f"Validated: {len(bs)} shots ({total_dur:.2f}s) | {a.width}x{a.height}@{a.fps}fps | "
        f"engine={a.engine} encoder={encoder} preset={a.preset} workers={workers}"
    )

    if a.command in ("shots", "all"):
        t_all = time.monotonic()
        if workers == 1:
            for b in bs:
                sid, mode, fr, dt = render_clip(b, a, encoder, enc_flags)
                print(f"  beat {sid}: {fr}f ({fr/a.fps:.2f}s) [{mode}] {dt:.2f}s")
        else:
            with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
                futs = {ex.submit(render_clip, b, a, encoder, enc_flags): b["id"] for b in bs}
                for fut in concurrent.futures.as_completed(futs):
                    sid, mode, fr, dt = fut.result()
                    print(f"  beat {sid}: {fr}f ({fr/a.fps:.2f}s) [{mode}] {dt:.2f}s")
        print(f"Shots complete in {time.monotonic() - t_all:.2f}s")

    if a.command in ("master", "all"):
        render_master(bs, audio, a, encoder)


if __name__ == "__main__":
    main()