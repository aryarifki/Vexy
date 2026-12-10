# Arsitektur Render Format Panjang Vexy — Fase 2

Status: DOKUMEN DESAIN yang sebagian sudah TERBUKTI. Kontrak mode chunk §2 **sudah dibangun dan terbukti** (babak bukti pertama Fase 2), dan opsi skala §2.5 **sudah dibangun dan terbukti pada master 1920×1080** (babak bukti kedua, 10 Desember 2026). Bagian yang masih desain murni ditandai per bagian.

Konteks mesin (**SUDAH TERBUKTI**, harness studio): folder gaya (`source.html` + `style.json`) → MP4. Mesin gaya adalah fungsi murni waktu: `window.__ready`, `window.seek(t)`, canvas `#stage`, audio offline `SFX.render(scoreSound, ...)`. Vendor lokal (three.js r128 + font Google), Chromium Playwright headless. Master Fase 2: 1920×1080, 30 fps (keputusan skala di SPESIFIKASI-FORMAT-PANJANG.md §1.1).

Konteks VM (**SUDAH TERBUKTI**): 1,5 CPU bersama, RAM ±8 GB (bebas sering ±1 GB) — render paralel lokal terbatas. Chromium Playwright bersama di `~/.cache/ms-playwright`. ffmpeg 8.1.2 tersedia.

---

## 1. Mengapa Chunk

Video 5–8 menit pada 30 fps = 9.000–14.400 frame. Render satu jalan penuh di VM ini berisiko: satu kegagalan di menit ke-7 membuang seluruh render, dan RAM bebas yang sempit membuat proses panjang rapuh. Mode chunk membagi timeline menjadi potongan yang:

- dirender independen,
- gagal dan diulang **per potongan** (chunk adalah unit ulang terkecil),
- bisa disebar ke pekerja lain (Kaggle) untuk video panjang.

Batas chunk sebaiknya selaras dengan batas segmen/bab naskah (lihat SPESIFIKASI-FORMAT-PANJANG.md §2) agar sambungan chunk jatuh di tempat yang memang dirancang sebagai sambungan, tetapi kontrak §2 tidak mengharuskannya: chunk adalah potongan timeline murni.

## 2. Kontrak Mode Chunk `render.py`

**SUDAH DIBANGUN DAN TERBUKTI** (babak bukti pertama: 3 chunk × 624 frame gaya 02, sambungan bit-exact, regresi mode lama identik — lihat `bukti/CATATAN-BUKTI.md`).

### 2.1 Argumen baru

`render.py` menerima dua argumen baru:

| Argumen | Arti |
|---|---|
| `--mulai <detik>` | Awal jendela render pada timeline gaya (detik, boleh desimal) |
| `--sampai <detik>` | Akhir jendela render pada timeline gaya (detik, boleh desimal) |

### 2.2 Semantik frame

1. Dengan `--mulai` dan `--sampai`, render.py merender frame untuk **t dalam [mulai, sampai)** pada timeline gaya.
2. **Jumlah frame = round((sampai − mulai) × fps).**
3. **Frame ke-i (i mulai dari 0) berkoresponden dengan t global = mulai + i/fps.** Mesin gaya dipanggil lewat `window.seek(t global)` untuk setiap frame, sehingga potongan chunk identik dengan potongan yang sama pada render penuh — tidak ada pergeseran fase animasi di sambungan.
4. fps mengikuti fps produksi (master Fase 2: 30).

### 2.3 Audio chunk

1. Skor audio penuh (`SFX.render(scoreSound, ...)`) dirender **sekali untuk seluruh timeline**, lalu **diiris per chunk** pada jendela [mulai, sampai) yang sama dengan jendela frame-nya.
2. Alasannya: audio yang dirender per potongan terpisah dapat berbeda fase/ekor efek di batas potongan; satu render penuh yang diiris menjamin sambungan audio kontinu antar-chunk.
3. Irisan audio chunk adalah berkas audio chunk itu sendiri; pencampuran narasi/musik/SFX akhir mengikuti irisan yang sama (narasi per segmen sudah berupa berkas per segmen dari prosedur VO, dipetakan ke timeline global).

### 2.4 Kompatibilitas mundur

**Tanpa `--mulai`/`--sampai`, perilaku render.py persis seperti sebelumnya** (render penuh satu jalan). Mode chunk adalah tambahan opt-in; tidak ada perubahan perilaku bawaan.

### 2.5 Opsi skala render `--skala`

