# Catatan Bukti Jalan B — Fase 2 Vexy (kanvas asli 1920×1080)

Tanggal: 2026-12-10. Gaya uji: 02 Chalk Talk dari registri
(`~/workspace/vexy/audit-vexy-skills/prompts/styles/02-chalk-talk/`, dibaca
saja, TIDAK diubah). Salinan kerja yang diporting:
`~/workspace/vexy/fase2/bukti-jalan-b/gaya-02-1080p/` (source.html +
style.json tersalin; style.json tidak diubah).

Alasan gaya ini wajib Jalan B menurut SPESIFIKASI-FORMAT-PANJANG.md §1.1:
papannya adalah lapisan raster yang dibakar per-piksel
(`createImageData(BW × HH)` dengan noise 2D + ghost text + smear penghapus).
Pada Jalan A lapisan raster 1280×720 itu ikut terangkat skala oleh ffmpeg
(lanczos) sehingga teksturnya melunak; pada Jalan B papan dibakar ulang
pada resolusi asli sehingga grain-nya natif per-piksel.

## 1. Titik-titik porting (semua ×1,5 dari 1280×720, pada salinan saja)

- Atribut kanvas: `width="1280" height="720"` → `width="1920" height="1080"`;
  konstanta `W = 1920, HH = 1080`.
- Papan: `BW 2700 → 4050`, dibakar pada tinggi 1080 (`board()` memakai `HH`).
  Skala noise papan ikut ×1,5 (`x/140 → x/210`, `x/22 → x/33`) agar fitur
  tekstur sebanding, bukan membesar; ghost text: posisi dan ukuran font
  ×1,5 (34→51, 30→45, 32→48 px); smear penghapus lama: rentang posisi,
  panjang (160–460 → 240–690), lebar garis (36–90 → 54–135), blur 9→13,5 px.
- Pusat kamera: 640/360 → 960/540 di `applyCam`, `toScreen`, transform pola
  tooth di kompositor, dan pembagi pan suara (`/640 → /960` di `px()`).
- `CAM`: semua centerX/centerY ×1,5 (640→960, 360→540, 560→840, 430→645,
  380→570, 370→555, 1950→2925); zoom TIDAK berubah.
- `ITEMS`: semua koordinat x/y, titik `pts`, argumen `quad`/`ellipse`,
  lebar garis `w`, dan ukuran font `head`/`hand` ×1,5 (judul 104→156,
  persamaan 64→96, label 40→60, takeaway 112→168 dan 132→198, dst.).
  `sup`: font 36→54, `dy −34 → −51`.
- `gx`/`gy`: `1440 + (d/365)·960 → 2160 + (d/365)·1440`,
  `600 − (v/40)·400 → 900 − (v/40)·600`. PENTING: argumen `gx(365)` dan
  `gy(1)` adalah NILAI DATA (hari dan nilai kurva), bukan piksel, jadi
  sengaja TIDAK diskalakan; jari-jari ring2 `ellipse(..., 44, 40)` adalah
  piksel sehingga diskalakan → 66, 60.
- Penghitung: font `head 76 → 114`, posisi 482/497 → 723/745,5.
- `WIPE`: x0/x1/y0/y1 1390/2540/150/690 → 2085/3810/225/1035, langkah
  resample 14→21, sapuan mask 110/30 → 165/45, offset ±38 → ±57.
- Properti layar: bingkai/tray (tinggi 20→30, tray bawah 34→51, posisi
  potongan kapur 880/960/1010 → 1320/1440/1515 beserta panjangnya),
  stik kapur (seluruh geometri ×1,5, blur 6→9), penghapus (geometri ×1,5,
  blur 8→12, posisi tray 180 → 270), debu jatuh (rentang dan kecepatan
  ×1,5), gradien cahaya kelas (560,120,80, 640,300,900 →
  840,180,120, 960,450,1350), haze hapusan (blur 10→15, lebar 90→135),
  jitter huruf (−2..2 → −3..3), garis tepi huruf 1,4→2,1, langkah resample
  goresan 3→4,5, amplitudo wobble 1,4→2,1.
- Argumen posisi dunia pada skor suara `px(t, x)` ×1,5 (400→600, 780→1170,
  1440→2160, dst.) agar pan mengikuti papan baru.
