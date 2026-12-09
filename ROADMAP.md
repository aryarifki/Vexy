# Roadmap Vexy

Lima fase pembangunan studio video panjang YouTube 16:9 (dokumenter, cerita,
dongeng, film). Status diperbarui terakhir: **10 Desember 2026, 01:37 WIB**.

## Fase 0 — Fondasi dan rumah baru · SELESAI

- Proyek diputuskan berdiri di rumah baru bernama **Vexy**, terpisah dari
  Wealthnest (video pendek 9:16 psikologi uang tetap di rumahnya sendiri).
- Repo proyek `aryarifki/Vexy` (Apache-2.0) dan repo gudang bahan
  `aryarifki/Vexy-Skills` (62 gaya + skill agen, ekstrak Nafay 3D, atribusi
  wajib dipertahankan).
- Keputusan kanal: kanal YouTube Vexy tersendiri. Pembuatan kanal dan pilihan
  nama/handle adalah langkah manual pemilik — **belum dikerjakan**.

## Fase 1 — Audit dan fusi bahan · SELESAI

- Audit Vexy-Skills: 62 gaya terpetakan ke keluarga (dokumenter/penjelas,
  dongeng/cerita, film naratif, lain-lain); 5 skill agen dinilai —
  faceless-shorts ADAPTASI, ai-video-editor ADAPTASI sebagai acuan harness,
  blender-story-shorts ADAPTASI BERSYARAT (dorman), roblox-story-shorts
  TOLAK, stream-clips TOLAK. Laporan: `docs/LAPORAN-AUDIT-VEXY-SKILLS.md`.
- Analisis 31 sumber skill fusi Wealthnest **dari berkas sumber aslinya**
  (25 dibaca dari berkas, 6 dari catatan audit dan ditandai): pola besarnya,
  penolakan Wealthnest beralasan "bukan Remotion" gugur di Vexy; penolakan
  beralasan lisensi, identitas/biaya pihak ketiga, dan domain tetap berlaku.
  Laporan: `docs/LAPORAN-ANALISIS-SUMBER-FUSI.md`.
- Skill `youtube-channel-strategist` (dari pemilik) ditambahkan ke
  Vexy-Skills sebagai skill keenam, commit `9632424`, terverifikasi
  `verify_repo.py` lulus, dan terpasang aktif untuk perencanaan kanal.

## Fase 2 — Arsitektur pipa panjang · BERJALAN

Sudah terbukti:

- **Fork mesin terjawab**: Vexy berjalan dua mesin. Remotion tetap tulang
  punggung utama; jalur HTML diadopsi sebagai mesin kedua.
- **huashu-art-motion dipakai** sebagai arsitektur acuan jalur HTML
  (keputusan pemilik 10 Des 2026). Uji penentunya **LULUS** di VM ini:
  setup resmi ±4,3 menit (±0,9 GB cache), adegan uji grammar grafik
  1920×1080@30 dirender dalam 25 detik (±0,14 dtk/frame), QA deterministik
  lolos, gerbang penyerahan kuning yang dapat dipertahankan. Catatan keras:
  seluruh perkakas dan laporan gerbangnya berbahasa Mandarin, dan gerbang
  filmnya struktural mencurigai tata letak grammar grafiknya sendiri.
  Artefak: `uji-huashu/`.
- **Harness render gaya studio jadi dan terbukti** (`studio/harness/`):
  folder gaya → MP4 16:9 lokal, tanpa CDN (three.js + font ter-vendor).
  Bukti render: 02 Chalk Talk (16:9 bawaan), 28 Timeline Rail (diporting
  sungguhan ke 16:9, `studio/gaya-port/`), 31 Storybook (mode panggung),
  05 Data Story (uji asap).
- **Registri 62 gaya selesai** (`studio/REGISTRI-GAYA.md`): 7 SIAP RENDER ·
  41 PERLU PORTING (bisa dipakai hari ini lewat mode panggung) · 14 BERAT-3D
  (SwiftShader, lambat).
- **Kru agy disetujui sebagai kru pendiri Vexy** dengan izin akses tanpa
  batas dari pemilik. Pemberlakuan teknis izin itu ke semua profil agy
  **terhenti di tengah** atas perintah berhenti pemilik dan menunggu
  perintah lanjut darinya.

Masih terbuka di fase ini:

- Strategi VO format panjang: narasi per adegan dengan gerbang SPS per
  segmen (warisan prosedur Wealthnest yang terkunci) — belum diuji pada
  video panjang.
- Lapisan laporan Bahasa Indonesia untuk keluaran gerbang huashu yang
  berbahasa Mandarin.
- Porting tata letak 41 gaya vertikal ke 16:9 penuh, per gaya sesuai
  kebutuhan produksi (jalur portingnya sudah terbukti pada gaya 28).

## Fase 3 — Pilot dokumenter · BELUM DIMULAI

- Keluarga: Dokumenter/Penjelas. Gaya: **05 Data Story** (16:9 bawaan, 2D
  murah, nol porting). Topik contoh yang diterima pemilik: "Sejarah Uang
  Kertas: dari Jiaozi Dinasti Song sampai Rupiah".
- Gerbang sebelum produksi: pemilik ingin **melihat contoh model videonya
  dulu**. Pembuatan contoh gaya 05 itu **dihentikan di tengah** atas perintah
  pemilik (10 Des 2026) dan hanya dilanjutkan atas perintahnya.
- Pilot menguji pipanya, bukan gayanya: satu video 5–8 menit sampai terbit,
  dengan QC yang diskalakan dan biaya serta jam produksi terukur.

## Fase 4 — Serialisasi · BELUM

- Keluarga format tetap: dongeng/cerita, dokumenter, cerita sejarah, dengan
  irama rilis rutin di kanal Vexy.
- Gaya pahlawan cadangan yang disiapkan audit: 01 Creator Motion Graphics,
  31 Storybook, 58 Shadow Puppets (resonansi Indonesia terkuat), 08 Clay
  Diorama (menunggu jalur 3D realistis).
- Perencanaan kanal memakai skill youtube-channel-strategist.

## Fase 5 — Skala · BELUM

- Pustaka gaya ditambah lewat metode kloning dari tangkapan layar
  (prosedur di knowledge Vexy-Skills).
- Keputusan 3D: blender-story-shorts diaktifkan hanya bila film 3D naratif
  memang dikehendaki, dengan konsekuensi pemasangan Blender dan jalur
  render yang realistis (CPU bersama VM ini tidak cukup).
- Operasi dua kanal (Wealthnest pendek + Vexy panjang) berjalan rutin dengan
  papan swarm sebagai lapisan koordinasi bersama.
