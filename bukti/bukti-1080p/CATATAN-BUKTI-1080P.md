# Catatan Bukti Master 1080p — Fase 2 Vexy

Tanggal: 2026-12-10. Gaya uji: salinan panjang gaya 02 (Chalk Talk) di
`~/workspace/vexy/fase2/bukti/gaya-02-panjang/` (DURATION = 62,4 detik,
kanvas 1280×720), dibaca saja, tidak diubah. Gaya 02 asli di registri
tidak disentuh. Dokumen ini menutup utang babak pertama, yang berhenti
di 1280×720: master Fase 2 menurut SPESIFIKASI-FORMAT-PANJANG.md §1.1
adalah 1920×1080 lewat Jalan A (skala render 1,5×).

## 1. Cara skala diimplementasikan (aditif di render.py)

Berkas diubah: `~/workspace/vexy/studio/harness/render.py` saja.

- Opsi baru `--skala F` (float, bawaan `1.0`). Validasi: `--skala`
  harus > 0, selain itu render berhenti dengan kode 2.
- Bila `--skala != 1.0`, setelah ukuran kanvas dibaca dari halaman,
  harness menambahkan satu filter ke rantai `-vf` ffmpeg:

  ```
  scale=w=<lebar×skala>:h=<tinggi×skala>:flags=lanczos
  ```

  Dimensi target dibulatkan lalu dipaksa genap (syarat yuv420p/libx264).
  Untuk kanvas 1280×720 dan `--skala 1.5`: keluaran tepat 1920×1080.
  Log render mencetak baris `SKALA: 1.5x 1280x720 -> 1920x1080 (lanczos)`.
- Rantai filter digabung koma dalam satu `-vf`: pada mode `panggung`,
  filter skala ditambahkan SETELAH filter panggung yang lama (dasar
  1280×720), jadi mode lama tetap bekerja dan ikut diskalakan.
- Perilaku bawaan tidak berubah: tanpa `--skala`, tidak ada filter
  skala yang ditambahkan sama sekali dan pipa ffmpeg persis seperti
  sebelumnya. Dibuktikan dengan regresi di §4.

Kenapa skala di pipa ffmpeg, bukan kanvas diperbesar: kanvas gaya tetap
1280×720 persis seperti desain gaya; yang diskalakan adalah bitmap
frame hasil tangkapan, sesuai rumusan Jalan A di spesifikasi
("kanvas gaya tetap 1280×720, render diskalakan 1,5×").

## 2. Render chunk 1080p

Perintah (mode kanvas, mode chunk, 30 fps):

```
cd ~/workspace/vexy/studio/harness
~/.local/bin/uv run --with playwright python render.py \
  --gaya ~/workspace/vexy/fase2/bukti/gaya-02-panjang \
  --keluar ~/workspace/vexy/fase2/bukti-1080p/chunk1-1080p.mp4 \
  --mulai 0 --sampai 20.8 --fps 30 --skala 1.5
```

Log (`log-render-1080p.txt`): `DURATION=62.4 render=20.8s
canvas={'w': 1280, 'h': 720}`, `CHUNK: [0.0, 20.8) frame=624 fps=30`,
`SKALA: 1.5x 1280x720 -> 1920x1080 (lanczos)`, `SELESAI`, exit 0.

## 3. Angka verifikasi (ffprobe, `probe-1080p.txt`)

Diukur dengan `ffprobe -count_frames` atas `chunk1-1080p.mp4`:

| Parameter | Target | Terukur | Status |
|---|---|---|---|
| Resolusi video | 1920×1080 | 1920×1080 | COCOK |
| Codec video | h264 | h264 (High, level 40) | COCOK |
| Frame rate | 30 fps | r_frame_rate 30/1, avg 30/1 | COCOK |
| Jumlah frame video | 624 | nb_frames 624, nb_read_frames 624 | COCOK |
| Durasi | ±20,8 dtk | 20,800000 dtk (video dan format) | COCOK |
| Audio | AAC stereo 48 kHz | AAC LC, 48000 Hz, stereo, 20,8 dtk | COCOK |
| Ukuran berkas | — | 8.087.422 byte (±7,8 MB) | — |
| Bitrate video | — | ±2,95 Mbps (720p babak pertama: ±1,17 Mbps) | — |

Salinan untuk pengguna: `~/workspace/user/files/bukti-master-1080p-vexy.mp4`,
MD5 identik dengan berkas bukti (`4ab5c2ebfaac99d5371be569dae9474e`).

## 4. Regresi tanpa skala

Render pendek gaya yang sama TANPA `--skala` (`--durasi 2`, berkas
sementara di /tmp, sudah dihapus; log di `log-regresi-tanpa-skala.txt`):
tidak ada baris `SKALA`, keluaran 1280×720, h264, 60 frame, 2,000 dtk.
Perilaku lama utuh.

## 5. Pemeriksaan visual frame

