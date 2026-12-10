#!/usr/bin/env python3
"""Gabung chunk MP4 hasil render.py --mulai/--sampai menjadi satu MP4.

Jalan:
  python3 gabung.py --masuk chunk1.mp4 chunk2.mp4 ... --keluar final.mp4

Cara sambung: ffmpeg concat demuxer. Video di-stream-copy (hanya sah bila
semua chunk berparameter identik — resolusi/fps/codec diperiksa dulu dan
gabung gagal jelas bila beda). Audio WAJIB di-encode ulang ke AAC, tidak
pernah stream-copy: stream-copy AAC antar-berkas meninggalkan priming
samples yang membuat audio bergeser/drift (pelajaran render Kaggle
Wealthnest).

Sesudah menyambung, hasil diverifikasi dengan ffprobe: total frame video
harus sama dengan jumlah frame semua chunk, dan durasi hasil harus dalam
±0,1 detik dari jumlah durasi chunk. Exit non-nol bila tidak cocok.
"""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path


def probe(path: Path) -> dict:
    """Ambil parameter video + jumlah frame terhitung + durasi dari ffprobe."""
    cmd = ["ffprobe", "-v", "error", "-count_frames",
           "-show_streams", "-show_format", "-of", "json", str(path)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(f"FFPROBE GAGAL: {path}\n{r.stderr}", file=sys.stderr)
        sys.exit(2)
    data = json.loads(r.stdout)
    v = next((s for s in data["streams"] if s["codec_type"] == "video"), None)
    if v is None:
        print(f"TIDAK ADA STREAM VIDEO: {path}", file=sys.stderr)
        sys.exit(2)
    frame = v.get("nb_read_frames") or v.get("nb_frames")
    return {
        "codec": v["codec_name"],
        "width": v["width"],
        "height": v["height"],
        "fps": v.get("avg_frame_rate") or v.get("r_frame_rate"),
        "frames": int(frame),
        "durasi": float(data["format"]["duration"]),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--masuk", nargs="+", required=True,
                    help="berkas chunk, urut sesuai waktu")
    ap.add_argument("--keluar", required=True)
    a = ap.parse_args()

    masuk = [Path(p) for p in a.masuk]
    for p in masuk:
        if not p.exists():
            print("TIDAK ADA:", p, file=sys.stderr)
            return 2

    info = [probe(p) for p in masuk]
    ref = info[0]
    for p, inf in zip(masuk, info):
        print(f"CHUNK {p}: {inf['width']}x{inf['height']} {inf['codec']} "
              f"fps={inf['fps']} frame={inf['frames']} durasi={inf['durasi']:.3f}s")
        for kunci in ("codec", "width", "height", "fps"):
            if inf[kunci] != ref[kunci]:
                print(f"PARAMETER BEDA: {p} {kunci}={inf[kunci]} "
                      f"(chunk pertama {ref[kunci]}); stream-copy video "
                      f"tidak sah, gabung dibatalkan", file=sys.stderr)
                return 2
    total_frame = sum(i["frames"] for i in info)
    total_dur = sum(i["durasi"] for i in info)
    print(f"TOTAL CHUNK: frame={total_frame} durasi={total_dur:.3f}s")

    keluar = Path(a.keluar)
    keluar.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False,
                                     encoding="utf-8") as f:
        for p in masuk:
            f.write("file '%s'\n" % str(p.resolve()).replace("'", "'\\''"))
        daftar = f.name
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", daftar,
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(keluar)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    Path(daftar).unlink(missing_ok=True)
    if r.returncode != 0:
        print("FFMPEG GAGAL:\n" + r.stderr[-3000:], file=sys.stderr)
        return r.returncode

    hasil = probe(keluar)
    print(f"HASIL {keluar}: {hasil['width']}x{hasil['height']} "
          f"{hasil['codec']} fps={hasil['fps']} frame={hasil['frames']} "
          f"durasi={hasil['durasi']:.3f}s")
    ok_frame = hasil["frames"] == total_frame
    ok_dur = abs(hasil["durasi"] - total_dur) <= 0.1
    print(f"VERIFIKASI frame: {hasil['frames']} vs {total_frame} -> "
          f"{'COCOK' if ok_frame else 'TIDAK COCOK'}")
    print(f"VERIFIKASI durasi: {hasil['durasi']:.3f}s vs {total_dur:.3f}s "
          f"(selisih {hasil['durasi'] - total_dur:+.3f}s, toleransi ±0,1s) -> "
          f"{'COCOK' if ok_dur else 'TIDAK COCOK'}")
    if not (ok_frame and ok_dur):
        return 1
    print("SELESAI:", keluar)
    return 0


if __name__ == "__main__":
    sys.exit(main())
