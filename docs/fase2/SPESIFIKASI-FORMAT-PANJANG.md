# Spesifikasi Format Panjang Vexy — Fase 2

Status: DOKUMEN DESAIN. Bagian yang ditandai **SUDAH TERBUKTI** berasal dari praktik Wealthnest, harness studio, atau huashu. Bagian yang ditandai **BARU DESAIN** adalah keputusan Fase 2 yang menunggu validasi pilot pertama.

Vexy adalah studio video panjang YouTube 16:9 (dokumenter, cerita, dongeng, film), terpisah dari Wealthnest (video pendek 9:16). Dua mesin produksi:

1. **Remotion** — tulang punggung, dipakai untuk segmen yang menuntut presisi data (grafik, angka, tabel bergerak).
2. **Jalur HTML (harness studio)** — folder gaya (`source.html` + `style.json`) dirender menjadi MP4; arsitektur per shot mengacu pada huashu-art-motion.

---

## 1. Master Teknis

| Parameter | Nilai | Keterangan |
|---|---|---|
| Rasio aspek | 16:9 | Format panjang YouTube |
| Resolusi master | 1920×1080 | Master Fase 2 |
| Frame rate | 30 fps | Tetap di seluruh video, semua chunk, semua mesin |
| Codec keluaran | H.264 + AAC | Konsisten dengan jalur harness dan gabungan chunk |
| Audio master | Narasi + musik latar + SFX, satu berkas campuran akhir | Lihat §5 |

### 1.1 Keputusan skala render 1080p

**Jalan A SUDAH TERBUKTI** (babak bukti kedua Fase 2, 10 Desember 2026: opsi `--skala 1.5` pada harness menghasilkan chunk 1920×1080/624 frame/20,800 dtk dengan teks tajam pada pemeriksaan visual — lihat ARSITEKTUR-RENDER.md §2.5 dan §6). **Jalan B SUDAH TERBUKTI** (babak penutupan Fase 2, 10 Desember 2026: gaya 02 Chalk Talk diporting sungguhan ke kanvas asli 1920×1080 — papan dibakar ulang pada 4050×1080, seluruh koordinat dan font diskalakan ×1,5, tanpa `--skala` dan tanpa transform menyeluruh — chunk [0, 15) terender 1920×1080, 450 frame, 15,000 dtk, nol pageerror; frame t=5 dan t=12 tajam dengan grain papan natif; laju 18,15 dtk render per dtk video, ±11% lebih lambat dari Jalan A. Catatan: `bukti-jalan-b/CATATAN-BUKTI-JALAN-B.md`.) Gaya bawaan harness studio dirancang pada kanvas 1280×720. Master Fase 2 adalah 1920×1080. Dua jalan yang sah, dipilih per gaya dan dicatat di manifes render:

| Jalan | Cara | Kapan dipakai |
|---|---|---|
| A. Skala render 1,5× | Kanvas gaya tetap 1280×720, render diskalakan 1,5× ke 1920×1080 | Gaya yang elemennya vektor/teks dan tajam saat diskalakan |
| B. Kanvas asli 1080p | Gaya ditulis/diporting langsung pada kanvas 1920×1080 | Gaya dengan raster, tekstur, atau detail halus yang pecah bila diskalakan |

Alasan keputusan ini dicatat eksplisit: menaikkan resolusi master ke 1080p adalah standar minimum yang layak untuk video panjang YouTube, tetapi memaksa semua gaya ditulis ulang di 1080p akan membuang 62 gaya terdaftar yang sudah ada. Skala 1,5× menjaga pustaka gaya tetap berguna; kanvas asli 1080p disediakan untuk gaya yang kualitasnya tidak selamat dari penskalaan. Pilihan jalan per gaya adalah bagian dari manifes render (lihat ARSITEKTUR-RENDER.md) dan diperiksa oleh gerbang kesinambungan QC.

### 1.2 Pustaka gaya

**SUDAH TERBUKTI (inventaris harness).** 62 gaya terdaftar, terbagi:

| Kategori | Jumlah | Arti untuk Fase 2 |
|---|---|---|
| SIAP RENDER | 7 | 16:9 bawaan, bisa langsung dipakai pilot |
| PERLU PORTING | 41 | Gaya vertikal; bisa dipakai lewat mode panggung, perlu porting dan uji sebelum produksi |
| BERAT-3D | 14 | Bergantung 3D; render lambat di SwiftShader, hindari untuk pilot dan produksi rutin |

Pilot Fase 2 hanya memakai gaya SIAP RENDER. Gaya PERLU PORTING dan BERAT-3D tidak masuk pilot.

---

## 2. Model Bab dan Adegan

