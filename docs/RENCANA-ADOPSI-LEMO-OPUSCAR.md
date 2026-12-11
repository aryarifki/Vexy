# Rencana Adopsi Lemo-Opuscar untuk Proyek Vexy

Disusun 11 Desember 2026 atas perintah Adryan. Sumber yang diperiksa: repo
`lemomo-ai/lemo-opuscar` (README, TECHNIQUE.md, bagian lisensi; 99 gaya,
15 kategori, 151 commit, 27.832 bintang saat diperiksa) dan keadaan Vexy
nyata (registri 62 gaya di `studio/REGISTRI-GAYA.md`, pipa HyperFrames,
Fase 2 selesai, pilot Fase 3 gaya 05 berjalan, VO Orus Bahasa Indonesia,
SFX real-sfx + earshot).

## Batas yang mengikat seluruh rencana

1. Evaluasi statis. Tidak ada kode lemo-opuscar yang dijalankan untuk
   menyusun rencana ini, dan tidak ada yang dipasang.
2. Prompt gaya dan panduan lemo-opuscar (`STYLE.md`, `DIRECTOR.md`,
   `TECHNIQUE.md`, `MY-STYLES.md`, dan Markdown lain) berlisensi
   CC BY-NC 4.0 dengan izin tambahan hanya untuk membuat film sendiri dan
   menyertakannya dalam berkas proyek film itu. Karena itu teksnya TIDAK
   boleh disalin atau diadaptasi ke repo publik `aryarifki/Vexy`. Yang
   boleh dipelajari adalah mekanismenya; semua aturan dan gaya turunan
   ditulis ulang dengan kata sendiri di dokumen Vexy. Kode mereka MIT dan
   film yang kita buat milik kita termasuk komersial, tetapi rencana ini
   sengaja tidak bergantung pada menyalin kode mereka: pipa kita sudah
   punya padanannya.
3. Pipa Vexy tetap: HyperFrames, format panjang berbab 1920×1080 30 fps,
   VO Orus Bahasa Indonesia satu generate langsung kirim dengan vonis
   telinga Adryan, SFX real-sfx + earshot. Pilot Fase 3 yang sedang
   berjalan tidak diubah rencananya oleh dokumen ini.
4. Setiap tahap berhenti di gerbang vonis Adryan. Tidak ada tahap yang
   lanjut otomatis.

## Vonis ringkas

Lemo-opuscar lebih lengkap sebagai perpustakaan gaya (99 lawan 62) dan
sebagai musik (skor orisinal per film lawan musik latar kita). Ia tidak
lebih lengkap sebagai pipa produksi format panjang berbahasa Indonesia:
VO mereka Inggris (Kokoro lokal) dan Mandarin (edge-tts daring), bawaan
film pendek 1920×1080 24 fps, dituning untuk Claude effort high, dan
menuntut ffmpeg 7+. Kesimpulan: pinjam mekanisme tertentu secara
bertahap, jangan adopsi pipa, jangan lewati.

---

## 1. Inventaris 99 gaya dipetakan terhadap 62 gaya Vexy

### 1.1 Peta kategori

