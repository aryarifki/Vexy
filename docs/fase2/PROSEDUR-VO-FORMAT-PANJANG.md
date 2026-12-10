# Prosedur VO Format Panjang Vexy — Fase 2

Status: ADAPTASI. Prosedur ini mengadaptasi Prosedur VO Paralel Wealthnest (`~/workspace/wealthnest-voice/PROSEDUR-VO-PARALEL.md`, dikunci Adryan 2026-12-09, **SUDAH TERBUKTI** pada produksi Wealthnest) ke format panjang. Yang berubah hanyalah satuan kerjanya: dari satu naskah pendek utuh menjadi per segmen. Semua ambang gerbang **tidak berubah nilainya**. Bagian yang ditandai **BARU DESAIN** adalah konsekuensi adaptasi yang menunggu validasi pilot.

---

## 1. Prinsip Induk: VO Per Segmen

**BARU DESAIN (adaptasi).**

1. VO dirender **per adegan/segmen**: satu segmen (15–45 detik, lihat SPESIFIKASI-FORMAT-PANJANG.md §2) adalah satu unit naskah yang dirender sendiri.
2. **DILARANG** merender satu take utuh 5–8 menit. Alasannya: gerbang SPS Wealthnest mengasumsikan unit yang bisa diulang murah; take 8 menit yang gagal di satu kalimat memaksa pengulangan 8 menit, dan drift antar-pertiga kehilangan makna pada unit sepanjang itu.
3. Setiap segmen melewati prosedur lengkap di bawah ini secara mandiri. Segmen yang lulus tidak pernah disentuh lagi oleh kegagalan segmen lain (§7).

## 2. Resep Suara Terkunci

**SUDAH TERBUKTI (Wealthnest, tidak berubah).**

| Komponen | Nilai |
|---|---|
| Suara | Orus |
| Model | gemini-3.8-flash-lite-tts |
| Bahasa | id-ID |
| Teks gaya | Teks gaya baku terkunci kanal (sama persis untuk semua segmen, semua video) |
| Batch | 4 take paralel lintas kunci API berbeda |

Satu resep yang sama untuk semua segmen adalah syarat konsistensi karakter suara antaradegan (§5).

## 3. Alur Per Segmen

**SUDAH TERBUKTI** untuk langkah 1–4 (angka waktu terukur Wealthnest, lihat §8); langkah 5 adalah **BARU DESAIN**.

| Langkah | Tindakan | Gerbang/alat |
|---|---|---|
| 1. Batch | Buat 4 take segmen itu SEKALIGUS secara paralel lintas kunci API berbeda, resep §2 | — |
| 2. Saring | whisper-base (timing saja) pada 4 take: laju rata-rata SPS, drift per sepertiga segmen, laju kalimat penutup segmen | Gerbang §4 |
| 3. Pilih | Take terbaik yang lulus gerbang §4 menjadi calon pemenang | — |
| 4. Verifikasi dua lapis | (a) selaraskan transkrip whisper-base pemenang terhadap naskah segmen dengan skor base KETAT — kalimat cocok terbukti oleh base; (b) kalimat sengketa disambung jadi satu berkas (margin konteks kecil, hening singkat antar potongan) dan diperiksa whisper-medium faster-whisper SATU kali jalan; petakan kembali per kalimat, nilai dari teksnya dengan standar baca produksi | §6 |
| 5. Cek sambungan | Bandingkan pemenang segmen ini dengan segmen sebelumnya yang sudah lulus: selisih laju dan timbre | Gerbang §5 |

### 3.1 Hitung suku kata (SPS)

**SUDAH TERBUKTI (Wealthnest).** Semua laju dalam **suku kata/detik (SPS)**, dihitung rule-based per kata naskah: gugus vokal adalah nukleus; diftong ai/au/oi/ei = 1 nukleus; pasangan vokal lain = hiatus 2 nukleus. Aproksimasi ini terdokumentasi (mis. "kuintiliun" terhitung 5, ucapan umum 4) dan konsisten di semua take sehingga efeknya pada rasio drift kecil.