**SUDAH DIBANGUN DAN TERBUKTI** (babak bukti kedua, 10 Desember 2026; catatan: `bukti-1080p/CATATAN-BUKTI-1080P.md`).

1. `render.py` menerima `--skala F` (bawaan 1.0). Bila F ≠ 1.0, filter `scale=w×F:h×F:flags=lanczos` ditambahkan ke rantai ffmpeg (dimensi dipaksa genap); pada mode panggung, skala diterapkan sesudah filter panggung.
2. Inilah implementasi **Jalan A** SPESIFIKASI-FORMAT-PANJANG.md §1.1: `--skala 1.5` pada gaya kanvas 1280×720 menghasilkan master 1920×1080.
3. Bukti: chunk [0, 20,8) gaya 02 pada `--skala 1.5` → 1920×1080, 624 frame, 30 fps, 20,800 dtk; frame t=5 dan t=15 diperiksa visual (teks tajam, tidak pecah, komposisi identik dengan acuan 720p; SSIM 0,977 terhadap acuan yang diturunkan skala). Regresi: render tanpa `--skala` tetap tepat 1280×720.
4. Biaya terukur: 339,91 dtk per chunk 20,8 dtk (±1,9× dari 720p) — lihat §6.

## 3. Skrip Gabung `gabung.py`

**SUDAH DIBANGUN DAN TERBUKTI** (babak bukti pertama; pengukuran ulang babak kedua: 16,5 dtk untuk menggabung 3 chunk / 62,4 dtk, verifikasi frame dan durasi lulus).

Tugas: menyambung chunk-chunk MP4 menjadi satu berkas video akhir.

| Aspek | Aturan |
|---|---|
| Urutan | Mengikuti manifes render (§5), bukan nama berkas semata |
| Video | Boleh **stream-copy** bila parameter semua chunk identik (resolusi, fps, codec, profil) — gabung.py memverifikasi keseragaman parameter sebelum memilih stream-copy; bila tidak identik, gagal dan laporkan, jangan diam-diam re-encode video |
| Audio | **WAJIB re-encode ke AAC** — tidak ada pengecualian stream-copy untuk audio |
| Verifikasi hasil | gabung.py memverifikasi **total frame** dan **durasi hasil** terhadap jumlah seluruh chunk; selisih apa pun = gagal, berkas hasil tidak dinyatakan selesai |

### 3.1 Alasan audio wajib re-encode

**SUDAH TERBUKTI (pelajaran render Kaggle Wealthnest):** penggabungan chunk dengan stream-copy audio menimbulkan **drift priming AAC** — offset kecil di setiap sambungan yang menumpuk sepanjang video. Re-encode audio saat penggabungan menghilangkan drift itu. Aturan ini berlaku sama untuk render lokal maupun chunk dari Kaggle.

## 4. Desain Paralel dan Pemulihan

### 4.1 Di mana chunk dirender

**BARU DESAIN**, dibatasi fakta VM yang **TERBUKTI**.

| Jalur | Cara | Kapan |
|---|---|---|
| Lokal berurutan/antre | Chunk dirender satu per satu (atau antre terbatas) di VM | Bawaan. RAM bebas sering ±1 GB dan CPU 1,5 bersama membuat paralel lokal agresif tidak aman |
| Pekerja Kaggle per chunk | Chunk disebar ke kernel Kaggle, satu chunk (atau kelompok chunk) per kernel | Opsi untuk video panjang atau tenggat ketat |

Catatan Kaggle (**SUDAH TERBUKTI**, Wealthnest): output Kaggle **visual-identik, bukan bit-identik** dengan render lokal. Konsekuensinya: mencampur chunk lokal dan chunk Kaggle dalam satu video diperbolehkan hanya bila lulus gerbang kesinambungan warna/font antar-chunk (QC-FORMAT-PANJANG.md), dan asal-usul setiap chunk dicatat di manifes.