| Kategori lemo-opuscar | Jumlah | Padanan terdekat di Vexy | Penilaian |
|---|---|---|---|
| 01 Edit & Documentary | 8 | 56 doc-cinema, 46 breaking-desk, 30 evidence-board, 28 timeline-rail | Sebagian tumpang tindih; investigasi visual dan montase konstruktivis belum punya padanan |
| 02 Painting & Illustration | 5 | 31 storybook, 22 paper-craft (ilustrasi datar) | Celah nyata: lukisan yang dibangun goresan demi goresan tidak kita punya |
| 03 Sketch & Board | 7 | 02 chalk-talk, 23 marker-board | Tumpang tindih besar; cukup |
| 04 Traditional Crafts | 7 | 58 shadow-puppets, 61 woodcut-tale, 27 parchment-map | Celah nyata: tinta, kaca patri, iluminasi emas, potongan kertas |
| 05 Print & Printmaking | 8 | 25 zine-collage, 61 woodcut-tale | Celah nyata: risograf, halftone dossier, ukiran tembaga |
| 06 Graphic & Type | 8 | 01 creator-motion, 03 clean-tech, 34 swiss-grid, 29 isotype | Tumpang tindih besar; zoom skala belum punya padanan persis |
| 07 Line Diagrams | 8 | 24 blueprint, 11 exploded-view, 16 iso-cutaway | Tumpang tindih besar; cukup |
| 08 Cartoons | 6 | 60 rubber-hose-reel, 26 comic-panels, 59 visual-novel | Tumpang tindih; anime cel dan sitkom bukan prioritas dokumenter |
| 09 Games | 4 | 32 pixel-quest | Tumpang tindih; bukan prioritas |
| 10 Film & Tape | 5 | 57 vhs-camcorder, 33 terminal | Sebagian baru: film bisu, found footage liminal, double exposure |
| 11 Screens & Interfaces | 6 | 04 software-walkthrough, 06 warm-canvas, overlay 48–55 | Tumpang tindih; spreadsheet film menarik tetapi sempit |
| 12 Light & Lines | 5 | 62 neon-line, 20 synth-grid, 35 math-canvas | Sebagian baru: garis aliran angin, pointilisme cahaya |
| 13 3D & Miniature | 8 | K3 three.js 08–21 (clay-diorama, low-poly-atlas, product-turntable, dll.) | Tumpang tindih besar; pop-up book dan tilt-shift belum persis |
| 14 Instruments & Evidence | 8 | 30 evidence-board (jauh), 17 globe-arcs (jauh) | Celah terbesar dan paling relevan: satelit, LiDAR, mikroskop, X-ray, radar, termal, meja cahaya arsip |
| 15 Data & Maps | 6 | 05 data-story, 14 data-city, 37 market-tape, 28 timeline-rail | Sebagian baru: data fisik, model proyeksi, peta transit, simulasi blob |

Hitungan kasarnya: dari 99 gaya, sekitar separuh punya padanan fungsional
di 62 gaya kita. Nilai tambahnya terkonsentrasi di empat wilayah:
Instruments & Evidence, Painting & Illustration, Traditional Crafts, dan
sebagian Data & Maps serta Print & Printmaking. Di wilayah lain kita
sudah setara atau lebih dalam untuk format panjang.

### 1.2 Kandidat ekspansi terprioritas

Kriteria urutan: relevansi untuk dokumenter/explainer Indonesia format
panjang, kebaruan terhadap 62 gaya, kelayakan dibangun sendiri di
HyperFrames (canvas 2D diutamakan; WebGL SwiftShader lambat), dan risiko
lisensi (mekanisme saja, ditulis ulang). Usaha dinyatakan dalam sesi
kerja agen termasuk contoh 15–30 detik dan uji asap; render latar tidak
dihitung.

**Prioritas 1 — dibangun saat produksi pertama membutuhkannya**

1. **Meja Cahaya Arsip** (mekanisme Archive Light Table, kat. 14).
   Alasan: paling dekat dengan bahasa visual pilot gaya 05 yang sudah
   divonis dokumenter oleh Adryan (meja arsip, benda, stempel). Versi
   kita: dokumen dan foto arsip di atas meja cahaya, kamera menyusuri,
   anotasi menempel benda, angka selalu bersumber. Cocok untuk sejarah,
   investigasi dokumen, biografi. Usaha: sedang, 1–2 sesi; canvas 2D,
   memakai ulang pola komposisi contoh gaya 05.
2. **Investigasi Visual** (mekanisme Visual Investigation, kat. 01).
   Alasan: rekonstruksi peristiwa dari bukti dan garis waktu terukur;
   format dokumenter Indonesia yang kuat (kecelakaan, bencana, kasus).
   Versi kita: peta/diagram rekonstruksi, penanda waktu, sumber per
   klaim wajib. Usaha: sedang-besar, 2 sesi; disiplin faktanya menyatu
   dengan tahap 0 di bawah.
