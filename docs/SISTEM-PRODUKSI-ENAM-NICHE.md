# Sistem Produksi Vexy Enam Niche — Blueprint Stabilisasi v1.1

Revisi v1.1 (2026-12-11 05:47 WIB) menerapkan temuan audit agen
Adryan: risiko YPP satu suara, validasi pasar S6, vonis telinga
batch dan kamus pelafalan, Shorts corong di S2 dan gerbang G20,
manajemen risiko multi-kanal dan daftar merah niche 4, kriteria
pivot horor, biaya per video di S4, dan verifikasi nama model TTS.

Keputusan Adryan 2026-12-11 05:32 WIB: **seluruh sistem produksi stabil
untuk semua niche dulu, sebelum peluncuran kanal.** Dokumen ini adalah
blueprint stabilisasi itu. Ia tidak membuat kanal, tidak menerbitkan
apa pun, dan tidak mengunci urutan peluncuran.

Enam niche resmi (keputusan 2026-12-11 05:27 WIB):

1. **Anatomi Pasar** — forensik pasar modal, hukum, dan psikologi
   berbasis data.
2. **Dokumenter sejarah non-ekonomi** — sejarah yang lainnya; bukan
   sejarah ekonomi, karena sudah ada dua niche ekonomi.
3. **Dongeng animasi misteri dan horor.**
4. **Forensik Hukum dan Data Publik Sehari-hari.** Nama final
   terkunci, keputusan Adryan 2026-12-11 05:48 WIB: hukum saja
   sebagai nama dan bingkai; politik masuk hanya lewat data
   kebijakan dan putusan resmi, bukan forensik politik partisan.
   Alasannya di §7.
5. **AI praktis untuk bisnis dan produktivitas.**
6. **Psikologi & filsafat praktis.**

Wealthnest adalah proyek terpisah dengan rumahnya sendiri dan tidak
masuk blueprint ini.

Dokumen induk yang dirujuk dan tidak digantikan dokumen ini:
`STRATEGI-KANAL-BARU.md` (strategi Anatomi Pasar),
`paket-push/ROADMAP.md`, `studio/REGISTRI-GAYA.md` (63 gaya),
`fase2/SPESIFIKASI-FORMAT-PANJANG.md`,
`fase2/QC-FORMAT-PANJANG.md` (gerbang G1–G19),
`fase2/PROSEDUR-VO-FORMAT-PANJANG.md` (§13 amendemen tanpa audit),
`fase2/TEMPLAT-FAKTA.md`, `fase2/TEMPLAT-TIMELINE.json`.

---

## 1. Arti "stabil" — definisi yang bisa diuji

Sistem produksi satu niche disebut **stabil** hanya bila kelima syarat
berikut terbukti, bukan direncanakan:

| Kode | Syarat stabil | Bukti yang dituntut |
|---|---|---|
| S1 | Bahasa visual niche terkunci | Contoh gaya 15–30 detik bermusik dan ber-SFX, dibandingkan berdampingan dengan gaya dasarnya, **lolos vonis Adryan** (alur gaya milik sendiri, QC §10.4) |
| S2 | Satu video uji utuh selesai ujung ke ujung | Berkas final 1920×1080 30 fps dari pipa yang sama dengan produksi nanti, bukan render sekali jalan, **plus minimal satu Short corong 9:16** dari video uji itu lulus G20 |
| S3 | QC penuh lulus terukur | G1–G20 tercatat per gerbang; pengecualian tertulis, tidak ada lulus diam-diam |
| S4 | Beban dan biaya produksi terukur dan berulang | Catatan waktu per tahap (riset, naskah, VO, render, QC) **dan biaya per video** (kuota API TTS/LLM, komputasi render, lisensi aset) dari video uji; irama rilis dan unit economics niche diturunkan dari angka itu, bukan dari harapan |
| S5 | Vonis pemilik atas video uji | Adryan menonton dan memvonis layak jadi kanal niche itu, seperti vonis pilot dokumenter 2026-12-11 04:00 WIB |

Selama S1–S5 belum lengkap, status niche adalah **belum stabil** dan
kanalnya tidak diluncurkan.

### S6 — Validasi pasar awal, terpisah dari stabil produksi

S1–S5 mengukur **stabil teknis** dan berhenti pada vonis internal
pemilik. Ia tidak membuktikan penonton mau mengklik dan bertahan.
Karena itu ada gerbang terpisah sesudah peluncuran:

| Kode | Syarat | Bukti yang dituntut |
|---|---|---|
| S6 | Validasi pasar awal | Tiga video pertama kanal pertama yang tayang dibaca CTR dan retention graph-nya; temuan itu **mengkalibrasi ulang packaging dan pacing lima niche lain** sebelum niche berikutnya diluncurkan |

Stabil produksi boleh selesai untuk keenam niche sebelum satu pun
tayang (keputusan Adryan 05:32 WIB), tetapi packaging dan pacing
tidak dikunci final sampai S6 terbaca: gaya yang indah menurut kita
bisa saja ber-CTR rendah di layar ponsel penonton, dan kalibrasi itu
murah di kanal pertama, mahal sesudah enam kanal berjalan. Ini berlaku per niche: satu niche stabil
tidak menstabilkan lima lainnya, walau pipanya sama.

### Status bukti saat blueprint ini ditulis (2026-12-11)

| Niche | S1 contoh gaya | S2 video uji utuh | S3 QC | S4 beban terukur | S5 vonis | Status |
|---|---|---|---|---|---|---|
| 1 Anatomi Pasar | **Lulus vonis Adryan 2026-12-11 16:57 WIB**: contoh S1 Market Tape 28,60 dtk disetujui | Belum: belum ada video uji niche ini | Belum | Belum | Belum | **Belum stabil** — S1 lulus, S2–S5 belum |
| 2 Dokumenter sejarah non-ekonomi | Ya untuk formatnya: contoh gaya 05 divonis dokumenter; pilot sejarah uang kertas lolos vonis layak kanal | Ya untuk format dokumenter (pilot 437,13 dtk, 13.114 frame), tetapi topiknya sejarah ekonomi, bukan niche ini | Ya pada pilot (offset 0,00–0,02 ms di 10 titik, tanpa frame slide) | Sebagian dari pilot | Ya untuk format, belum untuk niche non-ekonomi | **Format terbukti, niche belum stabil** — S1 contoh Tambora Vox-Documentary v3 sinkron menunggu perbandingan hasil agen Adryan, belum divonis |
| 3 Dongeng animasi misteri & horor | **Lulus vonis Adryan 2026-12-11 18:08 WIB**: contoh S1 Shadow Puppets + Visual Novel 33,17 dtk disetujui; suara Algieba terkunci | Belum | Belum | Belum | Belum | **Belum stabil** — S1 lulus, S2–S5 belum |
| 4 Forensik hukum & data publik | **Lulus vonis Adryan 2026-12-11 17:54 WIB**: contoh S1 Evidence Board + Timeline Rail 28,40 dtk disetujui; suara Kore tetap draf belum terkunci | Belum | Belum | Belum | Belum | **Belum stabil** |
| 5 AI praktis bisnis & produktivitas | **Lulus vonis Adryan 2026-12-11 17:40 WIB**: contoh S1 Software Walkthrough + Clean Tech 22,60 dtk disetujui; suara Achird tetap draf belum terkunci | Belum | Belum | Belum | Belum | **Belum stabil** — S1 lulus, S2–S5 belum |
| 6 Psikologi & filsafat praktis | **Lulus vonis Adryan 2026-12-11 17:30 WIB**: contoh S1 Quote Cinema + Storybook 31,71 dtk disetujui; suara Sulafat tetap draf belum terkunci | Belum | Belum | Belum | Belum | **Belum stabil** — S1 lulus, S2–S5 belum |

Yang **sudah terbukti bersama** dan tidak perlu dibuktikan ulang per
niche: pipa HyperFrames `studio/hf/` merender 62 gaya registri (uji
asap lengkap) plus gaya 63 milik sendiri; gabung chunk persis frame
dengan audio AAC re-encode; video uji utuh Fase 2 (335,63 dtk) dan
pilot Fase 3 selesai dengan QC terukur; skor orisinal VSCO 2 CE lolos
vonis telinga; rantai SFX real-sfx + earshot terpasang dan teruji
sampel; VO satu generate tanpa audit berjalan di produksi nyata (pilot memakai Orus).

Yang **belum terbukti di niche mana pun**: irama rilis mingguan
berkelanjutan, analytics pasca-terbit (belum ada kanal), dan beban
produksi enam niche berjalan bersamaan. Blueprint ini menstabilkan
sistem per niche; beban gabungan enam kanal adalah keputusan
peluncuran terpisah.