**BARU DESAIN.** Video format panjang dibagi menjadi **bab**, dan setiap bab dibagi menjadi **adegan/segmen**. Segmen adalah juga unit VO dan unit render terkecil yang bermakna naratif (lihat PROSEDUR-VO-FORMAT-PANJANG.md dan ARSITEKTUR-RENDER.md).

| Satuan | Rentang durasi | Dasar |
|---|---|---|
| Video utuh | 5–8 menit (300–480 detik) | Kelas durasi Fase 2 |
| Bab | 60–120 detik | Satu bab = satu gagasan utuh yang bisa diringkas satu kalimat; di bawah 60 detik bab terasa seperti potongan, di atas 120 detik penonton kehilangan penanda posisi dan kartu bab kehilangan fungsi orientasinya |
| Adegan/segmen | 15–45 detik | Satu segmen = satu unit naskah yang dirender VO sendiri; cukup pendek untuk diulang sendiri bila gagal, cukup panjang untuk memuat satu gerakan naratif (klaim, contoh, atau belokan) |

Konsekuensi jumlah: video 5–8 menit terdiri dari kira-kira 3–7 bab dan 10–30 segmen. Angka ini turunan dari rentang di atas, bukan target yang dipaksakan; naskah menentukan jumlah sebenarnya.

Aturan struktur:

1. Setiap bab wajib bisa diringkas dalam satu kalimat jujur; kalimat itu menjadi dasar judul bab (§6).
2. Batas bab selalu jatuh pada batas segmen. Tidak ada segmen yang menyeberang dua bab.
3. Batas segmen jatuh pada batas kalimat naskah. Tidak ada kalimat yang terpotong oleh batas segmen.
4. Segmen pertama video adalah pembuka (hook + janji isi); segmen terakhir adalah penutup (simpulan + kalimat penutup video). Keduanya tunduk pada gerbang khusus di dokumen VO dan QC.

---

## 3. Kesinambungan Antaradegan (di dalam satu bab)

**BARU DESAIN**, sebagian mengadaptasi pelajaran kesinambungan Wealthnest (**SUDAH TERBUKTI** di kanal pendek, diterapkan di sini sebagai desain).

1. **Transisi visual.** Setiap pergantian adegan memakai satu transisi dari himpunan terbatas per video (mis. potong bersih, dissolve pendek, gerakan kamera berlanjut). Transisi dipilih per video, dicatat di naskah produksi, dan tidak berganti-ganti tanpa alasan naratif. Transisi tidak boleh menutupi teks atau angka yang sedang dibaca penonton.
2. **Jangkar visual berulang.** Setiap bab memiliki minimal satu jangkar visual yang berulang (objek, motif, warna aksen, atau elemen diagram yang tumbuh) sehingga penonton mengenali bahwa adegan-adegan itu satu rangkaian. Jangkar bab berbeda dari bab lain, tetapi gaya kemasan tetap sama.
3. **Posisi elemen kemasan.** Elemen kemasan (label bab kecil, penanda data, kredit sumber) selalu menempati posisi yang sama di semua adegan dan semua bab dalam satu video. Posisi ditetapkan di awal produksi dan tidak berpindah antar-chunk render.
4. **Palet dan tipografi.** Satu palet warna dan satu keluarga font per video, di semua mesin (HTML maupun Remotion) dan semua chunk. Perbedaan rendering antar-chunk yang mengubah warna atau font adalah cacat QC (lihat QC-FORMAT-PANJANG.md, gerbang kesinambungan antar-chunk).
5. **Gerakan.** Elemen yang muncul harus sudah selesai bergerak (mapan) sebelum informasi utamanya harus dibaca; tidak ada elemen yang muncul sebelum isyarat narasinya.

---

## 4. Kesinambungan Antarbab

**BARU DESAIN.**

1. **Kartu bab.** Setiap bab (kecuali bab pertama) dibuka dengan kartu bab: judul bab (§6) ditampilkan 2–3 detik, boleh di atas latar adegan pembuka bab yang sudah mulai terbangun. Kartu bab adalah satu-satunya tempat judul bab tampil penuh.
2. **Jeda antarbab.** Ada jeda terukur di batas bab: jeda narasi 0,7–1,0 detik (jeda dramatis pra-pembuka bab, dilindungi dari normalisasi jeda — lihat dokumen VO) disertai jeda/penurunan musik (§5.3). Jeda ini adalah penanda posisi utama bagi penonton.
3. **Rekap mikro.** Bab baru dibuka dengan paling banyak satu kalimat rekap yang menjembatani dari bab sebelumnya ("Karena X, maka pertanyaan berikutnya adalah Y"). Rekap mikro bukan ringkasan ulang; bila bab bisa berdiri tanpa rekap, rekap ditiadakan.
4. **Janji yang ditepati.** Bila pembuka video atau kartu bab menjanjikan isi, isi itu wajib benar-benar muncul di bab yang bersangkutan (§6).

