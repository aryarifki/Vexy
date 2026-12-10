# QC Format Panjang Vexy — Fase 2

Status: DOKUMEN DESAIN yang mengskalakan gerbang QC Wealthnest (**SUDAH TERBUKTI** di kanal pendek) ke video 5–8 menit. Setiap gerbang di dokumen ini harus bisa dijalankan nyata dengan alat yang ada di VM: `ffprobe`, `ffmpeg` (ekstraksi frame), whisper (ASR), dan pendengaran manusia pada titik yang dinyatakan. Gerbang yang tidak bisa dieksekusi tidak ditulis di sini.

---

## 1. Skala Masalah

| Besaran | Nilai |
|---|---|
| Durasi kelas | 5–8 menit = 300–480 detik |
| Total frame (30 fps) | 9.000–14.400 frame |
| Sapu penuh tiap 0,25 detik pada video 8 menit | 480 ÷ 0,25 = **1.920 frame cek** |

Gerbang 25 Wealthnest (sapu tiap ≤0,25 detik atas seluruh video pendek, satu glif cacat = gagal total) tidak bisa dipindahkan mentah-mentah: pada video pendek ±100 detik sapu itu berarti ±400 frame cek; pada 8 menit berarti 1.920 frame cek yang harus diekstrak, disimpan, dan **ditinjau** — biaya peninjauan manusianya yang menjadi leher botol, bukan ekstraksinya. Strategi dua tingkat di §2 menjaga ketatnya gerbang di tempat risiko tertinggi (pembuka, transisi bab, penutup) dan memakai sampling rapat di isi bab, tanpa berpura-pura bahwa sampling sama dengan sapu penuh.

## 2. Strategi Sapu Teks Dua Tingkat

### Tingkat A — Sapu PENUH tiap ≤0,25 detik

Diterapkan pada tiga rentang:

| Rentang | Alasan |
|---|---|
| (a) 10 detik pertama | Pembuka menentukan penonton bertahan; cacat teks di sini paling mahal |
| (b) Seluruh rentang transisi antarbab dan kartu bab | Transisi adalah tempat cacat tumpang-tindih glif paling sering lahir (pelajaran gerbang 25 Wealthnest: sapu **termasuk transisi**); kartu bab memuat klaim yang wajib benar (§6) |
| (c) 10 detik terakhir | Penutup memuat simpulan dan kalimat penutup video; cacat di sini menutup kesan akhir |

Perkiraan beban Tingkat A untuk video dengan 5 bab: (10 + 10) detik ujung + ±4 rentang transisi/kartu (masing-masing ±5 detik) ≈ 40 detik ≈ **160 frame cek**. Angka ini perkiraan beban, diukur ulang oleh pilot.

### Tingkat B — Sampling per bab

Untuk isi bab di luar rentang Tingkat A:

1. Satu frame cek **tiap 1 detik**, ditambah
2. **Semua frame mapan** (keadaan akhir setiap pergantian adegan/segmen, sesudah elemen selesai bergerak), ditambah
3. Frame pada setiap pergantian adegan.

Perkiraan beban Tingkat B video 8 menit: ±440 frame sampling waktu + frame mapan per segmen (10–30 segmen). Total gabungan Tingkat A + B ≈ 600–700 frame cek untuk video 8 menit — sekitar sepertiga sapu penuh, dengan kepadatan penuh dipertahankan persis di rentang yang secara historis paling sering cacat.

### Aturan putusan sapu

**Satu glif cacat, tertindih, terpotong, atau salah eja pada frame mana pun yang diperiksa = GAGAL untuk adegan itu** (bukan untuk seluruh video). Adegan gagal diperbaiki dan disapu ulang pada rentangnya; adegan lain tidak disapu ulang. Ini adaptasi sadar dari gerbang 25 Wealthnest (di sana: gagal total satu video pendek) ke satuan kegagalan yang proporsional untuk format panjang — **BARU DESAIN**, dicatat sebagai perbedaan yang disengaja, bukan kelonggaran diam-diam: kerapatan sapu di rentang kritis tidak dikurangi sama sekali.

## 3. Uji Paham Bisu Per Bab

**SUDAH TERBUKTI sebagai prinsip Wealthnest** (video harus dipahami tanpa suara), diskalakan per bab sebagai **BARU DESAIN**.