## 4. Gerbang SPS Per Segmen

**SUDAH TERBUKTI — ambang SAMA persis dengan Wealthnest, tidak diskalakan ulang untuk format panjang.**

| Gerbang | Ambang | Akibat gagal |
|---|---|---|
| Drift antar-pertiga segmen | Di luar **±10% SPS** = tolak | Take gugur |
| Lantai penutup segmen — absolut | Kalimat penutup segmen di bawah **5,30 SPS** = tolak | Take gugur |
| Lantai penutup segmen — relatif | Kalimat penutup segmen lebih dari **8% di bawah rata-rata SPS take-nya sendiri** = tolak | Take gugur |

Catatan istilah: "kalimat penutup" di sini adalah kalimat terakhir **segmen**. Untuk segmen terakhir video, kalimat penutup segmen adalah juga kalimat penutup video dan tunduk pada kewajiban catat §9.

## 5. Konsistensi Karakter Suara Antaradegan

**BARU DESAIN** (gerbang sambungan per kalimatnya **SUDAH TERBUKTI** dari aturan tambal Wealthnest; penerapannya antar-segmen adalah desain baru).

1. Satu resep terkunci (§2) untuk semua segmen, tanpa pengecualian.
2. **Cek sambungan antar segmen berurutan:** untuk setiap pasangan segmen yang berurutan, selisih laju (SPS rata-rata) antara pemenang segmen N dan N+1 wajib **≤8%**, dan timbre/karakter suara **didengar** pada titik sambungnya (bukan hanya diukur).
3. Satu segmen yang karakter suaranya menyimpang (terdengar seperti penutur atau tenaga berbeda) **ditolak walaupun seluruh gerbang SPS-nya lolos**. Segmen itu diulang sendiri (§7).
4. Cek ini dijalankan berurutan mengikuti urutan segmen dalam video, sehingga penyimpangan terdeteksi pada segmen pelakunya, bukan menumpuk di akhir.

## 6. Verifikasi Dua Lapis Per Segmen

**SUDAH TERBUKTI (Wealthnest), diterapkan per segmen.**

1. Lapis base ketat membuktikan kalimat-kalimat yang cocok; penilaian base lunak/runtuh **DILARANG** (teruji tidak mengurangi sengketa dan tidak masuk prosedur).
2. Kalimat sengketa **disambung menjadi satu berkas per segmen** dan diperiksa whisper-medium (faster-whisper) satu kali jalan. Pemeriksaan medium per potongan terpisah **DILARANG** (teruji lebih lambat dan lebih kasar).
3. Skor token mentah ASR bisa lebih rendah karena artefak ejaan angka; putusan diambil dari teks hasil medium, dengan standar baca produksi.

## 7. Aturan Pengulangan dan Tambal

**SUDAH TERBUKTI (prinsip Wealthnest), diperluas per segmen sebagai BARU DESAIN.**

1. **Segmen gagal diulang sendiri:** batch baru 4 take hanya untuk segmen itu. Segmen lain yang sudah lulus tidak diulang, tidak dirender ulang, tidak diverifikasi ulang.
2. **Tambal per kalimat:** bila cacat tepat di kalimat terakhir segmen (atau cacat lokal tunggal lain) pada take yang nyaris lulus, regenerasi kalimat itu saja dan sambung di bawah **gerbang sambungan: selisih laju ≤8%, jarak timbre terukur, titik sambung didengar**.
3. **Sambungan tambal yang terdengar = batch baru** untuk segmen itu. Tambal bukan jalan memaksa take buruk lulus.
4. Urutan eskalasi per segmen: tambal (bila cacat lokal) → batch baru segmen itu → berhenti dan laporkan bila dua batch berturut-turut gagal (jangan mengulang tanpa batas).

## 8. Normalisasi Jeda dan Larangan