3. **Briefing Satelit** (mekanisme Satellite Briefing, kat. 14).
   Alasan: Indonesia kepulauan; citra satelit publik untuk banjir,
   kebakaran hutan, perubahan kota, gunung. Versi kita: citra berlisensi
   jelas (periksa per sumber, catat di CREDITS), penanda ukur, sebelum-
   sesudah. Usaha: sedang, 1–2 sesi; risiko utama lisensi citra, bukan
   kode.
4. **Data Fisik** (mekanisme Data Physicalization, kat. 15).
   Alasan: memperluas gaya 05 dari grafik layar menjadi data yang
   menjadi benda (tumpukan, berat, volume) — sejalan dengan timbangan
   koin di pilot. Usaha: kecil-sedang, 1 sesi; sebagian sudah terbukti
   di storyboard pilot.

**Prioritas 2 — sesudah prioritas 1 terbukti satu**

5. **Survei LiDAR / Pemindaian Titik** (kat. 14): awan titik yang
   menyingkap bentuk di bawah permukaan; kuat untuk arkeologi dan
   geografi Indonesia. Usaha: besar, 2–3 sesi; WebGL atau canvas titik
   padat, render lambat harus dianggarkan.
6. **Kamera Termal dan Sapuan Radar** (kat. 14): dua mekanisme
   instrumen yang murah di canvas 2D (palet panas, sapuan dan gema).
   Usaha: kecil-sedang, 1 sesi untuk keduanya sebagai varian satu
   keluarga "instrumen".
7. **Ilustrasi Sains Pensil Warna** (kat. 02): gambar sains yang
   dibangun goresan; cocok biologi dan anatomi explainer. Usaha:
   sedang, 1–2 sesi; mesin goresan adalah pekerjaan intinya.
8. **Cat Air / Tinta** (kat. 02 dan 04): satu mesin goresan basah
   melayani dua rupa. Untuk sejarah dan sastra; versi Indonesia bisa
   diarahkan ke rupa wayang/batik dengan kata dan gambar sendiri, bukan
   meniru prompt mereka. Usaha: sedang-besar, 2 sesi.
9. **Iluminasi Emas dan Ukiran Tembaga** (kat. 04 dan 05): rupa
   manuskrip dan plat ukiran untuk sejarah pra-modern; menyambung
   pilot Sejarah Uang Kertas. Usaha: sedang, 1–2 sesi.

**Prioritas 3 — hanya bila topik memanggil**

10. **Peta Transit dan Peta 3D Penjelas** (kat. 15), **Model Proyeksi**
    (kat. 15), **Zoom Skala** (kat. 06), **Montase Konstruktivis**
    (kat. 01), **Simfoni Kota** (kat. 01), **Dossier Halftone**
    (kat. 05), **Garis Aliran Angin** (kat. 12), **Buku Pop-up Kertas**
    (kat. 13). Masing-masing kecil-sedang, 1 sesi, dibangun hanya oleh
    produksi nyata, mengikuti pola kandidat template Wealthnest.

**Tidak diprioritaskan**: Cartoons selain yang sudah kita punya, Games,
Screens & Interfaces, Sketch & Board tambahan, Graphic & Type tambahan.
Bukan karena jelek, tetapi wilayah itu sudah tertutup 62 gaya kita dan
tidak menggerakkan dokumenter format panjang.

### 1.3 Aturan ekspansi

- Satu gaya baru per produksi yang membutuhkannya; tidak ada proyek
  "porting 37 gaya" sekaligus.
- Gaya baru masuk registri sebagai nomor 63 dan seterusnya dengan nama
  dan deskripsi kata sendiri, contoh render, dan uji asap seperti 62
  gaya lama. Atribusi mekanisme dicatat jujur di dokumen rencana ini,
  bukan dengan menyalin teks mereka.
- Contoh 15–30 detik dan perbandingan berdampingan dengan gaya
  terdekat kita sebelum gaya disimpan (pola alur gaya milik sendiri,
  ditulis ulang di §3.4).

---

## 2. Musik skor orisinal

### 2.1 Apa yang mereka lakukan

