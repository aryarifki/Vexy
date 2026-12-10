#!/usr/bin/env python3
"""Pembangun komposisi HyperFrames produksi Vexy.

Diberi nomor gaya (mis. 05), menghasilkan komposisi HyperFrames siap
render di studio/hf/komposisi/<folder-gaya>/ dari source.html asli gaya
itu di pustaka Vexy-Skills. Pola porting persis seperti yang terbukti
pada uji HyperFrames (lihat uji-hyperframes/LAPORAN-KELUARGA.md):

- Kode adegan diekstrak BYTE-PER-BYTE dari <script> utama source.html
  (sampai sebelum bagian PLAYER) — tidak ada logika gambar yang ditulis
  ulang.
- Kode baru hanya blok kabel hf-seek (±23 baris): listener peristiwa
  hf-seek memanggil fungsi gambar asli; timeline GSAP kosong
  didaftarkan untuk memenuhi kontrak root-timeline HyperFrames.
- Font dimuat lokal dari vendor harness (bukan CDN) agar deterministik;
  berkas font kit Google Fonts yang bernama harfiah "font?kit=..."
  diganti nama aman (server berkas statis memotong query -> 404).
- three.min.js r128 dilokalkan dari vendor harness bila gaya three.
- Audio TIDAK dibangun di sini: jalankan audio.py sesudahnya untuk
  mengisi audio.wav (skor SFX dirender offline dari halaman asli).

Pakai:
  python3 bangun.py 05                # komposisi aspek bawaan
  python3 bangun.py 28 --panggung '#0f2a24'   # varian panggung 1920x1080
  python3 bangun.py --semua           # bangun ke-62 gaya (aspek bawaan)
"""
import argparse, json, re, shutil, sys
from pathlib import Path

HF = Path(__file__).resolve().parent
STUDIO = HF.parent
GAYA_ROOT = Path("/home/hatch/workspace/vexy/audit-vexy-skills/prompts/styles")
VENDOR = STUDIO / "harness" / "vendor"
KELUAR = HF / "komposisi"


def info_gaya(num: str) -> dict:
    """Metadata gaya dari index.json + source.html (STYLE dan TL.D)."""
    idx = json.loads((GAYA_ROOT / "index.json").read_text(encoding="utf-8"))
    entri = next((e for e in idx if e["num"] == num), None)
    if entri is None:
        raise SystemExit(f"nomor gaya {num} tidak ada di index.json")
    folder = GAYA_ROOT / Path(entri["path"]).name
    teks = (folder / "source.html").read_text(encoding="utf-8")
    # Ukuran canvas: tag <canvas id="stage"> berlaku untuk ke-62 gaya.
    mc = re.search(r'<canvas id="stage" width="(\d+)" height="(\d+)"', teks)
    if not mc:
        raise SystemExit(f"{num}: tag canvas #stage tidak ditemukan")
    w, h = int(mc.group(1)), int(mc.group(2))
    # three/footage: blok STYLE ada di gaya 08-62. Gaya 01-07 tidak punya
    # blok STYLE; di sana three dibaca dari tag skrip three.js dan
    # footage dari masukan berkas A-roll (hanya gaya 06).
    m = re.search(r"const STYLE = \{([^}]*)\}", teks)
    if m:
        blok = m.group(1)
        three = re.search(r"three:\s*true", blok) is not None
        footage = re.search(r"footage:\s*true", blok) is not None
    else:
        three = "three.min.js" in teks or "ajax/libs/three.js" in teks
        footage = 'id="arfile"' in teks
    md = re.search(r"TL = \{\s*D:\s*([0-9.]+)", teks)
    if not md:
        raise SystemExit(f"{num}: TL.D tidak ditemukan")
    return dict(num=num, id=entri["id"], name=entri["name"],
                folder=folder, w=w, h=h, three=three, footage=footage,
                dur=float(md.group(1)))


def ekstrak_skrip(sumber: Path) -> str:
    lines = sumber.read_text(encoding="utf-8").splitlines()
    akhir = next(i for i, l in enumerate(lines) if "PLAYER ===" in l)
    awal = max(i for i in range(akhir) if lines[i].strip() == "<script>")
    skrip = "\n".join(lines[awal + 1:akhir])
    assert "const CM = " in skrip and "function explainer" in skrip, sumber
    assert "function scoreSound" in skrip, sumber
    assert "getElementById('play')" not in skrip, sumber
    return skrip


