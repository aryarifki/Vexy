#!/usr/bin/env python3
"""Pra-render audio produksi Vexy: skor SFX satu gaya -> audio.wav.

HyperFrames tidak merender skor Web Audio offline; ia hanya
menempatkan berkas media. Skrip ini memanggil SFX.render dari halaman
asli gaya (metode identik harness lama) dan menulis hasilnya sebagai
audio.wav di folder komposisi gaya itu, sepanjang durasi penuh gaya.

Jalan (butuh Playwright dari cache bersama, jangan pasang ulang):
  ~/.local/bin/uv run --with playwright python audio.py 05
  ~/.local/bin/uv run --with playwright python audio.py --semua
"""
import argparse, base64, functools, http.server, json, socketserver
import sys, threading, wave, array
from pathlib import Path

HF = Path(__file__).resolve().parent
sys.path.insert(0, str(HF))
from bangun import info_gaya, KELUAR, VENDOR  # noqa: E402


class Diam(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def render_skor(folder: Path, dur: float, keluar: Path) -> None:
    # Intersepsi request persis seperti harness lama: font dan three.js
    # dipenuhi dari vendor lokal, request luar lain dibatalkan. Tanpa
    # ini halaman asli bergantung pada CDN dan window.__ready bisa
    # tidak pernah tercapai (terbukti pada gaya 08 di bawah beban).
    peta_font = json.loads((VENDOR / "fonts-map.json").read_text(encoding="utf-8"))
    three_js = (VENDOR / "three.min.js").read_bytes()
    handler = functools.partial(Diam, directory=str(folder))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as srv:
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--use-gl=swiftshader",
                                        "--enable-unsafe-swiftshader",
                                        "--mute-audio", "--no-sandbox"])
            page = b.new_page()

            def rute(route):
                u = route.request.url
                if "fonts.googleapis.com/css2" in u:
                    css = peta_font.get(u)
                    if css is None:
                        route.continue_()
                        return
                    route.fulfill(status=200, content_type="text/css", body=css)
                elif "fonts.gstatic.com" in u or (
                        "fonts.googleapis.com" in u and u.endswith(".woff2")):
                    berkas = VENDOR / "fonts" / u.rsplit("/", 1)[-1]
                    if berkas.exists():
                        route.fulfill(status=200, content_type="font/woff2",
                                      body=berkas.read_bytes())
                    else:
                        route.abort()
                elif "cdnjs.cloudflare.com/ajax/libs/three.js" in u:
                    route.fulfill(status=200,
                                  content_type="application/javascript",
                                  body=three_js)
                elif u.startswith(f"http://127.0.0.1:{port}"):
                    route.continue_()
                else:
                    route.abort()

            page.route("**/*", rute)
            page.goto(f"http://127.0.0.1:{port}/source.html")
            page.wait_for_function("window.__ready === true", timeout=90000)
            b64 = page.evaluate(
                """async (dur) => {
                  const r = await window.SFX.render(
                    window.scoreSound, dur, 48000, {voiceover: false});
                  const u8 = new Uint8Array(r.inter.buffer,
                    r.inter.byteOffset, r.inter.byteLength);
                  let s = '';
                  for (let i = 0; i < u8.length; i += 32768)
                    s += String.fromCharCode(...u8.subarray(i, i + 32768));
                  return btoa(s);
                }""", dur)
            b.close()
        srv.shutdown()
    mentah = base64.b64decode(b64)
    f = array.array("f"); f.frombytes(mentah)
    pcm = array.array("h", (int(max(-1.0, min(1.0, x)) * 32767) for x in f))
    keluar.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(keluar), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000)
        w.writeframes(pcm.tobytes())
    print(f"{keluar}: {keluar.stat().st_size} byte, "
          f"{len(f) // 2 / 48000:.2f} detik")


def satu(num: str) -> None:
    g = info_gaya(num)
    keluar = KELUAR / g["folder"].name / "audio.wav"
    render_skor(g["folder"], g["dur"], keluar)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("num", nargs="?", help="nomor gaya dua digit")
    ap.add_argument("--semua", action="store_true")
    a = ap.parse_args()
    if a.semua:
        from bangun import GAYA_ROOT
        idx = json.loads((GAYA_ROOT / "index.json").read_text(encoding="utf-8"))
        gagal = []
        for e in idx:
            try:
                satu(e["num"])
            except Exception as ex:
                gagal.append((e["num"], repr(ex)))
        for n, pesan in gagal:
            print(f"GAGAL {n}: {pesan}", file=sys.stderr)
        sys.exit(1 if gagal else 0)
    if not a.num:
        ap.error("beri nomor gaya atau --semua")
    satu(a.num)