**SUDAH TERBUKTI (Wealthnest), berlaku per segmen tanpa perubahan.**

### 8.1 Normalisasi jeda — HANYA penyelamatan bersyarat

Pemicu deterministik, keduanya harus terpenuhi:

- |drift SPS utuh| segmen **> 10%**, TETAPI
- |drift artikulasi murni| (senyap antar-kalimat dikeluarkan) **≤ 10%**.

Bila terpicu: pangkas hanya jeda antar-kalimat **> 350 ms** menjadi **250–320 ms**.

**DILINDUNGI, tidak disentuh normalisasi:**

| Jeda | Rentang |
|---|---|
| Jeda dramatis pra-penutup (sebelum kalimat penutup segmen) | 0,7–1,0 detik |
| Jeda batas adegan/segmen | ±0,5 detik |
| **Jeda dramatis di batas bab** (sebelum kalimat pertama bab baru / sesudah kalimat terakhir bab) | **0,7–1,0 detik** — BARU DESAIN: perlakuan perlindungan yang sama dengan jeda pra-penutup, karena fungsinya sama (penanda posisi) |

Di luar pola pemicu, normalisasi jeda **TIDAK** dijalankan.

### 8.2 Larangan tetap

1. **Ekor tumbal DILARANG** (kalimat umpan sesudah kalimat penutup asli di umpan TTS) — teruji memperburuk drift.
2. **Micro time-stretching DILARANG** pada segmen mana pun, termasuk penutup — narasi tidak pernah diregang waktu. Audio tetap 100% Orus murni.

## 9. Kewajiban Catat: Validasi Ulang Konstanta 5,30

**SUDAH TERBUKTI sebagai caveat Wealthnest, menjadi kewajiban prosedural di sini.**

Konstanta lantai absolut 5,30 SPS adalah kalibrasi **konservatif** hasil konversi yang divalidasi terhadap distribusi penutup sehat; sampel kalibrasinya tidak memuat satu pun penutup yang benar-benar melambat, jadi ia bukan pemisah empiris sehat-vs-melambat.

Kewajiban per produksi format panjang:

1. Catat SPS absolut dan relatif **kalimat penutup segmen terakhir video** (kalimat penutup video) di laporan produksi — selalu, lulus maupun gagal.
2. Setiap kasus nyata penutup yang melambat (di segmen mana pun) wajib dicatat nilai SPS absolut dan relatifnya.
3. Catatan ini adalah bahan validasi ulang apakah konstanta 5,30 perlu digeser; keputusan menggeser konstanta bukan wewenang prosedur ini.

## 10. Perkiraan Waktu Prosedur

### 10.0 Hasil ukur bukti skala kecil (10 Desember 2026, babak bukti kedua Fase 2)

Prosedur ini **sudah dijalankan ujung-ke-ujung** pada naskah boneka dokumenter 3 segmen / 2 bab (55, 53, 58 kata; 76,4 dtk narasi rakitan) — laporan penuh: `bukti-vo/LAPORAN-BUKTI-VO.md`. Ketiga segmen lulus pada batch pertama tanpa tambal dan tanpa batch ulang. Waktu nyata per segmen:

| Segmen | Batch | Saring | Verifikasi dua lapis | Total |
|---|---|---|---|---|
| 1 (55 kata) | 6,9 dtk | 43,5 dtk | 251,8 dtk (4 kandidat diperiksa) | **302,2 dtk** |
| 2 (53 kata) | 10,3 dtk | 17,8 dtk | 59,5 dtk (2 kandidat) | **87,6 dtk** |
| 3 (58 kata) | 8,5 dtk | 22,8 dtk | 30,4 dtk (1 kandidat) | **61,7 dtk** |