---

## 2. Mesin bersama — satu pipa untuk enam niche

Semua niche memakai mesin yang sama. Yang berbeda per niche hanya
bahasa visual, struktur naskah, sumber bukti, dan pagar risikonya
(§4–§9).

### 2.1 Pipa produksi baku

1. **Packaging first.** Sebelum naskah: 5 variasi judul, 2 sketsa
   thumbnail (maksimal 3–4 kata, satu visual dominan). Ide yang tidak
   bisa diringkas jadi thumbnail kontras diganti sudutnya. Kemasan
   tunduk kemasan jujur (spesifikasi §6): klaim judul/thumbnail ⊆ isi,
   angka kemasan = angka isi.
2. **Berkas fakta dulu, naskah kemudian.** Setiap klaim faktual
   narasi/layar satu baris di berkas fakta (templat
   `fase2/TEMPLAT-FAKTA.md`, gerbang G18). Klaim belum terverifikasi
   tidak masuk naskah final. Angka ilustratif/karangan dilarang masuk
   narasi, teks layar, judul hasil, dan metadata (keputusan Adryan
   2026-12-11 05:09 WIB); kemasan boleh tajam, angka di dalam video
   hasil hitungan/sumber sungguhan.
3. **Signature proof.** Setiap video panjang wajib minimal satu bukti
   orisinal yang tidak ada di kanal lain (bentuknya per niche di
   §4–§9). Tanpa signature proof, video tidak masuk produksi.
4. **Naskah per bab/segmen.** Bab 60–120 detik, segmen 15–45 detik
   (spesifikasi §2); segmen adalah unit VO dan unit render. Hook
   30 detik: validasi janji judul, pratinjau bukti, open loop.
   Pergantian lapisan konteks tiap 60–90 detik.
5. **Satu timeline JSON sumber kebenaran** (`TEMPLAT-TIMELINE.json`,
   gerbang G19): bab, segmen, berkas VO, hit point, teks layar
   terdaftar. Gambar, skor, SFX, subtitle membaca angka waktu yang
   sama; tidak ada salinan manual antarlapis. Teks layar terdaftar
   diperiksa keterbacaannya sebelum render (G17: tampil ≥ maks(1,0
   dtk; kata × 0,35 dtk)).
6. **VO faceless suara berbeda per niche, tanpa audit.**
   `gemini-3.8-flash-lite-tts` (nama model terverifikasi cocok
   dengan prosedur VO Wealthnest dan Vexy yang berlaku, revisi
   v1.1), satu generate per segmen, vonis telinga
   Adryan satu-satunya penilai take (prosedur VO §13). API saat
   kuota sehat, Google AI Studio jalur cadangan resmi saat kuota
   habis. Ekor tumbal dan micro time-stretch dilarang. Tidak ada
   wajah tampil di niche mana pun (keputusan 2026-12-11 05:05 WIB).
   **Suara berbeda per niche (koreksi Adryan 2026-12-11 11:08 WIB):**
   suara tidak harus Orus; faceless dipertahankan, tiap niche suara
   Gemini TTS sendiri agar enam kanal di satu akun AdSense tidak
   terdengar satu profil identik (risiko inauthentic/repetitive
   content): Anatomi Pasar **Rasalgethi** tegas-analitis (terkunci
   vonis Adryan 2026-12-11 11:24 WIB; Charon ditolak), sejarah
   **Gacrux** tenang-dokumenter, horor **Algieba** mencekam tempo
   sedang cenderung cepat (terkunci beserta teks persona temponya
   oleh vonis Adryan 2026-12-11 11:26 WIB yang menyetujui contoh
   tempo cepat sesudah contoh pertama dinilai terlalu lambat;
   Enceladus ditolak),
   forensik hukum **Kore** datar-prosedural, AI praktis **Achird**
   cepat-praktis, psikologi **Sulafat** hangat-reflektif. Status
   Rasalgethi terkunci oleh vonis 11:24 WIB dan Algieba beserta
   persona temponya terkunci oleh vonis 11:26 WIB; empat suara
   lain, Gacrux, Kore, Achird, dan Sulafat, masih draf pilihan
   menunggu vonis eksplisit Adryan dan belum terkunci; suara yang
   ditolak diganti kandidat lain. Rincian di
   `fase4-templat-bersama/PERSONA-ORUS-ENAM-NICHE.md`. Wealthnest
   tetap Orus, proyek terpisah, tidak berubah.
   Penawar utama risiko YPP tetap bukti orisinal, signature proof,
   dan arah seni khas per niche, bukan wajah atau suara manusia.
   **Vonis telinga batch:** take dikirim per bab atau satu audio
   gabungan utuh per video berpenanda nomor segmen, bukan satu per
   satu per segmen, agar Adryan tidak menjadi bottleneck 20–35 kali
   per video; segmen yang ditolak di-generate ulang satu kali dan
   timeline JSON digeser dari durasi take pengganti sebelum render.
   **Kamus pelafalan per niche** adalah artefak wajib tahap templat
   bersama (§10 tahap 0): ticker BEI, singkatan POJK/RUPS/HMETD,
   nama tokoh sejarah, istilah hukum dan filsafat, beserta varian
   TTS-nya, agar kesalahan baca dicegah sebelum generate.
7. **Render HyperFrames** lewat `studio/hf/` (`bangun.py`,
   `audio.py`, `render.py`), master 1920×1080 30 fps H.264 + AAC.
   Gaya vertikal 16:9 lewat varian `--panggung` atau porting tata
   letak per gaya sesuai kebutuhan; gaya 3D K3 (08–21, SwiftShader)
   hanya render latar terjadwal, bukan tulang punggung niche mana
   pun. Chunk digabung `gabung.py`, audio wajib re-encode AAC.
8. **Musik skor orisinal per bab** (spesifikasi §5.1): sampler sendiri
   dari VSCO 2 CE (CC0), cue dari timeline, di bawah narasi terukur
   (acuan uji: skor ±15,9 dB di bawah campuran, campuran −16,05
   LUFS), ducking tanpa memompa. Bukan musik latar loop.
9. **SFX rantai real-sfx + earshot** (spesifikasi §5.4): yang ada di
   pustaka pribadi 225 berkas atau uisfx 936 CC0 diambil lewat
   real-sfx; yang belum ada dibuat earshot dari katalog 922 desain.
   Lisensi bersih tercatat per berkas, CC0 diutamakan. Vonis telinga
   Adryan penilai akhir; ekstra pendengaran earshot tidak dipasang.
10. **QC G1–G20 penuh** (§3), lalu paket terbit: judul final,
    thumbnail (2–3 opsi untuk Test & Compare mulai video ketiga
    kanal itu), deskripsi, disclaimer niche, Shorts corong, dan
    **penandaan konten sintetis/AI (altered or synthetic content
    disclosure)** sesuai kebijakan YouTube yang berlaku saat
    terbit, wajib terutama untuk rekonstruksi sejarah (niche 2),
    visual horor (niche 3), dan topik publik/politik (niche 4);
    label rekonstruksi di layar tidak menggantikan disclosure
    platform.
11. **Analytics sesudah terbit** (§2.3). Belum berjalan karena belum
    ada kanal; sistemnya disiapkan sekarang agar peluncuran tidak
    mulai dari nol.

### 2.2 Shorts corong baku

Tiga Shorts per video panjang (irama per niche di §4–§9): satu temuan
atau momen terkuat, hook ulang khusus vertikal 35–55 detik, bukan
potongan mentah, wajib Related Video ke video panjangnya. Shorts
adalah corong, bukan jalur YPP utama; jalur jam tayang long-form yang
dikejar. Gaya overlay registri (48 Punch Captions, 49 Karaoke Subs,
50 Callout Kit) adalah lapisan caption Shorts baku.

Format vertikal memakai disiplin proyek Wealthnest yang sudah
terbukti (catatan Adryan 2026-12-11 05:47 WIB): safe zone 1080×1920,
teks esensial x=90..990, tidak ada yang esensial di bawah y=1530,
rail kanan bawah bebas untuk tombol UI, caption chunked terbaca di
layar ponsel; lalu ditambah format sesuai niche di atasnya.
Wealthnest tetap proyek terpisah; yang dipinjam disiplin format
vertikalnya, bukan identitas atau aturannya. Short corong masuk
syarat stabil S2 dan gerbang G20 (§3), bukan pekerjaan sesudah
peluncuran.

### 2.3 Analytics baku

Sistem evaluasi dari strategi Anatomi Pasar berlaku untuk keenam
niche, dengan benchmark disesuaikan per niche sesudah data nyata ada:

