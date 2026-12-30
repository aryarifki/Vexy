<p align="center">
  <img src="assets/banner.webp" alt="Vexy — Long-Form Animation & Documentary Studio" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Format-16%3A9%20Long--Form-C86446?style=flat-square" alt="Format: 16:9 Long-Form" />
  <img src="https://img.shields.io/badge/Styles-62%20Visual%20Presets-141210?style=flat-square" alt="Styles: 62 Visual Presets" />
  <img src="https://img.shields.io/github/license/aryarifki/Vexy?style=flat-square" alt="License" />
</p>

# Vexy

Studio animasi video panjang untuk dokumenter, cerita, dongeng, dan film 16:9 — 62 gaya visual dalam satu pipa render yang deterministik dan diawasi manusia.

**62 gaya animasi · 4 keluarga teknis · mesin render HyperFrames · 124 berkas pratinjau · arsip bukti pengujian terbuka**

Repo ini adalah rumah proyek Vexy: etalase gaya, kode studio, dokumen
arsitektur, laporan audit, dan bukti pengujian. Bahan gaya dan skill agen
tinggal terpisah di [Vexy-Skills](https://github.com/aryarifki/Vexy-Skills)
(62 gaya animasi + 6 skill agen, ekstrak pustaka Nafay 3D dengan atribusi
dipertahankan). Seluruh 62 gaya sudah terporting ke pipa HyperFrames dan
lolos uji asap tanpa pengecualian; klik poster mana pun di halaman ini untuk
menonton pratinjau MP4-nya.

Sejak Desember 2026 Vexy berjalan sebagai studio enam kanal niche di
YouTube, keenamnya hidup dan berproduksi. Daftar kanalnya ada di
[Enam kanal Vexy](#enam-kanal-vexy) di bawah; halaman project-nya di
[avenia.my.id/vexy](https://avenia.my.id/vexy/). Fokus produksi saat ini
Meja Pikiran dan Berkas Warga di depan, empat kanal lain tetap jalan
bergilir. Jaritangan dan Format 3 bukan bagian Vexy dan punya aturan
sendiri.

## Table of Contents

- [Enam kanal Vexy](#enam-kanal-vexy)
- [Etalase animasi](#etalase-animasi)
- [Lihat hasilnya: 62 gaya](#lihat-hasilnya-62-gaya)
- [Yang bisa dilakukan pipa ini](#yang-bisa-dilakukan-pipa-ini)
- [Arsitektur mutakhir](#arsitektur-mutakhir)
- [Workflow + skills dan aturan produksi](#workflow--skills-dan-aturan-produksi)
- [Status proyek per 30 Desember 2026](#status-proyek-per-30-desember-2026)
- [Bukti pengujian](#bukti-pengujian)
- [Peta isi repo](#peta-isi-repo)
- [Catatan reproduksi, atribusi, dan lisensi](#catatan-reproduksi-atribusi-dan-lisensi)

## Enam kanal Vexy

Enam kanal niche Vexy terkunci dan semuanya hidup di YouTube. Tiap kanal
punya halaman detail sendiri di situs project, berisi niche, pagar
editorial, dan video pertamanya. Berkas Warga membahas masalah hukum dan
alur hukumnya, penyelidikan, penyidikan, penuntutan, persidangan, sampai
keputusan hakim, bukan berkas atau dokumennya.

| Kanal | Niche | YouTube | Halaman project |
| --- | --- | --- | --- |
| Berkas Warga | Masalah dan alur hukum: penyelidikan sampai keputusan hakim | [@BerkasWargaID](https://www.youtube.com/@BerkasWargaID) | [avenia.my.id/vexy/berkas-warga](https://avenia.my.id/vexy/berkas-warga/) |
| Mesin Bantu | Tips, trik, dan update Android dan AI | [@MesinBantu](https://www.youtube.com/@MesinBantu) | [avenia.my.id/vexy/mesin-bantu](https://avenia.my.id/vexy/mesin-bantu/) |
| Meja Pikiran | Psikologi & Filsafat Praktis | [@MejaPikiran](https://www.youtube.com/@MejaPikiran) | [avenia.my.id/vexy/meja-pikiran](https://avenia.my.id/vexy/meja-pikiran/) |
| Anatomi Pasar | Forensik pasar modal berbasis data | [@AnatomiPasar](https://www.youtube.com/@AnatomiPasar) | [avenia.my.id/vexy/anatomi-pasar](https://avenia.my.id/vexy/anatomi-pasar/) |
| Arsip Waktu | Dokumenter sejarah | [@ArsipWaktuChannel](https://www.youtube.com/@ArsipWaktuChannel) | [avenia.my.id/vexy/arsip-waktu](https://avenia.my.id/vexy/arsip-waktu/) |
| Pintu Sunyi | Dongeng animasi misteri dan horor | [@PintuSunyiID](https://www.youtube.com/@PintuSunyiID) | [avenia.my.id/vexy/pintu-sunyi](https://avenia.my.id/vexy/pintu-sunyi/) |

## Workflow + skills dan aturan produksi

Vexy berjalan sebagai workflow plus skill agen, dua lapis beda tugas.
Workflow-nya adalah sistem produksi enam niche: studio HyperFrames
0.10.82, artifacts per episode bertahap 00 sampai 05 dengan satu manifest
sebagai pusat kebenaran, dan render resmi di InstaBox dengan VM utama
sebagai cadangan. Skill-nya, `vexy-produksi` (dibuat 30 Desember 2026),
adalah lapisan instruksi untuk agen yang mengerjakan produksi: aturan
bersama enam niche, gerbang vonis, dan urutan kerja, dengan pengecualian
per niche ditulis sebagai nilai bernama yang tidak boleh ditimpa default
bersama. Status episode tidak disalin ke skill; skill menunjuk catatan
statusnya. Skill gaya imporan faceless-shorts dan blender-story bukan
sistem produksi Vexy; blender-story dorman.

Aturan produksi yang mengikat saat ini:

- **Intro 8 detik** mulai episode kedua tiap kanal, sesudah hook; video
  pertama yang sudah tayang tidak diubah. Watermark logo kecil dan nama
  channel di kanan atas.
- **VO sekali generate langsung kirim tanpa audit**, suara per niche:
  Berkas Warga Kore, Mesin Bantu Achird, Meja Pikiran Sulafat, Anatomi
  Pasar Rasalgethi, Pintu Sunyi Algieba; suara Arsip Waktu belum terkunci.
  Modelnya gemini-3.8-flash-lite-tts, telinga pemilik satu-satunya penilai.
- **Jeda VO universal** dari alignment kata sebenarnya: sesudah pembuka
  +0,70 detik, batas kalimat atau bagian +0,45 detik, sebelum penutup
  +0,65 detik, di atas jeda alami, tanpa time-stretch. Kata pertama harus
  persis kalimat pertama naskah, tanpa sisa director's notes.
- **Backsound tegang mengacak emosi** di semua niche Vexy (dikunci
  21 Desember 2026), dinamis per bab, aset Flow Music dulu lalu generate
  baru bila tidak cocok. Aset musik Vox sudah dihapus dan dilarang.
- **Stok bebas lisensi hanya Arsip Waktu** (Sejarah), nol foto diam.
  Niche lain animasi dinamis per beat dengan model niche-nya sendiri;
  PPT dan slide statis dilarang.
- **Hening dan masuk lembut** sesudah intro dan sesudah setiap transisi
  bab; transisi adalah pratinjau bab berikutnya, tanpa label
  "Selanjutnya". Teks layar hanya teks penonton, label produksi dilarang
  di frame termasuk transisi.
- **Pola ruanganpsikologi**: hook 2 detik, label konsep, daftar bernomor,
  save-bait dan gantungan seri, CTA komen satu kata, janji seri; satu
  ajakan simpan, tanpa manipulasi atau klaim tanpa jangkar.
- **Sampel sebelum render penuh**: pilot lulus niche itu sendiri dibuka
  dulu, sampel 30 detik lulus vonis mata pemilik, lalu QC yang bisa gagal,
  freezedetect, sapu teks dan caption, anatomi, dan transisi hanya untuk
  perpindahan tempat yang benar-benar berubah.

## Etalase animasi

### 05 · Data Story — gaya pilot

[![Poster gaya 05 Data Story](previews/gaya-05.jpg)](previews/gaya-05.mp4)

**Dokumenter / Penjelas · Data/grafik 2D · 1280×720.** Gaya dokumenter/penjelas yang dipilih untuk pilot pertama
Vexy, "Sejarah Uang Kertas: dari Jiaozi Dinasti Song sampai Rupiah".
Produksi Vexy kini berjalan di enam kanal niche di atas; etalase gaya di
repo ini tetap menjadi rujukan visual produksinya.

| Gaya unggulan | Gaya unggulan |
| --- | --- |
| [![Poster gaya 02 Chalk Talk](previews/gaya-02.jpg)](previews/gaya-02.mp4)<br>**02 · Chalk Talk**<br>Dokumenter / Penjelas · Gambar tangan 2D · 1280×720<br>Gambar tangan di papan kapur untuk penjelasan yang dibangun langkah demi langkah. | [![Poster gaya 06 Warm Canvas](previews/gaya-06.jpg)](previews/gaya-06.mp4)<br>**06 · Warm Canvas**<br>Lain-lain (overlay / format pendek / khusus) · Talking head 2D + footage · 1280×720<br>Komposit media: footage pada trek video dengan lapisan canvas mode OVERLAY, terbukti deterministik. |
| [![Poster gaya 15 Glass Icons](previews/gaya-15.jpg)](previews/gaya-15.mp4)<br>**15 · Glass Icons**<br>Dokumenter / Penjelas · 3D three.js · 720×1280<br>Wakil keluarga three.js WebGL: ikon kaca tiga dimensi dalam format vertikal bawaan. | [![Poster gaya 28 Timeline Rail](previews/gaya-28.jpg)](previews/gaya-28.mp4)<br>**28 · Timeline Rail**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280<br>Data dan grafik vertikal yang dapat dipentaskan ke panggung 1920×1080. |

## Lihat hasilnya: 62 gaya

Pratinjau di bawah berasal dari uji asap pipa HyperFrames pada aspek bawaan
tiap gaya: potongan detik [0,10) untuk K1/K4 dan [0,6) untuk K2/K3. Poster
adalah satu frame representatif dari potongan yang sama. Nama, keluarga
cerita, medium, dan aspek tiap gaya diambil dari
[registri gaya](studio/REGISTRI-GAYA.md), yang juga memuat status dan cara
memanggil setiap gaya.

### K1 · Canvas 2D asli 16:9 — 6 gaya

Gaya 01, 02, 03, 04, 05, dan 07 lahir dalam format lanskap, sehingga menjadi
keluarga paling langsung untuk dokumenter dan penjelas format panjang.

| Gaya | Gaya |
| --- | --- |
| [![Poster gaya 01 Creator Motion Graphics](previews/gaya-01.jpg)](previews/gaya-01.mp4)<br>**01 · Creator Motion Graphics**<br>Dokumenter / Penjelas · Tipografi kinetik 2D · 1280×720 | [![Poster gaya 02 Chalk Talk](previews/gaya-02.jpg)](previews/gaya-02.mp4)<br>**02 · Chalk Talk**<br>Dokumenter / Penjelas · Gambar tangan 2D · 1280×720 |
| [![Poster gaya 03 Clean Tech](previews/gaya-03.jpg)](previews/gaya-03.mp4)<br>**03 · Clean Tech**<br>Dokumenter / Penjelas · Tipografi kinetik 2D · 1280×720 | [![Poster gaya 04 Software Walkthrough](previews/gaya-04.jpg)](previews/gaya-04.mp4)<br>**04 · Software Walkthrough**<br>Dokumenter / Penjelas · Layar & UI 2D · 1280×720 |
| [![Poster gaya 05 Data Story](previews/gaya-05.jpg)](previews/gaya-05.mp4)<br>**05 · Data Story**<br>Dokumenter / Penjelas · Data/grafik 2D · 1280×720 | [![Poster gaya 07 Pop Info](previews/gaya-07.jpg)](previews/gaya-07.mp4)<br>**07 · Pop Info**<br>Dokumenter / Penjelas · Ilustrasi 2D · 1280×720 |

### K2 · Canvas 2D vertikal mode panggung — 29 gaya

Gaya 22–45 dan 58–62 dirender pada aspek vertikal bawaannya. Untuk master
16:9, varian `--panggung` menskalakan canvas ke tinggi 1080 dan memusatkannya
di panggung 1920×1080; porting tata letak penuh dilakukan hanya bila sebuah
produksi benar-benar membutuhkannya.

| Gaya | Gaya |
| --- | --- |
| [![Poster gaya 22 Paper Craft](previews/gaya-22.jpg)](previews/gaya-22.mp4)<br>**22 · Paper Craft**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 | [![Poster gaya 23 Marker Board](previews/gaya-23.jpg)](previews/gaya-23.mp4)<br>**23 · Marker Board**<br>Dokumenter / Penjelas · Gambar tangan 2D · 720×1280 |
| [![Poster gaya 24 Blueprint](previews/gaya-24.jpg)](previews/gaya-24.mp4)<br>**24 · Blueprint**<br>Dokumenter / Penjelas · Gambar tangan 2D · 720×1280 | [![Poster gaya 25 Zine Collage](previews/gaya-25.jpg)](previews/gaya-25.mp4)<br>**25 · Zine Collage**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 |
| [![Poster gaya 26 Comic Panels](previews/gaya-26.jpg)](previews/gaya-26.mp4)<br>**26 · Comic Panels**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 | [![Poster gaya 27 Parchment Map](previews/gaya-27.jpg)](previews/gaya-27.mp4)<br>**27 · Parchment Map**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 |
| [![Poster gaya 28 Timeline Rail](previews/gaya-28.jpg)](previews/gaya-28.mp4)<br>**28 · Timeline Rail**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280 | [![Poster gaya 29 Isotype](previews/gaya-29.jpg)](previews/gaya-29.mp4)<br>**29 · Isotype**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280 |
| [![Poster gaya 30 Evidence Board](previews/gaya-30.jpg)](previews/gaya-30.mp4)<br>**30 · Evidence Board**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 | [![Poster gaya 31 Storybook](previews/gaya-31.jpg)](previews/gaya-31.mp4)<br>**31 · Storybook**<br>Dongeng / Cerita · Ilustrasi 2D · 720×1280 |
| [![Poster gaya 32 Pixel Quest](previews/gaya-32.jpg)](previews/gaya-32.mp4)<br>**32 · Pixel Quest**<br>Dongeng / Cerita · Retro 2D · 720×1280 | [![Poster gaya 33 Terminal](previews/gaya-33.jpg)](previews/gaya-33.mp4)<br>**33 · Terminal**<br>Lain-lain (overlay / format pendek / khusus) · Retro 2D · 720×1280 |
| [![Poster gaya 34 Swiss Grid](previews/gaya-34.jpg)](previews/gaya-34.mp4)<br>**34 · Swiss Grid**<br>Dokumenter / Penjelas · Tipografi kinetik 2D · 720×1280 | [![Poster gaya 35 Math Canvas](previews/gaya-35.jpg)](previews/gaya-35.mp4)<br>**35 · Math Canvas**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280 |
| [![Poster gaya 36 Tactics Board](previews/gaya-36.jpg)](previews/gaya-36.mp4)<br>**36 · Tactics Board**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280 | [![Poster gaya 37 Market Tape](previews/gaya-37.jpg)](previews/gaya-37.mp4)<br>**37 · Market Tape**<br>Dokumenter / Penjelas · Data/grafik 2D · 720×1280 |
| [![Poster gaya 38 Quiz Countdown](previews/gaya-38.jpg)](previews/gaya-38.mp4)<br>**38 · Quiz Countdown**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 | [![Poster gaya 39 Top 5 Countdown](previews/gaya-39.jpg)](previews/gaya-39.mp4)<br>**39 · Top 5 Countdown**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 |
| [![Poster gaya 40 Tier List](previews/gaya-40.jpg)](previews/gaya-40.mp4)<br>**40 · Tier List**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 | [![Poster gaya 41 Chat Story](previews/gaya-41.jpg)](previews/gaya-41.mp4)<br>**41 · Chat Story**<br>Film Pendek / Naratif · Format pendek 2D · 720×1280 |
| [![Poster gaya 42 Versus Split](previews/gaya-42.jpg)](previews/gaya-42.mp4)<br>**42 · Versus Split**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 | [![Poster gaya 43 Myth or Fact](previews/gaya-43.jpg)](previews/gaya-43.mp4)<br>**43 · Myth or Fact**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 |
| [![Poster gaya 44 Recipe Steps](previews/gaya-44.jpg)](previews/gaya-44.mp4)<br>**44 · Recipe Steps**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 | [![Poster gaya 45 Quote Cinema](previews/gaya-45.jpg)](previews/gaya-45.mp4)<br>**45 · Quote Cinema**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 |
| [![Poster gaya 58 Shadow Puppets](previews/gaya-58.jpg)](previews/gaya-58.mp4)<br>**58 · Shadow Puppets**<br>Dongeng / Cerita · Karakter 2D · 720×1280 | [![Poster gaya 59 Visual Novel](previews/gaya-59.jpg)](previews/gaya-59.mp4)<br>**59 · Visual Novel**<br>Film Pendek / Naratif · Karakter 2D · 720×1280 |
| [![Poster gaya 60 Rubber Hose Reel](previews/gaya-60.jpg)](previews/gaya-60.mp4)<br>**60 · Rubber Hose Reel**<br>Film Pendek / Naratif · Karakter 2D · 720×1280 | [![Poster gaya 61 Woodcut Tale](previews/gaya-61.jpg)](previews/gaya-61.mp4)<br>**61 · Woodcut Tale**<br>Dongeng / Cerita · Karakter 2D · 720×1280 |
| [![Poster gaya 62 Neon Line](previews/gaya-62.jpg)](previews/gaya-62.mp4)<br>**62 · Neon Line**<br>Film Pendek / Naratif · Karakter 2D · 720×1280 |  |

### K3 · Three.js WebGL vertikal — 14 gaya

Gaya 08–21 adalah adegan 3D three.js. Semuanya berjalan di HyperFrames,
tetapi tanpa GPU render WebGL lewat SwiftShader tetap lambat, jadi keluarga
ini dijadwalkan sebagai render latar, bukan pekerjaan interaktif.

| Gaya | Gaya |
| --- | --- |
| [![Poster gaya 08 Clay Diorama](previews/gaya-08.jpg)](previews/gaya-08.mp4)<br>**08 · Clay Diorama**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 09 Bio Glow](previews/gaya-09.jpg)](previews/gaya-09.mp4)<br>**09 · Bio Glow**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 10 Cosmic Scale](previews/gaya-10.jpg)](previews/gaya-10.mp4)<br>**10 · Cosmic Scale**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 11 Exploded View](previews/gaya-11.jpg)](previews/gaya-11.mp4)<br>**11 · Exploded View**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 12 Low-Poly Atlas](previews/gaya-12.jpg)](previews/gaya-12.mp4)<br>**12 · Low-Poly Atlas**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 13 Size Lineup](previews/gaya-13.jpg)](previews/gaya-13.mp4)<br>**13 · Size Lineup**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 14 Data City](previews/gaya-14.jpg)](previews/gaya-14.mp4)<br>**14 · Data City**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 15 Glass Icons](previews/gaya-15.jpg)](previews/gaya-15.mp4)<br>**15 · Glass Icons**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 16 Iso Cutaway](previews/gaya-16.jpg)](previews/gaya-16.mp4)<br>**16 · Iso Cutaway**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 17 Globe Arcs](previews/gaya-17.jpg)](previews/gaya-17.mp4)<br>**17 · Globe Arcs**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 18 Physics Toybox](previews/gaya-18.jpg)](previews/gaya-18.mp4)<br>**18 · Physics Toybox**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 19 Deep Layers](previews/gaya-19.jpg)](previews/gaya-19.mp4)<br>**19 · Deep Layers**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |
| [![Poster gaya 20 Synth Grid](previews/gaya-20.jpg)](previews/gaya-20.mp4)<br>**20 · Synth Grid**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 | [![Poster gaya 21 Product Turntable](previews/gaya-21.jpg)](previews/gaya-21.mp4)<br>**21 · Product Turntable**<br>Dokumenter / Penjelas · 3D three.js · 720×1280 |