Frame diam diekstrak dari chunk 1080p dan diperiksa dengan membaca
berkas gambarnya langsung (bukan hanya angka):

- `frame-1080p-t5.png` (t = 5, 1920×1080): judul kapur putih
  "Get 1% better" dan kata "every" kapur merah muda yang sedang ditulis
  (tongkat kapur merah muda terlihat di ujung kata) tajam dan terbaca
  penuh; tekstur goresan kapur tetap terlihat, tidak pecah, tidak ada
  blok artefak penskalaan yang mengganggu. Bingkai kayu atas/bawah,
  penghapus, dan nampan kapur (putih/kuning/merah muda) utuh di dalam
  bingkai; tidak ada elemen keluar bingkai. Tulisan hantu samar
  "x² − 4x + 4 = 0" dan "HW: p. 214" tetap samar sebagaimana desain.
- `frame-1080p-t15.png` (t = 15, 1920×1080): "every day." bergaris
  bawah kuning, persamaan `1.00³⁶⁵ = 1` dengan label biru
  "← stay the same", dan `1.01³⁶⁵ ≈ 3.8` yang sedang ditulis kapur
  merah muda, semuanya tajam dan terbaca. Bagian atas judul terpotong
  di tepi atas frame: itu gerakan kamera gaya aslinya (kamera sudah
  bergeser turun pada t ini), BUKAN cacat skala — frame acuan 720p pada
  t yang sama (`frame-720p-t15-acuan.png`) menunjukkan potongan yang
  persis sama.
- Komposisi sama dengan 720p: frame acuan t = 5 dan t = 15 dari chunk1
  720p babak pertama (`frame-720p-t5-acuan.png`,
  `frame-720p-t15-acuan.png`) berdampingan posisi elemen demi elemen
  dengan versi 1080p. Uji kuantitatif pendukung: frame 1080p diturunkan
  kembali ke 1280×720 lalu dibandingkan SSIM dengan acuan 720p pada
  t yang sama: 0,9772 (t = 5) dan 0,9777 (t = 15). Di bawah 1,0 karena
  grain film gaya ini digambar ulang acak 12×/detik di setiap render
  dan ada satu generasi encode tambahan; posisi dan isi identik.

Jujur soal ketajaman: penskalaan lanczos tidak menciptakan detail baru.
Yang terbukti di sini adalah teks vektor/kapur hasil render 720p naik
ke 1080p tanpa pecah dan tanpa artefak yang mengganggu keterbacaan,
sesuai prasyarat Jalan A untuk gaya vektor/teks. Gaya berbasis raster
atau tekstur halus tetap harus menempuh Jalan B (kanvas asli 1080p)
sesuai spesifikasi.

## 6. Waktu render terukur

| Render | Waktu |
|---|---|
| Chunk ini, 1080p (skala 1,5×), 624 frame | **339,91 detik (±5 menit 40 detik)** |
| Chunk 720p babak pertama, 624 frame (CATATAN-BUKTI.md) | ±3 menit (±180 detik) |

Jadi jalur 1080p pada mesin ini kira-kira **1,9× lebih lambat** per
chunk 20,8 detik. Kenaikan masuk akal: jumlah piksel naik 2,25× dan
yang melambat adalah encode libx264 preset medium pada pipa ffmpeg,
sedangkan tangkapan frame Playwright tidak berubah ukuran. Konsekuensi
praktis: video 62,4 detik penuh (3 chunk) akan makan kira-kira
17 menit render pada jalur ini, bukan ±9 menit seperti 720p.

## 7. Friksi jujur

1. `/usr/bin/time` tidak ada di VM ini; pengukuran waktu memakai
   cap waktu shell (`date +%s.%N`) sebelum/sesudah perintah, hasilnya
   ditulis ke `log-render-1080p.txt` sebagai `ELAPSED_SECONDS=339.91`.
2. `coded_height` pada ffprobe terbaca 1088 (pembulatan blok codec
   H.264); tinggi tampil (`height`) tetap 1080 dan frame PNG hasil
   ekstrak berukuran persis 1920×1080. Bukan cacat.
3. Tidak ada friksi lain: render sekali jalan tanpa error halaman,
   tanpa request luar yang diblokir, tanpa pengulangan.

## 8. Isi folder bukti ini

- `chunk1-1080p.mp4` — chunk [0, 20,8) pada 1920×1080.
- `chunk1-1080p.ffmpeg.log` — log ffmpeg render.
- `log-render-1080p.txt` — log render + waktu terukur.
- `probe-1080p.txt` — keluaran ffprobe lengkap (-count_frames).
- `frame-1080p-t5.png`, `frame-1080p-t15.png` — frame periksa 1080p.
- `frame-720p-t5-acuan.png`, `frame-720p-t15-acuan.png` — acuan 720p.
- `log-regresi-tanpa-skala.txt` — bukti regresi mode lama.
- `CATATAN-BUKTI-1080P.md` — dokumen ini.