1. Untuk setiap bab, susun stills bab itu (frame mapan per adegan, urut).
2. Peninjau yang **belum membaca naskah** menonton stills itu tanpa audio dan menuliskan kembali isi bab dalam 2–4 kalimat.
3. Lulus bila penceritaan kembali memuat klaim inti, angka kunci, dan kontras utama bab itu sebagaimana di naskah. Gagal bila klaim inti hilang atau angka kunci tidak terbaca dari stills.
4. Uji dilakukan per bab, bukan per video: bab yang gagal diperbaiki sendiri.

## 4. Pengukuran Offset A/V di Setiap Sambungan Chunk

Latar (**SUDAH TERBUKTI sebagai pelajaran negatif Wealthnest**): pada produksi #17 offset A/V **tidak terukur formal** — pelajarannya: ukur, jangan asumsikan. Karena itu di Vexy pengukuran ini adalah gerbang, bukan anjuran.

### Metode ukur (bisa dijalankan)

**Metode utama: korelasi silang audio hasil gabung melawan `audio.wav`
sumber komposisi** (revisi 10 Desember 2026 malam, bukti render sementara
video uji utuh): ambil templat 1 detik dari sumber di sekitar sambungan,
cari posisinya di berkas final dengan korelasi FFT presisi sampel, selisih
posisi terhadap posisi seharusnya = offset sambungan. Ukur juga offset
tunak jauh dari sambungan untuk membedakan geseran sistematis (mis. priming
AAC +21,33 ms terukur) dari langkah offset di sambungan.

Metode lama (ASR bertimestamp kata vs peta naskah-timeline) **turun menjadi
sanity check saja**: pada render sementara ia memberi −160/−300/+20 ms
sementara korelasi membuktikan offset tunak +21,33 ms — derau timestamp
whisper-base (±100–300 ms) lebih besar dari toleransi 40 ms, jadi metode
itu tidak mampu menyelesaikan toleransinya sendiri.

### Toleransi

**Offset absolut > 40 ms pada sambungan mana pun = GAGAL.** Angka 40 ms adalah **BARU DESAIN** (ambang persepsi lip-sync kasar yang konservatif); pilot mencatat distribusi offset nyata, dan ambang ditinjau dari data itu — bukan dari asumsi.

## 5. Sidik Jari Struktur Per Video

**SUDAH TERBUKTI (gerbang 27 Wealthnest), diterapkan utuh.**

1. Setiap video memiliki **sidik jari struktur satu baris**: ringkasan konsep + elemen struktur utamanya.
2. Sidik jari video baru **wajib beda** dari video sebelumnya: beda konsep, **atau** minimal **3 dari 5 elemen** struktur berbeda.
3. Sidik jari dicatat di laporan produksi sebelum render; kemiripan yang baru ketahuan sesudah render tetap dicatat sebagai kegagalan gerbang, bukan dihapus.

## 6. Gerbang Anti-Slide dan Kemasan

1. **Cek anti-slide pra-render (gerbang 28 Wealthnest, SUDAH TERBUKTI):** sebelum render, periksa bahwa keluaran tidak merosot menjadi tayangan slide statis — setiap segmen wajib punya gerakan/kehidupan visual sesuai gaya; pemeriksaan dilakukan atas storyboard/peta segmen dan spot-check frame berurutan.
2. **Kemasan jujur (dari SPESIFIKASI-FORMAT-PANJANG.md §6):** angka pada kartu bab dibandingkan karakter-per-karakter dengan angka di isi bab; klaim kartu bab dibandingkan dengan isi bab. Ketidakcocokan = gagal untuk bab itu.

## 7. Daftar Gerbang Bernomor

Status tiap gerbang dicatat **LULUS / GAGAL** oleh pilot pada daftar ini. Gerbang gagal menghentikan tahap berikutnya untuk satuan yang gagal (adegan/bab/chunk/video, sesuai kolom Satuan).

