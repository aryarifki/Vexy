#!/usr/bin/env python3
"""Prune intermediate artifacts Vexy episode terbit. Dry-run DEFAULT.

Aturan (Adryan + GRIM, 2026-12-11):
- Hanya intermediate: 03_chunks/, 01_audio/takes/, frame QC di 04_qc/
  (subfolder frame; QC_REPORT.md dan contact_sheet.jpg dipertahankan).
- Hanya episode dengan 05_publish/signoff.json berisi published_at
  lebih tua dari --days (default 14, selaras aturan chunk terbit).
- Aset, master, plan, manifest, dan arsip TIDAK pernah auto-hapus.
- Tanpa --apply: hanya melaporkan (dry-run).
"""
import argparse
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

VEXY = Path(__file__).resolve().parents[2]
ARTIFACTS = VEXY / "artifacts"
QC_KEEP = {"QC_REPORT.md", "contact_sheet.jpg"}


def dir_size(path: Path) -> int:
    return sum(p.stat().st_size for p in path.rglob("*") if p.is_file())


def parse_dt(value):
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)


def candidates(ep_dir: Path):
    out = []
    for rel in ("03_chunks", "01_audio/takes"):
        p = ep_dir / rel
        if p.is_dir() and any(p.rglob("*")):
            out.append(p)
    qc = ep_dir / "04_qc"
    if qc.is_dir():
        for child in sorted(qc.iterdir()):
            if child.is_dir():  # frame QC per gerbang
                out.append(child)
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true", help="benar-benar menghapus (default dry-run)")
    ap.add_argument("--days", type=int, default=14)
    args = ap.parse_args()
    if args.days < 14:
        print("ERROR: --days tidak boleh di bawah 14 (aturan chunk terbit).", file=sys.stderr)
        return 2

    now = datetime.now(timezone.utc)
    total = 0
    found = 0
    if not ARTIFACTS.is_dir():
        print("artifacts/ belum ada.")
        return 0

    for manifest_path in sorted(ARTIFACTS.glob("*/*/manifest.json")):
        ep_dir = manifest_path.parent
        # Keamanan: hanya di dalam artifacts/, bukan _shared.
        if "_shared" in ep_dir.parts:
            continue
        signoff = ep_dir / "05_publish" / "signoff.json"
        published_at = None
        if signoff.is_file():
            try:
                published_at = parse_dt(json.loads(signoff.read_text(encoding="utf-8")).get("published_at"))
            except (ValueError, AttributeError):
                published_at = None
        if published_at is None:
            continue  # belum terbit / arsip: tidak pernah auto-hapus
        age_days = (now - published_at).days
        if age_days < args.days:
            continue
        for target in candidates(ep_dir):
            resolved = target.resolve()
            if ARTIFACTS.resolve() not in resolved.parents:
                print(f"LEWATI (di luar artifacts): {target}")
                continue
            size = dir_size(target)
            total += size
            found += 1
            verb = "HAPUS" if args.apply else "DRY-RUN akan hapus"
            print(f"{verb}: {target.relative_to(VEXY)} ({size/1e6:.1f} MB, terbit {age_days} hari lalu)")
            if args.apply:
                shutil.rmtree(target)
                target.mkdir(parents=True, exist_ok=True)  # struktur tahap tetap ada

    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"[{mode}] {found} target, total {total/1e6:.1f} MB. Aset/master/arsip tidak disentuh.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
