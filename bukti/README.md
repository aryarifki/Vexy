# Bukti Pengujian Vexy

Folder ini adalah arsip bukti: setiap klaim teknis penting tentang pipa
render Vexy pernah diuji dengan pekerjaan nyata, dan folder ini menyimpan
catatan, log, dan berkas hasil ujinya apa adanya, termasuk hasil yang
negatif dan pekerjaan yang terhenti. Dokumen arsitektur yang dirujuk
pengujian-pengujian ini ada di `docs/fase2/`; contoh hasil render seluruh
62 gaya ada di `previews/`; laporan audit Fase 1 ada di
`docs/LAPORAN-AUDIT-VEXY-SKILLS.md` dan
`docs/LAPORAN-ANALISIS-SUMBER-FUSI.md`.

Semua pengujian di bawah ini dijalankan pada 10 Desember 2026.

## Indeks per pengujian

### 1. `bukti-1080p/` — Bukti master 1920×1080 (Jalan A)

- **Tujuan:** membuktikan master Fase 2 pada resolusi penuh 1920×1080
  lewat opsi skala 1,5× di harness (Jalan A menurut
  `docs/fase2/SPESIFIKASI-FORMAT-PANJANG.md` §1.1), sesudah babak pertama
  berhenti di 1280×720.
- **Vonis: TERTUTUP (lulus).** Chunk gaya 02 pada skala 1,5× terverifikasi
  1920×1080, 624 frame, 30 fps, 20,800 detik; frame t=5 dan t=15 tajam,
  komposisi identik dengan acuan 720p (SSIM 0,977); waktu render 339,91
  detik per chunk (±1,9× biaya 720p).
- **Berkas:** [CATATAN-BUKTI-1080P.md](bukti-1080p/CATATAN-BUKTI-1080P.md)
  · [chunk1-1080p.mp4](bukti-1080p/chunk1-1080p.mp4) (berkas master bukti
  yang diserahkan identik byte-per-byte dengan chunk ini, SHA-256 sama,
  jadi diterbitkan satu kali) · frame perbandingan
  [t5](bukti-1080p/frame-1080p-t5.png) /
  [t15](bukti-1080p/frame-1080p-t15.png) dan acuan 720p-nya ·
  [probe-1080p.txt](bukti-1080p/probe-1080p.txt) · log render dan log
  regresi tanpa skala di folder yang sama.

### 2. `bukti-kaggle/` — Bukti render paralel Kaggle, jalur HTML

- **Tujuan:** membuktikan opsi render paralel di kernel Kaggle sebagai
  sumber CPU tambahan di luar VM untuk format panjang.
- **Vonis: NEGATIF FINAL, di platformnya, bukan di harness.** Tiga
  pendekatan kandas di sisi Kaggle: unggahan dataset menjawab sukses
  tetapi tidak pernah muncul (status 403), penyematan muatan di notebook
  ditolak batas ukuran, dan 5 kernel terakhir mengantre ±75 menit tanpa
  pernah dieksekusi (pemeriksaan terakhir 11:46 WIB tetap `QUEUED`,
  sesudah itu kernel dihapus). Tidak ada satu pun chunk Kaggle yang
  pernah dihasilkan, jadi tidak ada angka waktu Kaggle yang sah.
- **Berkas:** [CATATAN-BUKTI-KAGGLE.md](bukti-kaggle/CATATAN-BUKTI-KAGGLE.md)
  (kronologi tiga pendekatan) ·
  [CATATAN-PANEN-KAGGLE.md](bukti-kaggle/CATATAN-PANEN-KAGGLE.md)
  (putusan akhir dan pembersihan kernel). Artefak kernel dan paket
  dataset percobaan dipertahankan secara lokal, tidak diterbitkan.

### 3. `bukti-vo/` — Bukti prosedur VO format panjang, skala kecil