- **Ritual mingguan 20 menit:** CTR browse/suggested, retensi 30 detik
  pertama, AVD, sumber traffic, video terlemah.
- **Pohon keputusan:** impression tinggi + CTR < 4% → ganti
  thumbnail/judul lewat Test & Compare, tunggu 72 jam; CTR tinggi +
  retensi awal anjlok → perbaiki hook video berikutnya, bukan
  thumbnail; keduanya rendah → topik/sudut terlalu umum, evaluasi
  packaging first-nya.
- **Ritual bulanan 60 menit:** pilar terkuat/terlemah, protokol
  penyelamatan 3 video terlemah, keputusan seri lanjutan.
- Angka benchmark strategi (CTR 6,5–8,5%, AVD > 50%, target 90 hari)
  adalah **target transkrip, bukan janji hasil**, dan hanya dipakai
  sebagai tolok evaluasi.

### 2.4 Aturan gaya baru

Gaya di luar 63 registri hanya masuk lewat alur gaya milik sendiri
(QC §10.4): rencana tertulis, frame dari kode nyata, contoh 15–30
detik bermusik dan ber-SFX, perbandingan berdampingan, vonis Adryan,
lalu masuk registri nomor berikutnya dengan kata dan kode sendiri.
Satu gaya baru per produksi yang membutuhkannya; tidak ada porting
massal. Kandidat ekspansi yang sudah tercatat (Investigasi Visual,
Briefing Satelit, Data Fisik, LiDAR/thermal/radar, ilustrasi pensil
sains, cat air, iluminasi emas, ukiran tembaga) dinilai ulang
terhadap enam niche ini saat giliran niche-nya tiba, bukan dibangun
di muka.

### 2.5 Manajemen risiko multi-kanal

Enam kanal di bawah satu akun AdSense (akun AdSense terpisah per
kanal dilarang kebijakan), tiap kanal Brand Account sendiri, tidak
saling promosi paksa antar-niche yang audiensnya berbeda. Aturan
isolasi risiko:

- **Upload unlisted minimal H-2** sebelum tayang untuk video niche
  berisiko (terutama niche 4 dan topik kriminal/politik niche mana
  pun): cek ikon dolar hijau/kuning dan status pembatasan sebelum
  publik, perbaiki kemasan/isi selagi belum tayang.
- Satu kanal terkena masalah kebijakan berat tidak otomatis
  menenggelamkan lima lainnya bila Brand Account, identitas, dan
  riwayat kepatuhannya terpisah rapi; yang menyatukan risiko adalah
  akun AdSense, jadi pelanggaran berulang di kanal mana pun
  diperlakukan sebagai risiko portofolio, bukan risiko kanal itu
  saja.
- Daftar merah topik niche 4 ada di §7 dan berlaku sebagai pagar
  portofolio: topik daftar merah tidak dipindah ke niche lain untuk
  mengakali pagarnya.

---

## 3. Gerbang QC bersama G1–G20

Ringkasan mengikat dari `fase2/QC-FORMAT-PANJANG.md` untuk G1–G19;
bunyi lengkap dan metode ukurnya di dokumen itu. G20 ditambahkan
revisi v1.1 dari audit. QC khusus niche (§4–§9)
**menambah**, tidak mengurangi.

| Gerbang | Isi |
|---|---|
| G1 | Sapu teks tingkat A (10 dtk pertama, transisi/kartu bab, 10 dtk terakhir, tiap ≤0,25 dtk): nol glif cacat/tertindih |
| G2 | Sapu teks tingkat B (tiap 1 dtk + frame mapan + pergantian adegan): nol glif cacat |
| G3 | Paham bisu per bab: stills bab bisa dipahami tanpa naskah |
| G4 | Offset A/V ≤ 40 ms di setiap sambungan chunk (korelasi silang) |
| G5 | Sambungan chunk bersih: tanpa klik, tanpa hening tak disengaja > 200 ms |
| G6 | Kesinambungan warna/font antar-chunk identik |
| G7 | Durasi total dalam kelas niche (§4–§9; kelas dasar spesifikasi 5–8 menit, niche boleh menetapkan kelasnya sendiri di blueprint ini) |
| G8 | Total frame gabungan = jumlah frame chunk di manifes |
| G9 | Audio gabungan AAC re-encode, bukan stream-copy |
| G10 | Sidik jari struktur tercatat dan beda dari video sebelumnya kanal itu |
| G11 | Anti-slide pra-render: tidak ada frame terbaca sebagai slide presentasi |
| G12 | Kemasan jujur: angka kartu bab = angka isi; klaim kartu ⊆ isi |
| G13 | VO semua segmen terkunci vonis telinga Adryan lewat batch per bab/audio utuh berpenanda segmen (tanpa audit) |
| G14 | Musik di bawah narasi di seluruh video, ducking tidak memompa |
| G15 | Master 1920×1080, 30 fps, H.264 + AAC |
| G16 | Segmen mesin lain (bila ada) parameter identik + lulus G6; cabang Kaggle ditutup negatif final |
| G17 | Keterbacaan teks layar terdaftar: tampil ≥ maks(1,0 dtk; kata × 0,35 dtk) |
| G18 | Berkas fakta menutup semua klaim narasi dan layar |
| G19 | Satu timeline JSON; selisih cue gambar/bunyi pada hit point = 0 ms |
| G20 | QC vertikal 9:16 Short corong: safe zone UI Shorts bersih (rail kanan dan bawah bebas teks/angka penting, disiplin vertikal Wealthnest), hook ≤ 3 detik, caption terbaca di layar ponsel |

**Gerbang sinkron VO–beat umum (terkunci 2026-12-11, insiden
Tambora, berlaku semua niche dan semua mesin render, bukan hanya
Vox-Documentary):** (1) kepala setiap take VO dicek transkrip ASR
detik awalnya sebelum campuran untuk kebocoran instruksi gaya TTS
yang ikut terucap; ini cek kebocoran, bukan audit kualitas take,
aturan satu generate tanpa audit tidak berubah; segmen bocor dibuang
di titik hening sebelum narasi mulai, tanpa generate ulang.
(2) Beat/cue visual wajib diturunkan dari alignment kata/kalimat
VO yang sebenarnya; beat durasi seragam dilarang di semua gaya.
(3) QC onset kalimat terhadap titik potong visual sebelum kirim;
potong visual memimpin kata kuncinya sekitar 0,25 detik.
G4 hanya mengukur offset sambungan chunk dan G19 hanya kesamaan
cue antar-mesin, keduanya tidak menggantikan gerbang ini.

Urutan menjalankan: pra-render G11/G10/G17/G18/G19 → per chunk
G6/G5/G1/G2 → sesudah gabung G8/G9/G4/G7/G15 → per bab G3/G12/G14 →
Short corong G20 → tanda tangan akhir semua gerbang tercatat.

---

### Peta gaya terkunci per niche (keputusan Adryan 2026-12-11 16:42 WIB)

Tiap niche mempunyai tulang punggung gaya sendiri; gaya pendukung
dipinjam untuk beat tertentu, bukan mengganti identitas niche.
Peta ini mengunci pilihan gaya, bukan menyatakan S1 niche mana pun
lulus: contoh gaya tiap niche tetap menunggu vonis Adryan.

| Niche | Tulang punggung | Pendukung |
|---|---|---|
| Dokumenter sejarah non-ekonomi | Vox-Documentary hybrid (rekonstruksi sinematik) | HyperFrames/GSAP/three r187/sculta untuk peta, medan, skala, mekanisme, data; 05/63/27/28/56 lapisan arsip |
| Anatomi Pasar | 37 Market Tape + 05 Data Story | 30 Evidence Board forensik kasus, 63 Meja Cahaya Arsip dokumen, 28 Timeline Rail kronologi, 34 Swiss Grid tabel; sculta objek pasar dibedah |
| Dongeng misteri & horor | 58 Shadow Puppets + 59 Visual Novel | Rekonstruksi sinematik Vox adegan manusia, 61 Woodcut Tale, 31 Storybook gelap, 57 VHS Camcorder, 30 Evidence Board penyelidikan |
| Forensik Hukum & Data Publik | 30 Evidence Board + 28 Timeline Rail | 27 Parchment Map wilayah, 05 Data Story angka publik, 63 Meja Cahaya Arsip, 34 Swiss Grid |
| AI praktis bisnis & produktivitas | 04 Software Walkthrough + 03 Clean Tech | 21 Product Turntable alat, 01 Creator Motion Graphics, 24 Blueprint arsitektur alur, 33 Terminal momen perintah |
| Psikologi & filsafat praktis | 45 Quote Cinema + 31 Storybook | 08 Clay Diorama metafora benda nyata, 02 Chalk Talk penjelasan, 43 Myth or Fact klaim diuji, 34 Swiss Grid distribusi eksperimen |