Catatan Kaggle jalur HTML Vexy (**NEGATIF FINAL**, ditutup babak penutupan Fase 2, 10 Desember 2026): percobaan menjalankan harness ini di kernel Kaggle tertahan di platform — dataset tidak terbaca (403 pada status), notebook besar ditolak (400), dan 5 kernel pembawa+render berstatus QUEUED ±75 menit tanpa eksekusi. Pada pemeriksaan panen terakhir (10 Des 2026, 11:46 WIB) kelima kernel **masih QUEUED dan tidak pernah tereksekusi**; polling dihentikan dan kelima kernel dihapus untuk membebaskan slot sesi. Putusan akhir: opsi Kaggle untuk jalur HTML **ditutup pada kondisi platform sekarang**; harness-nya sendiri tidak pernah terbukti gagal (Chromium/Playwright di kernel tidak pernah sempat berjalan). Perencanaan produksi memakai jalur lokal berurutan/antre sebagai satu-satunya jalur terukur. Rincian: §6.1, `bukti-kaggle/CATATAN-BUKTI-KAGGLE.md`, dan `bukti-kaggle/CATATAN-PANEN-KAGGLE.md`.

**Render lokal adalah bawaan** (SUDAH TERBUKTI sebagai kebijakan Wealthnest, diteruskan ke Vexy). Kaggle adalah akselerasi opt-in per produksi, bukan bawaan.

### 4.2 Pemulihan chunk gagal

1. **Chunk adalah unit ulang terkecil.** Chunk yang gagal (crash, frame rusak, tidak lulus QC per chunk) dirender ulang **sendirian**; chunk lain tidak disentuh.
2. Render ulang memakai parameter yang tercatat di manifes render (§5): gaya, rentang [mulai, sampai), fps, mode skala, asal pekerja. Render ulang dengan parameter yang ditebak DILARANG.
3. Setelah render ulang, chunk pengganti melewati QC per chunk dan verifikasi gabung diulang oleh gabung.py (total frame + durasi).

## 5. Manifes Render

**BARU DESAIN.** Satu berkas JSON per produksi, dibuat sebelum render pertama dan diperbarui pada setiap render ulang.

Isi wajib:

| Bidang | Isi |
|---|---|
| `gaya` | Nama/ID gaya + jalan skala (1,5× atau kanvas asli 1080p) |
| `hash_gaya` | Hash berkas gaya (`source.html`, `style.json`) saat render |
| `fps` | 30 |
| `resolusi` | 1920×1080 |
| `chunk[]` | Per chunk: `mulai`, `sampai`, jumlah frame yang diharapkan, berkas hasil, asal pekerja (lokal/Kaggle), status (menunggu/render/lulus/gagal/di-render-ulang) |
| `audio_skor` | Berkas render offline skor penuh yang menjadi sumber irisan audio |
| `gabung` | Hasil verifikasi gabung.py: total frame terukur, durasi terukur, lulus/gagal |

Manifes adalah satu-satunya sumber kebenaran untuk "chunk ini dirender dengan parameter apa". Bila manifes dan berkas di disk berbeda, yang salah adalah prosesnya, bukan manifesnya — berhenti dan selidiki.

## 6. Model Biaya/Waktu: Tabel Pengukuran

**Aturan tetap: jangan diisi dari perkiraan.** Tabel di bawah ini pertama kali sengaja dikosongkan untuk pilot. Pada **babak bukti kedua Fase 2 (10 Desember 2026)** sebagian sel diisi dari pengukuran bukti nyata — setiap angka bertanda sumbernya: **LOKAL TERUKUR** (render/ukur di VM ini), **KAGGLE** (terukur di Kaggle), atau **SKALA PERKIRAAN** (turunan aritmetik dari angka terukur, bukan pengukuran). Sel yang memang hanya bisa diukur pilot utuh tetap ditandai menunggu pilot. Mengarang angka di tabel ini adalah cacat dokumen.

### 6.1 Laju render per gaya

