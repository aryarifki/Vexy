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

Mode chunk: --mulai A --sampai B merender hanya frame untuk t global
[A, B) — frame ke-i memakai t = A + i/fps, audio skor dirender dari 0
sepanjang B lalu diiris pada level sampel — untuk dirangkai kembali
menjadi satu MP4 utuh dengan gabung.py.

Opsi skala (aditif, 2026-12-10, Bukti Master 1080p Fase 2): --skala F
menambahkan filter `scale=...:flags=lanczos` ke pipa ffmpeg sehingga
keluaran diskalakan F kali ukuran kanvas (mis. --skala 1.5 mengubah
1280x720 menjadi 1920x1080, Jalan A di SPESIFIKASI-FORMAT-PANJANG.md
§1.1). Tanpa opsi ini (bawaan 1.0) tidak ada filter skala yang
ditambahkan dan perilaku keluaran persis seperti sebelumnya.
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
    ap.add_argument("--skala", type=float, default=1.0,
                    help="faktor skala keluaran ffmpeg (lanczos); bawaan "
                         "1.0 = tanpa filter skala, perilaku lama persis. "
                         "Contoh: 1.5 untuk 1280x720 -> 1920x1080")
    ap.add_argument("--tanpa-audio", action="store_true")
    ap.add_argument("--mulai", type=float, default=None,
                    help="mode chunk: awal jendela waktu global (detik)")
    ap.add_argument("--sampai", type=float, default=None,
                    help="mode chunk: akhir jendela waktu global (detik, eksklusif)")
    a = ap.parse_args()
    if (a.mulai is None) != (a.sampai is None):
        print("--mulai dan --sampai harus diberikan bersamaan", file=sys.stderr)
        return 2
    if not a.skala > 0:
        print("--skala harus > 0", file=sys.stderr)
        return 2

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
            chunk = a.mulai is not None
            if chunk:
                if not 0 <= a.mulai < a.sampai <= dur_total + 1e-6:
                    print(f"RENTANG CHUNK TIDAK VALID: mulai={a.mulai} "
                          f"sampai={a.sampai} DURATION={dur_total}",
                          file=sys.stderr)
                    return 2
                # audio dirender dari t=0 sepanjang `sampai`, lalu diiris
                dur = a.sampai
            else:
                dur = a.durasi or min(dur_total, 6.0)
                dur = min(dur, dur_total)
            ukuran = page.evaluate(
                "({w: document.getElementById('stage').width,"
                " h: document.getElementById('stage').height})")
            print(f"DURATION={dur_total} render={dur}s canvas={ukuran}")
            if chunk:
                print(f"CHUNK: [{a.mulai}, {a.sampai}) "
                      f"frame={round((a.sampai - a.mulai) * a.fps)} "
                      f"fps={a.fps}")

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
                mentah = base64.b64decode(b64)
                if chunk:
                    # SFX.render selalu mulai dari t=0: iris jendela
                    # [mulai, sampai) pada level frame sampel stereo
                    # float32 (2 kanal x 4 byte = 8 byte per frame sampel).
                    lewati = int(round(a.mulai * 48000)) * 8
                    ambil = int(round((a.sampai - a.mulai) * 48000)) * 8
                    mentah = mentah[lewati:lewati + ambil]
                tulis_wav(wav_path, mentah, 48000)

            # --- frame per frame ke pipa ffmpeg ---
            keluar = Path(a.keluar)
            keluar.parent.mkdir(parents=True, exist_ok=True)
            vf = []
            rantai_vf = []
            if a.mode == "panggung":
                warna = a.warna_panggung.replace("#", "0x")
                rantai_vf.append(
                    f"scale=w=1280:h=720:"
                    "force_original_aspect_ratio=decrease,"
                    f"pad=1280:720:(ow-iw)/2:(oh-ih)/2:color={warna}")
                dasar_w, dasar_h = 1280, 720
            else:
                dasar_w, dasar_h = int(ukuran["w"]), int(ukuran["h"])
            if a.skala != 1.0:
                # Dimensi keluaran harus genap untuk yuv420p/libx264.
                out_w = int(round(dasar_w * a.skala))
                out_h = int(round(dasar_h * a.skala))
                out_w -= out_w % 2
                out_h -= out_h % 2
                rantai_vf.append(
                    f"scale=w={out_w}:h={out_h}:flags=lanczos")
                print(f"SKALA: {a.skala}x {dasar_w}x{dasar_h} "
                      f"-> {out_w}x{out_h} (lanczos)")
            if rantai_vf:
                vf = ["-vf", ",".join(rantai_vf)]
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
            if chunk:
                n = round((a.sampai - a.mulai) * a.fps)
                t_awal = a.mulai
            else:
                n = int(dur * a.fps)
                t_awal = 0.0
            for i in range(n):
                t = t_awal + i / a.fps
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
