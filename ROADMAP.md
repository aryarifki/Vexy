# Roadmap Vexy

Lima fase pembangunan studio video panjang YouTube 16:9 (dokumenter, cerita,
dongeng, film). Status diperbarui terakhir: **10 Desember 2026, 12:20 WIB**.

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

## Fase 2 — Arsitektur pipa panjang · SELESAI

Inti fase ini dikerjakan 10 Desember 2026 atas perintah pemilik ("Mulai
Fase 2 sekarang"): empat dokumen desain tertulis, mode chunk harness
dibangun dan dibuktikan dengan render nyata. Babak penutupan (perintah
pemilik "selesaikan fase 2", 10 Desember 2026) menutup semua sisa utang
bukti yang bisa ditutup putaran ini; daftar bukti penutupnya ada di
bagian akhir seksi ini. Video uji utuh ditutup
final malam yang sama sesudah aturan VO diperbarui; pendengaran timbre
dan paham bisu adalah penilaian pemilik/pilot.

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
- **Empat dokumen desain Fase 2 tertulis** (`docs/fase2/`):
  `SPESIFIKASI-FORMAT-PANJANG.md` (master 1920×1080 30fps, model bab
  60–120 dtk dan segmen 15–45 dtk, kesinambungan antaradegan/antarbab,
  aturan audio dan kemasan jujur), `PROSEDUR-VO-FORMAT-PANJANG.md`
  (adaptasi prosedur VO Wealthnest per segmen: batch 4 take, gerbang SPS
  dengan ambang yang sama persis, verifikasi dua lapis per segmen,
  pengulangan hanya segmen gagal), `ARSITEKTUR-RENDER.md` (kontrak mode
  chunk, gabung, paralel, manifes render, model biaya/waktu),
  `QC-FORMAT-PANJANG.md` (sapu teks dua tingkat, paham bisu per bab,
  offset A/V per sambungan, gerbang G1–G16 yang bisa dieksekusi).
- **Mode chunk harness dibangun dan terbukti** (`studio/harness/render.py`
  + `gabung.py`): argumen `--mulai/--sampai` merender rentang [mulai,
  sampai) pada timeline gaya dengan audio diiris dari satu render skor
  penuh; `gabung.py` menyambung chunk dengan video stream-copy dan audio
  **wajib re-encode AAC** (pelajaran priming drift), lalu memverifikasi
  total frame dan durasi. Bukti nyata: gaya 02 diskalakan ×3 menjadi
  62,4 detik, dirender sebagai 3 chunk × 624 frame, digabung menjadi
  1.872 frame; kedua sambungan **bit-exact** (MD5 frame batas identik),
  freezedetect 0 kejadian, audio sambungan kontinu tanpa hening ≥0,2 dtk
  dan tanpa klik; regresi mode lama lulus (spesifikasi keluaran identik
  dengan bukti render sebelum mode chunk ada). Mode lama tidak berubah
  perilaku.
- **Kru agy** sudah memegang akses ke semua proyek pemilik (diberlakukan
  dan dibuktikan per profil pada uji penuh Wealthnest 10 Des 2026).

Babak bukti kedua (10 Desember 2026, atas perintah pemilik "lanjutkan
pekerjaan roadmap fase 2") menutup sebagian besar utang bukti babak
pertama:

- **Master 1920×1080 terbukti di jalur harness.** Opsi `--skala 1.5`
  (Jalan A spesifikasi) dibangun aditif di `render.py` dan dibuktikan:
  chunk gaya 02 [0, 20,8) terender 1920×1080, 624 frame, 30 fps,
  20,800 dtk; frame diperiksa visual tajam dan identik komposisinya
  dengan acuan 720p; regresi tanpa skala tidak berubah. Waktu terukur
  339,91 dtk per chunk 20,8 dtk (±1,9× dari 720p). Artefak:
  `docs/fase2/` + bukti lokal `bukti-1080p/`.
- **Prosedur VO format panjang terbukti ujung-ke-ujung pada skala
  kecil.** Naskah boneka dokumenter 3 segmen / 2 bab dijalankan persis
  dokumennya: ketiga segmen lulus batch pertama (drift −7,0% / −3,6% /
  +0,6%; penutup 5,79 / 5,85 / 6,16 SPS; sambungan +5,2% dan −1,0%),
  WAV rakitan 76,365 dtk dengan jeda terukur persis 0,500 dtk (batas
  segmen) dan 0,850 dtk (batas bab). Waktu nyata per segmen 302,2 /
  87,6 / 61,7 dtk — penggerak biaya adalah jumlah kandidat verifikasi,
  bukan panjang segmen. Kejadian cacat dicatat apa adanya: satu take
  menyuarakan blok gaya dan lolos saring SPS (tertangkap lapisan
  verifikasi), satu take gugur di lantai absolut 5,17 SPS. Artefak:
  bukti lokal `bukti-vo/`.
- **Model biaya/waktu tidak lagi kosong.** Tabel di
  `ARSITEKTUR-RENDER.md` §6 kini memuat angka terukur bertanda sumber
  (laju render 720p ±8,7 dan 1080p 16,34 dtk render per dtk video,
  overhead gabung 16,5 dtk, waktu VO per segmen). Sel yang hanya bisa
  diukur pilot utuh tetap ditandai menunggu pilot.
- **Lapisan laporan Bahasa Indonesia untuk huashu selesai dibangun**
  (`docs/fase2/LAPORAN-HUASHU-ID.md`): templat catatan pengiriman per
  gerbang, bagian khusus stempel kuning dengan 4 alasan kuning nyata
  dokumenter data, glosarium 105 entri Mandarin→Indonesia dari keluaran
  nyata, dan contoh terisi penuh.
- **Render paralel Kaggle jalur HTML: HASIL NEGATIF di platform.**
  Tiga pendekatan dicoba (dataset+kernel pola Wealthnest; semat base64;
  kernel pembawa + `kernel_sources`): dataset tidak terbaca (403 pada
  status), notebook besar ditolak (400), dan 5 kernel berstatus QUEUED
  ±75 menit tanpa pernah dieksekusi. Harness-nya sendiri **tidak**
  terbukti gagal — eksekusi tidak pernah dimulai. Putusan akhirnya ada
  di babak penutupan di bawah. Artefak: bukti lokal `bukti-kaggle/`.

Babak penutupan (10 Desember 2026, perintah pemilik "selesaikan
fase 2"):

- **Opsi Kaggle jalur HTML: NEGATIF FINAL, ditutup.** Pemeriksaan panen
  terakhir (11:46 WIB) menemukan kelima kernel tetap QUEUED dan tidak
  pernah tereksekusi sejak push; polling dihentikan dan kelima kernel
  dihapus (slot sesi bebas, terkonfirmasi bersih). Opsi ini ditutup
  pada kondisi platform sekarang — antrean batch tidak pernah
  mengeksekusi, bukan karena harness gagal. Artefak: bukti lokal
  `bukti-kaggle/CATATAN-PANEN-KAGGLE.md`.
- **Jalan B (kanvas asli 1080p) terbukti.** Gaya 02 Chalk Talk
  diporting sungguhan ke kanvas asli 1920×1080 (papan dibakar ulang
  pada 4050×1080, koordinat dan font ×1,5, tanpa `--skala`): chunk
  15 detik terverifikasi 1920×1080 / 450 frame / 15,000 dtk, nol
  pageerror, frame tajam dengan grain papan natif. Laju 18,15 dtk
  render per dtk video (±11% di atas Jalan A). Kedua jalan skala
  spesifikasi kini terbukti. Artefak: bukti lokal `bukti-jalan-b/`.
- **Video uji utuh: TERHENTI SEBAGIAN oleh batas kuota penyedia.**
  Naskah dokumenter uji 12 segmen / 4 bab ("Sejarah Jam Mekanik",
  710 kata) selesai; prosedur VO berjalan pada skala utuh dan 4 dari
  12 segmen lulus penuh, sebelum API Gemini TTS mengembalikan HTTP
  429 berulang lintas kunci dan pekerjaan dihentikan sesuai aturan
  berhenti keras 429. Temuan skala utuh yang terbukti: gerbang rasio
  kata ASR menangkap 3 take blok-gaya sebelum penilaian SPS;
  kegagalan drift massal 3 dari 7 segmen yang digenerasi; satu
  sambungan gagal +9,0%. Tanpa narasi utuh, render uji dan QC penuh
  tidak dijalankan. Artefak: bukti lokal `bukti-uji-utuh/`.

Penutupan final (10 Desember 2026 malam, sesudah aturan VO diperbarui
menjadi tanpa audit dan VO 12/12 terkunci vonis telinga pemilik):

- **Video uji utuh selesai dirender final dan QC penuh.** Narasi
  12 segmen 335,61 dtk, render empat bab HyperFrames 1920×1080
  (10.068 frame), gabung persis frame, berkas akhir 335,632 dtk.
  QC G1–G16 dijalankan: G1 lulus sesudah perbaikan transisi kartu,
  G4 lulus metode korelasi (offset tunak +21,33 ms), G13 terkunci
  vonis telinga pemilik. G3 paham bisu dan timbre menunggu vonis
  pemilik sebagai penilaian, bukan pekerjaan belum selesai.
  Laporan: `bukti/bukti-uji-utuh/LAPORAN-PENUTUPAN-FASE2.md`.
- Tabel biaya, putusan konstanta penutup, dan revisi metode G4
  tertulis di dokumen Fase 2.

Catatan yang tetap berlaku:

- Porting tata letak 41 gaya vertikal ke 16:9 penuh tetap per gaya
  sesuai kebutuhan produksi (jalur portingnya sudah terbukti pada
  gaya 28 dan, untuk kanvas asli 1080p, pada bukti Jalan B).

## Fase 3 — Pilot dokumenter · SELESAI

- Keluarga: Dokumenter/Penjelas. Gaya: **05 Data Story** (16:9 bawaan, 2D
  murah, nol porting). Topik: "Sejarah Uang Kertas: dari Jiaozi Dinasti
  Song sampai Rupiah".
- Contoh gaya 05 (78,20 dtk, meja arsip berkesinambungan) divonis
  **dokumenter** oleh Adryan 2026-12-11 01:02 WIB; VO pembuka dan
  segmen 4–15 disetujui telinganya tanpa audit.
- Pilot penuh selesai: 5 bab, 15 segmen, **437,13 dtk (7 menit 17 detik),
  13.114 frame**, 1920×1080 30 fps, QC offset korelasi 0,00–0,02 ms
  di 10 titik tanpa drift, loudness −18,19 LUFS, tanpa frame terbaca
  sebagai slide. Berkas `pilot-sejarah-uang-kertas-vexy.mp4`, laporan
  `fase3-pilot/LAPORAN-RENDER-PILOT.md`.
- **Vonis Adryan 2026-12-11 04:00 WIB: "ya"** atas pertanyaan format
  pilot layak jadi kanal. Fase 3 SELESAI; pilot belum diterbitkan dan
  kanal belum dibuat, keduanya keputusan terpisah pemilik.

## Fase 4 — Serialisasi · BERJALAN (stabilisasi enam niche)

- Keluarga format tetap: dongeng/cerita, dokumenter, cerita sejarah, dengan
  irama rilis rutin di kanal Vexy.
- Gaya pahlawan cadangan yang disiapkan audit: 01 Creator Motion Graphics,
  31 Storybook, 58 Shadow Puppets (resonansi Indonesia terkuat), 08 Clay
  Diorama (menunggu jalur 3D realistis).
- Perencanaan kanal memakai skill youtube-channel-strategist.
- **Rencana multi-kanal Adryan (2026-12-11 04:30 WIB):** ia akan
  membangun beberapa kanal YouTube lintas niche, kanal clipper, dan
  YouTube Kids dengan gaya animasi bermacam-macam. Itulah alasan ia
  memberi banyak referensi gaya video: pustaka gaya Vexy (kini 63 gaya),
  kandidat template, real-sfx, earshot, dan lemo-opuscar adalah
  persediaan bahasa visual dan suara untuk keluarga kanal itu, bukan
  hanya satu kanal dokumenter. Serialisasi Fase 4 karena itu dibaca
  sebagai serialisasi lintas kanal: tiap kanal memilih keluarga format
  dan gaya pahlawannya sendiri dari pustaka yang sama, dengan pipa,
  QC, VO, SFX, dan skor yang sama. Kanal mana yang dibuat lebih dulu,
  nama, dan handle adalah keputusan Adryan; belum ada kanal yang
  dibuat atas rencana ini.
- **Portofolio resmi kanal, keputusan Adryan 2026-12-11 05:27 WIB:**
  dari daftar lima niche sebelumnya ia hanya menyetujui nomor 1.
  Enam niche portofolionya: (1) Anatomi Pasar, forensik pasar modal,
  hukum, dan psikologi berbasis data; (2) dokumenter sejarah bukan
  sejarah ekonomi (sudah ada dua niche ekonomi), sejarah yang
  lainnya; (3) dongeng animasi misteri dan horor, menggantikan
  dongeng dan animasi anak; (4) Forensik Hukum dan Data Publik
  Sehari-hari (nama final terkunci 2026-12-11 05:48 WIB; politik
  masuk hanya lewat data kebijakan dan putusan resmi); (5) AI
  praktis untuk bisnis dan produktivitas;
  (6) Psikologi & Filsafat Praktis. Wealthnest dan clipper tidak
  masuk daftar baru ini. Urutan peluncuran belum diputuskan dan
  menunggu keputusan Adryan. Rincian di
  `~/workspace/vexy/STRATEGI-KANAL-BARU.md`, seksi Portofolio Resmi
  Kanal.
- **Stabilisasi sistem produksi dulu (keputusan Adryan 2026-12-11
  05:32 WIB):** seluruh sistem produksi enam niche distabilkan
  sebelum peluncuran kanal mana pun. Blueprintnya
  `~/workspace/vexy/SISTEM-PRODUKSI-ENAM-NICHE.md` — definisi stabil
  S1–S5 per niche (contoh gaya lolos vonis, video uji utuh, QC
  G1–G19, beban terukur, vonis pemilik), sistem per niche, dan
  urutan pengerjaan stabilisasi. Fase 4 serialisasi menunggu
  stabilitas itu terbukti.
- **Tahap templat bersama selesai 2026-12-11** (perintah Adryan
  11:07 WIB): artefak di `fase4-templat-bersama/` — kamus pelafalan
  enam niche, suara berbeda per niche (koreksi 11:08 WIB: tidak
  harus Orus; Charon, Gacrux, Enceladus, Kore, Achird, Sulafat,
  draf menunggu vonis telinga contohnya; faceless dan satu
  generate tanpa audit tetap, Wealthnest tetap Orus), templat
  vertikal Shorts HyperFrames teruji render 1080×1920 6 detik dan
  gerbang G20 lulus terukur nol piksel esensial di rail/zona
  bawah, templat paket terbit ber-disclosure, pemeriksa mekanis
  G20, berkas fakta dan timeline enam niche, daftar periksa
  S1–S6. Fase 4 belum selesai: S1–S5 belum lengkap di niche mana
  pun, tahap berikutnya contoh gaya sejarah non-ekonomi.

## Fase 5 — Skala · BELUM

- Pustaka gaya ditambah lewat metode kloning dari tangkapan layar
  (prosedur di knowledge Vexy-Skills), melayani kebutuhan gaya
  bermacam-macam enam niche portofolio resmi di atas.
- Keputusan 3D: blender-story-shorts diaktifkan hanya bila film 3D naratif
  memang dikehendaki, dengan konsekuensi pemasangan Blender dan jalur
  render yang realistis (CPU bersama VM ini tidak cukup).
- Operasi multi-kanal enam niche portofolio resmi berjalan rutin
  dengan papan swarm sebagai lapisan koordinasi bersama.