| Gaya | Jalan skala | Detik render per detik video (lokal) | Detik render per detik video (Kaggle) | Catatan |
|---|---|---|---|---|
| 02 Chalk Talk (salinan panjang 62,4 dtk) | Kanvas asli 1280×720 (tanpa skala) | **±8,7** — LOKAL TERUKUR: ±180 dtk per chunk 20,8 dtk (babak bukti pertama) | Tidak terukur — lihat catatan Kaggle di bawah tabel | Laju tangkapan Playwright; encode 720p |
| 02 Chalk Talk (salinan panjang) | A — skala render 1,5× ke 1920×1080 | **16,34** — LOKAL TERUKUR: 339,91 dtk per chunk 20,8 dtk (bukti-1080p) | Tidak terukur | ±1,9× lebih lambat dari 720p; selisihnya di encode libx264 pada piksel 2,25×, tangkapan tidak berubah |
| 02 Chalk Talk (salinan porting 1080p) | B — kanvas asli 1920×1080 | **18,15** — LOKAL TERUKUR: 272,20 dtk per chunk 15,0 dtk (bukti-jalan-b) | Tidak terukur | ±11% lebih lambat dari Jalan A; yang melambat adalah tangkapan bitmap 2,25× dan pembakaran papan per-piksel, bukan encode |
| 05 Data Story komposisi uji utuh 335,6 dtk | Kanvas asli 1920×1080 (HyperFrames) | **4,6–4,7** — LOKAL TERUKUR render final penutupan Fase 2 (Bab 2: 359,6 dtk/76,2 dtk video; Bab 3: 417,7/90,1; Bab 4: 434,4/95,2). Bab 1 915,4 dtk/74,1 dtk tidak dipakai sebagai laju: CPU VM berbagi dengan dua produksi Wealthnest bersamaan | Tidak terukur | Render sementara malam yang sama: 4,6–5,3 dtk/dtk. Overhead tahap audio HyperFrames ±42 dtk per irisan (memproses seluruh audio.wav tiap irisan) |
| _(gaya pilot)_ | | _(isi pilot)_ | _(isi pilot)_ | |

**Catatan Kaggle (NEGATIF FINAL, ditutup 10 Desember 2026):** bukti render paralel Kaggle untuk jalur HTML **gagal di tahap eksekusi platform, bukan di harness**. Tiga pendekatan dicoba: (1) pola dataset+kernel Wealthnest — unggahan dataset dilaporkan "successful" tetapi dataset tidak pernah muncul dan status menjawab `403 Forbidden GetDatasetStatus`; (2) muatan disemat base64 di notebook — ditolak `400 Bad Request SaveKernel` pada 9,52 MB dan 1,74 MB, kontrol 0,63 MB lolos (ada batas ukuran notebook di antaranya); (3) muatan dibagi 2 kernel pembawa + `kernel_sources` — 5 kernel ter-push (sempat terbukti batas `Maximum batch CPU session count of 5`), tetapi **kelimanya berstatus QUEUED ±75 menit tanpa pernah dieksekusi** (acuan Wealthnest: antre ±20 detik). Pemeriksaan panen penutupan (10 Des 2026, 11:46 WIB): kelima kernel **tetap QUEUED, waktu eksekusi nol**; polling dihentikan dan kelima kernel dihapus (terkonfirmasi bersih di daftar kernel akun). Putusan akhir: **opsi Kaggle jalur HTML DITUTUP pada kondisi platform sekarang** — bukan tertolak karena harness (Chromium/Playwright di kernel tidak pernah sempat berjalan), melainkan karena antrean batch tidak pernah mengeksekusi. Tidak ada angka Kaggle yang sah untuk diisi, sekarang maupun pada penutupan ini. Kronologi: `bukti-kaggle/CATATAN-BUKTI-KAGGLE.md` dan `bukti-kaggle/CATATAN-PANEN-KAGGLE.md`.

### 6.2 Waktu per chunk dan gabung

| Ukuran chunk (detik) | Waktu render per chunk (lokal) | Waktu render per chunk (Kaggle) | Overhead gabung.py (seluruh video) |
|---|---|---|---|
| 20,8 (720p, gaya 02) | **±180 dtk** — LOKAL TERUKUR | Tidak terukur (lihat catatan Kaggle §6.1) | — |
| 20,8 (1080p skala 1,5×, gaya 02) | **339,91 dtk** — LOKAL TERUKUR | Tidak terukur | — |
| 62,4 utuh (3 chunk 720p) | ±540 dtk berurutan — SKALA PERKIRAAN dari 3 × ±180 | Tidak terukur | **16,5 dtk** — LOKAL TERUKUR (gabung ulang 3 chunk babak pertama, verifikasi frame/durasi lulus) |
| 335,6 utuh (4 irisan bab 1080p gaya 05) | **2.127 dtk** berurutan — LOKAL TERUKUR render final penutupan (915,4 + 359,6 + 417,7 + 434,4; Bab 1 melambat oleh CPU berbagi) | Tidak terukur | Gabung 4 irisan: frame 10.068 = 10.068 persis, durasi 335,632 vs 335,600 dtk (gabung.py) |

### 6.3 Total jam produksi per tahap (satu video pilot)