---

## 4. Niche 1 — Anatomi Pasar

Forensik pasar modal, hukum, dan psikologi berbasis data. Strategi
lengkapnya di `STRATEGI-KANAL-BARU.md` (identitas, lima pilar
berbobot 40/25/20/10/5 untuk 90 hari pertama, 100 ide, 20 packaging,
rencana 90 hari); seksi ini menetapkan sistem produksinya.

- **Format dan durasi:** long-form 16:9, **12–16 menit** (kelas G7
  niche ini, lebih panjang dari kelas dasar 5–8 menit demi jam tayang
  dan mid-roll; konsekuensinya bab 6–10, segmen 20–35). Satu video
  per minggu saat berjalan.
- **Gaya visual terkunci:** **37 Market Tape + 05 Data Story**
  sebagai tulang punggung (peta gaya 2026-12-11 16:42 WIB),
  **63 Meja Cahaya Arsip** dokumen, **30 Evidence Board** bab forensik kasus,
  **28 Timeline Rail** untuk kronologi aksi korporasi, **34 Swiss
  Grid** untuk tabel distribusi yang harus dingin dan terbaca.
  Identitas strategi: editorial-investigatif gelap `#111418`, aksen
  merah marun anomali, hijau zamrud sinyal valid. **Contoh gaya baru
  yang perlu dibuktikan:** satu contoh 15–30 detik "meja bukti pasar"
  (grafik distribusi hidup di atas meja arsip + dokumen prospektus
  disorot) berdampingan dengan gaya 05 polos, vonis Adryan — ini S1
  niche ini. Grafik data dibuat sendiri (Python/Matplotlib/Plotly
  tema gelap) dan masuk sebagai aset adegan, bukan tangkapan layar
  platform.
- **Struktur naskah:** hook 30 detik (janji judul → pratinjau satu
  angka hasil scraping → open loop) → aturan uji yang adil → bukti
  data → kasus/dokumen hukum → penjelasan psikologis → batas hukum
  dan risiko → penutup menyambung video pasangan seri. Pergantian
  lapisan tiap 60–90 detik: klaim/mitos → bukti grafik → dokumen →
  psikologi.
- **Signature proof:** minimal satu per video — backtest historis
  dengan aturan uji dinyatakan di layar (periode, semesta saham,
  biaya, survivorship), distribusi anomali hasil scraping sendiri,
  atau sorotan pasal POJK/halaman prospektus resmi. Metodologi cukup
  terbuka untuk diaudit penonton; kode mentah tampil maksimal 3–5
  detik.
- **Sumber data:** data historis BEI/IHSG hasil scraping sendiri,
  keterbukaan informasi BEI, prospektus dan laporan keuangan emiten,
  POJK dan UU Pasar Modal, putusan pengadilan. Setiap angka masuk
  berkas fakta dengan sumber dan penopangnya (G18).
- **Pagar hukum/kebijakan:** edukasi dan riset data, **bukan
  rekomendasi beli/jual, bukan sinyal, tanpa janji profit**;
  disclaimer di awal video dan deskripsi. Konsentrasi/anomali bukan
  bukti manipulasi; tuduhan tidak mendahului dokumen resmi —
  bingkai investigatif boleh, menuduh emiten/investor bernama tanpa
  dokumen resmi tidak boleh. Membership riset berkala dan kelas
  analisis saham tertentu tidak masuk sistem ini (mendekati nasihat
  investasi berizin OJK); produk digital edukasi umum boleh.
  Sponsor sekuritas hanya dengan aturan penolakan dan pengungkapan
  konflik tertulis sebelum kanal menerima sponsor pertama.
- **VO:** faceless suara niche ini satu generate tanpa audit (§2.1 butir 6).
  Istilah asing dan ticker diberi varian TTS di naskah; pengucapan
  divonis telinga Adryan pada take.
- **Musik dan SFX:** skor orisinal per bab, karakter tegang-tenang
  (senar rendah, piano jarang); SFX real-sfx untuk kertas, stempel,
  bunyi bursa dari pustaka berlisensi; earshot untuk bunyi
  antarmuka/data yang belum ada. Tidak ada bunyi "cuan" kartun.
- **Packaging dan thumbnail:** packaging first 5 judul + 2 sketsa;
  thumbnail maksimal 3–4 kata, satu grafik mencolok atau dokumen
  disorot, kontras tinggi; Test & Compare 2–3 opsi mulai video
  ketiga. Judul boleh tajam berbentuk pertanyaan/eksperimen teruji;
  judul hasil ("hanya 2 yang untung") hanya bila angka itu hasil uji
  sungguhan di video itu.
- **Shorts corong:** 3 per minggu (Selasa/Kamis/Sabtu 18.30 WIB pada
  rencana strategi), satu temuan data per Short, hook ulang vertikal,
  Related Video wajib.
- **QC khusus niche:** (a) aturan uji backtest dinyatakan dan cocok
  dengan hitungan di berkas fakta; (b) angka judul/thumbnail/kartu =
  angka isi (G12 diperketat ke kemasan luar); (c) disclaimer tampil
  dan terbaca (G17); (d) tidak ada nama emiten/investor dituduh
  melampaui dokumen resmi yang ditampilkan; (e) grafik sumbu dan
  satuan benar, tidak memotong sumbu untuk membesarkan efek.
- **Irama produksi realistis:** 1 long-form 12–16 menit + 3 Shorts
  per minggu. Beban acuan strategi 7 jam 50 menit/minggu adalah
  alokasi transkrip untuk alur manual; beban mesin agen kita diukur
  pada video uji (S4) dan irama dikunci dari angka itu. Riset data
  adalah tahap terberat niche ini; dataset 4 video pertama
  dikumpulkan sekaligus di muka.
- **Uji stabilitas:** contoh gaya "meja bukti pasar" 15–30 detik
  (S1) → satu video uji utuh dari ide Tier 1 strategi dengan
  signature proof backtest sungguhan (S2) → QC G1–G20 + QC khusus
  (S3) → catatan beban per tahap (S4) → vonis Adryan (S5).
  **Belum terbukti:** seluruhnya sebagai niche; yang terbukti baru
  bahasa dokumenter data di bawahnya.

## 5. Niche 2 — Dokumenter sejarah non-ekonomi

Sejarah yang lainnya: peristiwa, tokoh, teknologi, perang, kota,
peradaban — bukan sejarah ekonomi/uang. Formatnya yang paling
terbukti di Vexy; niche-nya yang belum.

- **Pola hybrid terkunci (keputusan Adryan 2026-12-11 15:40 WIB):**
  Vox-Documentary (repo Adryan `aryarifki/Vox-Documentary`) adalah
  tulang punggung editorial dan visual rekonstruksi sinematik niche
  ini: struktur hook, beat visual 4–5 detik terkunci gagasan narasi,
  mini-turn, riset per klaim, kartu kontinuitas, QC anakronisme, dan
  disiplin cue/mixing suara. HyperFrames, GSAP, three r187, dan
  sculta menangani peta, medan, skala, mekanisme, garis waktu, dan
  data. Chunk kedua jalur disambung profil master yang sama
  (1920×1080, 30 fps) dan diverifikasi frame eksak. Teks layar
  minimal berbasis fakta, bukan nol teks mutlak: label rekonstruksi,
  tanggal, dan nama tempat tampil bila membawa fakta yang tidak
  terbaca dari gambar; teks dekoratif dilarang. VO tetap suara niche
  Gemini satu generate tanpa audit; VO Kokoro/Parler/ElevenLabs dari
  Vox tidak diadopsi. Aset musik/SFX bawaan Vox tidak dipakai
  sebelum lisensinya terverifikasi per berkas; skor orisinal dan
  real-sfx/earshot tetap jalur produksi.
- **Gerbang sinkron VO–beat (terkunci 2026-12-11, insiden Tambora
  v1/v2):** (1) Kepala VO wajib dicek transkrip ASR detik awal
  sebelum campuran untuk kebocoran instruksi gaya TTS yang ikut
  terucap; ini cek kebocoran, bukan audit kualitas take, aturan satu
  generate tanpa audit tidak berubah. Kepala bocor dibuang di titik
  hening sebelum kalimat pertama, bukan ditutup pad. (2) Beat visual
  wajib diturunkan dari alignment kata/kalimat VO yang sebenarnya
  (align.py/WORDS.tsv, dijangkar silence-detect), dilarang durasi
  beat seragam; potong visual memimpin kata kunci beat sekitar
  0,2–0,3 detik. (3) QC sinkron sebelum kirim: onset kalimat hasil
  ASR pada berkas final dibandingkan titik potong beat, selisih
  dicatat di laporan produksi; beat yang gambarnya tidak cocok
  dengan kalimat yang sedang diucapkan = gagal, render ulang.