- **Tujuan:** menjalankan PROSEDUR-VO-FORMAT-PANJANG secara ujung-ke-ujung
  pada naskah boneka (sejarah uang kertas, 3 segmen / 2 bab) sebelum
  dipakai pada video utuh.
- **Vonis: TERTUTUP (lulus).** Semua segmen lulus pada batch pertama:
  drift −7,0% / −3,6% / +0,6%; cek sambungan +5,2% dan −1,0% (ambang
  ≤8%); jeda terukur persis 0,500 detik di batas segmen dan 0,850 detik
  di batas bab. Kejadian cacat dicatat jujur: take pertama segmen 3
  menyuarakan blok gaya dan sempat lolos gerbang saring SPS, tertangkap
  oleh lapisan verifikasi kata ASR; titik buta itu kini tercatat di
  dokumen prosedur.
- **Berkas:** [LAPORAN-BUKTI-VO.md](bukti-vo/LAPORAN-BUKTI-VO.md) ·
  [naskah-boneka.md](bukti-vo/naskah-boneka.md) ·
  [bukti-vo-panjang-vexy.wav](bukti-vo/bukti-vo-panjang-vexy.wav)
  (rakitan akhir 76,365 detik).

### 4. `bukti-jalan-b/` — Bukti Jalan B, kanvas asli 1920×1080

- **Tujuan:** membuktikan jalur kedua menuju master 1080p: gaya raster
  diporting sungguhan ke kanvas asli 1920×1080 (bukan upscale), supaya
  lapisan raster seperti papan kapur gaya 02 terbakar natif per piksel.
- **Vonis: LULUS.** Chunk [0, 15) terverifikasi 1920×1080, 450 frame,
  15,000 detik, nol pageerror; frame diam tajam dengan grain papan natif;
  laju 18,15 detik render per detik video (±11% di atas Jalan A).
- **Berkas:** [CATATAN-BUKTI-JALAN-B.md](bukti-jalan-b/CATATAN-BUKTI-JALAN-B.md)
  · [chunk-jalan-b.mp4](bukti-jalan-b/chunk-jalan-b.mp4) · frame dan crop
  perbandingan Jalan A vs Jalan B di folder yang sama ·
  [probe-jalan-b.txt](bukti-jalan-b/probe-jalan-b.txt) · log render.

### 5. `bukti-uji-utuh/` — Video uji utuh "Sejarah Jam Mekanik"

- **Tujuan:** bukti penutup Fase 2: satu video dokumenter utuh 12 segmen /
  4 bab yang melatih seluruh pipa pada skala nyata (VO per segmen, render
  per chunk, QC G1–G16).
- **Vonis: TERHENTI SEBAGIAN pada putaran yang didokumentasikan di sini.**
  Naskah selesai (710 kata); VO 4 dari 12 segmen lulus penuh, segmen 2, 6,
  7 gugur drift pada batch pertama, dan cek sambungan segmen 3→4 gagal
  +9,0% dari ambang 8%; pekerjaan kemudian berhenti oleh HTTP 429 (kuota
  Gemini TTS terlampaui lintas kunci), sehingga render dan QC atas berkas
  utuh tidak dijalankan pada putaran itu. Folder ini diterbitkan apa
  adanya dengan status parsial tersebut; penyelesaiannya adalah pekerjaan
  terpisah yang memperbarui folder ini menyusul.
- **Berkas:** [naskah-uji.md](bukti-uji-utuh/naskah-uji.md) ·
  [LAPORAN-VO-UJI.md](bukti-uji-utuh/LAPORAN-VO-UJI.md) ·
  [LAPORAN-UJI-UTUH.md](bukti-uji-utuh/LAPORAN-UJI-UTUH.md).

### 6. `bukti-render/` — Tiga bukti render pekerjaan yang sama

Pekerjaan acuan yang identik untuk ketiganya: gaya 02 versi panjang,
3 chunk × 624 frame + penggabungan, 1280×720 (hasil akhir 1.872 frame,
62,421 detik).

