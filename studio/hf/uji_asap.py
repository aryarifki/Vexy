#!/usr/bin/env python3
"""Uji asap satu atau beberapa gaya lewat pipa produksi hf/.

Per gaya: bangun komposisi (bangun.py) -> pra-render audio (audio.py)
-> render satu chunk asap lewat render.py -> verifikasi keluaran:
ffprobe (resolusi/fps/durasi/jumlah frame sesuai target) dan satu
frame terekstrak pada 50% chunk diperiksa tidak kosong/hitam polos
(ragam luma + jumlah warna sampel di atas ambang).

Chunk asap: K1/K4 detik [0,10); K2/K3 detik [0,6); selalu pada aspek
bawaan gaya dan selalu diklem ke durasi penuh gaya.

Hasil per gaya ditulis ke hf/hasil-asap/NN.json (sumber tabel
TABEL-UJI-ASAP-62.md). Jalan:
  python3 uji_asap.py 01 02 03        # gaya tertentu
  python3 uji_asap.py --keluarga K2   # satu keluarga penuh
"""
import argparse, json, math, subprocess, sys, time
from pathlib import Path

HF = Path(__file__).resolve().parent
HASIL = HF / "hasil-asap"
UV = Path.home() / ".local" / "bin" / "uv"

K1 = {"01", "02", "03", "04", "05", "07"}
K3 = {f"{n:02d}" for n in range(8, 22)}
K4 = {"06"} | {f"{n:02d}" for n in range(46, 58)}
SEMUA = [f"{n:02d}" for n in range(1, 63)]


def keluarga(num: str) -> str:
    if num in K1: return "K1"
    if num in K3: return "K3"
    if num in K4: return "K4"
    return "K2"


def potong_untuk(num: str, dur_penuh: float) -> float:
    dasar = 10.0 if keluarga(num) in ("K1", "K4") else 6.0
    return min(dasar, dur_penuh)


def jalan(cmd: list[str], log: Path | None = None) -> tuple[int, float]:
    t0 = time.time()
    if log:
        with open(log, "wb") as f:
            rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    else:
        rc = subprocess.run(cmd, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL).returncode
    return rc, time.time() - t0


def probe(mp4: Path) -> dict:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-count_frames", "-show_entries",
         "stream=width,height,avg_frame_rate,nb_read_frames:format=duration",
         "-of", "json", str(mp4)], capture_output=True, text=True).stdout
    d = json.loads(out)
    s = d["streams"][0]
    num, den = s["avg_frame_rate"].split("/")
    return dict(lebar=s["width"], tinggi=s["height"],
                fps=round(int(num) / int(den), 3),
                frame=int(s["nb_read_frames"]),
                durasi=float(d["format"]["duration"]))


def stats_frame(mp4: Path, t: float) -> dict:
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(mp4),
         "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True).stdout
    px = [raw[i:i + 3] for i in range(0, len(raw) - 2, 3 * 131)]
    lumas = [0.2126 * p[0] + 0.7152 * p[1] + 0.0722 * p[2] for p in px]
    rata = sum(lumas) / len(lumas)
    var = sum((x - rata) ** 2 for x in lumas) / len(lumas)
    return dict(luma_rata=round(rata, 2), luma_std=round(math.sqrt(var), 2),
                warna_unik=len({bytes(p) for p in px}), sampel=len(px))


def uji_satu(num: str) -> dict:
    sys.path.insert(0, str(HF))
    from bangun import info_gaya
    g = info_gaya(num)
    kel = keluarga(num)
    potong = potong_untuk(num, g["dur"])
    keluar = HASIL / f"asap-{num}.mp4"
    log = HASIL / f"{num}.log"
    r = dict(num=num, id=g["id"], nama=g["name"], keluarga=kel,
             target=f"{g['w']}x{g['h']} @30fps, {potong} dtk",
             status="GAGAL", waktu_render=None, catatan="")
    t_all = time.time()
    try:
        rc, _ = jalan(["python3", str(HF / "bangun.py"), num], log)
        if rc != 0:
            r["catatan"] = "bangun.py gagal; lihat log"
            return r
        rc, _ = jalan([str(UV), "run", "--with", "playwright", "python",
                       str(HF / "audio.py"), num], log)
        if rc != 0:
            r["catatan"] = "audio.py gagal; lihat log"
            return r
        rc, t_render = jalan(
            ["python3", str(HF / "render.py"), num, "--start", "0",
             "--end", str(potong), "--keluar", str(keluar)], log)
        r["waktu_render"] = round(t_render, 1)
        if rc != 0:
            r["catatan"] = f"render exit {rc}; lihat log"
            return r
        p = probe(keluar)
        frame_harap = round(potong * 30)
        masalah = []
        if (p["lebar"], p["tinggi"]) != (g["w"], g["h"]):
            masalah.append(f"resolusi {p['lebar']}x{p['tinggi']}")
        if abs(p["fps"] - 30) > 0.1:
            masalah.append(f"fps {p['fps']}")
        if abs(p["frame"] - frame_harap) > 2:
            masalah.append(f"frame {p['frame']} != ~{frame_harap}")
        if abs(p["durasi"] - potong) > 0.2:
            masalah.append(f"durasi {p['durasi']}")
        st = stats_frame(keluar, potong * 0.5)
        r["frame_stats"] = st
        if st["luma_std"] < 4.0 or st["warna_unik"] < 40:
            masalah.append(f"frame tengah nyaris polos: {st}")
        if masalah:
            r["catatan"] = "; ".join(masalah)
            return r
        r["status"] = "BERJALAN"
        r["catatan"] = (f"ffprobe {p['lebar']}x{p['tinggi']} {p['fps']}fps "
                        f"{p['frame']} frame {p['durasi']:.2f} dtk; "
                        f"frame tengah std {st['luma_std']}, "
                        f"{st['warna_unik']} warna sampel")
        return r
    except Exception as ex:
        r["catatan"] = f"pengecualian: {ex!r}"
        return r
    finally:
        r["waktu_total"] = round(time.time() - t_all, 1)
        HASIL.mkdir(parents=True, exist_ok=True)
        (HASIL / f"{num}.json").write_text(
            json.dumps(r, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8")
        print(f"{num} {r['id']}: {r['status']} "
              f"(render {r['waktu_render']} dtk) — {r['catatan']}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("nums", nargs="*")
    ap.add_argument("--keluarga", choices=["K1", "K2", "K3", "K4"])
    a = ap.parse_args()
    daftar = a.nums
    if a.keluarga:
        daftar = [n for n in SEMUA if keluarga(n) == a.keluarga]
    if not daftar:
        ap.error("beri nomor gaya atau --keluarga")
    gagal = 0
    for n in daftar:
        if uji_satu(n)["status"] != "BERJALAN":
            gagal += 1
    sys.exit(1 if gagal else 0)