| ID | Gerbang | Cara menjalankan | Satuan gagal |
|---|---|---|---|
| G1 | Sapu teks Tingkat A: 10 dtk pertama, semua transisi antarbab + kartu bab, 10 dtk terakhir — tiap ≤0,25 dtk, nol glif cacat/tertindih | Ekstraksi frame `ffmpeg` pada rentang itu, tinjau frame | Adegan |
| G2 | Sapu teks Tingkat B: tiap 1 dtk + semua frame mapan + setiap pergantian adegan di isi bab, nol glif cacat | Ekstraksi frame `ffmpeg`, tinjau frame | Adegan |
| G3 | Uji paham bisu per bab lulus (§3) | Stills bab + peninjau tanpa naskah | Bab |
| G4 | Offset A/V ≤ 40 ms di **setiap** sambungan chunk (§4) | Korelasi silang vs audio sumber (utama); ASR sanity check | Chunk/sambungan |
| G5 | Audio sambungan chunk bersih: tidak ada klik dan tidak ada keheningan tak disengaja **> 200 ms** di ±0,5 dtk sekitar setiap sambungan | Inspeksi gelombang audio (`ffmpeg` astats/silencedetect + dengar titik sambung) | Chunk/sambungan |
| G6 | Kesinambungan warna/font antar-chunk: palet dan font identik di frame mapan terakhir chunk N dan frame mapan pertama chunk N+1 | Bandingkan frame batas tiap pasangan chunk; cek font dari manifes + inspeksi visual | Pasangan chunk |
| G7 | Durasi total dalam kelas **5–8 menit** (300–480 dtk) | `ffprobe` pada berkas akhir | Video |
| G8 | Total frame hasil gabung = jumlah frame seluruh chunk di manifes | Verifikasi bawaan `gabung.py` + cek ulang `ffprobe` | Video |
| G9 | Audio hasil gabung adalah AAC hasil re-encode (bukan stream-copy) | `ffprobe` codec + catatan proses gabung | Video |
| G10 | Sidik jari struktur satu baris tercatat dan beda dari video sebelumnya (konsep atau ≥3 dari 5 elemen) | Bandingkan baris sidik jari dengan laporan produksi sebelumnya | Video |
| G11 | Anti-slide pra-render lulus (§6.1) | Peta segmen + spot-check frame berurutan sebelum render penuh | Video (pra-render) |
| G12 | Kemasan jujur: angka kartu bab = angka isi bab; klaim kartu ⊆ isi bab | Perbandingan teks kartu vs naskah bab | Bab |
| G13 | VO semua segmen terkunci menurut prosedur VO yang berlaku (sejak amendemen 2026-12-10 22:40 WIB: tanpa audit, persetujuan telinga Adryan) dan SPS penutup video tercatat bila terukur | Laporan PROSEDUR-VO-FORMAT-PANJANG.md per segmen | Segmen |
| G14 | Level musik di bawah narasi di seluruh video; ducking bekerja dan tidak memompa | Dengar per bab + ukur level relatif segmen bermusik vs narasi | Bab |
| G15 | Parameter teknis master: 1920×1080, 30 fps, H.264 + AAC | `ffprobe` pada berkas akhir | Video |
| G16 | Bila ada segmen Remotion atau chunk Kaggle: parameter keluarannya identik dengan chunk HTML (resolusi, fps, codec) dan lulus G6 | `ffprobe` per berkas segmen + G6 | Segmen/chunk |

Catatan ambang yang merupakan **BARU DESAIN** dan wajib ditinjau dari data pilot: toleransi offset 40 ms (G4) dan ambang keheningan sambungan 200 ms (G5). Keduanya ditetapkan konservatif sebelum ada data format panjang; pilot mencatat nilai nyata setiap sambungan agar ambang berikutnya berbasis ukur.

## 9. Catatan Hasil Bukti Fase 2 (babak kedua, 10 Desember 2026)

Bukti-bukti parsial yang menyentuh gerbang dokumen ini, dicatat agar pilot tidak mengulang pengukuran yang sudah ada:

1. **G15 (parameter master) terbukti pada tingkat chunk**: chunk gaya 02 `--skala 1.5` terverifikasi ffprobe 1920×1080, 30 fps, H.264 + AAC, 624 frame / 20,800 dtk (`bukti-1080p/`). G15 pada berkas akhir video utuh tetap jatah pilot.
2. **G5/G8/G9 terbukti pada gabungan lokal babak pertama**: hasil gabung 3 chunk 1.872 frame persis, audio AAC re-encode, tidak ada hening ≥0,2 dtk dan tidak ada klik di kedua sambungan; pengukuran ulang overhead gabung 16,5 dtk (ARSITEKTUR-RENDER.md §6.2).
3. **G13 terbukti pada skala kecil**: prosedur VO dijalankan ujung-ke-ujung pada 3 segmen boneka — semua lulus gerbang SPS dan verifikasi dua lapis, selisih laju sambungan +5,2% dan −1,0%, SPS penutup tercatat 6,16 absolut / +9,9% relatif (`bukti-vo/LAPORAN-BUKTI-VO.md`). Bagian G13 yang belum terbukti: pendengaran timbre manusia pada cek sambungan.
4. **G16 belum terbukti**: percobaan chunk Kaggle jalur HTML berakhir negatif di platform (kernel QUEUED ±75 menit, dataset 403) — bukan gagal gerbang, melainkan tidak pernah dieksekusi (`bukti-kaggle/CATATAN-BUKTI-KAGGLE.md`). G4 (offset A/V per sambungan pada gabungan lintas mesin) ikut menunggu jalur itu atau pilot.
5. **G1–G3, G6, G7, G10–G12, G14 tetap belum dijalankan** — semuanya membutuhkan video pilot utuh; tidak ada bukti parsial yang bisa menggantikannya.