### K4 · Komposit media dan footage — 13 gaya

Gaya 06 dan 46–57 menggabungkan canvas dengan media/footage. Jalur A-roll
terbukti deterministik: klip pada trek video plus canvas mode OVERLAY
menghasilkan 300/300 frame identik pada dua render gaya 06. Sebagian gaya
keluarga ini adalah lapisan overlay atau format pendek vertikal, bukan mesin
cerita format panjang, dan registri menandainya apa adanya.

| Gaya | Gaya |
| --- | --- |
| [![Poster gaya 06 Warm Canvas](previews/gaya-06.jpg)](previews/gaya-06.mp4)<br>**06 · Warm Canvas**<br>Lain-lain (overlay / format pendek / khusus) · Talking head 2D + footage · 1280×720 | [![Poster gaya 46 Breaking Desk](previews/gaya-46.jpg)](previews/gaya-46.mp4)<br>**46 · Breaking Desk**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 |
| [![Poster gaya 47 Podcast Clip](previews/gaya-47.jpg)](previews/gaya-47.mp4)<br>**47 · Podcast Clip**<br>Lain-lain (overlay / format pendek / khusus) · Format pendek 2D · 720×1280 | [![Poster gaya 48 Punch Captions](previews/gaya-48.jpg)](previews/gaya-48.mp4)<br>**48 · Punch Captions**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 |
| [![Poster gaya 49 Karaoke Subs](previews/gaya-49.jpg)](previews/gaya-49.mp4)<br>**49 · Karaoke Subs**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 | [![Poster gaya 50 Callout Kit](previews/gaya-50.jpg)](previews/gaya-50.mp4)<br>**50 · Callout Kit**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 |
| [![Poster gaya 51 Lower Thirds](previews/gaya-51.jpg)](previews/gaya-51.mp4)<br>**51 · Lower Thirds**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 | [![Poster gaya 52 Headline Backdrop](previews/gaya-52.jpg)](previews/gaya-52.mp4)<br>**52 · Headline Backdrop**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 |
| [![Poster gaya 53 Stack Split](previews/gaya-53.jpg)](previews/gaya-53.mp4)<br>**53 · Stack Split**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 | [![Poster gaya 54 Sticker Pop](previews/gaya-54.jpg)](previews/gaya-54.mp4)<br>**54 · Sticker Pop**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 |
| [![Poster gaya 55 Glitch Pack](previews/gaya-55.jpg)](previews/gaya-55.mp4)<br>**55 · Glitch Pack**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 | [![Poster gaya 56 Doc Cinema](previews/gaya-56.jpg)](previews/gaya-56.mp4)<br>**56 · Doc Cinema**<br>Dokumenter / Penjelas · Lapisan overlay 2D · 720×1280 |
| [![Poster gaya 57 VHS Camcorder](previews/gaya-57.jpg)](previews/gaya-57.mp4)<br>**57 · VHS Camcorder**<br>Lain-lain (overlay / format pendek / khusus) · Lapisan overlay 2D · 720×1280 |  |

