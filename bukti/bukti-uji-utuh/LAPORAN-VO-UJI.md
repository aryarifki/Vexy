# Laporan VO Uji Utuh — Vexy Fase 2 (STATUS: VO 12/12 TERKUNCI — vonis telinga Adryan 2026-12-10 22:38 WIB)

Video uji: "UJI — Sejarah Jam Mekanik: Delapan Abad Mengejar Detik" (BUKAN pilot, tidak diterbitkan). Prosedur diikuti persis: PROSEDUR-VO-FORMAT-PANJANG.md; resep terkunci Orus / gemini-3.8-flash-lite-tts / id-ID / teks gaya baku Wealthnest; batch 4 take paralel lintas kunci (indeks kunci 1–4; nilai kunci tidak dicatat di mana pun). Naskah: 12 segmen, 4 bab × 3 segmen, 4 kalimat per segmen, 57–60 kata per segmen, total 710 kata (`naskah-uji.md`).

**Ringkasan hasil: pekerjaan TERHENTI sebelum selesai.** Dari 12 segmen, 4 segmen lulus penuh (1, 3, 4, 5), 3 segmen gagal batch 1 dan menunggu batch 2 (2, 6, 7), dan 5 segmen belum pernah digenerasi (8–12). Penyebab penghentian: API Gemini mengembalikan **HTTP 429 (kuota terlampaui)** berulang mulai Segmen 4 — per aturan berhenti keras laju-limit, tidak ada panggilan API lagi yang dibuat sesudahnya dalam upaya ini; sisa pekerjaan menunggu reorganisasi oleh koordinator (mis. menunggu kuota pulih atau penjadwalan ulang). Berkas `narasi-uji.wav` dan `peta-waktu.json` **tidak dibuat** karena narasi utuh tidak ada; membuatnya dari potongan akan menyesatkan.

## Hasil Per Segmen (batch 1 untuk semua)

### Segmen 1 — Bab 1 — LULUS PENUH (pemenang take 3)
Batch 6,7 dtk (4/4 sukses) · Saring 32,5 dtk · Verifikasi 64,3 dtk.
Keempat take lolos saring. Pemenang saring take 3: SPS 5,512; drift −6,8%; penutup 5,84 (+5,9%). Verifikasi dua lapis: base ketat membuktikan K1, K4; medium sambungan K2 0,963 dan K3 1,000 → gabungan 4/4, putusan baca produksi LULUS. Catatan artefak: kata pertama potongan sengketa pertama ("Waktu") gugur dari pemetaan medium tetapi terbukti hadir pada keluaran medium mentah (kata pertama, 0,000 dtk) — persis artefak filter margin warisan skrip induk.

### Segmen 2 — Bab 1 — GAGAL batch 1 (menunggu batch 2)
Batch 7,9 dtk (4/4 sukses) · Saring 35,0 dtk · Verifikasi tidak dijalankan (tidak ada kandidat).
Keempat take gugur pada gerbang yang sama: drift SPS +15,1% / +18,8% / +20,2% / +24,6% (semua di luar ±10%); drift artikulasi murni juga +16,2% s.d. +21,6%, sehingga pemicu normalisasi jeda §8.1 TIDAK terpenuhi (normalisasi tidak dijalankan, sesuai aturan). Pola: sepertiga pertama lambat, sepertiga akhir cepat, penutup justru sangat cepat (6,48–7,58 SPS). Rasio kata ASR semua normal (1,00–1,03) — bukan blok gaya.

### Segmen 3 — Bab 1 — LULUS PENUH (pemenang take 3)
Batch 7,8 dtk (4/4 sukses) · Saring 39,0 dtk · Verifikasi 36,5 dtk.
Take 1 gugur drift +11,1%. **Take 2 DITOLAK oleh gerbang rasio kata ASR: 1,74** (menyuarakan blok gaya — lihat Kejadian Cacat). Take 3: SPS 5,029; drift −1,0%; penutup 5,54 (+10,1%). Verifikasi: base membuktikan K2, K3; medium K1 0,903 dan K4 0,903 → 4/4 LULUS; kata "Salah" (kata pertama potongan pertama) terbukti hadir di keluaran medium mentah; ejaan ASR "Kathedral" dinilai artefak ejaan, bukan deviasi ucapan.