- **Folder artifact kontinuitas (ASUMSI, menunggu koreksi Adryan):**
  struktur persis folder artifact Adryan belum dijelaskan, jadi
  struktur wajar berikut dipakai sementara per produksi di
  `artifact-<produksi>/`: `STYLE_LOCK.md` (palet, lensa, cahaya,
  grain, larangan), `TOKOH.md` + gambar referensi tokoh berulang,
  `KOSTUM.md`, `LOKASI.md` + referensi lokasi, `ERA.md` (material
  culture, arsitektur, teknologi yang boleh/tidak boleh tampil),
  `PROMPT-PER-BEAT.md`, dan gambar terpilih per beat. Setiap prompt
  generate wajib mengacu kartu yang relevan; gambar diperiksa
  anakronisme, huruf palsu, dan konsistensi sebelum render. Struktur
  ini asumsi GRIM dari repo Vox, bukan pola Adryan yang terkonfirmasi.

- **Format dan durasi:** long-form 16:9, **8–14 menit** (kelas G7
  niche ini; pilot 7 menit 17 detik membuktikan ujung bawahnya,
  topik sejarah besar menuntut ujung atas). Satu video per minggu
  saat berjalan, dua minggu sekali bila riset sumber primer berat.
- **Gaya visual:** **05 Data Story** meja arsip berkesinambungan
  (terbukti, divonis dokumenter), **63 Meja Cahaya Arsip** untuk
  dokumen dibaca tembus cahaya, **27 Parchment Map** untuk peta dan
  wilayah, **28 Timeline Rail** kronologi, **56 Doc Cinema** lapisan
  arsip, **58 Shadow Puppets** dan **61 Woodcut Tale** untuk babak
  cerita rakyat/sejarah Nusantara, **31 Storybook** untuk sejarah
  yang diceritakan sebagai dongeng dewasa. Data hidup di benda
  (timbangan, cap, lapisan kertas, peta menyala), teks hanya stempel
  arsip kecil pada benda; dilarang kartu judul bertumpuk, bullet,
  teks melayang, panel dashboard, ikon datar, transisi slide,
  menampilkan ulang kalimat narasi. **Contoh gaya baru yang perlu
  dibuktikan:** satu contoh 15–30 detik topik non-ekonomi (mis.
  peta/artefak perang atau teknologi) membuktikan bahasa meja arsip
  tidak terasa ekonomi; kandidat ekspansi ukiran tembaga dan
  iluminasi emas dinilai di sini bila topik membutuhkannya.
- **Struktur naskah:** pembuka satu benda/momen konkret → dunia
  sebelum peristiwa → belokan → akibat berantai → sisa yang masih
  hidup hari ini. Jangkar konkret terverifikasi per bab; rekonstruksi
  berlabel di layar.
- **Signature proof:** satu artefak/dokumen/peta yang dibedah di meja
  arsip per video, dengan sumber primer atau sekunder kuat dicatat
  di berkas fakta; perbandingan "yang dikira orang vs yang
  ditunjukkan dokumen" adalah bentuk khasnya.
- **Sumber data:** arsip dan museum, dokumen primer terbitan,
  literatur sejarah akademik, foto domain publik atau CC BY/CC
  BY-SA terverifikasi dengan kredit di frame. Tanggal, nama, dan
  angka korban/ukuran wajib dua sumber bila dipersengketakan, dan
  persengketannya dinyatakan di narasi.
- **Pagar hukum/kebijakan:** akurasi sejarah adalah pagar utama;
  topik sensitif (peristiwa 1965, konflik komunal, tokoh yang masih
  hidup/keluarganya) memakai sumber resmi dan akademik, tanpa
  tuduhan melampaui dokumen, tanpa glorifikasi kekerasan. Foto
  arsip berlisensi jelas per berkas. Rekonstruksi visual selalu
  berlabel rekonstruksi.
- **VO:** faceless suara niche ini satu generate tanpa audit; nama asing diberi
  varian TTS, vonis telinga Adryan.
- **Musik dan SFX:** skor orisinal per bab (bahasa musik yang sudah
  lolos vonis di contoh gaya 05); SFX real-sfx foley arsip (kertas,
  logam, kayu, lonceng) dari pustaka berlisensi, earshot untuk bunyi
  benda yang belum ada. Musik pilot lama (loop latar) tidak dipakai
  lagi; produksi niche ini lahir dengan skor orisinal.
- **Packaging dan thumbnail:** packaging first; thumbnail satu benda
  hero + maksimal 4 kata; judul berbentuk pertanyaan/momen, bukan
  daftar fakta. Test & Compare mulai video ketiga.
- **Shorts corong:** 2–3 per video, satu artefak atau belokan
  sejarah per Short, Related Video wajib.
- **QC khusus niche:** (a) setiap tanggal/nama/angka cocok berkas
  fakta; (b) label rekonstruksi tampil dan terbaca; (c) kredit foto
  di frame; (d) tidak ada anakronisme visual yang disengaja tanpa
  label; (e) peta batas wilayah sesuai zamannya atau dinyatakan
  perkiraan.
- **Irama produksi realistis:** 1 video 8–14 menit per minggu; riset
  sumber adalah tahap terberat, render terbukti. Beban diukur ulang
  pada video uji non-ekonomi karena pilot ekonomi tidak otomatis
  mewakili riset sejarah lain.
- **Uji stabilitas:** contoh gaya non-ekonomi 15–30 detik (S1) →
  satu video uji utuh topik sejarah non-ekonomi dengan skor orisinal
  sejak lahir (S2) → QC penuh (S3) → beban terukur (S4) → vonis
  Adryan (S5). **Sudah terbukti:** format, gaya 05/63, pipa, QC,
  skor. **Belum terbukti:** niche non-ekonominya sendiri.

## 6. Niche 3 — Dongeng animasi misteri dan horor

Cerita animasi misteri dan horor untuk penonton umum/dewasa, bukan
konten anak: tidak ditandai made for kids, tidak memakai bahasa
anak. Ini niche dengan jarak terjauh dari yang sudah terbukti,
karena ia menuntut karakter konsisten dan ketegangan yang dibangun,
bukan data yang ditampilkan.

- **Format dan durasi:** long-form 16:9, **8–15 menit** per cerita
  (kelas G7 niche ini), satu cerita utuh per video atau seri
  bersambung dengan akhir bab menggantung yang jujur. Satu video per
  minggu saat berjalan; seri pendek 2–3 bagian untuk cerita besar.
- **Gaya visual terkunci:** **58 Shadow Puppets + 59 Visual Novel**
  sebagai tulang punggung (peta gaya 2026-12-11 16:42 WIB; resonansi
  Indonesia terkuat, bayangan bahasa horor alami), rekonstruksi
  sinematik Vox adegan manusia, **61 Woodcut Tale** ukiran gelap,
  **31 Storybook** varian gelap, **57 VHS Camcorder** lapisan rekaman
  ditemukan, **30 Evidence Board** untuk misteri penyelidikan,
  **26 Comic Panels** untuk ritme panel tegang. **Contoh gaya baru
  yang wajib dibuktikan sebelum apa pun:** satu contoh 15–30 detik
  adegan tegang utuh (karakter konsisten antarshot, kamera bergerak
  satu ruang, satu momen takut tanpa jumpscare murah) berdampingan
  dengan gaya dasarnya, vonis Adryan. Tanpa S1 ini niche tidak
  bergerak; konsistensi karakter adalah risiko teknis nomor satu
  dan harus dibuktikan, bukan dijanjikan.
- **Struktur naskah:** pembuka in medias res satu momen salah →
  dunia normal yang retak → penyelidikan/pelarian dengan petunjuk
  adil (penonton bisa menebak, tidak ditipu) → pengungkapan →
  harga yang dibayar tokoh → sisa yang tidak selesai. Cerita
  orisinal atau adaptasi folklor domain publik; sumber folklor
  dicatat, karangan dinyatakan karangan.
- **Signature proof:** bentuk khas niche ini adalah **satu adegan
  takut yang dibangun murni dari bahasa visual kanal** (bayangan,
  suara, ruang) tanpa stok jumpscare — bukti orisinalnya adalah
  arah seni dan konsistensi karakter yang bisa dikenali penonton
  sebagai milik kanal ini. Untuk misteri berbasis kasus nyata,
  signature proof kembali ke dokumen: berkas fakta dan label
  rekonstruksi berlaku penuh.