## Yang bisa dilakukan pipa ini

- **Memporting gaya tanpa menulis ulang adegan.** `bangun.py` mengekstrak
  kode adegan asli byte-per-byte ke komposisi HyperFrames dan menambahkan
  blok kabel `hf-seek` sekitar 23 baris.
- **Pra-render skor suara.** `audio.py` mengubah skor SFX prosedural tiap
  gaya menjadi `audio.wav`, karena HyperFrames menempatkan berkas media,
  bukan merender skor Web Audio secara offline.
- **Render utuh atau per irisan.** `render.py` memakai fasilitas resmi
  HyperFrames `--start/--end`, sehingga video panjang dapat dirender per bab
  atau chunk lalu disambung dan diverifikasi oleh `gabung.py`.
- **Determinisme yang terukur.** Pada chunk acuan, HyperFrames menghasilkan
  624/624 frame identik antar-run dan sekitar 2× lebih cepat daripada
  harness lama; seluruh 62 gaya kemudian lolos uji asap di pipa yang sama.
- **Narasi dengan gerbang mutu.** VO sekali generate per niche dengan
  suara terkunci tiap kanal, jeda universal dari alignment kata, dan QC
  kata pertama persis naskah; lihat aturan produksi di atas.

```bash
cd studio/hf
python3 bangun.py 05
~/.local/bin/uv run --with playwright python audio.py 05
python3 render.py 05 --start 0 --end 20.8 --keluar chunk-05-a.mp4
```