---

## 5. Aturan Audio

### 5.1 Musik latar

**BARU DESAIN**, pola mengikuti praktik kanal (satu berkas musik latar kanal di Wealthnest adalah **SUDAH TERBUKTI** sebagai kebiasaan produksi).

1. Satu berkas musik latar untuk seluruh video (berkas musik kanal atau berkas per video yang dipilih sebelum produksi dan dicatat). Tidak ada ganti musik di tengah video kecuali di batas bab dan dengan alasan naratif yang dicatat.
2. Level musik selalu di bawah narasi: musik adalah latar, bukan pesaing. Penyetelan level dilakukan per campuran akhir dan diperiksa pada gerbang audio QC.
3. **Ducking:** level musik diturunkan otomatis mengikuti kehadiran narasi (sidechain/ducking), dan naik hanya pada jeda narasi yang disengaja (jeda antarbab, momen hening dramatis). Ducking tidak boleh terdengar memompa; serangan dan lepas diatur halus.
4. Musik tidak pernah menutupi SFX yang membawa informasi.

### 5.2 Level narasi acuan

**BARU DESAIN** (angka acuan ditetapkan pilot dan dicatat di laporan produksi pilot; dokumen ini menetapkan prinsipnya, bukan mengarang hasil ukurnya).

1. Narasi adalah elemen audio acuan: semua elemen lain disetel relatif terhadap narasi.
2. Konsistensi level narasi antar-segmen adalah syarat lulus gerbang sambungan VO; segmen yang level atau karakternya menyimpang ditolak (lihat PROSEDUR-VO-FORMAT-PANJANG.md).
3. Tidak ada pemrosesan yang meregang waktu narasi dalam keadaan apa pun (larangan micro time-stretching, lihat dokumen VO).

### 5.3 Transisi audio antarbab

**BARU DESAIN.**

1. Di setiap batas bab ada transisi audio yang terukur, salah satu dari: (a) crossfade musik pendek melintasi batas, atau (b) jeda hening terukur 0,7–1,0 detik yang selaras dengan jeda narasi antarbab (§4.2).
2. Pilihan transisi konsisten di seluruh video: semua batas bab memakai pola yang sama.
3. Tidak ada klik, potongan kasar, atau keheningan tak disengaja di sambungan mana pun — termasuk sambungan chunk render, yang diatur di ARSITEKTUR-RENDER.md dan diperiksa di QC-FORMAT-PANJANG.md.

---

## 6. Elemen Kemasan yang Jujur

**BARU DESAIN** sebagai aturan tertulis Fase 2; prinsipnya sejalan dengan aturan anti-anotasi-produksi Wealthnest (**SUDAH TERBUKTI**: teks layar hanya boleh memuat isi cerita, bukan catatan produksi).

1. **Judul bab dan kartu bab hanya boleh mengklaim apa yang benar-benar dibahas di bab itu.** Judul bab adalah ringkasan satu kalimat bab (§2 aturan 1), bukan umpan.
2. **Tidak ada clickbait data:** kartu bab, judul video, dan teks kemasan tidak boleh mengklaim angka, peristiwa, atau kesimpulan yang tidak tampil di isi bab/video yang bersangkutan.
3. **Angka pada kartu harus sama dengan angka di isi.** Bila isi menyebut satu angka, kartu yang merujuknya menyebut angka yang persis sama, termasuk satuan dan tahunnya. Ketidakcocokan angka kartu-vs-isi adalah cacat QC yang menggagalkan bab itu.
4. **Judul video** tunduk pada aturan yang sama terhadap keseluruhan isi video.
5. Teks kemasan tidak pernah memuat instruksi produksi, label internal, atau catatan QC.

---

## 7. Ringkasan Keputusan

| # | Keputusan | Status |
|---|---|---|
| 1 | Master 1920×1080, 30 fps, 16:9 | BARU DESAIN |
| 2 | Skala render 1,5× atau kanvas asli 1080p, dipilih per gaya, dicatat di manifes | BARU DESAIN |
| 3 | Pilot hanya memakai 7 gaya SIAP RENDER | Berdasar inventaris TERBUKTI |
| 4 | Video 5–8 menit; bab 60–120 dtk; segmen 15–45 dtk | BARU DESAIN |
| 5 | Kartu bab + jeda antarbab 0,7–1,0 dtk + rekap mikro maks 1 kalimat | BARU DESAIN |
| 6 | Satu musik latar, di bawah narasi, dengan ducking | BARU DESAIN |
| 7 | Kemasan jujur: klaim kartu = isi, angka kartu = angka isi | BARU DESAIN |