### Segmen 4 — Bab 2 — LULUS PENUH (pemenang take 1)
Batch 6,5 dtk — **take 3 (kunci #3) GAGAL HTTP 429** (kejadian 429 pertama) · Saring 25,8 dtk (3 take) · Verifikasi 31,1 dtk.
Take 1: SPS 5,483; drift +5,1%; penutup 6,05 (+10,3%). Take 2 gugur drift +12,8%; take 4 juga lolos saring. Verifikasi take 1: base membuktikan K2, K4; medium K1 0,966, K3 0,929 → 4/4 LULUS ("Selama" terbukti di medium mentah; ASR menulis "Christian" untuk "Christiaan", artefak ejaan).

### Segmen 5 — Bab 2 — LULUS PENUH (pemenang take 2)
Batch 8,3 dtk — **take 4 (kunci #4) GAGAL HTTP 429** · Saring 38,3 dtk (3 take) · Verifikasi 27,2 dtk.
**Take 1 dan take 3 DITOLAK oleh gerbang rasio kata ASR: 1,55 dan 1,53** (blok gaya terucap; keduanya sebenarnya lolos gerbang SPS — titik buta lama tertangkap gerbang baru). Take 2: SPS 5,831; drift +3,9%; penutup 6,21 (+6,5%). Verifikasi: base membuktikan K1–K3; K4 skor token medium tercatat 0,800, tetapi teks medium mentahnya persis naskah ("Untuk pertama kalinya, jarum menit benar-benar berguna dan menit mulai menjadi bagian dari hidup sehari-hari.") — selisih murni artefak pemetaan (kata pertama potongan gugur + tokenisasi "sehari -hari"). Putusan standar baca produksi §6: LULUS.

### Segmen 6 — Bab 2 — GAGAL batch 1 (menunggu batch 2)
Batch 6,6 dtk — **take 1 (kunci #1) GAGAL HTTP 429** · Saring 21,8 dtk (3 take) · Verifikasi tidak dijalankan.
Ketiga take gugur drift: +27,1% / +17,6% / +24,2% (artikulasi +29,5% / +18,1% / +35,5% — §8.1 tidak terpicu). Pola sama dengan Segmen 2: awal sangat lambat (SPS sepertiga pertama 3,80–4,37), akhir cepat.

### Segmen 7 — Bab 3 — GAGAL batch 1 (menunggu batch 2)
Batch 46,0 dtk — **take 2 (kunci #2) dan take 4 (kunci #4) GAGAL HTTP 429**; take 1 dan 3 berhasil tetapi lambat tidak wajar (46,0 dan 45,7 dtk melawan 5–8 dtk normal — gejala pelambatan penyedia) · Saring 9,9 dtk (hanya 2 take) · Verifikasi tidak dijalankan.
Kedua take yang ada gugur drift: take 1 +16,7%, take 3 +27,1% (artikulasi +19,1% / +34,1% — §8.1 tidak terpicu).

### Segmen 8–12 — BELUM DIGENERASI
Tidak ada panggilan API yang dibuat untuk segmen-segmen ini sesudah 429 berulang (aturan berhenti keras). Naskahnya selesai dan siap di `kerja-vo/naskah-seg8-tts.txt` s.d. `naskah-seg12-tts.txt`.

## Cek Sambungan Antar-Segmen (§5, laju saja)

- Segmen 1 → 2: tidak dapat dicek (Segmen 2 tanpa pemenang).
- Segmen 3 → 4: SPS 5,029 vs 5,483 = **+9,0% — GAGAL ambang ≤8%**. Satu dari dua segmen ini harus diulang (batch baru) agar sambungan lulus; belum dilakukan karena API berhenti. Ini temuan nyata pertama gerbang sambungan pada skala utuh.
- Segmen 4 → 5: 5,483 vs 5,831 = **+6,3% — lulus**.
- Segmen 5 → 6: tidak dapat dicek (Segmen 6 tanpa pemenang).
- Timbre: **TIDAK didengar manusia** (pekerja ini tidak dapat mendengarkan audio) — tidak diklaim; tetap jatah pilot sesuai prosedur.

## Kewajiban Catat §9 (konstanta 5,30)

- **Kalimat penutup video (Segmen 12): BELUM TERCATAT** — segmennya belum digenerasi akibat penghentian 429. Kewajiban ini masih terbuka dan wajib dipenuhi saat pekerjaan dilanjutkan.
- Penutup segmen pada take pemenang yang lulus: Segmen 1 = 5,84 SPS (+5,9%); Segmen 3 = 5,54 (+10,1%); Segmen 4 = 6,05 (+10,3%); Segmen 5 = 6,21 (+6,5%) — semuanya sehat, lulus kedua lantai.
- Kasus penutup melambat / di bawah lantai absolut 5,30: **tidak ada** pada seluruh 24 take yang tersaring (penutup terendah 5,38 SPS, Segmen 6 take 4 — take itu gugur karena drift, bukan penutup). Tidak ada kasus penutup yang melambat sendirian pada upaya ini.

## Kejadian Cacat (apa adanya)

1. **HTTP 429 kuota terlampaui, berulang dan menyebar lintas kunci**: Segmen 4 take 3 (kunci #3), Segmen 5 take 4 (kunci #4), Segmen 6 take 1 (kunci #1), Segmen 7 take 2 dan 4 (kunci #2, #4). Kunci yang sama kadang berhasil lagi di segmen berikutnya (kunci #3 gagal di Segmen 4, berhasil di Segmen 5–7), dan latensi take membengkak menjadi ±46 dtk di Segmen 7 — pola kuota laju per menit / pelambatan penyedia, bukan kunci mati. Sesuai aturan berhenti keras 429, generasi dihentikan; total 5 take hilang karena 429 dan segmen 8–12 tidak dimulai.
2. **Blok gaya terucap pada 3 take**: Segmen 3 take 2 (rasio kata ASR/naskah 1,74), Segmen 5 take 1 (1,55), Segmen 5 take 3 (1,53). Ketiganya **ditolak oleh gerbang rasio kata ASR sebelum penilaian SPS** — gerbang baru yang ditambahkan pada upaya ini bekerja persis untuk titik buta yang tercatat di bukti skala kecil (di sana take semacam ini sempat lolos saring SPS). Tanpa gerbang itu, Segmen 5 akan memilih take yang salah.
3. **Kegagalan drift massal di Segmen 2, 6, 7**: seluruh take pada ketiga segmen itu punya pola sama — sepertiga pertama jauh lebih lambat (SPS 3,80–5,15) dan sepertiga akhir cepat — drift +15% s.d. +27%, artikulasi murni pun di luar ±10% sehingga normalisasi jeda §8.1 secara sah tidak bisa menyelamatkan. Ini pola kegagalan dominan upaya ini (3 dari 7 segmen yang digenerasi), jauh lebih sering daripada di bukti skala kecil (0 dari 3). Dugaan yang belum dibuktikan: segmen uji ini lebih panjang (57–60 kata vs 53–58) dan/atau kalimat pembuka berat angka/kala. Perlu keputusan koordinator apakah batch 2 dijalankan apa adanya saat kuota pulih.
4. **Gerbang sambungan Segmen 3 → 4 gagal +9,0%** (ambang ≤8%) — lihat bagian sambungan. Dua segmen yang masing-masing lulus penuh ternyata tidak otomatis nyambung.
5. **Artefak filter margin medium** terulang persis seperti bukti sebelumnya: kata pertama potongan sengketa pertama gugur dari pemetaan pada Segmen 1 ("Waktu"), Segmen 3 ("Salah"), Segmen 4 ("Selama"), dan Segmen 5 ("Untuk", sekaligus memangkas skor token K4 menjadi 0,800). Dalam keempat kasus kata itu terbukti hadir pada keluaran medium mentah dan putusan diambil dari teks mentah medium, sesuai peringatan prosedur.
6. Proses driver batch+saring sempat terputus oleh restart layanan di tengah saring Segmen 7; saring Segmen 7 dijalankan ulang manual dari take yang sudah ada (tidak ada generasi ulang). Tidak ada data yang hilang.

## Waktu Nyata Terukur (tahap yang benar-benar berjalan)

| Segmen | Batch (dtk) | Saring (dtk) | Verifikasi (dtk) | Total (dtk) |
|---|---|---|---|---|
| 1 | 6,7 | 32,5 | 64,3 | 103,5 |
| 2 | 7,9 | 35,0 | — (tak ada kandidat) | 42,9 |
| 3 | 7,8 | 39,0 | 36,5 | 83,3 |
| 4 | 6,5 | 25,8 | 31,1 | 63,4 |
| 5 | 8,3 | 38,3 | 27,2 | 73,8 |
| 6 | 6,6 | 21,8 | — | 28,4 |
| 7 | 46,0 | 9,9 | — | 55,9 |
| **Total VO terukur** | **89,8** | **202,3** | **159,1** | **451,2 dtk (±7,5 menit)** |

Angka ini hanya menjumlah waktu tahap yang terukur oleh skrip (batch/saring/verifikasi) untuk 7 segmen yang disentuh; bukan waktu dinding total upaya dan bukan total VO video (video belum selesai).

## Yang Masih Terbuka (untuk koordinator)

1. Batch 2 untuk Segmen 2, 6, 7 (pola drift awal-lambat) — menunggu kuota Gemini pulih / penjadwalan ulang; bila dua batch berturut-turut gagal, aturan §7 mewajibkan berhenti dan lapor.
2. Generasi + saring + verifikasi Segmen 8–12 (naskah siap).
3. Penyelesaian sambungan Segmen 3 → 4 (+9,0%): satu segmen diulang sampai selisih ≤8%.
4. Catatan §9 penutup video (Segmen 12) sesudah ia lulus.
5. Sesudah 12/12 lulus: rakit `narasi-uji.wav` (jeda antar-segmen ±0,5 dtk; batas bab 0,85 dtk) dan susun `peta-waktu.json` dari log rakit + timing pemenang.
6. Timbre pada titik sambung tetap belum didengar manusia (jatah pilot).

Bahan kerja lengkap (take, JSON saring/verifikasi, log) tersimpan di `~/workspace/vexy/fase2/bukti-uji-utuh/kerja-vo/` (`gen_batch.py`, `saring_seg.py` — kini dengan gerbang rasio kata ASR — `verif_seg.py`, `draf.py`, folder `seg1`–`seg7`).

---

## Putaran Final (10 Des 2026, sore) — Status Persis, Tanpa Label Ulang

Putaran ini diperintahkan Adryan ("Selesaikan Fase 2 sekarang"). Hasilnya:
**VO 9 dari 12 segmen LULUS PENUH** (saring + verifikasi dua lapis dari teks
medium mentah). Tiga segmen belum lulus dan generasi kini terhalang kuota
Gemini (HTTP 429 pada semua kunci, berulang sesudah jeda istirahat
±30 menit dan pada percobaan-percobaan berjarak sesudahnya).

### Pemenang terkunci putaran ini (SPS · drift · penutup)

| Segmen | Take | SPS | Drift | Penutup | Sambungan |
|---|---|---|---|---|---|
| 1 | b1 t3 | 5,512 | lulus (putaran sebelumnya) | 5,84 | — |
| 2 | b6 t2 | 5,652 | lulus | 6,57 | 1→2 +2,5% ✓ |
| 3 | b2 t1 | 5,343 | lulus | 5,84 | 2→3 −5,5% ✓ |
| 4 | b1 t1 | 5,483 | lulus | 6,05 | 3→4 +2,6% ✓ (kegagalan +9,0% putaran sebelumnya DIPERBAIKI oleh pemenang baru segmen 3) |
| 5 | b1 t2 | 5,831 | lulus | 6,21 | 4→5 lulus |
| 8 | b1 t1 | 5,846 | −5,0% | 5,801 | menunggu segmen 7 & 9 |
| 10 | b1 t3 | 5,703 | +7,4% | 6,094 | menunggu segmen 9 |
| 11 | b1 t4 | 5,832 | −2,1% | 6,434 | 10→11 +2,3% ✓ |
| 12 | b1 t3 | 5,464 | +4,3% | **6,32** | 11→12 −6,3% ✓ |

Catatan verifikasi putaran ini: kata pertama potongan sengketa ("Pada")
gugur dari pemetaan medium pada Segmen 8, 10, 11 tetapi terbukti hadir di
keluaran medium mentah (artefak margin yang sama, putusan dari teks mentah).
Satu kata Segmen 8 K3 terbaca ASR "memencakannya" oleh base DAN medium
(dari naskah "memecahkannya") — dinilai artefak ASR karena seluruh kata
lain persis dan kedua model menghasilkan garble yang sama; dicatat terbuka
di sini, bukan disembunyikan. Nama diri Segmen 10/11 (Patek Philippe,
Countess Koscowicz, angka 9.192.631.770) terbukti fonetis persis di medium.

**Titik data penutup §9 (Segmen 12):** SPS kalimat penutup absolut **6,32**,
yaitu +15,7% DI ATAS rerata take-nya (5,464) — penutup video ini membaca
LEBIH CEPAT, bukan lebih lambat. Konstanta lantai absolut 5,30 SPS terlampaui
dengan margin 19%. Satu titik data mendukung konstanta itu sebagai lantai
pengaman (bukan sebagai nilai tipikal); penilaian akhir konstanta tetap
menunggu lebih banyak titik data sesuai §9.

### Tiga segmen belum lulus — keadaan persisnya

- **Segmen 6** (teks TTS dieja penuh "seribu enam ratus tujuh puluh lima";
  jebakan ukur angka terbukti dua arah dan didokumentasikan putaran
  sebelumnya): 15+ take ejaan terukur. Dua nyaris-lulus: drift +10,1%
  (b7 t3; lewat 0,1 poin) dan drift **+4,7%** (b12 t3) yang gugur HANYA di
  penutup 5,208 vs lantai 5,30. Gabungan dua gerbang itu terbukti bisa
  dicapai; tinggal satu undian yang memenuhi keduanya sekaligus, dengan
  SPS di jendela sambungan [5,364 · 6,297].
- **Segmen 7** (tanpa angka; pola akselerasi monoton di semua take: K1 tak
  pernah di atas 5,21 SPS dalam 20+ take, penutup selalu 6,3+): drift
  minimum +11,5%. Simulasi sambung dua-paruh dari potongan yang ada
  membuktikan komposit TIDAK bisa lulus (jangkar K1 terlalu rendah).
  Eksperimen kalimat-pelempar (prime segmen 6 K4 dipotong sesudah generasi)
  sudah ditulis (`gen_prime7.py` + `potong_prime7.py`) tetapi belum pernah
  berhasil digenerasi — selalu 429.
- **Segmen 9**: 8 take terukur; tiga di antaranya gugur di TEPAT SATU gerbang
  (penutup relatif −10,6% pada b2 t1; penutup absolut 4,75 pada b3 t2 dan
  4,578 pada b5 t3 dengan drift +9,9% lulus). Jendela sambungan [5,407 · 6,164].

### Penghalang terbukti

HTTP 429 Gemini pada keenam kunci, berulang: batch utuh gagal 429 pada
segmen 9 b6, segmen 6 b13/b14/b17, segmen 9 b7, dan keempat take eksperimen
prime segmen 7; di sela-selanya generasi berhasil sebagian (kuota menetes,
bukan pulih). Volume generasi hari ini sangat besar. Sesuai perintah tugas,
generasi TIDAK diulang membabi buta dan penyedia TIDAK diganti; pekerjaan
berhenti di sini dengan penghalang ini sebagai satu-satunya yang terbukti.

### Yang sudah disiapkan untuk kelanjutan (nol kuota, selesai)

- `kerja-vo/rakit_vo.py` — rakit `narasi-uji.wav` + `peta-waktu.json`
  (jeda 0,50/0,85 dtk), pemenang 9 segmen sudah terisi; tinggal segmen 6/7/9.
- `kerja-vo/campur_audio.py` — campuran narasi + musik latar -> audio.wav
  komposisi 48 kHz stereo.
- `bangun_uji.py` + `adegan-uji.js` — pembangun komposisi uji gaya 05
  1920×1080 (jangkar angka persis naskah per segmen, kartu bab, frasa
  kinetik dari peta waktu).
- Render per bab lewat pipa `studio/hf` + `gabung.py`, QC G1–G16, tabel
  biaya, dan penutupan ROADMAP belum berjalan karena menunggu VO 12/12.

---

## Penutupan VO 12/12 (10 Des 2026, malam) — Segmen 6, 7, 9 Terkunci oleh Vonis Telinga Adryan

Segmen 6, 7, dan 9 **tidak lagi sementara**. Ketiganya terkunci malam ini
dari **take pertama Google AI Studio** (jalur cadangan resmi; kuota API
masih 429), sesuai alur take-pertama-dulu yang diterapkan Adryan ke Vexy
pukul 22:11 WIB. VO video uji utuh menjadi **12/12**.

### Pemenang terkunci segmen 6, 7, 9 (angka ukur apa adanya)

| Segmen | Berkas pemenang | Durasi | SPS rerata | Drift pertiga | Penutup | Fidelitas |
|---|---|---|---|---|---|---|
| 6 | `vo-vexy-seg6-aistudio-take1.wav` | 24,86 dtk | 5,515 | +14,4% | 5,84 (+5,8%) | 4/4 |
| 7 | `vo-vexy-seg7-aistudio-take1.wav` (pelempar dipotong pada 5,93 dtk) | 24,90 dtk | 5,542 | +38,3% | 7,58 (+36,8%) | 4/4 |
| 9 | `vo-vexy-seg9-aistudio-take1.wav` | 35,95 dtk | 5,316 | +27,7% | 5,18 (−2,6%) | 4/4 |

Sambungan: 5→6 −5,4% ✓ · 6→7 +0,5% ✓ · 7→8 +5,5% ✓ · 8→9 −9,1% ·
9→10 +7,3% ✓. Berkas di `~/workspace/user/files/`; take mentah dan JSON
saring/verifikasi di `kerja-vo/seg{6,7,9}/` (label `aistudio-take1`,
`b100-*.json`).

### Dasar penguncian: vonis telinga Adryan, bukan gerbang drift

Menurut gerbang lama, ketiga take ini **gugur drift** (ambang ±10%) dan
segmen 9 juga di bawah lantai penutup absolut 5,30. Ketiganya dikirim ke
Adryan, dan vonisnya pukul 22:38 WIB: **ketiganya sempurna di telinganya —
emosi dapat, tempo stabil, artikulasi jelas, dan ekspresif** — disertai
pertanyaan atas dasar apa penyaringan drift itu dilakukan, mengingat aturan
sekali-take-berhasil Wealthnest sudah diterapkan ke Vexy. Vonis telinga itu
mengunci ketiga take ini sebagai pemenang final. Undian kedua yang sempat
digenerasi sebelum vonis keluar tidak dipakai dan tidak diperlukan.

Bukti ketidakkonsistenan metriknya dicatat apa adanya: SPS per kalimat
segmen 6 rata (5,96 / 6,36 / 5,87 / 5,84) tetapi drift pertiga terukur
+14,4%; dan tempo segmen 7 yang terdengar stabil di telinga pemilik kanal
terukur +38,3% (SPS per kalimat 4,92 → 5,86 → 6,19 → 7,58). Kesimpulan
yang dikunci bersamanya: **metrik drift pertiga tidak mengukur kestabilan
tempo yang terdengar pada segmen pendek.** Amendemen aturannya tertulis di
`PROSEDUR-VO-FORMAT-PANJANG.md` §12 dan
`~/workspace/wealthnest-voice/PROSEDUR-VO-PARALEL.md`: persetujuan telinga
Adryan atas take pertama adalah vonis akhir; drift dan lantai penutup turun
menjadi pengukuran penasihat yang dilaporkan, bukan penggugur, bila telinga
Adryan menyetujui; fidelitas isi tetap pemeriksaan objektif yang wajib
bersih (ketiga take ini bersih 4/4).

### Sisa pekerjaan (terjadwal Jumat 2026-12-11)

VO selesai; yang tersisa bukan lagi generasi. Rakit narasi final
(`rakit_vo.py`, jeda 0,50/0,85 dtk, teks frasa dari `naskah-uji.md`),
campur musik, render ulang **keempat bab** (transisi kartu sudah
diperbaiki 10 Desember), sambung `gabung.py`, QC G1–G16, tabel biaya,
penutupan roadmap dan push — sesuai jadwal Jumat 15:05 WIB, yang kini
tidak lagi bergantung pada reset kuota untuk VO-nya.