## Arsitektur mutakhir

- **Mesin render resmi: HyperFrames 0.10.82** (per 30 Desember 2026) lewat pipa
  [`studio/hf/`](studio/hf/README.md), diputuskan pemilik pada
  10 Desember 2026 sesudah uji A/B dan pembuktian per keluarga gaya.
- **Harness lama dipensiunkan sebagai mesin render.**
  `studio/harness/render.py` tinggal arsip; yang tetap hidup adalah
  `studio/harness/gabung.py` sebagai penyambung dan verifikator chunk serta
  `vendor/` untuk three.js dan font lokal.
- **Master format panjang 1920×1080, 30 fps**, dengan bab 60–120 detik dan
  segmen narasi 15–45 detik. Spesifikasi, prosedur VO, arsitektur render,
  dan QC G1–G16 ada di [`docs/fase2/`](docs/fase2/ARSITEKTUR-RENDER.md).
- **Pekerja render resmi InstaBox**, VM utama cadangan; mesin lain hanya
  atas perintah eksplisit pemilik per produksi.
- **Kru produksi:** GRIM (Muse) sebagai koordinator dan hakim mutu,
  dengan pekerja agen untuk pekerjaan paralel. Setiap keluaran kru adalah
  draf yang wajib melewati gerbang QC yang sama; keputusan terbit tetap
  milik pemilik.