| Tahap | Waktu terukur | Catatan |
|---|---|---|
| Naskah | _(isi pilot)_ | Belum ada pengukuran |
| VO (semua segmen, termasuk pengulangan) | **451,5 dtk untuk 3 segmen boneka (76,4 dtk narasi)** — LOKAL TERUKUR (bukti-vo) | Per segmen 302,2 / 87,6 / 61,7 dtk; penggerak biaya adalah jumlah kandidat yang masuk verifikasi dua lapis, bukan panjang segmen. Rincian: PROSEDUR-VO-FORMAT-PANJANG.md §10 |
| VO video uji utuh (parsial, penutupan Fase 2) | **451,2 dtk untuk 7 segmen yang sempat digenerasi** (batch 89,8 + saring 202,3 + verifikasi 159,1) — LOKAL TERUKUR (bukti-uji-utuh) | Hanya 4 dari 12 segmen lulus penuh sebelum penyedia mengembalikan HTTP 429 berulang; pekerjaan VO video uji **terhenti oleh batas kuota penyedia**, bukan oleh gerbang. Rincian: PROSEDUR-VO-FORMAT-PANJANG.md §10.2 dan `bukti-uji-utuh/LAPORAN-VO-UJI.md` |
| Render (semua chunk) | Per chunk terukur di §6.2; total video pilot _(isi pilot)_ | Video uji utuh 335,6 dtk gaya 05 terender penuh 4 irisan bab: 2.127 dtk total berurutan LOKAL TERUKUR (Bab 1 melambat CPU berbagi; laju bersih Bab 2–4: 4,6–4,7 dtk render per dtk video) |
| Gabung | **16,5 dtk** untuk video 62,4 dtk / 3 chunk — LOKAL TERUKUR | Lihat §6.2 |
| QC | QC G1–G16 video uji utuh dijalankan penuh pada berkas final penutupan Fase 2 (sapu frame G1/G2, korelasi offset G4, freezedetect G11, ukur audio G5/G14) — LOKAL TERUKUR keberadaannya, jam dinding tidak dicatat terpisah | G3 paham bisu dan timbre menunggu vonis Adryan |
| **Total** | _(isi pilot)_ | |

## 7. Posisi Dua Mesin Lain

Dicatat agar tidak dibangun ulang dan tidak tertukar perannya.

### 7.1 Huashu (huashu-art-motion)

- Peran: **arsitektur acuan per shot** untuk jalur HTML — produksi per shot dengan tabel shot + lint.
- Friksi nyata (**SUDAH TERBUKTI**): perkakas dan laporan gerbang huashu berbahasa Mandarin. Untuk Vexy, laporan gerbang huashu wajib dibungkus **lapisan laporan Bahasa Indonesia** sebelum masuk berkas produksi; putusan gerbang tidak boleh bergantung pada laporan yang tidak dibaca peninjau. **Lapisan itu sekarang SUDAH DIBANGUN** (babak bukti kedua Fase 2): `LAPORAN-HUASHU-ID.md` di folder fase2 — templat catatan pengiriman siap salin-isi per gerbang (storyboard_lint, clip_lint, qa.py, deliver.py), bagian khusus stempel kuning dengan 4 alasan kuning nyata dokumenter data, glosarium 105 entri Mandarin→Indonesia dari keluaran nyata uji huashu, dan satu contoh terisi penuh.
- Friksi nyata lain (**SUDAH TERBUKTI**): gerbang film huashu bisa berstatus kuning untuk tata letak grafik — status kuning bukan lulus; penanganannya diputuskan peninjau, bukan diabaikan.
- Pelajaran proses (**SUDAH TERBUKTI**): dalam produksi nyata, langkah peninjau independen pada alur huashu wajib benar-benar dijalankan, bukan dianggap sudah tercakup oleh lint otomatis.

### 7.2 Remotion

- Peran: **cadangan presisi data** — segmen grafik padat angka (deret data, perbandingan, tabel bergerak) yang menuntut ketepatan nilai dan posisi yang menjadi kekuatan Remotion sebagai tulang punggung.
- Segmen Remotion masuk timeline yang sama: keluaran segmennya diperlakukan setara chunk (parameter identik 1920×1080 30 fps, audio mengikuti irisan timeline global) dan tunduk pada QC yang sama, termasuk gerbang kesinambungan antar-chunk.
- Tidak ada pembangunan ulang Remotion maupun huashu dalam Fase 2; keduanya dipakai sebagaimana adanya.

## 8. Keputusan Migrasi Mesin Render — HyperFrames (10 Desember 2026)