- **Sumber data:** folklor dan legenda Nusantara domain publik,
  cerita orisinal, kasus nyata hanya dari dokumen resmi/berita
  terverifikasi dengan nama disamarkan bila perlu.
- **Pagar hukum/kebijakan:** bukan made for kids dan tidak
  dipasarkan ke anak; kekerasan/gore digambarkan lewat bayangan
  dan akibat, bukan detail grafis (keramahan iklan dan kebijakan
  kekerasan grafis); tidak menuduh orang/tempat nyata berhantu atau
  berbuat jahat tanpa dokumen; tempat nyata yang disebut mendapat
  perlakuan hormat, tanpa ajakan mendatangi lokasi berbahaya;
  peringatan konten singkat di pembuka bila tema berat (bunuh diri,
  kekerasan seksual tidak digambarkan). Cerita adaptasi karya
  berhak cipta dilarang; folklor domain publik dan orisinal saja.
- **VO:** faceless suara niche ini satu generate tanpa audit. Ini niche paling
  menuntut VO: tempo horor hidup dari jeda naskah, bukan suntingan
  tempo (micro time-stretch tetap dilarang). Dialog tokoh dibedakan
  lewat penulisan dan jeda, bukan ganti suara, kecuali Adryan
  memutuskan lain sesudah video uji. Vonis telinga Adryan menentukan
  apakah satu suara cukup untuk cerita berdialog.
- **Musik dan SFX:** skor orisinal per bab karakter gelap (dengung
  senar rendah, nada tunggal jarang, hening yang disengaja); SFX
  adalah pencerita utama niche ini — real-sfx untuk foley nyata
  (langkah, pintu, hujan, napas dari pustaka berlisensi), earshot
  untuk bunyi yang belum ada dan tidak boleh terdengar stok.
  Keheningan terukur adalah alat resmi; G5 (hening tak disengaja)
  dibedakan dari hening disengaja yang tercatat di timeline.
- **Packaging dan thumbnail:** packaging first; thumbnail satu
  siluet/benda salah + maksimal 3 kata; judul pertanyaan misteri
  tanpa membocorkan pengungkapan dan tanpa clickbait isi (G12).
  Tidak ada wajah berteriak stok.
- **Shorts corong:** 2–3 per video, satu momen tegang 35–55 detik
  yang berdiri sendiri dan menggantung ke video panjang, Related
  Video wajib. Shorts horor tidak memakai jumpscare volume keras.
- **QC khusus niche:** (a) konsistensi karakter antarshot (rupa,
  pakaian, skala) disapu per bab; (b) petunjuk misteri adil —
  pengungkapan bisa ditelusur balik ke petunjuk yang tampil;
  (c) tidak ada jumpscare yang hanya mengandalkan volume; level
  puncak SFX terukur di bawah batas yang ditetapkan video uji;
  (d) label karangan/adaptasi folklor tampil; (e) paham bisu G3
  diperketat: ketegangan terbaca tanpa suara.
- **Irama produksi realistis:** 1 video 8–15 menit per minggu adalah
  target sesudah stabil; sebelum itu niche ini yang paling lambat
  karena aset karakter dan adegan dibangun per cerita. Beban
  diukur pada video uji; bila beban per menitnya dua kali niche
  dokumenter, irama resmi niche ini dua minggu sekali, diputuskan
  dari angka S4, bukan dipaksakan mingguan.
- **Uji stabilitas:** contoh gaya adegan tegang 15–30 detik (S1,
  gerbang terberat niche ini) → satu cerita uji utuh 8–15 menit
  plus satu Short corong (S2) → QC penuh + QC khusus (S3) → beban
  dan biaya terukur (S4) → vonis Adryan, termasuk vonis satu suara
  Algieba untuk dialog (S5). **Belum terbukti:** seluruhnya.
- **Kriteria pivot/kill:** bila dalam dua iterasi S1 (maksimal dua
  hari kerja) konsistensi karakter antarshot atau dialog satu suara
  suara niche ini tidak lolos vonis Adryan, niche ini langsung pivot ke format
  monolog arsip/bayangan (shadow silhouette) tanpa dialog banyak
  tokoh, dan S1 diulang untuk format pivot itu. Tidak ada iterasi
  ketiga mengejar format yang sama; waktu stabilisasi tidak boleh
  disedot satu niche tanpa ujung.

## 7. Niche 4 — Forensik Hukum dan Data Publik Sehari-hari

Membongkar bagaimana aturan, anggaran, dan data publik menyentuh
hidup sehari-hari: pola putusan, hak pekerja dan konsumen, layanan
publik, kebijakan yang terasa di dompet dan antrean. Bukan kanal
berita harian dan bukan kanal partisan.

**Nama final terkunci (keputusan Adryan 2026-12-11 05:48 WIB):
Forensik Hukum dan Data Publik Sehari-hari, hukum saja, bukan
politik-hukum.** Politik masuk hanya lewat data kebijakan dan
putusan resmi, bukan forensik politik partisan. Alasannya: kata
politik di nama mengundang penonton dan pelapor partisan, menaikkan
risiko limited ads, mass reporting, dan tuduhan pencemaran nama
baik, padahal isi niche ini memang hukum dan data publik; bingkai
hukum menjaga janji kanal tetap prosedural dan bisa dibuktikan
dokumen, dan kebijakan publik tetap bisa dibedah penuh lewat pasal,
anggaran, dan putusannya. Pagar §7 berlaku penuh.

- **Format dan durasi:** long-form 16:9, **10–16 menit** (kelas G7
  niche ini). Satu video per minggu saat berjalan; topik mengikuti
  isu publik yang berumur panjang, bukan kejar berita hari ini.
- **Gaya visual terkunci:** **30 Evidence Board + 28 Timeline Rail**
  sebagai tulang punggung (peta gaya 2026-12-11 16:42 WIB),
  **27 Parchment Map** wilayah, **05 Data Story** angka publik,
  **63 Meja Cahaya Arsip** dokumen resmi, **34 Swiss Grid** tabel dingin, **52 Headline Backdrop**
  dan **46 Breaking Desk** hanya sebagai lapisan kutipan berita
  berlabel sumber, bukan bahasa utama. **Contoh gaya baru yang
  perlu dibuktikan:** satu contoh 15–30 detik "meja bukti publik"
  (satu dokumen resmi + satu distribusi data warga) berdampingan
  dengan gaya 30/63, vonis Adryan.
- **Struktur naskah:** satu pengalaman warga konkret → aturan yang
  mengaturnya (pasal ditampilkan) → data bagaimana aturan itu
  bekerja nyata → celah antara bunyi aturan dan praktik → apa yang
  bisa dilakukan penonton secara sah. Setiap video berakhir pada
  kegunaan praktis, bukan kemarahan.
- **Signature proof:** satu analisis data publik orisinal per video
  — scraping/olah data terbuka (putusan pengadilan, anggaran,
  statistik resmi, tarif layanan) menjadi distribusi yang belum
  pernah ditampilkan kanal lain, atau sorotan pasal resmi yang
  menentukan nasib kasusnya.
- **Sumber data:** peraturan perundang-undangan dan putusan
  pengadilan resmi, data terbuka pemerintah (BPS, kementerian,
  pemda), dokumen anggaran publik, laporan lembaga resmi. Berita
  hanya penunjuk jalan menuju dokumen; klaim berdiri di dokumen.
- **Pagar hukum/kebijakan:** pagar terberat kedua sesudah Anatomi
  Pasar. Tidak menuduh pejabat/lembaga/orang bernama berbuat jahat
  melampaui dokumen resmi; konsentrasi dan pola bukan bukti niat
  jahat. Bukan nasihat hukum per kasus: edukasi hukum umum +
  disclaimer, arahkan ke advokat/lembaga bantuan hukum untuk kasus
  pribadi. Netralitas prosedural: kritik kebijakan berbasis data
  boleh, kampanye partisan dan serangan personal tidak. Isu pemilu
  mengikuti kebijakan YouTube dan hukum pemilu yang berlaku saat
  produksi; topik kriminal dibatasi iklan (limited ads) diperhitungkan
  sejak packaging. Data pribadi warga tidak ditampilkan; data
  publik diagregasi.
- **Daftar merah (no-go list) niche ini:** kasus pidana yang belum
  inkracht dibahas sebagai tuduhan terhadap terdakwa bernama; isu
  SARA; tuduhan terhadap individu yang masih hidup tanpa putusan
  atau dokumen resmi; materi kampanye/serangan personal politisi;
  data pribadi warga dari kebocoran data. Topik daftar merah tidak
  masuk produksi dan tidak dipindah ke niche lain. Video niche ini
  wajib upload unlisted minimal H-2 untuk cek ikon dolar (§2.5).