Skor ditulis dari peta cue timeline yang sama dengan gambar: peristiwa
nada `(waktu, instrumen, nada, durasi, kecepatan, pan)` dimainkan
sampler dari pustaka sampel bebas; senar petik rakyat dimodelkan fisik
(Karplus-Strong, dengan tekukan dan vibrato); sintesis numpy untuk
drone dan efek; foley prosedural pada waktu peristiwa; campuran
di-duck dan dikompres, lalu loudnorm dua lintasan −14 LUFS. Catatan
teknik mereka juga memperingatkan ujung rendah skor sintesis cepat
berat: energi 20–120 Hz dijaga sekitar −3 dB relatif sisanya.

### 2.2 Pustaka sampel: lisensi dan ukuran

| Pustaka | Lisensi | Isi | Ukuran unduhan |
|---|---|---|---|
| VSCO 2 CE (Versilian) | CC0 1.0 | Orkestra: gesek, tiup kayu, kuningan, perkusi | 70–400 MB per pustaka |
| VCSL (Versilian Community) | CC0 1.0 | Umum: mallet, harpa, saksofon, perkusi, folk | 70–400 MB |
| FreePats | CC0 1.0 (per bank, periksa berkasnya) | Gitar, akordeon, organ, drum kit tertentu | 70–400 MB |
| Karoryfer Samples | CC0 1.0 (rilis bebasnya) | Bass, gitar, saksofon, drum | 70–400 MB |
| Salamander Grand Piano V3 | CC BY 3.0, atribusi wajib | Piano grand | 70–400 MB |
| MuldjordKit (lewat FreePats) | CC BY 4.0, atribusi wajib | Drum | termasuk rentang di atas |

Ukuran per pustaka menurut dokumentasi teknik mereka; paket musik
mereka sendiri (numba untuk senar petik) sekitar 140 MB, inti sekitar
350 MB. Kita tidak wajib mengambil semuanya: satu-dua pustaka CC0 cukup
untuk uji, dan CC0 sejalan dengan aturan SFX kita (berlisensi bersih
tercatat per berkas, CC0 diutamakan). Salamander dan MuldjordKit boleh
dipakai dengan atribusi tertulis di CREDITS produksi; bila ingin bebas
atribusi penuh, hindari keduanya pada uji pertama.

### 2.3 Integrasi ke pipa Vexy tanpa mengganti yang sudah jalan

- VO tidak disentuh: Orus, satu generate, vonis telinga Adryan.
- SFX tidak diganti: real-sfx (rekaman nyata pustaka pribadi + uisfx)
  dan earshot (sintesis katalog) tetap menangani seluruh SFX. Foley
  prosedural mereka tidak diadopsi sebagai jalur ketiga; earshot sudah
  menutup peran itu.
- Yang ditambah hanya lapis musik: menggantikan musik latar generik di
  bawah narasi dengan skor yang ditulis per bab dari peta cue yang sama
  dengan storyboard (beat, hit point, jeda bab). Sampler ditulis
  sendiri di Python (numpy/scipy/soundfile sudah ada di lingkungan
  kita; numba hanya bila senar petik dipakai) membaca peristiwa nada
  dari berkas cue produksi. Tidak menyalin `sampler.py` mereka
  meskipun MIT; menulis sendiri menjaga pipa tetap milik kita dan
  ukurannya kecil.
- Aturan campuran mengikuti yang sudah terbukti: narasi −1 dB headroom,
  musik terukur di bawah narasi (pilot dan uji Fase 2 memakai sekitar
  20 dB di bawah), loudness akhir diukur dan dilaporkan; target
  −14 LUFS dua lintasan boleh diuji sebagai pembanding, bukan mengganti
  gerbang QC yang ada tanpa vonis.
- Setiap instrumen yang dipakai dicatat di CREDITS produksi: pustaka,
  lisensi, atribusi bila CC BY.

### 2.4 Uji tahap 1