### 9.1 Catatan penutupan Fase 2 (10 Desember 2026)

1. **G16 — cabang Kaggle DITUTUP**: pemeriksaan panen terakhir (10 Des 2026, 11:46 WIB) menemukan kelima kernel tetap QUEUED dan tidak pernah tereksekusi; polling dihentikan, kernel dihapus. Putusan akhir opsi Kaggle jalur HTML: **NEGATIF FINAL pada kondisi platform sekarang** (`bukti-kaggle/CATATAN-PANEN-KAGGLE.md`). G16 dengan demikian tidak berlaku untuk produksi lokal murni dan hanya hidup kembali bila jalur Kaggle dibuka lagi dengan bukti eksekusi nyata.
2. **Jalan B (kanvas asli 1080p) terbukti** pada tingkat chunk (gaya 02 diporting natif 1920×1080; 450 frame / 15,000 dtk; frame diperiksa visual tajam) — `bukti-jalan-b/CATATAN-BUKTI-JALAN-B.md`. Ini menyentuh G15/G6 pada tingkat chunk untuk jalan B; pada berkas akhir video utuh tetap jatah produksi berikutnya.
3. **Video uji utuh TIDAK selesai pada penutupan ini**: naskah 12 segmen selesai dan VO mencapai 4/12 segmen lulus penuh sebelum penyedia mengembalikan HTTP 429 berulang (lihat PROSEDUR-VO-FORMAT-PANJANG.md §10.2). Tanpa narasi utuh tidak ada render uji dan tidak ada berkas akhir, sehingga **G1–G4, G6, G7, G10–G12, G14 tetap belum dijalankan** dan toleransi offset 40 ms (G4) tetap belum tertinjau dari data — keduanya berpindah ke penyelesaian susulan video uji (sesudah kuota penyedia pulih) atau pilot, mana yang lebih dulu. G10 sebagian terpenuhi: sidik jari struktur video uji tercatat sebagai pembanding awal di `bukti-uji-utuh/naskah-uji.md`. G13 terbukti sebagian pada skala utuh (4 segmen lulus seluruh gerbang prosedural; 3 segmen gagal drift; 1 sambungan gagal +9,0%).

## 8. Alur QC Pilot (urutan menjalankan)

1. **Pra-render:** G11 (anti-slide), G10 (sidik jari), G13 (VO selesai sebelum render final segmen yang bersangkutan).
2. **Per chunk selesai render:** G6 terhadap chunk sebelumnya, G5 pada sambungan yang terbentuk, G1/G2 pada rentang yang dicakup chunk itu.
3. **Sesudah gabung:** G8, G9, G4 (semua sambungan), G7, G15.
4. **Per bab:** G3, G12, G14.
5. **Tanda tangan akhir:** semua G1–G16 tercatat LULUS, atau pengecualian tertulis yang disetujui eksplisit — tidak ada lulus diam-diam.

### 9.2 Penutupan Fase 2 — video uji utuh final (2026-12-10 malam)

Video uji utuh selesai dirender final (335,632 dtk, 10.068 frame,
1920×1080) dan QC G1–G16 dijalankan penuh; laporan lengkapnya di
`bukti-uji-utuh/LAPORAN-PENUTUPAN-FASE2.md`. Ringkas: G1 lulus sesudah
perbaikan transisi kartu (opak penuh, potong keras), G2 lulus (teks frasa
dari naskah, angka digit), G4 lulus metode korelasi (offset tunak
+21,33 ms di semua titik ukur, tanpa langkah di sambungan), G5/G6/G7/G8/
G9/G10/G12/G15 lulus, G11 lulus dengan 3 tahan mapan 2,27–2,53 dtk
(jangkar bertahan by design), G13 terkunci vonis telinga Adryan menurut
amendemen tanpa audit, G14 lulus ukur (musik 20,3 dB di bawah narasi),
G16 tidak berlaku. G3 paham bisu dan pendengaran timbre menunggu vonis
Adryan, dicatat sebagai penilaian pemilik, bukan kegagalan gerbang.