- **VO:** faceless suara niche ini satu generate tanpa audit; istilah hukum
  diterjemahkan satu kalimat konkret sesudah disebut.
- **Musik dan SFX:** skor orisinal per bab karakter tenang-tegas;
  SFX real-sfx kertas/stempel/antrean dari pustaka berlisensi,
  earshot untuk bunyi antarmuka layanan publik. Tanpa musik
  "breaking news" sensasional.
- **Packaging dan thumbnail:** packaging first; thumbnail satu
  dokumen/angka publik + maksimal 4 kata; judul berbentuk hak,
  biaya, atau celah aturan yang terasa sehari-hari. Judul menuduh
  ("pejabat X mencuri") dilarang tanpa putusan/dokumen yang
  menyatakan itu di isi.
- **Shorts corong:** 3 per minggu, satu hak atau satu angka publik
  per Short, Related Video wajib.
- **QC khusus niche:** (a) setiap pasal dikutip persis dan cocok
  berkas fakta; (b) tidak ada tuduhan bernama melampaui dokumen;
  (c) disclaimer edukasi hukum tampil terbaca; (d) data publik
  bertanggal — versi data dinyatakan di layar, data basi tidak
  disajikan sebagai hari ini; (e) agregasi data warga tidak bisa
  membalik ke individu.
- **Irama produksi realistis:** 1 long-form + 3 Shorts per minggu;
  riset dokumen dan pembersihan data publik adalah tahap terberat.
  Dataset putusan/anggaran dibangun sekali dan dipakai berulang
  lintas video, dicatat sebagai aset niche.
- **Uji stabilitas:** contoh gaya "meja bukti publik" 15–30 detik
  (S1) → satu video uji utuh dengan signature proof data publik
  orisinal (S2) → QC penuh + QC khusus (S3) → beban terukur (S4) →
  vonis Adryan (S5). **Belum terbukti:** seluruhnya sebagai niche;
  bahasa dokumennya berbagi fondasi dengan niche 1 dan 2.

## 8. Niche 5 — AI praktis untuk bisnis dan produktivitas

Automasi data, scraping, dan AI yang benar-benar dipakai kerja dan
bisnis: alur kerja nyata, hasil terukur, tanpa janji sulap. Niche
pencarian evergreen; penonton datang membawa masalah.

- **Format dan durasi:** long-form 16:9, **8–14 menit** (kelas G7
  niche ini), satu masalah → satu alur kerja selesai per video.
  Satu sampai dua video per minggu saat berjalan; niche ini yang
  paling ringan risetnya dan paling cepat basi alatnya.
- **Gaya visual terkunci:** **04 Software Walkthrough + 03 Clean Tech**
  sebagai tulang punggung (peta gaya 2026-12-11 16:42 WIB),
  **21 Product Turntable** alat, **01 Creator Motion Graphics**
  untuk pembuka dan ringkasan, **24 Blueprint** untuk arsitektur
  alur, **23 Marker Board** untuk penjelasan konsep, **33 Terminal**
  hanya untuk momen perintah yang memang perlu dilihat. Rekaman
  layar alur kerja nyata adalah aset utama dan masuk sebagai trek
  video komposit (keluarga K4 terbukti deterministik); data contoh
  selalu data dummy berlabel. **Contoh gaya baru yang perlu
  dibuktikan:** satu contoh 15–30 detik alur kerja nyata dari
  masalah ke hasil dalam bahasa visual kanal (bukan rekaman layar
  mentah berjam-jam), berdampingan dengan gaya 04 polos, vonis
  Adryan.
- **Struktur naskah:** masalah dan biaya manualnya → alur kerja
  langkah demi langkah di layar → hasil terukur (waktu, biaya,
  galat) → batas dan kegagalan jujur alatnya → templat/berkas yang
  bisa ditiru penonton. Versi alat dan tanggal uji dinyatakan di
  awal; video yang alatnya berubah besar mendapat catatan
  pembaruan, bukan dibiarkan menyesatkan.
- **Signature proof:** satu alur kerja yang benar-benar dijalankan
  dan diukur sendiri per video — sebelum/sesudah dengan angka
  waktu dan hasil nyata dari data dummy atau data publik. Klaim
  "hemat sekian jam" hanya dari pengukuran itu.
- **Sumber data:** dokumentasi resmi alat, uji sendiri tercatat
  (versi, tanggal, pengaturan), harga resmi bertanggal. Perbandingan
  alat memakai tugas yang sama persis.
- **Pagar hukum/kebijakan:** tidak mengajarkan scraping yang
  melanggar ketentuan layanan atau hukum (data pribadi, paywall,
  akses tanpa izin); contoh scraping hanya data publik yang
  diizinkan dan menghormati robots/ketentuan situs, dinyatakan di
  video. Afiliasi dan sponsor alat diungkapkan di awal dan
  deskripsi; alat sponsor tetap diuji dengan tugas yang sama dan
  kegagalannya tetap ditampilkan. Tidak ada janji penghasilan.
  Kunci API dan data pribadi tidak pernah tampil di layar; layar
  dibersihkan sebelum rekam dan disapu QC.
- **VO:** faceless suara niche ini satu generate tanpa audit; istilah Inggris
  alat diberi varian TTS bila perlu.
- **Musik dan SFX:** skor orisinal ringan per bab atau tanpa skor
  pada segmen layar padat; SFX real-sfx bunyi UI dari uisfx CC0,
  earshot untuk bunyi antarmuka yang belum ada. Bunyi notifikasi
  tidak dipakai menipu penonton.
- **Packaging dan thumbnail:** packaging first berorientasi
  pencarian; thumbnail satu hasil/layar + maksimal 4 kata; judul
  memuat masalah dan alatnya persis seperti dicari orang. Test &
  Compare mulai video ketiga.
- **Shorts corong:** 3 per minggu, satu trik 35–55 detik yang
  selesai di Short itu sendiri, Related Video ke alur lengkapnya.
- **QC khusus niche:** (a) alur di layar benar-benar bisa ditiru
  dari langkah yang ditampilkan; (b) versi dan tanggal uji tampil;
  (c) tidak ada kunci API, token, atau data pribadi di frame mana
  pun (sapu G1/G2 diperketat ke layar); (d) pengungkapan
  afiliasi/sponsor tampil; (e) angka hemat waktu/biaya cocok
  pengukuran di berkas fakta.
- **Irama produksi realistis:** 1–2 long-form + 3 Shorts per minggu;
  tahap terberat adalah menyiapkan alur yang benar-benar jalan dan
  membersihkan layar, bukan render. Niche ini kandidat pengisi
  jadwal saat niche berat sedang riset.
- **Uji stabilitas:** contoh gaya alur kerja 15–30 detik (S1) →
  satu video uji utuh satu masalah selesai dengan pengukuran
  sebelum/sesudah (S2) → QC penuh + QC khusus (S3) → beban
  terukur (S4) → vonis Adryan (S5). **Belum terbukti:** seluruhnya
  sebagai niche; gaya 03/04 baru lolos uji asap registri.

## 9. Niche 6 — Psikologi & filsafat praktis

Bias kognitif, pengambilan keputusan, dan filsafat yang dipakai
hidup sehari-hari, dibuktikan data dan eksperimen, bukan motivasi
generik. Umur konten terpanjang dari enam niche; risikonya menjadi
khotbah kalau buktinya tipis.

- **Format dan durasi:** long-form 16:9, **8–14 menit** (kelas G7
  niche ini), satu bias/pertanyaan per video. Satu video per minggu
  saat berjalan.
- **Gaya visual terkunci:** **45 Quote Cinema + 31 Storybook**
  sebagai tulang punggung (peta gaya 2026-12-11 16:42 WIB),
  **08 Clay Diorama** metafora benda nyata, **02 Chalk Talk**
  penjelasan, **43 Myth or Fact** klaim diuji, **34 Swiss Grid**
  distribusi eksperimen, **35 Math Canvas** probabilitas digambar. **Contoh gaya baru yang perlu
  dibuktikan:** satu contoh 15–30 detik eksperimen pikiran yang
  dimainkan visual (penonton ikut memilih, lalu distribusi jawaban
  dibuka) berdampingan dengan gaya 02 polos, vonis Adryan.
- **Struktur naskah:** situasi sehari-hari yang dikenali penonton →
  penonton diajak memilih/menebak → bukti eksperimen dan data →
  mekanisme di baliknya (psikologi/filsafat diterjemahkan konkret)
  → aturan praktis yang bisa dipakai minggu ini → batas aturan itu.