Satu bab dari produksi berikutnya sesudah pilot (bukan mengubah pilot
yang berjalan): skor orisinal satu bab penuh, dibandingkan berdampingan
dengan versi musik latar bab yang sama. Bukti yang diserahkan: berkas
bab dua versi, angka loudness dan jarak musik-narasi, daftar instrumen
dan lisensinya, ukuran unduhan nyata. Vonis telinga Adryan menentukan
lanjut atau berhenti; bila berhenti, tidak ada yang hilang selain satu
bab uji.

---

## 3. Disiplin kecil yang ditulis ulang ke dokumen Vexy

Empat disiplin berikut diadopsi sebagai aturan Vexy dengan bunyi kata
sendiri. Tujuan penulisan: `fase2/QC-FORMAT-PANJANG.md` dan
`fase2/SPESIFIKASI-FORMAT-PANJANG.md` (atau dokumen fase berikutnya yang
menggantikannya), pada tahap 0.

### 3.1 Cek keterbacaan teks layar (readcheck)

Bunyi aturan usulan: "Setiap teks yang tampil di layar wajib terdaftar
dengan kotak layarnya dan rentang tampilnya. Teks yang dimaksudkan
dibaca harus tampil cukup lama untuk dibaca pada kecepatan baca wajar
untuk jumlah katanya; teks yang memang tidak dimaksudkan dibaca penuh
(papan nama yang lewat, kredit kecil) ditandai eksplisit sebagai
pengecualian. Pemeriksaan dilakukan mekanis sebelum render penuh;
pelanggaran menolak komposisi." Ini melengkapi gerbang teks G1 yang
sudah ada (glif tertindih) dengan dimensi waktu tampil, yang belum kita
ukur. Usaha: kecil; komposisi contoh gaya 05 dan pilot sudah menempelkan
teks pada benda, jadi pendaftarannya alami.

### 3.2 Berkas fakta bersumber (FACTS)

Bunyi aturan usulan: "Produksi yang menyatakan fakta wajib menyimpan
satu berkas fakta di folder produksinya: setiap klaim faktual di narasi
dan layar, sumbernya, dan kutipan atau pengukuran yang menopangnya.
Klaim tanpa baris fakta tidak boleh tayang." Ini memformalkan yang
sudah kita lakukan di paket pra-produksi Wealthnest dan naskah pilot
(jangkar terverifikasi per segmen) menjadi artefak tetap format
panjang. Usaha: kecil; terutama templat dan kebiasaan.

### 3.3 Satu timeline sumber kebenaran

Bunyi aturan usulan: "Gambar, musik, SFX, dan subtitle membaca angka
waktu yang sama dari satu berkas timeline produksi (bab, segmen, beat,
hit point). Tidak ada penyalinan manual angka waktu antarlapis; selisih
cue visual dan cue bunyi diukur dan ditargetkan 0 ms pada hit point
yang dinyatakan." Pipa kita sudah dekat (onset ASR, offset korelasi
terukur); aturan ini menutup celah penyalinan manual saat skor musik
tahap 1 masuk. Usaha: kecil-sedang; berkas timeline per produksi.

### 3.4 Alur gaya milik sendiri

Bunyi aturan usulan: "Gaya khas kanal yang disimpan wajib melewati:
rencana tertulis apa yang berubah dan apa yang tidak boleh berubah dari
dasarnya, satu frame gaya dari kode nyata, contoh 15–30 detik dengan
musik dan SFX, perbandingan berdampingan dengan dasarnya, dan vonis
Adryan sebelum disimpan ke registri. Gaya yang belum divonis tinggal di
folder produksinya." Ini pola yang sama dengan kandidat template
Wealthnest dan contoh gaya 05, ditulis sebagai aturan tetap. Usaha:
kecil sebagai dokumen; biayanya muncul per gaya baru di tahap 2.

---

## 4. Yang ditolak dan alasannya

1. **Adopsi pipa penuh.** Menukar pipa format panjang berbahasa
   Indonesia yang sudah terbukti (62 gaya berjalan, video uji
   335,63 detik, QC G1–G16, pilot divonis dokumenter) dengan
   perpustakaan film pendek. Arsitekturnya sepupu (halaman web
   `render(t)` deterministik, Chrome frame demi frame); tidak ada
   keunggulan pipa yang membayar biaya membuang bukti kita.
