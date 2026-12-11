#!/usr/bin/env python3
"""Buat struktur episode artifacts Vexy + manifest.json awal.

Pemakaian:
  python3 init_episode.py <niche> <ep-id> <slug> [--title "Judul"]

Contoh:
  python3 init_episode.py sejarah-non-ekonomi ep01 tambora-1815 --title "Tambora 1815"

Koreksi yang mengikat (Adryan + GRIM, 2026-12-11):
- timescale hanya catatan profil, bukan gerbang gabung.py.
- manifest menunjuk timeline G19 + hash, tidak menduplikasi isinya.
- prune intermediate terbit 14 hari; arsip tidak auto-hapus.
"""
import argparse
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

VEXY = Path(__file__).resolve().parents[2]
ARTIFACTS = VEXY / "artifacts"

STAGES = [
    "00_plan",
    "01_audio/takes",
    "02_assets/images",
    "02_assets/videos",
    "02_assets/hf-komposisi",
    "03_chunks/shots",
    "04_qc",
    "05_publish",
]

DRIVE_FOLDER_NAME = "Vexy-Artifacts-Arsip"
DRIVE_FOLDER_URL = "https://drive.google.com/drive/folders/1eIJbwkXpF9ZBmXdhEi-NUo8tC3HEEu7K"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


def atomic_write_json(path: Path, data: dict) -> None:
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("niche")
    ap.add_argument("ep_id")
    ap.add_argument("slug")
    ap.add_argument("--title", default="")
    args = ap.parse_args()

    for label, value in (("niche", args.niche), ("ep-id", args.ep_id), ("slug", args.slug)):
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", value):
            print(f"ERROR: {label} harus huruf kecil/angka/tanda hubung: {value!r}", file=sys.stderr)
            return 2

    episode_id = f"{args.ep_id}_{args.slug}"
    ep_dir = ARTIFACTS / args.niche / episode_id
    if ep_dir.exists():
        print(f"ERROR: episode sudah ada, tidak ditimpa: {ep_dir}", file=sys.stderr)
        return 1

    for stage in STAGES:
        (ep_dir / stage).mkdir(parents=True, exist_ok=True)

    # Timeline G19 awal: sumber kebenaran beat/cue, manifest hanya menunjuknya.
    timeline = {
        "episode_id": episode_id,
        "version": 1,
        "note": "Timeline G19: satu sumber kebenaran beat/cue. Manifest menunjuk berkas ini + hash, tidak menduplikasi isinya.",
        "beats": [],
    }
    timeline_path = ep_dir / "00_plan" / "TIMELINE.json"
    atomic_write_json(timeline_path, timeline)

    manifest = {
        "episode_id": episode_id,
        "niche": args.niche,
        "title": args.title,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "status": "plan",
        "master_spec": {
            "width": 1920,
            "height": 1080,
            "fps": 30,
            "video_codec": "h264",
            "profile": "high",
            "audio_sr": 48000,
            "timescale_note": "15360 dicatat sebagai profil; BUKAN gerbang. gabung.py hanya memeriksa codec/lebar/tinggi/fps identik antar-chunk.",
        },
        "timeline": {
            "path": "00_plan/TIMELINE.json",
            "sha256": sha256_of(timeline_path),
        },
        "audio": {
            "vo_wav": "01_audio/VO.wav",
            "mix_wav": "01_audio/mix.wav",
            "mix_sha256": None,
            "duration_sec": None,
        },
        "chunks": [],
        "qc_gates": {},
        "retention": {
            "prune_intermediate_after_published_days": 14,
            "prune_scope": ["03_chunks", "01_audio/takes", "04_qc frames"],
            "never_auto_delete": ["00_plan", "02_assets", "05_publish", "manifest.json", "arsip Drive"],
            "published_at": None,
        },
        "cold_archive": {
            "provider": "google-drive",
            "folder_name": DRIVE_FOLDER_NAME,
            "folder_url": DRIVE_FOLDER_URL,
            "note": "Aset & master episode terbit diarsipkan ke sini dari daftar eksplisit; tidak ada unggah biner besar otomatis.",
        },
    }
    atomic_write_json(ep_dir / "manifest.json", manifest)
    print(ep_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