- **Signature proof:** satu eksperimen atau dataset yang dijalankan
  / diolah sendiri per video bila memungkinkan (simulasi keputusan,
  olah data survei publik, replikasi sederhana eksperimen klasik
  dengan metode dinyatakan), atau bedah studi primer dengan ukuran
  efek dan batasnya ditampilkan. Kutipan filsuf bukan bukti;
  ia bingkai sesudah bukti.
- **Sumber data:** jurnal dan studi primer, replikasi dan meta-
  analisis bila ada, data survei publik. Klaim psikologi populer
  yang gagal replikasi dinyatakan gagal, bukan diulang sebagai
  fakta. Ukuran sampel dan konteks studi disebut bila klaimnya
  besar.
- **Pagar hukum/kebijakan:** edukasi, bukan terapi dan bukan
  diagnosis; topik kesehatan mental memakai bahasa hati-hati,
  tanpa label diagnosis ke penonton, dengan arahan bantuan
  profesional bila tema berat. Tidak ada janji perubahan hidup.
  Filsafat disajikan sebagai kerangka berpikir, bukan kebenaran
  tunggal; aliran yang dibahas dinyatakan namanya.
- **VO:** faceless suara niche ini satu generate tanpa audit; nama dan istilah
  asing diberi varian TTS.
- **Musik dan SFX:** skor orisinal per bab karakter hangat-tenang;
  SFX real-sfx benda sehari-hari dari pustaka berlisensi, earshot
  untuk bunyi penanda pilihan/eksperimen.
- **Packaging dan thumbnail:** packaging first; thumbnail satu
  pilihan/situasi + maksimal 4 kata; judul pertanyaan keputusan
  yang dialami penonton, bukan nama biasnya saja. Test & Compare
  mulai video ketiga.
- **Shorts corong:** 3 per minggu, satu eksperimen mini atau satu
  aturan praktis per Short, Related Video wajib.
- **QC khusus niche:** (a) klaim studi cocok berkas fakta termasuk
  ukuran efek/batasnya; (b) tidak ada diagnosis atau janji terapi;
  (c) eksperimen sendiri metodenya dinyatakan dan angkanya hasil
  hitungan sungguhan; (d) kutipan berhak cipta pendek dan
  berlabel sumber; (e) aturan praktis benar-benar mengikuti bukti
  yang ditampilkan, bukan lompatan motivasi.
- **Irama produksi realistis:** 1 long-form + 3 Shorts per minggu;
  riset studi adalah tahap terberat, visualnya ringan. Dataset dan
  simulasi keputusan dipakai ulang lintas video.
- **Uji stabilitas:** contoh gaya eksperimen visual 15–30 detik
  (S1) → satu video uji utuh satu bias dengan signature proof
  eksperimen/data (S2) → QC penuh + QC khusus (S3) → beban
  terukur (S4) → vonis Adryan (S5). **Belum terbukti:** seluruhnya
  sebagai niche.

---

## 10. Urutan pengerjaan stabilisasi dan perkiraan beban

Urutan ini urutan **menstabilkan sistem**, bukan urutan peluncuran
kanal. Peluncuran tetap keputusan Adryan sesudah stabilitas terbukti.

Prinsip urutan: mulai dari yang fondasinya paling terbukti, akhiri
yang risiko teknisnya paling besar; setiap niche memakai ulang aset
niche sebelumnya (bahasa dokumen, dataset, templat).

| Tahap | Pekerjaan | Hasil yang mengunci tahap berikutnya | Perkiraan beban* |
|---|---|---|---|
| 0 | Kunci templat bersama: berkas fakta, timeline JSON, paket packaging, daftar QC khusus per niche, **kamus pelafalan per niche**, suara dan persona gaya baca berbeda per niche, templat vertikal Shorts dari disiplin Wealthnest | Semua niche memakai artefak yang sama | 0,5–1 hari kerja agen |
| 1 | Niche 2 dokumenter sejarah non-ekonomi: contoh gaya non-ekonomi + video uji utuh berskor orisinal | Membuktikan format terbukti pindah niche; bahasa arsip final | Contoh 0,5 hari; video uji 2–3 hari |
| 2 | Niche 1 Anatomi Pasar: contoh "meja bukti pasar" + video uji backtest | Dataset BEI dan templat grafik jadi aset; pagar hukum pasar teruji | Contoh 0,5 hari; video uji 3–4 hari (riset data terberat) |
| 3 | Niche 6 psikologi & filsafat: contoh eksperimen visual + video uji | Templat eksperimen/simulasi jadi aset | Contoh 0,5 hari; video uji 2 hari |
| 4 | Niche 5 AI praktis: contoh alur kerja + video uji terukur | Templat rekaman layar bersih + pengukuran | Contoh 0,5 hari; video uji 1–2 hari |
| 5 | Niche 4 forensik publik: contoh "meja bukti publik" + video uji data publik | Dataset data publik jadi aset; pagar tuduhan teruji | Contoh 0,5 hari; video uji 3 hari |
| 6 | Niche 3 misteri & horor: contoh adegan tegang + cerita uji utuh, dengan kriteria pivot/kill §6 (dua iterasi S1 maksimal dua hari, lalu pivot monolog arsip/bayangan) | Konsistensi karakter dan satu suara dialog divonis, atau format pivot terkunci | Contoh 1–2 hari (gerbang terberat); video uji 3–5 hari |
| 7 | Rekap stabilitas enam niche: tabel S1–S5 terisi bukti, beban dan biaya per video per niche terukur, irama gabungan dihitung, rencana pembacaan S6 tiga video pertama kanal pertama | Dasar keputusan peluncuran Adryan | 0,5 hari |

\* Perkiraan beban adalah **perkiraan perencanaan**, bukan janji
jadwal: dihitung dari beban terbukti pilot dokumenter dan video uji
Fase 2, dengan riset niche baru sebagai variabel terbesar. Angka
resmi tiap niche adalah catatan S4 video ujinya; perkiraan tabel ini
diganti angka itu sesudah tiap tahap selesai. Vonis Adryan di S1 dan
S5 tiap niche adalah gerbang manusia: tahap berikutnya tidak
mendahului vonis tahap yang sedang berjalan untuk niche yang sama,
tetapi contoh gaya niche lain boleh disiapkan sambil menunggu.

Total perkiraan stabilisasi keenamnya: **±3–4 minggu kerja agen**
bila berjalan berurutan dengan vonis tidak menunggu lama, di luar
keputusan peluncuran. Render video uji adalah beban mesin latar;
yang mengikat jadwal adalah riset, naskah, dan vonis.

### Yang tidak dikerjakan blueprint ini

- Membuat kanal, nama, handle, atau Brand Account apa pun.
- Menerbitkan video uji; video uji adalah bukti sistem, keputusan
  terbit terpisah.
- Mengunci urutan dan tanggal peluncuran enam niche.
- Monetisasi, sponsor, dan produk digital per niche di luar pagar
  yang tertulis di §4–§9.
- Porting massal gaya registri atau membangun gaya baru di muka
  tanpa produksi yang membutuhkannya.

---

## 11. Ringkasan status per niche

| Niche | Kelas durasi | Gaya tulang punggung | Signature proof | Risiko utama | Status bukti |
|---|---|---|---|---|---|
| 1 Anatomi Pasar | 12–16 mnt | 05, 63, 37, 30 | Backtest/distribusi scraping/pasal resmi | Tuduhan emiten, nasihat investasi | Fondasi terbukti, niche belum |
| 2 Sejarah non-ekonomi | 8–14 mnt | 05, 63, 27, 28 | Artefak/dokumen dibedah | Akurasi, topik sensitif | Format terbukti, niche belum |
| 3 Misteri & horor | 8–15 mnt | 58, 61, 31, 59 | Adegan takut bahasa visual sendiri | Konsistensi karakter, satu suara dialog | Belum terbukti |
| 4 Forensik publik | 10–16 mnt | 30, 63, 05, 34 | Analisis data publik orisinal | Tuduhan bernama, nasihat hukum | Belum terbukti |
| 5 AI praktis | 8–14 mnt | 04, 03, 01, 24 | Alur kerja terukur sebelum/sesudah | Scraping melanggar ketentuan, layar bocor | Belum terbukti |
| 6 Psikologi & filsafat | 8–14 mnt | 02, 07, 43, 34 | Eksperimen/data sendiri, bedah studi | Motivasi generik, klaim gagal replikasi | Belum terbukti |

Sistem disebut stabil produksi untuk semua niche hanya bila tabel
S1–S5 di §1 terisi bukti untuk keenamnya; validasi pasarnya adalah
S6 sesudah kanal pertama tayang, terpisah dari stabilitas teknis.
Sampai saat itu, dokumen ini adalah rencana pengerjaan, bukan klaim
selesai.