2. **VO Inggris/Mandarin.** Kokoro Inggris dan edge-tts Mandarin tidak
   melayani narasi Indonesia; Orus dengan vonis telinga Adryan sudah
   terkunci sebagai aturan. Pemeriksaan ASR per baris mereka juga tidak
   diadopsi sebagai gerbang VO, karena aturan tanpa audit VO mengikat:
   satu generate, langsung kirim.
3. **24 fps film pendek sebagai kelas.** Format kita 30 fps berbab
   60–120 detik, total 5–8 menit. Demo mereka 0:38–1:00 dan satu film
   memakan 30–60 menit agen; tidak ada bukti seri narasi format
   panjang berulang dengan gerbang terukur.
4. **Ketergantungan Claude effort high.** Gaya mereka dituning untuk
   Claude Fable/Opus/Sonnet dan README-nya sendiri memperingatkan model
   lain mungkin tidak mereproduksi gaya dengan baik. Pipa kita berjalan
   di agen kita sendiri; mekanisme yang dipinjam harus terbukti di
   tangan kita lewat contoh, bukan diasumsikan.
5. **ffmpeg 7+.** VM kita Ubuntu 24.04 membawa ffmpeg 6.1; kebutuhan
   mereka lahir dari perilaku loudnorm mux mereka, bukan kebutuhan
   kita. Tidak ada alasan memasang static build untuk pipa yang tidak
   kita adopsi. Bila loudnorm dua lintasan diuji di tahap 1, ia diuji
   dengan ffmpeg yang ada dan hasilnya diukur.
6. **Penyalinan prompt CC BY-NC.** Prompt gaya dan panduan mereka tidak
   masuk repo publik Vexy dalam bentuk asli maupun adaptasi. Mekanisme
   dipelajari, aturan dan gaya ditulis ulang kata sendiri, atribusi
   inspirasi dicatat di dokumen rencana ini. Tiga gaya mereka yang
   butuh generator gambar pengguna (Manga Panels, Text Flash Cuts,
   Comic History Cartoon) juga tidak diprioritaskan.
7. **Foley prosedural sebagai jalur SFX ketiga.** Sudah tertutup
   earshot; menambah jalur hanya menambah permukaan perawatan.

---

## 5. Rencana bertahap dengan gerbang vonis Adryan

Pilot Fase 3 tidak diubah oleh rencana ini dan sudah divonis layak jadi
kanal oleh Adryan 2026-12-11 04:00 WIB ("ya", pilot 437,13 dtk).
Keadaan terakhir: tahap 0, 1, dan 2 LOLOS VONIS; tahap 3 galeri BELUM
dikerjakan.

### Tahap 0 — Dokumen disiplin

- Isi: tulis empat aturan §3 ke QC dan spesifikasi format panjang
  dengan kata sendiri; templat berkas fakta; format berkas timeline.
- Usaha: kecil, satu sesi dokumen.
- Bukti: diff dokumen dan bunyi aturan final untuk dibaca Adryan.
- Gerbang: Adryan menyetujui bunyi aturan. Berhenti bila ada aturan
  yang terasa memberatkan produksi; aturan yang ditolak tidak ditulis.
- **LOLOS VONIS 2026-12-11 01:55 WIB.** Adryan menyetujui bunyi empat
  disiplin (G17 keterbacaan, G18 berkas fakta, G19 satu timeline,
  alur gaya milik sendiri) dan memerintahkan lanjut tahap 1.

### Tahap 1 — Musik skor uji satu bab

- Isi: unduh satu-dua pustaka CC0 (VSCO 2 CE dan/atau VCSL), tulis
  sampler sendiri, skor orisinal satu bab produksi berikutnya,
  perbandingan berdampingan dengan musik latar.
- Usaha: sedang, 1–2 sesi plus unduhan 70–400 MB per pustaka.
- Bukti: dua versi bab, angka loudness dan jarak musik-narasi, daftar
  instrumen dan lisensi, ukuran nyata di disk.