**KEPUTUSAN ADRYAN, SUDAH DIEKSEKUSI.** Mesin render Project Vexy
berpindah dari harness studio (`render.py`) ke **HyperFrames 0.10.29**
lewat pipa baru `studio/hf/` (`bangun.py` + `audio.py` + `render.py`).
Seluruh isi repo Vexy-Skills wajib berjalan di pipa baru **tanpa
pengecualian** — dan terbukti berjalan (lihat bukti di bawah). Bagian
§1–§7 dokumen ini adalah arsitektur era harness; yang tetap berlaku
dari sana adalah kontrak chunk (§2 semantik irisan, kini dipenuhi
fasilitas resmi `hyperframes render --start/--end`), aturan gabung
(§3, `gabung.py` tetap hidup), dan disiplin manifes (§5).

### 8.1 Bukti per keluarga

Uji A/B dan uji per keluarga (`uji-hyperframes/LAPORAN.md` +
`LAPORAN-KELUARGA.md`), pekerjaan identik di VM yang sama:

| Keluarga | Wakil | Waktu HF vs harness | Hasil |
|---|---|---|---|
| K1 canvas 16:9 | 02 (chunk 20,8 dtk) | 94–95 dtk vs 187 dtk (±2×) | deterministik 624/624 frame; SSIM 0,9752 |
| K1 canvas 16:9 | 05 Data Story | 54–56 dtk vs 78,2 dtk (1,44×) | deterministik 624/624 |
| K2 vertikal (panggung) | 28 ke 1920×1080 | 53,6 dtk vs 60,5 dtk (1,13×) | padanan mode panggung bersih |
| K3 three.js WebGL | 15 Glass Icons | 70,5 dtk vs 90,9 dtk (1,29×) | WebGL/SwiftShader berjalan utuh |
| K4 komposit media | 06 Warm Canvas | 48,9 dtk vs 36,7 dtk (0,75×) | satu-satunya keluarga di mana harness lebih cepat |

Uji asap pipa produksi atas **ke-62 gaya tanpa kecuali**
(`studio/hf/TABEL-UJI-ASAP-62.md`): **62/62 BERJALAN** — K1 6/6,
K2 29/29, K3 14/14, K4 13/13; total waktu render asap terukur
8.813,7 dtk di bawah beban empat worker paralel (angka bukti
berjalan, bukan tolok ukur kecepatan). Porting terotomatisasi:
kode adegan diekstrak byte-per-byte + blok kabel hf-seek ±23 baris
per gaya; dua perbaikan lapisan porting yang ditemukan selama
migrasi adalah intersepsi request pada pra-render audio (halaman
asli tidak lagi bergantung CDN) dan penggantian nama fungsi kabel
menjadi `hfRenderAt` (tabrakan nama dengan fungsi adegan gaya 07).

Jalur footage K4 **dibuktikan, bukan diasumsikan**: klip uji sebagai
A-roll pada trek video + canvas mode OVERLAY (gaya 06) menghasilkan
dua render dengan **300/300 frame identik (framemd5)**, bahkan MD5
berkas sama persis — berjalan deterministik.

### 8.2 Status harness lama

- `render.py` **DIPENSIUNKAN** sebagai mesin render (penanda besar
  di `studio/harness/README.md`); berkas dipertahankan sebagai arsip,
  tidak dihapus.
- `gabung.py` **tetap hidup**: penyambung + verifikator chunk pipa
  HyperFrames, dipanggil lewat `studio/hf/render.py gabung`; aturan
  §3 (audio wajib re-encode AAC, verifikasi total frame + durasi)
  tetap berlaku penuh.
- `vendor/` (three.js r128 + font Google lokal) tetap dipakai
  pembangun komposisi hf.
- Konsekuensi lintas mesin yang tercatat sejak uji A/B: keluaran
  HyperFrames dan harness **tidak bit-identik** (beda tekstur grain
  level piksel antar build Chromium), jadi chunk dari dua mesin tidak
  dicampur dalam satu film; di dalam pipa HyperFrames sendiri
  determinisme run-ke-run penuh.

### 8.3 Aset pratinjau

Hasil render ke-62 gaya menjadi aset pratinjau repo
(`previews/gaya-NN.mp4` + `previews/gaya-NN.jpg`, 124 berkas,
106 MB, dari keluaran uji asap §8.1) dan `REGISTRI-GAYA.md`
menautkannya per gaya sebagai galeri. Berkas biner diterbitkan lewat
jalur git sungguhan (relai deb-arya), bukan push-files yang terbukti
mengorupsi biner.