def bangun_fonts(sumber: Path, proyek: Path) -> list:
    """fonts.css lokal dari fonts-map vendor; kembalikan daftar string
    document.fonts.load untuk buildReady."""
    teks = sumber.read_text(encoding="utf-8")
    m = re.search(r'href="(https://fonts\.googleapis\.com/css2\?[^"]+)"', teks)
    if not m:
        raise SystemExit(f"{sumber}: URL font Google tidak ditemukan")
    url = m.group(1)
    peta = json.loads((VENDOR / "fonts-map.json").read_text(encoding="utf-8"))
    css = peta.get(url)
    if css is None:
        kunci = [k for k in peta if url.split("&display=")[0] in k]
        if not kunci:
            raise SystemExit(f"URL font tidak ada di peta vendor: {url}")
        css = peta[kunci[0]]
    blok = re.findall(r"/\*\s*([a-z-]+)\s*\*/\s*(@font-face\s*{[^}]*})", css)
    if not blok:
        blok = [("", b) for b in re.findall(r"@font-face\s*{[^}]*}", css)]
    fon_dir = proyek / "fonts"
    fon_dir.mkdir(parents=True, exist_ok=True)
    keluar, muat = [], []
    for i, (subset, b) in enumerate(blok):
        fam = re.search(r"font-family:\s*'([^']+)'", b).group(1)
        wgt = re.search(r"font-weight:\s*([0-9]+)", b).group(1)
        sty = re.search(r"font-style:\s*([a-z]+)", b).group(1)
        f = re.search(r"url\(([^)]+)\)", b).group(1).rsplit("/", 1)[-1]
        if "?" in f or "&" in f:
            # Berkas vendor bernama harfiah "font?kit=...&skey=..." (URL kit
            # Google Fonts): server berkas statis memotong query -> 404.
            # Ganti nama aman yang unik per blok.
            f_baru = (re.sub(r"[^A-Za-z0-9]+", "-", fam).strip("-")
                      + f"-{sty}-{wgt}-{i}.woff2")
            shutil.copy2(VENDOR / "fonts" / f, fon_dir / f_baru)
            keluar.append(f"/* {subset} */\n" + b.replace(
                re.search(r"url\([^)]+\)", b).group(0),
                f"url(fonts/{f_baru})"))
        else:
            keluar.append(f"/* {subset} */\n" + b.replace(
                re.search(r"url\([^)]+\)", b).group(0), f"url(fonts/{f})"))
            shutil.copy2(VENDOR / "fonts" / f, fon_dir / f)
        muat.append(f"{sty} {wgt} 40px \"{fam}\"")
    (proyek / "fonts.css").write_text("\n".join(keluar) + "\n",
                                      encoding="utf-8")
    return sorted(set(muat))