Temuan biaya yang mengubah cara membaca tabel perkiraan di §10.1: **penggerak biaya dominan adalah jumlah kandidat yang masuk verifikasi dua lapis, bukan panjang segmen.** Segmen 1 memakan 302,2 dtk karena tiga take teratas gugur di lapisan verifikasi (bukan di saring) sehingga empat kandidat diperiksa satu per satu; segmen yang pemenang saringnya bersih selesai dalam ±1–1,5 menit. Perencanaan produksi memakai angka ini: anggarkan ±1–5 menit per segmen bergantung kebersihan kandidat, dan perlakukan ±3 menit sebagai rata-rata kasar, bukan janji.

Dua temuan gerbang dari bukti yang sama, dicatat sebagai pelajaran prosedural:

1. **Gerbang SPS saring punya titik buta**: segmen 3 take 1 — model menyuarakan blok gaya (ASR 92 kata vs 58 kata naskah) — sempat **lolos** gerbang SPS saring. Penangkapnya adalah rasio sejajar/jumlah kata ASR dan lapisan verifikasi dua lapis. Konsekuensi: lapis verifikasi tidak boleh dilewati dengan alasan "saring sudah lulus", dan cek rasio jumlah kata ASR-vs-naskah adalah penangkap murah yang bekerja sebelum SPS dihitung.
2. **Artefak filter margin pada pemetaan medium**: kata pertama potongan sengketa pertama selalu gugur dari hasil pemetaan medium (terbukti dari stempel kata mentah medium: "Marco" dua kali, "Memasuki" satu kali, pada take berbeda). Ini warisan skrip induk dan berpotensi memicu sengketa semu di produksi; putusan untuk kata pertama potongan pertama wajib dicek ke keluaran medium mentah sebelum dinyatakan hilang.

Kewajiban catat §9 dari bukti ini: penutup segmen terakhir = **6,16 SPS absolut, +9,9% relatif** (sehat). Kasus gugur lantai absolut juga tercatat: segmen 3 take 2 penutup 5,17 SPS (relatif −0,0% — seluruh takenya memang lambat), bahan validasi ulang konstanta 5,30.

Yang **belum** terbukti oleh bukti skala kecil ini: pendengaran timbre oleh manusia pada cek sambungan §5 (penilaian memakai resep identik + selisih laju terukur: +5,2% dan −1,0%, keduanya ≤8%), perilaku prosedur pada 10–30 segmen video utuh, dan normalisasi jeda §8.1 (tidak terpicu pada bukti ini). Itu semua jatah pilot.

### 10.1 Tabel perkiraan awal (dasar Wealthnest)

Angka dasar **TERUKUR Wealthnest** untuk satu unit naskah pendek (±100 detik kelas Wealthnest; segmen format panjang 15–45 detik lebih pendek, jadi angka ini perkiraan konservatif per segmen, bukan hasil ukur format panjang):

| Tahap | Terukur Wealthnest (per unit) | Perkiraan per segmen format panjang |
|---|---|---|
| Batch 4 take paralel | ±24 detik | ±24 detik (didominasi latensi API, bukan durasi segmen) |
| Saring whisper-base 4 take | ±74 detik | ≤ ±74 detik (segmen lebih pendek dari unit Wealthnest) |
| Verifikasi dua lapis pemenang | ±87 detik | ≤ ±87 detik (berkurang bila kalimat sengketa sedikit) |
| **Total per segmen bersih** | **±185 detik (±3 menit)** | **±3 menit** |

Skala jujur untuk satu video: video 5–8 menit dengan 10–30 segmen membutuhkan kira-kira **30–90 menit** prosedur VO bila semua segmen lulus pada batch pertama. Pengulangan segmen gagal menambah ±3 menit per batch ulang segmen itu. Ini **perkiraan berbasis skala**, bukan janji; pilot wajib mencatat waktu nyata per segmen pada video utuh dan membandingkannya dengan hasil ukur skala kecil di §10.0 (lihat juga tabel pengukuran di ARSITEKTUR-RENDER.md).

