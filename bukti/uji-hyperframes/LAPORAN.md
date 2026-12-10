# Laporan Uji A/B: HyperFrames vs Harness Vexy

Tanggal: 10 Desember 2026 · Mesin: VM yang sama untuk kedua pihak ·
Pekerjaan acuan: gaya 02 versi panjang, chunk pertama [0, 624 frame) =
20,8 detik pertama, kanvas 1280×720, 30 fps.

Acuan harness: `~/workspace/user/files/bukti-render-panjang-vexy.mp4`
(624 frame pertamanya), waktu render chunk ini di VM ini **187 detik**
(dioperasikan agy). Hasil HyperFrames run 1 tersimpan sebagai
`~/workspace/user/files/bukti-hyperframes-chunk.mp4`.

## Hasil utama

| Aspek | Harness Vexy | HyperFrames 0.10.29 |
|---|---|---|
| Waktu render chunk (dinding) | 187 dtk | **94,2 dtk** (run 1), 95,2 dtk (run 2) |
| Waktu render menurut alatnya sendiri | — (termasuk di 187) | 90,1 / 90,5 dtk (tangkap 88,3 + audio 4,8 + lain-lain) |
| Pekerja render | 1 | 1 (gerbang encode memilih single worker) |
| Spesifikasi keluaran | 624 frame, 1280×720, 30 fps, 20,800 dtk, AAC 48 kHz | persis sama pada kedua run |
| Determinisme run-ke-run | terbukti bit-exact antar-chunk pada mesin sama | **624/624 frame identik** (framemd5 frame terdekode, run 1 vs run 2) |
| Kesamaan terhadap pihak lain | — | 0/624 frame bit-identik; SSIM global **0,9752** (Y 0,9659 · U 0,9964 · V 0,9916) |
| SSIM frame 100 / 300 / 600 vs acuan | — | 0,9662 / 0,9608 / 0,9648 |
| Audio | skor SFX dirender harness sendiri | aset WAV yang sama; peak −6,85 vs −6,95 dB, RMS −30,67 vs −30,73 dB |
| Ukuran berkas | (bagian dari 11,9 MB / 62,4 dtk) | 4,38 MB pada CRF 18 (disamakan ke harness; bawaan HF "looks" = CRF 16) |

**Putusan untuk pekerjaan chunk ini: HyperFrames ±2× lebih cepat,
deterministik penuh run-ke-run, dan setara secara visual.** Komposisi,
urutan gambar, pewaktuan, dan warna sama; pemeriksaan berdampingan pada
frame t=3, t=10, dan t=16 detik tidak menunjukkan elemen hilang atau
bergeser (angka counter pada t=16 sama persis: 14.4). Perbedaan terhadap
acuan hanya pada tekstur kapur/grain di level piksel (SSIM luma 0,966,
kroma ≥0,991) — wajar untuk dua build Chromium dan dua jalur tangkap
yang berbeda, tetapi berarti keluaran kedua mesin **tidak bit-identik**:
mencampur chunk HyperFrames dan chunk harness dalam satu film berisiko
meninggalkan perbedaan tekstur yang terlihat di sambungan, sedangkan
sambungan antar-chunk harness sendiri selama ini bit-exact.

## Biaya adopsi yang teramati

### Gesekan pemasangan di VM ini

1. `npm install hyperframes` sendiri mulus: 20 detik, 79 paket, 123 MB
   (hyperframes 0.10.29; syarat Node 22.19+ dan FFmpeg terpenuhi).
2. **HyperFrames menolak berjalan dengan cache bawaan di VM ini.**
   `~/.cache` (dan seluruh `/home/hatch`, mode 2770 grup nogroup) dianggap
   bisa diubah akun lain, sehingga `check`/`render` gagal keras. Obat
   resminya: `HYPERFRAMES_CACHE_DIR` ke direktori yang seluruh rantai
   induknya privat — dipakai `/root/.cache/hf-uji`. Di sana ia mengunduh
   Chromium-nya sendiri: **291 MB**, terjadi pada `check` pertama (±60
   dari 67 detik run itu).
3. **`/tmp` VM ini tmpfs 512 MB** → render menolak mulai ("Low disk
   space, 0.5 GB free at /tmp"). Obat: `TMPDIR` diarahkan ke folder di
   disk. Dua penyesuaian lingkungan ini wajib ada sebelum render pertama.
4. Lint menangkap satu kesalahan nyata: elemen `<audio>` tanpa `id`
   akan **bisu** di hasil render (`media_missing_id`). Perbaikan satu
   kata. Peringatan lain: berkas komposisi 529 baris dianggap terlalu
   besar — gaya rumah HyperFrames menghendaki sub-komposisi, sedangkan
   62 gaya Vexy memang satu berkas mandiri per gaya.

### Usaha porting satu gaya (gaya 02)

Kode adegan **tidak ditulis ulang**: CM + SFX + gaya + skor diekstrak
byte-per-byte dari `source.html` asli (41.354 byte) ke dalam cangkang
komposisi. Kode baru hanya ±25 baris kabel:

- Kontrak waktu: harness memanggil `window.seek(t)` (model tarik);
  HyperFrames menyiarkan peristiwa `hf-seek` dengan `e.detail.time`
  (model dorong) — pola canvas resmi HyperFrames, jadi pemetaannya
  hampir 1:1 untuk gaya canvas: satu listener memanggil fungsi gambar
  asli. Sebuah timeline GSAP kosong didaftarkan hanya untuk memenuhi
  kontrak root-timeline; ia tidak menggerakkan apa pun.
- Font: templat HyperFrames memuat GSAP dan font dari CDN. Untuk
  determinisme, GSAP 3.15.0 dan font gambar (Cabin Sketch 700, Kalam
  400/700, 8 berkas woff2) dilokalkan dari vendor harness.
- **Audio adalah perbedaan arsitektur yang sesungguhnya.** Harness
  merender skor SFX gaya secara offline dan men-mux-nya sendiri.
  HyperFrames hanya menempatkan berkas media: skor harus dirender dulu
  menjadi `audio.wav` (di sini dengan kode SFX asli lewat metode yang
  sama seperti harness) lalu dipasang sebagai elemen `<audio>`. Untuk
  62 gaya, ini satu langkah pipa tambahan per gaya dibanding alur
  harness yang terintegrasi.
- Yang dibuang dari berkas asli hanyalah UI pemainnya (bilah transport,
  scrubber, pemuat voiceover) — bukan bagian dari film.
- Jalur tangkap HyperFrames di VM ini jatuh ke mode "screenshot
  capture" (BeginFrame tidak berjalan, GPU perangkat lunak/SwiftShader,
  sama seperti harness) — log-nya sendiri menyebut mode ini lebih
  lambat, tetapi hasilnya tetap ±2× lebih cepat dari harness.

## Kesimpulan

Untuk chunk acuan ini HyperFrames menang di kecepatan (±2×), seri di
determinisme run-ke-run (sama-sama sempurna), dan setara secara visual
dengan catatan tekstur. Biaya adopsinya nyata tetapi terukur: dua
penyesuaian lingkungan wajib di VM ini, cache browser 291 MB, satu
langkah pra-render audio per gaya, dan hilangnya jaminan bit-identik
lintas mesin yang selama ini membuat penyambungan chunk harness aman.
