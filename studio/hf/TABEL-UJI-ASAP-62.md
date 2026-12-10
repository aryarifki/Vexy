# Tabel Uji Asap 62 Gaya — Pipa HyperFrames Vexy

Tanggal: 10 Desember 2026. Setiap gaya dibangun dengan `bangun.py`,
audionya dipra-render dengan `audio.py`, lalu dirender satu chunk asap
dengan `render.py` (HyperFrames 0.10.29) dan diverifikasi: ffprobe
(resolusi/fps/jumlah frame/durasi sesuai target) + frame tengah tidak
kosong/polos (statistik piksel). Chunk asap: K1/K4 detik [0,10),
K2/K3 detik [0,6), selalu pada aspek bawaan gaya.

Waktu render diukur di VM produksi dengan empat worker keluarga berjalan
paralel, jadi angka-angkanya terinflasi beban bersama; angka ini bukti
bahwa gaya berjalan, bukan tolok ukur kecepatan mesin tunggal.

| No | Gaya | Keluarga | Status | Waktu render (dtk) | Catatan | Pratinjau terbit |
|---|---|---|---|---|---|---|
| 01 | Creator Motion Graphics (`creator-motion`) | K1 | BERJALAN | 99.4 | ffprobe 1280x720 30.0fps 300 frame 10.00 dtk; frame tengah std 49.98, 822 warna sampel | belum (lihat catatan pratinjau) |
| 02 | Chalk Talk (`chalk-talk`) | K1 | BERJALAN | 65.4 | ffprobe 1280x720 30.0fps 300 frame 10.00 dtk; frame tengah std 28.89, 1244 warna sampel | belum (lihat catatan pratinjau) |
| 03 | Clean Tech (`clean-tech`) | K1 | BERJALAN | 169.0 | ffprobe 1280x720 30.0fps 300 frame 10.00 dtk; frame tengah std 33.01, 449 warna sampel | belum (lihat catatan pratinjau) |
| 04 | Software Walkthrough (`software-walkthrough`) | K1 | BERJALAN | 62.7 | ffprobe 1280x720 30.0fps 300 frame 10.00 dtk; frame tengah std 56.22, 470 warna sampel | belum (lihat catatan pratinjau) |
| 05 | Data Story (`data-story`) | K1 | BERJALAN | 191.3 | ffprobe 1280x720 30.0fps 300 frame 10.00 dtk; frame tengah std 24.47, 376 warna sampel | belum (lihat catatan pratinjau) |
| 06 | Warm Canvas (`warm-canvas`) | K4 | BERJALAN | 320.6 | Keluarga K4: jalur footage terbukti BERJALAN DETERMINISTIK (lihat catatan keluarga di bawah). | belum (lihat catatan pratinjau) |
| 07 | Pop Info (`pop-info`) | K1 | BERJALAN | 110.3 | Sempat GAGAL: tabrakan nama fungsi kabel renderAt dengan fungsi adegan; diperbaiki sentral (kabel -> hfRenderAt), uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 08 | Clay Diorama (`clay-diorama`) | K3 | BERJALAN | 102.8 | Sempat GAGAL di audio (window.__ready timeout, halaman menunggu CDN); diperbaiki sentral (intersepsi audio.py), uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 09 | Bio Glow (`bio-glow`) | K3 | BERJALAN | 132.5 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 19.89, 1134 warna sampel | belum (lihat catatan pratinjau) |
| 10 | Cosmic Scale (`cosmic-scale`) | K3 | BERJALAN | 297.4 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 74.64, 3026 warna sampel | belum (lihat catatan pratinjau) |
| 11 | Exploded View (`exploded-view`) | K3 | BERJALAN | 98.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 67.73, 700 warna sampel | belum (lihat catatan pratinjau) |
| 12 | Low-Poly Atlas (`low-poly-atlas`) | K3 | BERJALAN | 221.7 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 47.82, 2912 warna sampel | belum (lihat catatan pratinjau) |
| 13 | Size Lineup (`size-lineup`) | K3 | BERJALAN | 96.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 42.69, 749 warna sampel | belum (lihat catatan pratinjau) |
| 14 | Data City (`data-city`) | K3 | BERJALAN | 199.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 35.97, 738 warna sampel | belum (lihat catatan pratinjau) |
| 15 | Glass Icons (`glass-icons`) | K3 | BERJALAN | 182.6 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 34.27, 1286 warna sampel | belum (lihat catatan pratinjau) |
| 16 | Iso Cutaway (`iso-cutaway`) | K3 | BERJALAN | 153.4 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 50.52, 717 warna sampel | belum (lihat catatan pratinjau) |
| 17 | Globe Arcs (`globe-arcs`) | K3 | BERJALAN | 189.6 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 49.21, 1092 warna sampel | belum (lihat catatan pratinjau) |
| 18 | Physics Toybox (`physics-toybox`) | K3 | BERJALAN | 123.7 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 52.32, 633 warna sampel | belum (lihat catatan pratinjau) |
| 19 | Deep Layers (`deep-layers`) | K3 | BERJALAN | 85.7 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 52.26, 1128 warna sampel | belum (lihat catatan pratinjau) |
| 20 | Synth Grid (`synth-grid`) | K3 | BERJALAN | 107.8 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 55.14, 3381 warna sampel | belum (lihat catatan pratinjau) |
| 21 | Product Turntable (`product-turntable`) | K3 | BERJALAN | 303.9 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 56.42, 1222 warna sampel | belum (lihat catatan pratinjau) |
| 22 | Paper Craft (`paper-craft`) | K2 | BERJALAN | 47.2 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 43.15, 646 warna sampel | belum (lihat catatan pratinjau) |
| 23 | Marker Board (`marker-board`) | K2 | BERJALAN | 206.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 34.6, 181 warna sampel | belum (lihat catatan pratinjau) |
| 24 | Blueprint (`blueprint`) | K2 | BERJALAN | 651.4 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 36.5, 679 warna sampel | belum (lihat catatan pratinjau) |
| 25 | Zine Collage (`zine-collage`) | K2 | BERJALAN | 45.9 | Sempat GAGAL: komposisi terbangun dengan kabel lama (renderAt is not defined); uji ulang sesudah perbaikan kabel BERJALAN. | belum (lihat catatan pratinjau) |
| 26 | Comic Panels (`comic-panels`) | K2 | BERJALAN | 324.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 74.78, 1718 warna sampel | belum (lihat catatan pratinjau) |
| 27 | Parchment Map (`parchment-map`) | K2 | BERJALAN | 252.5 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 28.59, 1164 warna sampel | belum (lihat catatan pratinjau) |
| 28 | Timeline Rail (`timeline-rail`) | K2 | BERJALAN | 306.3 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 72.63, 390 warna sampel | belum (lihat catatan pratinjau) |
| 29 | Isotype (`isotype`) | K2 | BERJALAN | 304.5 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 24.2, 246 warna sampel | belum (lihat catatan pratinjau) |
| 30 | Evidence Board (`evidence-board`) | K2 | BERJALAN | 216.9 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 55.95, 1174 warna sampel | belum (lihat catatan pratinjau) |
| 31 | Storybook (`storybook`) | K2 | BERJALAN | 31.5 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi di bawah beban paralel; uji ulang BERJALAN tanpa perubahan kode. | belum (lihat catatan pratinjau) |
| 32 | Pixel Quest (`pixel-quest`) | K2 | BERJALAN | 118.3 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 65.38, 113 warna sampel | belum (lihat catatan pratinjau) |
| 33 | Terminal (`terminal`) | K2 | BERJALAN | 146.1 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 15.61, 394 warna sampel | belum (lihat catatan pratinjau) |
| 34 | Swiss Grid (`swiss-grid`) | K2 | BERJALAN | 27.4 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 88.41, 181 warna sampel | belum (lihat catatan pratinjau) |
| 35 | Math Canvas (`math-canvas`) | K2 | BERJALAN | 66.9 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 17.36, 104 warna sampel | belum (lihat catatan pratinjau) |
| 36 | Tactics Board (`tactics-board`) | K2 | BERJALAN | 68.8 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 39.29, 750 warna sampel | belum (lihat catatan pratinjau) |
| 37 | Market Tape (`market-tape`) | K2 | BERJALAN | 23.4 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 36.97, 261 warna sampel | belum (lihat catatan pratinjau) |
| 38 | Quiz Countdown (`quiz-countdown`) | K2 | BERJALAN | 23.2 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 59.42, 496 warna sampel | belum (lihat catatan pratinjau) |
| 39 | Top 5 Countdown (`top-5-countdown`) | K2 | BERJALAN | 27.5 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 63.87, 1023 warna sampel | belum (lihat catatan pratinjau) |
| 40 | Tier List (`tier-list`) | K2 | BERJALAN | 20.0 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 47.69, 296 warna sampel | belum (lihat catatan pratinjau) |
| 41 | Chat Story (`chat-story`) | K2 | BERJALAN | 21.9 | ffprobe 720x1280 30.0fps 180 frame 6.00 dtk; frame tengah std 21.95, 214 warna sampel | belum (lihat catatan pratinjau) |
| 42 | Versus Split (`versus-split`) | K2 | BERJALAN | 21.4 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 43 | Myth or Fact (`myth-or-fact`) | K2 | BERJALAN | 18.9 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 44 | Recipe Steps (`recipe-steps`) | K2 | BERJALAN | 24.2 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 45 | Quote Cinema (`quote-cinema`) | K2 | BERJALAN | 31.8 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 46 | Breaking Desk (`breaking-desk`) | K4 | BERJALAN | 137.3 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 68.15, 996 warna sampel | belum (lihat catatan pratinjau) |
| 47 | Podcast Clip (`podcast-clip`) | K4 | BERJALAN | 255.2 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 40.53, 1391 warna sampel | belum (lihat catatan pratinjau) |
| 48 | Punch Captions (`punch-captions`) | K4 | BERJALAN | 388.5 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 32.24, 1002 warna sampel | belum (lihat catatan pratinjau) |
| 49 | Karaoke Subs (`karaoke-subs`) | K4 | BERJALAN | 145.6 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 52.15, 807 warna sampel | belum (lihat catatan pratinjau) |
| 50 | Callout Kit (`callout-kit`) | K4 | BERJALAN | 186.5 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 62.34, 915 warna sampel | belum (lihat catatan pratinjau) |
| 51 | Lower Thirds (`lower-thirds`) | K4 | BERJALAN | 196.4 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 33.28, 641 warna sampel | belum (lihat catatan pratinjau) |
| 52 | Headline Backdrop (`headline-backdrop`) | K4 | BERJALAN | 105.5 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 58.27, 491 warna sampel | belum (lihat catatan pratinjau) |
| 53 | Stack Split (`stack-split`) | K4 | BERJALAN | 229.7 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 76.78, 874 warna sampel | belum (lihat catatan pratinjau) |
| 54 | Sticker Pop (`sticker-pop`) | K4 | BERJALAN | 142.7 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 38.67, 1120 warna sampel | belum (lihat catatan pratinjau) |
| 55 | Glitch Pack (`glitch-pack`) | K4 | BERJALAN | 98.4 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 28.18, 896 warna sampel | belum (lihat catatan pratinjau) |
| 56 | Doc Cinema (`doc-cinema`) | K4 | BERJALAN | 191.0 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 44.09, 1577 warna sampel | belum (lihat catatan pratinjau) |
| 57 | VHS Camcorder (`vhs-camcorder`) | K4 | BERJALAN | 238.1 | ffprobe 720x1280 30.0fps 300 frame 10.00 dtk; frame tengah std 31.76, 1924 warna sampel | belum (lihat catatan pratinjau) |
| 58 | Shadow Puppets (`shadow-puppets`) | K2 | BERJALAN | 33.6 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 59 | Visual Novel (`visual-novel`) | K2 | BERJALAN | 20.5 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 60 | Rubber Hose Reel (`rubber-hose-reel`) | K2 | BERJALAN | 39.2 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 61 | Woodcut Tale (`woodcut-tale`) | K2 | BERJALAN | 35.1 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |
| 62 | Neon Line (`neon-line`) | K2 | BERJALAN | 31.6 | Sempat GAGAL di audio: kegagalan jaringan sesaat uv/pypi; uji ulang BERJALAN. | belum (lihat catatan pratinjau) |

