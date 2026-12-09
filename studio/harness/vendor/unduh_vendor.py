#!/usr/bin/env python3
"""Unduh semua dependensi runtime gaya ke vendor/ (three.js + Google Fonts).

Sumber URL ditemukan dari source.html di clone audit (read-only).
Hasil:
  vendor/three.min.js            — three.js r128 (CDNJS, lisensi MIT)
  vendor/fonts/<berkas>.woff2    — semua berkas font yang dirujuk 54 URL css2
  vendor/fonts-map.json          — {url css2 persis: css dengan url() lokal}
Harness memakai peta ini untuk memenuhi request jaringan dari halaman gaya
secara lokal, jadi render tidak bergantung CDN.
"""
import json, re, sys, urllib.request
from pathlib import Path

DI_SINI = Path(__file__).resolve().parent
GAYA = Path.home() / "workspace/vexy/audit-vexy-skills/prompts/styles"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36"}


def ambil(url: str) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main() -> None:
    # three.js r128
    three = DI_SINI / "three.min.js"
    if not three.exists():
        three.write_bytes(ambil(
            "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"))
    print("three.min.js:", three.stat().st_size, "byte")

    urls = set()
    for html in sorted(GAYA.glob("*/source.html")):
        teks = html.read_text(encoding="utf-8", errors="ignore")
        urls.update(re.findall(r"https://fonts\.googleapis\.com/css2\?[^\s\"']+", teks))
    print("URL css2 unik:", len(urls))

    dir_font = DI_SINI / "fonts"
    dir_font.mkdir(exist_ok=True)
    peta, gagal = {}, []
    for url in sorted(urls):
        try:
            css = ambil(url).decode("utf-8")
        except Exception as e:  # noqa: BLE001
            gagal.append((url, str(e)))
            continue
        for g in sorted(set(re.findall(r"https://fonts\.gstatic\.com/[^\s)]+", css))):
            nama = g.rsplit("/", 1)[-1]
            tujuan = dir_font / nama
            if not tujuan.exists():
                tujuan.write_bytes(ambil(g))
            css = css.replace(g, nama)
        peta[url] = css
    (DI_SINI / "fonts-map.json").write_text(
        json.dumps(peta, ensure_ascii=False, indent=1), encoding="utf-8")
    berkas = list(dir_font.glob("*.woff2"))
    print("font terunduh:", len(berkas),
          "total byte:", sum(b.stat().st_size for b in berkas))
    print("css terpetakan:", len(peta), "gagal:", len(gagal))
    for u, e in gagal:
        print("GAGAL:", u, "->", e, file=sys.stderr)


if __name__ == "__main__":
    main()