- **Render lokal harness:** kedua sambungan persis bit per bit,
  freezedetect 0, audio bersih. Catatan:
  [CATATAN-BUKTI.md](bukti-render/CATATAN-BUKTI.md) · video:
  [bukti-render-panjang-vexy.mp4](bukti-render/bukti-render-panjang-vexy.mp4).
- **Render dioperasikan agy (Antigravity) di VM yang sama:** pekerjaan
  identik selesai dengan waktu dinding 11 menit 48 detik (eksekusi murni
  608 detik); sambungan bit-exact, SSIM frame 700 = 1,000000. Log:
  [log-agy.txt](bukti-render/log-agy.txt) ·
  [waktu.log](bukti-render/waktu.log) · video:
  [bukti-render-agy.mp4](bukti-render/bukti-render-agy.mp4).
- **Render dioperasikan agy di kontainer deb-arya (ponsel):** vonis
  **lebih lambat ±1,9×** (eksekusi murni ±1.179 detik melawan 608 detik);
  pola thermal throttling terbaca jelas (chunk dingin 1,63×, chunk
  berikutnya ±2,0–2,1× pada zona termal 68–69 °C); hasil sah (1.872
  frame, profil freezedetect identik) tetapi tidak bit-exact melawan VM
  (SSIM 0,976–0,978; beda hanya pada realisasi grain prosedural); layanan
  produksi yang berbagi kontainer tetap menjawab 200 sepanjang uji.
  Kesimpulan arsitektur: VM tetap simpul render utama, kontainer adalah
  operator cadangan yang terbukti bisa. Video:
  [bukti-render-kontainer.mp4](bukti-render/bukti-render-kontainer.mp4).

### 7. `uji-hyperframes/` — Uji A/B HyperFrames dan pembuktian per keluarga gaya

- **Tujuan:** menguji produk siap pakai HyperFrames melawan harness
  sendiri pada chunk acuan yang sama (waktu, determinisme, kualitas),
  lalu membuktikan kepakaiannya untuk setiap keluarga gaya di repo
  Vexy-Skills sebelum keputusan migrasi.
- **Vonis: HyperFrames ±2× lebih cepat** pada chunk acuan (94–95 detik
  melawan 187 detik), **deterministik penuh** run-ke-run (624/624 frame
  identik), dan **setara secara visual** (SSIM global 0,9752; beda hanya
  tekstur grain level piksel, dan keluaran lintas mesin tidak bit-identik).
  Pembuktian per keluarga: seluruh keluarga teknis yang ada mempunyai
  wakil lulus (canvas 16:9 termasuk gaya 05, vertikal terpanggung,
  three.js WebGL, komposit media bersyarat yang sesudah itu terbukti
  deterministik pada migrasi), dan irisan chunk resmi `--start/--end`
  menjaga arsitektur potong–sambung. Atas bukti ini harness dipensiunkan
  sebagai mesin render dan HyperFrames menjadi mesin resmi; lihat
  `studio/hf/` dan `docs/fase2/ARSITEKTUR-RENDER.md` §8.
- **Berkas:** [LAPORAN.md](uji-hyperframes/LAPORAN.md) (uji A/B) ·
  [LAPORAN-KELUARGA.md](uji-hyperframes/LAPORAN-KELUARGA.md) (per
  keluarga) · video: [bukti-hyperframes-chunk.mp4](uji-hyperframes/bukti-hyperframes-chunk.mp4)
  (chunk acuan) · [bukti-hf-gaya05.mp4](uji-hyperframes/bukti-hf-gaya05.mp4)
  · [bukti-hf-3d.mp4](uji-hyperframes/bukti-hf-3d.mp4) ·
  [bukti-hf-vertikal.mp4](uji-hyperframes/bukti-hf-vertikal.mp4) ·
  [bukti-hf-media.mp4](uji-hyperframes/bukti-hf-media.mp4).