- Gerbang: vonis telinga Adryan. Lanjut berarti skor orisinal menjadi
  pilihan baku produksi berikutnya; berhenti berarti musik latar tetap
  dan sampler disimpan sebagai alat opsional.
- **LOLOS VONIS 2026-12-11 02:36 WIB.** Adryan memvonis versi skor
  orisinal VSCO "bagus yg ini" melawan versi musik latar pada uji
  Bab 1 contoh gaya 05. Skor orisinal menjadi bahasa musik Vexy
  format panjang; penerapan penuh mulai produksi berikutnya, pilot
  yang sedang dirender tidak diubah kecuali Adryan memerintahkan lain.
  Bukti: `~/workspace/vexy/tahap1-skor/LAPORAN-TAHAP1-SKOR.md`.

### Tahap 2 — Gaya ekspansi pertama per produksi yang membutuhkan

- Isi: kandidat prioritas 1 (§1.2) dibangun versi sendiri di
  HyperFrames hanya saat produksi nyata membutuhkannya, mengikuti alur
  §3.4: frame gaya, contoh 15–30 detik, perbandingan berdampingan,
  vonis, lalu masuk registri nomor 63+.
- Usaha: per gaya sesuai §1.2 (kecil sampai besar).
- Bukti: contoh render, uji asap, entri registri dengan nama kata
  sendiri.
- Gerbang: vonis Adryan per gaya. Gaya yang ditolak tidak masuk
  registri dan tidak diulang tanpa alasan baru.
- **LOLOS VONIS 2026-12-11 02:57 WIB.** Adryan menjawab "yq" (ya)
  atas pertanyaan layak jadi gaya nomor 63. Meja Cahaya Arsip
  terdaftar sebagai gaya 63 di `studio/REGISTRI-GAYA.md`, pratinjau
  contoh 24 detik di `previews/gaya-63.mp4` + poster
  `previews/gaya-63.jpg` (lokal, belum push). Bukti:
  `~/workspace/vexy/tahap2-meja-cahaya/LAPORAN-TAHAP2.md`.

### Tahap 3 — Galeri dan registri gaya diperkaya

- Isi: registri Vexy diberi halaman per gaya (still, contoh, cocok
  untuk apa, cara memanggil) mengikuti pelajaran galeri mereka,
  dibangun dari pratinjau yang sudah terbit (124 berkas) tanpa menyalin
  teks atau gambar mereka.
- Usaha: sedang, 1–2 sesi; murni penyajian data yang sudah ada.
- Bukti: galeri lokal/repo yang bisa dibuka dan dipilih dari rupa
  gambarnya.
- Gerbang: Adryan menilai apakah galeri membantu memilih gaya;
  bila tidak, registri tabel yang sekarang cukup dan tahap ini ditutup.
- **BELUM dikerjakan** per 2026-12-11 04:00 WIB; menunggu perintah
  Adryan.

### Urutan dan syarat antar tahap

Tahap 0 mendahului tahap 1 dan 2 karena aturan timeline dan fakta
adalah prasyarat skor musik dan gaya investigasi. Tahap 1 dan 2 boleh
bertukar urutan mengikuti produksi berikutnya: bila produksi berikutnya
membutuhkan gaya baru, tahap 2 jalan dulu. Tahap 3 terakhir dan
opsional. Tidak ada tahap yang mengubah pilot Fase 3, VO, SFX, atau
pipa render.

### Catatan rencana multi-kanal (2026-12-11 04:30 WIB)

Adryan menyatakan rencananya membangun beberapa kanal YouTube lintas
niche, kanal clipper, dan YouTube Kids dengan gaya animasi
bermacam-macam; itulah alasan ia memberi banyak referensi gaya video.
Rencana adopsi ini karena itu melayani keluarga kanal itu, bukan satu
kanal dokumenter saja: kandidat gaya ekspansi dinilai juga dari
kecocokannya untuk niche lain dan animasi anak, dan tahap 3 galeri
menjadi alat memilih gaya lintas kanal. Urutan tahap dan gerbang vonis
tidak berubah.
