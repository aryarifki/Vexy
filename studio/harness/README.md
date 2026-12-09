# Harness Render Gaya HTML — Vexy Studio

Mengubah folder gaya dari pustaka Vexy-Skills (satu `source.html` + `style.json`)
menjadi **MP4 16:9**, sepenuhnya lokal. Inilah yang membuat ke-62 gaya bisa dipakai:
setiap gaya adalah berkas HTML mandiri dengan mesin yang sama
(`window.seek(t)` menggambar frame sebagai fungsi murni dari waktu,
`SFX.render(scoreSound, …)` merender skor suaranya secara offline).

## Cara pakai

```bash
~/.local/bin/uv run --with playwright python ~/workspace/vexy/studio/harness/render.py \
    --gaya <folder-gaya> --keluar <berkas.mp4> [--durasi 6] [--fps 30] \
    [--mode kanvas|panggung] [--warna-panggung '#fbf7ee']
```

- `--mode kanvas` — tangkap bitmap canvas apa adanya. Untuk gaya 16:9 bawaan
  (01–07, kanvas 1280×720) dan gaya yang sudah diporting ke 1280×720.
- `--mode panggung` — canvas vertikal (720×1280) ditempatkan utuh di tengah
  panggung 1280×720 berwarna `--warna-panggung` (samakan dengan warna latar
  gaya). Jalur cepat memakai gaya vertikal sebelum porting tata letak selesai.
- Audio selalu ikut: skor SFX gaya dirender offline pada timeline yang sama
  dengan gambar, lalu di-mux sebagai AAC. `--tanpa-audio` untuk mematikan.

## Cara kerja (mengapa rendernya reproduksibel)

1. Folder gaya disajikan lewat HTTP lokal; Playwright (Chromium headless dari
   cache bersama `~/.cache/ms-playwright`, instalasi yang sama dengan uji
   huashu — jangan pasang ulang) membuka `source.html`.
2. **Semua request keluar dicegat**: `fonts.googleapis.com/css2` dipenuhi dari
   `vendor/fonts-map.json`, berkas `.woff2` dari `vendor/fonts/`,
   `three.min.js` r128 dari `vendor/three.min.js`; request luar lain diblokir
   dan dicatat. Render tidak bergantung CDN dan tidak berubah karena jaringan.
3. Harness menunggu `window.__ready === true` (sinyal font selesai dimuat),
   membaca `window.DURATION`, lalu untuk setiap frame memanggil
   `window.seek(i/fps)` dan menangkap canvas `#stage` via `toDataURL`.
4. Frame dialirkan ke ffmpeg (image2pipe → libx264). Audio diambil dari
   `SFX.render(window.scoreSound, dur, 48000)` sebagai Float32 interleaved,
   ditulis menjadi WAV int16, lalu di-mux.

Perbarui vendor bila pustaka gaya berubah:
`python3 vendor/unduh_vendor.py` (mengunduh three.js + seluruh font yang
dirujuk 62 gaya; lisensi: three.js MIT, font Google OFL 1.1).

## Acuan: pola render Playwright dari `ai-video-editor`

Sesuai putusan audit, skill `ai-video-editor` (repo Vexy-Skills) **tidak**
dipasang sebagai skill produksi — ia editor talking-head, di luar misi Vexy
yang faceless. Nilai yang diambil adalah **pola harness render 16:9-nya**,
yang didokumentasikan di sini sebagai acuan (berkas acuan:
`skills/ai-video-editor/scripts/render.py` + `common.py` di clone audit):

- **Async Playwright + server lokal**: `serve()` menyajikan folder kerja via
  HTTP lokal; halaman dibuka dengan `async_playwright`, viewport 1400×1000,
  `device_scale_factor=1`.
- **Kesalahan = gagal keras**: `pageerror` dan `console` bertipe error
  dikumpulkan sejak awal; bila halaman tidak mencapai `window.__ready`
  (timeout 90 detik) atau ada error cerita, render berhenti dengan daftar
  error — bukan video setengah jadi. Harness Vexy meniru disiplin ini
  (mengumpulkan `pageerror` dan mencatat request luar yang diblokir).
- **Injeksi keadaan render**: `add_init_script` memasang `window.__RENDER
  = { scale }` dan skrip HiDPI sebelum halaman dimuat, agar halaman tahu ia
  sedang dirender dan pada skala berapa.
- **Kontrak frame eksplisit**: halaman menyediakan `window.__renderFrame(t,
  base64JpegFootage, quality)` — footage didekode oleh ffmpeg menjadi
  image2pipe MJPEG di sisi Python, dikirim per frame ke halaman untuk
  dikomposit, dan hasilnya (PNG base64) dikembalikan. Untuk gaya Vexy yang
  tanpa footage, kontrak ini menyusut menjadi `window.seek(t)` bawaan mesin
  gaya sendiri — alasan harness kita tidak perlu lapisan komposit.
- **Audio per potongan**: SFX dirender sekali lewat `window.__renderSfx(48000)`
  dan dipindah dalam potongan `window.__sfxChunk(offset, len)` (menghindari
  satu transfer raksasa). Harness Vexy memakai trik yang sama (btoa per
  potongan 32 KB) untuk `SFX.render`.
- **Paralel per rentang**: rentang frame dibagi ke chunk 240 frame untuk
  pekerja paralel. Harness Vexy saat ini satu pekerja (RAM VM terbatas);
  pola chunk ini jalur peningkatan bila render dipindah ke mesin lebih besar.
- **Argumen peluncuran Chromium**: `--force-color-profile=srgb`,
  `--disable-background-timer-throttling`,
  `--disable-renderer-backgrounding` — menjaga konsistensi warna dan
  mencegah timer latar ditahan selama render panjang.

## Batas yang diketahui

- Gaya three.js dirender lewat SwiftShader (tanpa GPU): benar tetapi lambat;
  registri menandainya `BERAT-3D`.
- Gaya vertikal dalam mode `kanvas` menghasilkan MP4 vertikal; untuk keluaran
  16:9 gunakan mode `panggung` atau porting tata letak (contoh porting:
  `studio/gaya-port/28-timeline-rail-landscape/`).