def bangun(num: str, panggung: str | None = None) -> Path:
    g = info_gaya(num)
    nama = g["folder"].name + ("-panggung" if panggung else "")
    proyek = KELUAR / nama
    proyek.mkdir(parents=True, exist_ok=True)
    sumber = g["folder"] / "source.html"
    skrip = ekstrak_skrip(sumber)
    muat = bangun_fonts(sumber, proyek)
    if g["three"]:
        shutil.copy2(VENDOR / "three.min.js", proyek / "three.min.js")
    shutil.copy2(HF / "gsap.min.js", proyek / "gsap.min.js")
    shutil.copy2(HF / "hyperframes.json", proyek / "hyperframes.json")
    (proyek / "meta.json").write_text(json.dumps(
        {"id": f"vexy-{g['id']}" + ("-panggung" if panggung else ""),
         "name": f"Vexy {g['num']} {g['name']}" + (" (panggung)" if panggung else ""),
         "createdAt": "2026-12-10T00:00:00.000Z"}, indent=2) + "\n")

    dur = g["dur"]
    muat_js = ", ".join(json.dumps(x) for x in muat)
    kabel = f"""
// ==================== KABEL HYPERFRAMES (satu-satunya kode baru) ====================
// Kontrak canvas HyperFrames: gambar dari e.detail.time pada listener hf-seek;
// data-duration di root. Timeline GSAP kosong didaftarkan hanya untuk memenuhi
// kontrak root-timeline; ia tidak menggerakkan apa pun.
const cvs = document.getElementById('stage'), ctx = cvs.getContext('2d');
const HF_DUR = {dur};
function hfRenderAt(t) {{ explainer(ctx, clamp(t, 0, HF_DUR)); }}
window.addEventListener('hf-seek', (e) => {{ hfRenderAt(e.detail.time); }});
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
tl.to({{ v: 0 }}, {{ v: 1, duration: HF_DUR, ease: 'none' }}, 0);
window.__timelines['main'] = tl;
tl.seek(0);
window.__hf = window.__hf || {{}};
window.__hf.buildReady = window.__hf.buildReady || {{}};
window.__hf.buildReady['fonts'] = (async () => {{
  try {{
    await Promise.all([{muat_js}].map((f) => document.fonts.load(f, 'AaZz09')));
    await document.fonts.ready;
  }} catch (e) {{}}
  hfRenderAt(0);
}})();
"""
    cw, ch = g["w"], g["h"]
    if panggung:
        rw, rh = 1920, 1080
        skala = rh / ch
        lebar_css = cw * skala
        kanvas = (f'<div style="position:absolute;left:50%;top:50%;'
                  f'transform:translate(-50%,-50%);width:{lebar_css}px;'
                  f'height:{rh}px;">'
                  f'<canvas id="stage" class="clip" data-start="0" '
                  f'data-duration="{dur}" data-track-index="0" '
                  f'width="{cw}" height="{ch}" '
                  f'style="display:block;width:100%;height:100%;"></canvas>'
                  f'</div>')
        bg = panggung
    else:
        rw, rh = cw, ch
        kanvas = (f'<canvas id="stage" class="clip" data-start="0" '
                  f'data-duration="{dur}" data-track-index="0" '
                  f'width="{cw}" height="{ch}"></canvas>')
        bg = "#000"
    three_tag = ('<script src="three.min.js"></script>\n    '
                 if g["three"] else "")
    html = f"""<!doctype html>
<html lang="id">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={rw}, height={rh}" />
    <link rel="stylesheet" href="fonts.css" />
    <script src="gsap.min.js"></script>
    {three_tag}<style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {rw}px; height: {rh}px; overflow: hidden; background: {bg}; }}
      #root {{ position: relative; width: {rw}px; height: {rh}px; background: {bg}; }}
      #stage {{ display: block; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="{rw}" data-height="{rh}">
      {kanvas}
      <audio id="skor" class="clip" src="audio.wav" data-start="0" data-duration="{dur}" data-track-index="1" preload="auto"></audio>
    </div>
    <script>
{skrip}
{kabel}
    </script>
  </body>
</html>
"""
    (proyek / "index.html").write_text(html, encoding="utf-8")
    print(f"{num} {g['id']}: komposisi -> {proyek} "
          f"({cw}x{ch}, {dur} dtk, three={g['three']}, footage={g['footage']})")
    return proyek


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("num", nargs="?", help="nomor gaya dua digit, mis. 05")
    ap.add_argument("--semua", action="store_true",
                    help="bangun ke-62 gaya (aspek bawaan)")
    ap.add_argument("--panggung", metavar="WARNA",
                    help="bangun varian panggung 1920x1080 dengan warna latar ini")
    a = ap.parse_args()
    if a.semua:
        idx = json.loads((GAYA_ROOT / "index.json").read_text(encoding="utf-8"))
        gagal = []
        for e in idx:
            try:
                bangun(e["num"])
            except SystemExit as ex:
                gagal.append((e["num"], str(ex)))
        for n, pesan in gagal:
            print(f"GAGAL {n}: {pesan}", file=sys.stderr)
        sys.exit(1 if gagal else 0)
    if not a.num:
        ap.error("beri nomor gaya atau --semua")
    bangun(a.num, a.panggung)