## Status proyek per 30 Desember 2026

- **Enam kanal hidup dan berproduksi.** Berkas Warga, Mesin Bantu, Meja
  Pikiran, Anatomi Pasar, Pintu Sunyi, dan Arsip Waktu semuanya sudah
  tayang publik dan lanjut berproduksi sepanjang Desember 2026; fokus
  Meja Pikiran dan Berkas Warga, empat lain bergilir.
- **Sistem produksi terkunci.** Aturan bersama dan pengecualian per niche
  hidup di skill `vexy-produksi`; workflow-nya artifacts 00 sampai 05 satu
  manifest, HyperFrames 0.10.82, render InstaBox.
- **Fondasi gaya selesai.** Audit Vexy-Skills memetakan 62 gaya, seluruhnya
  terporting ke pipa HyperFrames dan lolos uji asap; etalase di atas tetap
  rujukan visual produksi. Catatan fase teknis era 10 Desember 2026 ada di
  arsip bukti dan roadmap, bukan lagi status berjalan.
- Keputusan terbit tiap episode tetap milik pemilik; metrik kanal tidak
  diklaim di README ini.

## Bukti pengujian

Klaim teknis repo ini dibuktikan oleh pengujian nyata yang catatan, log, dan
berkas hasilnya disimpan di [`bukti/`](bukti/README.md), termasuk hasil
negatif dan pekerjaan yang terhenti:

- [Uji A/B HyperFrames](bukti/uji-hyperframes/LAPORAN.md) dan
  [pembuktian per keluarga gaya](bukti/uji-hyperframes/LAPORAN-KELUARGA.md),
  lengkap dengan video bukti gaya 05, 3D, vertikal, dan komposit media.
- [Bukti master 1080p Jalan A](bukti/bukti-1080p/CATATAN-BUKTI-1080P.md) dan
  [kanvas asli 1080p Jalan B](bukti/bukti-jalan-b/CATATAN-BUKTI-JALAN-B.md).
- [Bukti prosedur VO format panjang](bukti/bukti-vo/LAPORAN-BUKTI-VO.md)
  beserta rakitan audionya.
- [Video uji utuh yang masih parsial](bukti/bukti-uji-utuh/LAPORAN-UJI-UTUH.md),
  diterbitkan apa adanya dengan status belum tuntas.
- [Putusan negatif render paralel Kaggle](bukti/bukti-kaggle/CATATAN-PANEN-KAGGLE.md):
  tiga pendekatan kandas di sisi platform dan tidak ada chunk Kaggle yang
  pernah dihasilkan.

## Peta isi repo

| Jalur | Isi |
| --- | --- |
| [`previews/`](previews/gaya-05.mp4) | Poster dan pratinjau MP4 seluruh 62 gaya dari uji asap HyperFrames. |
| [`studio/REGISTRI-GAYA.md`](studio/REGISTRI-GAYA.md) | Registri 62 gaya: nama, keluarga, medium, aspek, status, cara memanggil, dan tautan pratinjau. |
| [`studio/hf/`](studio/hf/README.md) | Pipa render produksi HyperFrames: `bangun.py`, `audio.py`, `render.py`, komposisi 62 gaya, dan tabel uji asap. |
| [`studio/harness/`](studio/harness/README.md) | Arsip harness lama; `gabung.py` dan `vendor/` tetap hidup, `render.py` dipensiunkan sebagai mesin render. |
| [`docs/fase2/`](docs/fase2/ARSITEKTUR-RENDER.md) | Spesifikasi format panjang, prosedur VO, arsitektur render, QC G1–G16, dan laporan lapisan huashu berbahasa Indonesia. |
| [`docs/LAPORAN-AUDIT-VEXY-SKILLS.md`](docs/LAPORAN-AUDIT-VEXY-SKILLS.md) | Audit Fase 1 atas 62 gaya dan skill agen Vexy-Skills. |
| [`docs/LAPORAN-ANALISIS-SUMBER-FUSI.md`](docs/LAPORAN-ANALISIS-SUMBER-FUSI.md) | Analisis 31 sumber skill fusi dan putusannya untuk Vexy. |
| [`bukti/`](bukti/README.md) | Arsip bukti pengujian: catatan, log, frame perbandingan, audio, dan video hasil uji. |
| [`uji-huashu/`](uji-huashu/output/交付说明.md) | Artefak uji penentu huashu-art-motion: tabel shot, spec adegan, catatan penyerahan, dan laporan QA. |
| [`ROADMAP.md`](ROADMAP.md) | Roadmap lima fase beserta status mutakhir tiap fase. |

## Catatan reproduksi, atribusi, dan lisensi

- Berkas font biner vendor tidak ikut diterbitkan; font dibangun ulang
  secara lokal oleh skrip vendor dan dipetakan oleh berkas peta font yang
  ikut terbit. Aset biner komposisi HyperFrames juga dibangun ulang oleh
  `bangun.py` dan `audio.py`.
- Media hasil render produksi tidak disimpan di repo. Pengecualian yang
  disengaja adalah pratinjau 62 gaya di `previews/` dan berkas hasil
  pengujian di `bukti/`, yang memang diterbitkan sebagai contoh dan arsip
  bukti.
- Gaya animasi berasal dari pustaka Vexy-Skills, ekstrak nafay3d.com;
  atribusi Nafay 3D wajib dipertahankan. Kode dan dokumen repo Vexy
  berlisensi Apache License 2.0.

---

<p align="center">Maintained by <a href="https://github.com/aryarifki">Arya Rifki</a> · <a href="https://avenia.my.id">avenia.my.id</a></p>