- TL (waktu) TIDAK diubah sama sekali: durasi tetap 20,8 detik.
- Yang sengaja TIDAK diskalakan: pola `tooth()` 384×384 (ubin tekstur
  berulang; mempertahankan ukuran ubin yang sama berarti giginya relatif
  lebih halus pada 1080p, yaitu tekstur natif, bukan hasil angkat skala),
  lapisan `HALO` (relatif terhadap W/HH), hitungan segmen `quad`/`ellipse`,
  dan seluruh bagian SFX/CM (frekuensi audio bukan besaran piksel).
- BUKAN `ctx.scale` menyeluruh dan BUKAN `--skala` harness: halaman
  menggambar ulang vektor/teks/papan langsung pada 1920×1080.

## 2. Render

Perintah persis (mode kanvas, TANPA `--skala`):

```
~/.local/bin/uv run --with playwright python ~/workspace/vexy/studio/harness/render.py \
  --gaya ~/workspace/vexy/fase2/bukti-jalan-b/gaya-02-1080p \
  --keluar ~/workspace/vexy/fase2/bukti-jalan-b/chunk-jalan-b.mp4 \
  --mulai 0 --sampai 15 --fps 30
```

Log (`log-render-jalan-b.txt`): `DURATION=20.8 render=15.0s
canvas={'w': 1920, 'h': 1080}`, `CHUNK: [0.0, 15.0) frame=450 fps=30`,
`SELESAI`, exit 0, dan TIDAK ada baris `CATATAN` (nol pageerror, nol
request luar diblokir). Ukuran kanvas yang dibaca harness sendiri adalah
1920×1080, membuktikan kanvas asli, bukan hasil skala pipa.

Waktu render terukur (cap waktu shell): **272,20 detik** untuk 15 detik
video = **18,15 detik render per detik video**. Pembanding Jalan A:
339,91 detik / 20,8 detik = **16,34 detik per detik video**. Jalan B pada
gaya ini ±11% lebih lambat per detik video daripada Jalan A. Masuk akal:
yang melambat bukan encode-nya (sama-sama keluaran 1920×1080), melainkan
tangkapan frame Playwright yang bitmap-nya 2,25× lebih besar dan papan
4050×1080 yang dibakar per-piksel di dalam halaman.

## 3. Angka verifikasi (ffprobe, `probe-jalan-b.txt`)

Diukur dengan `ffprobe -count_frames` atas `chunk-jalan-b.mp4`:

| Parameter | Target | Terukur | Status |
|---|---|---|---|
| Resolusi video | 1920×1080 | 1920×1080 | COCOK |
| Codec video | H.264 | h264 (High) | COCOK |
| Frame rate | 30 fps | r_frame_rate 30/1, avg 30/1 | COCOK |
| Jumlah frame video | 450 | nb_frames 450, nb_read_frames 450 | COCOK |
| Durasi | 15,000 dtk | 15,000000 dtk (video, audio, format) | COCOK |
| Audio | AAC | AAC LC, 48000 Hz, stereo, 15,0 dtk | COCOK |
| Ukuran berkas | — | 6.225.506 byte (±5,9 MB), MD5 `c49acd55f62a4ec3fd06cc5104efaad5` | — |

`coded_height` terbaca 1088 (pembulatan blok H.264, sama seperti bukti
Jalan A); tinggi tampil tetap 1080 dan frame PNG ekstrak persis 1920×1080.

## 4. Pemeriksaan visual frame (dibaca langsung dari PNG)

- `frame-jalan-b-t5.png` (t = 5): kamera sudah bergeser turun-zoom sesuai
  kunci CAM asli (judul terpotong di tepi atas adalah gerakan kamera gaya
  asli, bukan cacat porting). "every day." merah muda bergaris bawah
  kuning, `1.00³⁶⁵ = 1` dengan label biru "← stay the same", dan penghitung
  `1.01³⁶⁵ ≈ 3.8` yang sedang ditulis stik kapur merah muda, semuanya
  tajam dan terbaca penuh. Ghost "HW: p. 214" dan "a² + b² = c²" samar
  sebagaimana desain. Bingkai kayu, penghapus, dan nampan berisi tiga
  potong kapur proporsional, tidak terentang, tidak keluar bingkai.
- `frame-jalan-b-t12.png` (t = 12): seksi grafik utuh: sumbu dengan label
  "you", "days →", "365", garis datar dan awal kurva kuning, label
  "1.00ⁿ same", ghost "f(x) = 2x + 1", "y = mx + b", dan "∑ n = n(n+1)/2"
  pada posisi yang benar relatif terhadap sumbu hasil `gx`/`gy` baru.
  Tidak ada elemen terpotong di luar potongan kamera yang memang dirancang.
