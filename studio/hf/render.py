#!/usr/bin/env python3
"""Pembungkus render produksi Vexy di atas HyperFrames.

Dua tugas:
1. Render irisan satu gaya: menjalankan `hyperframes render
   --start/--end` pada komposisi hasil bangun.py dengan lingkungan
   yang benar untuk VM ini, lalu berkas potongan siap diserahkan ke
   gabung.py (penyambung yang tetap hidup dari harness lama).
2. Gabung: meneruskan daftar chunk ke studio/harness/gabung.py.

Lingkungan wajib VM ini (terbukti di uji HyperFrames):
- HYPERFRAMES_CACHE_DIR harus menunjuk direktori yang seluruh rantai
  induknya privat (bawaan: /root/.cache/hf-uji); cache bawaan di
  /home/hatch ditolak HyperFrames karena /home/hatch mode 2770.
- TMPDIR harus di luar /tmp (tmpfs 512 MB -> render menolak mulai);
  bawaan: studio/hf/tmp.

Pakai:
  python3 render.py 05 --start 0 --end 20.8 --keluar chunk-05-a.mp4
  python3 render.py 05 --keluar penuh-05.mp4          # tanpa irisan
  python3 render.py gabung --masuk a.mp4 b.mp4 --keluar final.mp4

Kualitas bawaan "looks" dengan CRF 18 (disamakan dengan keluaran
harness lama; bawaan HyperFrames sendiri CRF 16). Render berjalan
non-strict: lint positif-palsu missing_three_script pada gaya
boilerplate terdokumentasi di README hf dan tidak menghalangi render.
"""
import argparse, os, subprocess, sys
from pathlib import Path

HF = Path(__file__).resolve().parent
CLI = HF / "node_modules" / ".bin" / "hyperframes"
GABUNG = HF.parent / "harness" / "gabung.py"


def env_produksi() -> dict:
    env = dict(os.environ)
    env.setdefault("HYPERFRAMES_CACHE_DIR", "/root/.cache/hf-uji")
    tmp = HF / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    env.setdefault("TMPDIR", str(tmp))
    return env


def render_irisan(num: str, mulai: float | None, sampai: float | None,
                  keluar: Path, crf: int = 18, panggung: bool = False) -> int:
    sys.path.insert(0, str(HF))
    from bangun import info_gaya, KELUAR
    g = info_gaya(num)
    proyek = KELUAR / (g["folder"].name + ("-panggung" if panggung else ""))
    if not proyek.exists():
        print(f"komposisi belum dibangun: {proyek} (jalankan bangun.py {num})",
              file=sys.stderr)
        return 2
    if not (proyek / "audio.wav").exists():
        print(f"audio.wav belum ada di {proyek} (jalankan audio.py {num})",
              file=sys.stderr)
        return 2
    keluar = keluar.resolve()
    keluar.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(CLI), "render", str(proyek), "--output", str(keluar),
           "--fps", "30", "--crf", str(crf)]
    if mulai is not None:
        cmd += ["--start", str(mulai)]
    if sampai is not None:
        cmd += ["--end", str(sampai)]
    print("+", " ".join(cmd))
    return subprocess.run(cmd, env=env_produksi()).returncode


def gabung(masuk: list[str], keluar: str) -> int:
    cmd = ["python3", str(GABUNG), "--masuk", *masuk, "--keluar", keluar]
    print("+", " ".join(cmd))
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "gabung":
        ap = argparse.ArgumentParser()
        ap.add_argument("gabung")
        ap.add_argument("--masuk", nargs="+", required=True)
        ap.add_argument("--keluar", required=True)
        a = ap.parse_args()
        sys.exit(gabung(a.masuk, a.keluar))
    ap = argparse.ArgumentParser()
    ap.add_argument("num", help="nomor gaya dua digit")
    ap.add_argument("--start", type=float, default=None)
    ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--keluar", required=True)
    ap.add_argument("--crf", type=int, default=18)
    ap.add_argument("--panggung", action="store_true",
                    help="pakai komposisi varian panggung")
    a = ap.parse_args()
    sys.exit(render_irisan(a.num, a.start, a.end, Path(a.keluar),
                           a.crf, a.panggung))
