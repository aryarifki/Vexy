#!/usr/bin/env python3
"""Harness render gaya HTML Vexy — folder gaya -> MP4 16:9.

Pola: tangkap frame headless per `window.seek(t)` + render audio offline
`SFX.render(scoreSound, ...)` lalu mux dengan ffmpeg. Semua dependensi
runtime (Google Fonts, three.js) dipenuhi dari vendor/ lokal lewat
pencegatan request Playwright — render tidak menyentuh CDN.

Jalan:
  ~/.local/bin/uv run --with playwright python render.py \
      --gaya <folder-gaya|berkas.html> --keluar <out.mp4> \
      [--durasi 5] [--fps 30] [--mode kanvas|panggung] [--warna-panggung '#fbf7ee']

Mode:
  kanvas   — tangkap bitmap canvas apa adanya (untuk gaya 16:9 bawaan dan
             gaya yang sudah diporting; keluaran mengikuti ukuran canvas,
             gaya bawaan landscape = 1280x720 persis).
  panggung — tangkap canvas bawaan lalu tempatkan utuh di atas panggung
             1280x720 berwarna (untuk gaya vertikal yang belum diporting).
"""
import argparse, base64, functools, http.server, json, re, socketserver
import struct, subprocess, sys, threading, wave
from pathlib import Path

DI_SINI = Path(__file__).resolve().parent
VENDOR = DI_SINI / "vendor"


class ServerDiam(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):  # noqa: D102
        pass


def tulis_wav(path: Path, inter: bytes, sr: int) -> None:
    """inter = byte mentah Float32Array interleaved stereo -> WAV int16."""
    import array
    f = array.array("f")
    f.frombytes(inter)
    pcm = array.array("h", (int(max(-1.0, min(1.0, x)) * 32767) for x in f))
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gaya", required=True, help="folder gaya atau berkas .html")
    ap.add_argument("--keluar", required=True)
    ap.add_argument("--durasi", type=float, default=None,
                    help="detik; bawaan = min(DURATION gaya, 6)")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--mode", choices=["kanvas", "panggung"], default="kanvas")
    ap.add_argument("--warna-panggung", default="#101014")
    ap.add_argument("--tanpa-audio", action="store_true")
    a = ap.parse_args()

    gaya = Path(a.gaya).resolve()
    html = gaya if gaya.is_file() else gaya / "source.html"
    if not html.exists():
        print("TIDAK ADA:", html, file=sys.stderr)
        return 2
    root = html.parent

    peta_font = json.loads((VENDOR / "fonts-map.json").read_text(encoding="utf-8"))
    three_js = (VENDOR / "three.min.js").read_bytes()

    handler = functools.partial(ServerDiam, directory=str(root))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as srv:
        port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{port}/{html.name}"

        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser = p.chromium.launch(args=[
                "--use-gl=swiftshader", "--enable-unsafe-swiftshader",
                "--mute-audio", "--no-sandbox"])
            page = browser.new_page(viewport={"width": 1400, "height": 1000})
            galat = []
            page.on("pageerror", lambda e: galat.append(str(e)))

            def rute(route):
                u = route.request.url
                if "fonts.googleapis.com/css2" in u:
                    css = peta_font.get(u)
                    if css is None:  # URL tak dikenal: ambil dari jaringan sekali
                        route.continue_()
                        return
                    # url(<nama>.woff2) di CSS hasil vendor bersifat relatif
                    # terhadap origin googleapis; arahkan ke berkas lokal
                    # lewat pola intersepsi gstatic di bawah.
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
                    galat.append("request luar diblokir: " + u)
                    route.abort()

            page.route("**/*", rute)
            page.goto(url)
            page.wait_for_function("window.__ready === true", timeout=60000)
            dur_total = page.evaluate("window.DURATION")
            dur = a.durasi or min(dur_total, 6.0)
            dur = min(dur, dur_total)
            ukuran = page.evaluate(
                "({w: document.getElementById('stage').width,"
                " h: document.getElementById('stage').height})")
            print(f"DURATION={dur_total} render={dur}s canvas={ukuran}")

            # --- audio offline (skor yang sama dengan gambar) ---
            wav_path = None
            if not a.tanpa_audio:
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
                wav_path = Path(a.keluar).with_suffix(".wav")
                tulis_wav(wav_path, base64.b64decode(b64), 48000)

            # --- frame per frame ke pipa ffmpeg ---
            keluar = Path(a.keluar)
            keluar.parent.mkdir(parents=True, exist_ok=True)
            vf = []
            if a.mode == "panggung":
                warna = a.warna_panggung.replace("#", "0x")
                vf = ["-vf", (f"scale=w=1280:h=720:"
                              "force_original_aspect_ratio=decrease,"
                              f"pad=1280:720:(ow-iw)/2:(oh-ih)/2:color={warna}")]
            cmd = ["ffmpeg", "-y", "-f", "image2pipe", "-framerate",
                   str(a.fps), "-i", "-"]
            if wav_path:
                cmd += ["-i", str(wav_path)]
            cmd += [*vf, "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-preset", "medium", "-r", str(a.fps)]
            if wav_path:
                cmd += ["-c:a", "aac", "-shortest"]
            cmd += [str(keluar)]
            log_ff = open(keluar.with_suffix(".ffmpeg.log"), "wb")
            proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                                    stdout=subprocess.DEVNULL, stderr=log_ff)
            n = int(dur * a.fps)
            for i in range(n):
                t = i / a.fps
                page.evaluate("(t) => window.seek(t)", t)
                data = page.evaluate(
                    "document.getElementById('stage')"
                    ".toDataURL('image/png').split(',')[1]")
                proc.stdin.write(base64.b64decode(data))
            proc.stdin.close()
            proc.wait()
            browser.close()
        srv.shutdown()

    if wav_path and wav_path.exists():
        wav_path.unlink()
    print("SELESAI:", a.keluar)
    for g in galat[:10]:
        print("CATATAN:", g, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