- Komposisi sama dengan gaya asli: posisi relatif elemen per elemen
  identik dengan acuan 720p/1080p Jalan A pada momen yang bersesuaian.

Pembanding jujur terhadap Jalan A (`frame-1080p-t5.png` di
`~/workspace/vexy/fase2/bukti-1080p/`, dengan crop 100% tersimpan di folder
ini sebagai `crop-jalan-a-t5-*.png` dan `crop-jalan-b-t5-*.png`):

- Catatan metodologis: bukti Jalan A memakai varian gaya PANJANG
  (linimasa diregang 3×), jadi frame t yang sama BUKAN momen yang sama;
  perbandingan dilakukan pada crop piksel-asli berisi elemen sejenis
  (teks kapur dan bidang papan kosong), bukan frame identik.
- Teks kapur: pada crop Jalan B, arsiran internal huruf Cabin Sketch
  terlihat lebih halus dan rapat per huruf (font digambar pada 156 px
  natif); pada Jalan A arsiran yang sama tampak sedikit lebih kasar dan
  melunak, khas hasil angkat lanczos.
- Tekstur papan: crop papan Jalan B menunjukkan mottling per-piksel yang
  lebih berbutir dan tepi ghost text yang lebih tegas; crop Jalan A lebih
  rata dan lembut, smear-nya melebar tanpa grain baru.
- Jujur soal besar perbedaan: perbedaannya NYATA tapi HALUS, bukan
  dramatis. Gaya kapur memang lunak secara estetika dan encode H.264
  CRF 18 mengompres sebagian grain pada kedua jalur. Keunggulan Jalan B
  paling terasa pada tekstur raster papan dan arsiran huruf saat dilihat
  pada piksel asli; untuk teks vektor polos tanpa tekstur, Jalan A sudah
  memadai, sesuai rumusan spesifikasi.

## 5. Friksi jujur

1. Percobaan render pertama terputus oleh SIGTERM dari lingkungan proses
   pada ±394 detik (frame ±349/450 menurut log ffmpeg), berkas MP4-nya
   tidak utuh dan dibuang. Render ulang identik berjalan sampai selesai
   dalam 272,20 detik. Selisih kecepatan antar-run cukup besar (run
   pertama berjalan ±1,13 detik/frame, run kedua ±0,60 detik/frame);
   angka resmi yang dilaporkan adalah run yang selesai.
2. Dua jebakan porting tertangkap saat pemeriksaan diff dan sudah
   diperbaiki sebelum render: (a) pemotongan blok ITEMS pada kemunculan
   pertama `];` (milik baris kurva `Array.from`) sempat membuat item
   sesudah kurva tidak terskala; (b) penskalaan regex awal sempat menyentuh
   argumen data `gx(365)`/`gy(1)` pada garis datar, dikembalikan karena
   itu nilai data, bukan koordinat.
3. Tidak ada pageerror dan tidak ada request luar yang diblokir pada run
   yang selesai.

## 6. Isi folder bukti ini

- `gaya-02-1080p/` — salinan gaya yang diporting (source.html 1920×1080 +
  style.json salinan utuh).
- `chunk-jalan-b.mp4` — chunk [0, 15) pada 1920×1080 natif.
- `chunk-jalan-b.ffmpeg.log` — log ffmpeg render.
- `log-render-jalan-b.txt` — log render + waktu terukur.
- `probe-jalan-b.txt` — keluaran ffprobe lengkap (-count_frames).
- `frame-jalan-b-t5.png`, `frame-jalan-b-t12.png` — frame periksa.
- `crop-jalan-b-t5-teks.png`, `crop-jalan-b-t5-papan.png`,
  `crop-jalan-a-t5-teks.png`, `crop-jalan-a-t5-papan.png` — crop piksel
  asli untuk perbandingan tekstur kedua jalan.
- `CATATAN-BUKTI-JALAN-B.md` — dokumen ini.

Putusan: Jalan B TERBUKTI untuk gaya raster 02 Chalk Talk. Halaman
menggambar natif pada kanvas 1920×1080 (dikonfirmasi harness), papan
dibakar ulang pada 4050×1080, keluaran lulus semua angka target, dan
tekstur papan/arsiran kapur pada piksel asli lebih berbutir natif
daripada hasil angkat skala Jalan A, dengan biaya render 18,15 vs
16,34 detik per detik video.