## Ringkasan per keluarga

| Keluarga | Gaya berjalan | Total waktu render asap (dtk) |
|---|---|---|
| K1 | 6 | 698.1 |
| K2 | 29 | 3186.0 |
| K3 | 14 | 2294.1 |
| K4 | 13 | 2635.5 |
| **Total** | **62** | **8813.7** |

## Catatan keluarga K4 — jalur footage

Jalur footage dibuktikan pada gaya 06 dengan klip uji (testsrc2 + penanda
terbakar): klip dipasang sebagai elemen `<video>` pada trek di bawah canvas
dan canvas disetel ke mode OVERLAY bawaan adegan. Dua render menghasilkan
**300/300 frame identik (framemd5)** — bahkan MD5 berkas MP4-nya sama persis.
Vonis: **berjalan deterministik**. Laporan lengkap lokal:
`studio/hf/hasil-asap/footage-k4.md` (tidak diterbitkan).

## Catatan pratinjau

Berkas pratinjau ke-62 gaya (`previews/gaya-NN.mp4` + `previews/gaya-NN.jpg`,
total 124 berkas, 106 MB) sudah disiapkan dari keluaran uji asap ini dan
tersimpan lokal di `paket-push/previews/`. Penerbitannya ke repo memakai
jalur git sungguhan via relai deb-arya (push-files tidak bisa membawa biner).