Penghematan yang tidak boleh dilakukan: mengurangi jumlah take, melonggarkan gerbang, atau melewatkan lapis medium. Penghematan yang sah: segmen diproses berurutan mengikuti naskah sehingga cek sambungan §5 berjalan tanpa pengerjaan ulang.

### 10.2 Hasil uji utuh parsial (penutupan Fase 2, 10 Desember 2026)

Prosedur dijalankan pada skala utuh untuk pertama kali: naskah dokumenter "Sejarah Jam Mekanik", 12 segmen / 4 bab, 57–60 kata per segmen, 710 kata total (naskah lengkap: `bukti-uji-utuh/naskah-uji.md`). Pekerjaan **terhenti oleh penyedia**: mulai segmen 4, Gemini mengembalikan HTTP 429 "kuota terlampaui" berulang lintas kunci (pola pelambatan laju penyedia, bukan kunci mati), dan sesuai aturan berhenti keras 429 tidak ada panggilan lanjutan pada putaran ini. Hasil sampai penghentian (laporan penuh: `bukti-uji-utuh/LAPORAN-VO-UJI.md`):

| Aspek | Hasil |
|---|---|
| Segmen lulus penuh (saring + verifikasi dua lapis) | **4 dari 12**: segmen 1 (take 3, SPS 5,512, penutup 5,84), 3 (take 3, 5,029, 5,54), 4 (take 1, 5,483, 6,05), 5 (take 2, 5,831, 6,21) — semua verifikasi 4/4 kalimat menurut standar baca produksi atas teks medium mentah |
| Segmen gagal batch 1 | **3 dari 7 yang digenerasi** (segmen 2, 6, 7): seluruh take gugur drift SPS (+15% s.d. +27%, pola sepertiga pertama lambat; drift artikulasi pun >10% sehingga normalisasi jeda §8.1 secara sah **tidak** terpicu) — laju kegagalan drift pada skala utuh jauh di atas bukti skala kecil (0 dari 3) |
| Segmen belum digenerasi | 5 (segmen 8–12) — naskah siap, generasi tidak pernah dimulai |
| Gerbang rasio kata ASR (pelajaran titik buta §10.0 butir 1) | **Bekerja sebagai gerbang eksplisit**: 3 take menyuarakan blok gaya (rasio kata ASR 1,74 / 1,55 / 1,53) ditolak **sebelum** penilaian SPS, termasuk dua take di segmen 5 yang tanpanya bisa terpilih salah |
| Cek sambungan §5 | Segmen 4→5 lulus (+6,3%); **segmen 3→4 GAGAL +9,0%** (ambang ≤8%) — satu segmen wajib diulang pada penyelesaian susulan |
| Penutup segmen terendah | 5,38 SPS — tidak ada kasus penutup di bawah lantai absolut 5,30 pada 24 take yang tersaring |
| Kewajiban catat §9 (penutup video) | **Belum tercatat** — segmen 12 tidak pernah digenerasi; validasi ulang konstanta 5,30 pada penutup video panjang tetap terbuka dan berpindah ke penyelesaian susulan/pilot |
| Waktu terukur (7 segmen yang digenerasi) | **451,2 dtk total**: batch 89,8 + saring 202,3 + verifikasi 159,1 — latensi take membengkak ke ±46 dtk menjelang 429 penuh |

Yang dibuktikan putaran ini pada skala utuh: gerbang rasio kata menutup titik buta saring; kegagalan drift massal adalah risiko nyata skala panjang (anggaran batch ulang harus dianggap normal, bukan pengecualian); dan batas laju penyedia adalah risiko jadwal yang nyata — 12 segmen × 4 take tidak selalu muat dalam satu jendela kuota. Yang **belum** terbukti bertambah satu: perilaku ujung-ke-ujung pada 12 segmen selesai dan rakitan narasi utuh — keduanya menunggu penyelesaian susulan sesudah kuota pulih. Pendengaran timbre manusia tetap belum dilakukan (jatah pilot, tidak diklaim di sini).
