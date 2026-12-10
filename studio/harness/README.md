> # ⚠ DIPENSIUNKAN SEBAGAI MESIN RENDER — 10 Desember 2026
>
> Per keputusan Adryan (10 Desember 2026), `render.py` di folder ini
> **tidak lagi dipakai produksi**. Mesin render resmi Project Vexy
> sekarang **HyperFrames** lewat pipa baru di `studio/hf/` (lihat
> `studio/hf/README.md`); ke-62 gaya sudah diuji berjalan di sana
> (`studio/hf/TABEL-UJI-ASAP-62.md`). Berkas ini dipertahankan sebagai
> arsip yang tertanda jelas, bukan dihapus.
>
> **Yang tetap hidup dari folder ini:** `gabung.py` — tetap menjadi
> penyambung + verifikator chunk untuk pipa HyperFrames (dipanggil
> lewat `studio/hf/render.py gabung`), dan folder `vendor/` (three.js
> r128 + font Google lokal) yang tetap dipakai pembangun komposisi
> hf. Dokumentasi di bawah ini adalah dokumentasi harness lama,
> dipertahankan untuk catatan sejarah dan untuk `gabung.py`.

# Harness Render Gaya HTML — Vexy Studio (ARSIP)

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

## Mode chunk + gabung (render panjang per potongan)

Render utuh yang panjang bisa dipecah menjadi chunk pada batas waktu
global mana pun, lalu dirangkai kembali dengan `gabung.py`:

```bash
# chunk [0, 20.8) dari timeline 62,4 detik, 624 frame pada 30 fps
~/.local/bin/uv run --with playwright python ~/workspace/vexy/studio/harness/render.py \
    --gaya <folder-gaya> --keluar chunk1.mp4 --mulai 0 --sampai 20.8 --fps 30

# rangkai (urut sesuai waktu)
python3 ~/workspace/vexy/studio/harness/gabung.py \
    --masuk chunk1.mp4 chunk2.mp4 chunk3.mp4 --keluar final.mp4
```

- `--mulai A --sampai B` (keduanya wajib bersamaan) merender hanya frame
  untuk t global dalam `[A, B)`: jumlah frame `round((B-A)*fps)`, frame
  ke-i memakai `t = A + i/fps`. `--durasi` diabaikan dalam mode ini.
  Validasi: `0 <= A < B <= DURATION` gaya; di luar itu render berhenti
  dengan pesan jelas.
- Audio chunk: `SFX.render` selalu merender skor dari t=0, jadi harness
  merender sepanjang `B` lalu **mengiris jendela `[A, B)` pada level frame
  sampel WAV** (48000 Hz stereo; lewati `A*48000` frame sampel). Hasilnya
  audio chunk persis melanjutkan chunk sebelumnya pada sampel yang sama.
- `gabung.py` menyambung dengan ffmpeg concat demuxer: video stream-copy
  (parameter semua chunk — codec/resolusi/fps — diperiksa dulu; beda =
  gagal jelas), **audio selalu di-encode ulang ke AAC** (stream-copy AAC
  meninggalkan priming samples yang membuat drift; pelajaran render
  Kaggle Wealthnest). Sesudah menyambung, `gabung.py` memverifikasi via
  ffprobe: total frame video hasil = jumlah frame semua chunk dan durasi
  hasil dalam ±0,1 detik dari jumlah durasi chunk; exit non-nol bila
  tidak cocok.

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
