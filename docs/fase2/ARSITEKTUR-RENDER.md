# Arsitektur Render Format Panjang Vexy — Fase 2

Status: DOKUMEN DESAIN. Antarmuka mode chunk pada §2 adalah kontrak yang sedang dibangun paralel oleh pekerja lain; dokumen ini mencatatnya **persis** agar semua pihak menyamakan kata-katanya. Jangan mengubah `render.py` berdasarkan dokumen ini tanpa koordinasi — dokumen ini adalah spesifikasi, bukan implementasi.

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

**BARU DESAIN — antarmuka persis, sedang dibangun paralel.**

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

## 3. Skrip Gabung `gabung.py`

**BARU DESAIN.**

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

## 6. Model Biaya/Waktu: Tabel Pengukuran Pilot

**WAJIB DIISI PILOT — jangan diisi dari perkiraan.** Tabel di bawah ini sengaja kosong. Pilot pertama mengukur dan mengisinya; angka hasil pilot menjadi dasar perencanaan produksi berikutnya. Mengarang angka di tabel ini adalah cacat dokumen.

### 6.1 Laju render per gaya

| Gaya | Jalan skala | Detik render per detik video (lokal) | Detik render per detik video (Kaggle) | Catatan |
|---|---|---|---|---|
| _(isi pilot)_ | | | | |
| _(isi pilot)_ | | | | |
| _(isi pilot)_ | | | | |

### 6.2 Waktu per chunk dan gabung

| Ukuran chunk (detik) | Waktu render per chunk (lokal) | Waktu render per chunk (Kaggle) | Overhead gabung.py (seluruh video) |
|---|---|---|---|
| _(isi pilot)_ | | | |
| _(isi pilot)_ | | | |

### 6.3 Total jam produksi per tahap (satu video pilot)

| Tahap | Waktu terukur pilot | Catatan |
|---|---|---|
| Naskah | _(isi pilot)_ | |
| VO (semua segmen, termasuk pengulangan) | _(isi pilot)_ | Bandingkan dengan perkiraan PROSEDUR-VO-FORMAT-PANJANG.md §10 |
| Render (semua chunk) | _(isi pilot)_ | |
| Gabung | _(isi pilot)_ | |
| QC | _(isi pilot)_ | Bandingkan dengan biaya sapu QC-FORMAT-PANJANG.md §2 |
| **Total** | _(isi pilot)_ | |

## 7. Posisi Dua Mesin Lain

Dicatat agar tidak dibangun ulang dan tidak tertukar perannya.

### 7.1 Huashu (huashu-art-motion)

- Peran: **arsitektur acuan per shot** untuk jalur HTML — produksi per shot dengan tabel shot + lint.
- Friksi nyata (**SUDAH TERBUKTI**): perkakas dan laporan gerbang huashu berbahasa Mandarin. Untuk Vexy, laporan gerbang huashu wajib dibungkus **lapisan laporan Bahasa Indonesia** sebelum masuk berkas produksi; putusan gerbang tidak boleh bergantung pada laporan yang tidak dibaca peninjau.
- Friksi nyata lain (**SUDAH TERBUKTI**): gerbang film huashu bisa berstatus kuning untuk tata letak grafik — status kuning bukan lulus; penanganannya diputuskan peninjau, bukan diabaikan.
- Pelajaran proses (**SUDAH TERBUKTI**): dalam produksi nyata, langkah peninjau independen pada alur huashu wajib benar-benar dijalankan, bukan dianggap sudah tercakup oleh lint otomatis.

### 7.2 Remotion

- Peran: **cadangan presisi data** — segmen grafik padat angka (deret data, perbandingan, tabel bergerak) yang menuntut ketepatan nilai dan posisi yang menjadi kekuatan Remotion sebagai tulang punggung.
- Segmen Remotion masuk timeline yang sama: keluaran segmennya diperlakukan setara chunk (parameter identik 1920×1080 30 fps, audio mengikuti irisan timeline global) dan tunduk pada QC yang sama, termasuk gerbang kesinambungan antar-chunk.
- Tidak ada pembangunan ulang Remotion maupun huashu dalam Fase 2; keduanya dipakai sebagaimana adanya.
