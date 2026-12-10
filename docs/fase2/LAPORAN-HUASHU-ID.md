# Lapisan Laporan Bahasa Indonesia untuk Gerbang Huashu — Vexy Fase 2

Dokumen ini adalah **lapisan pelaporan**, bukan perkakas baru dan bukan penulisan ulang perkakas huashu-art-motion. Perkakas huashu tetap dijalankan apa adanya dan tetap mengeluarkan laporan berbahasa Mandarin; dokumen ini hanya menyediakan templat terjemahan dan glosarium supaya hasil gerbang itu bisa dibaca, dinilai, dan diputuskan oleh peninjau berbahasa Indonesia.

Acuan desain: `ARSITEKTUR-RENDER.md` §7.1 — laporan gerbang huashu wajib dibungkus lapisan laporan Bahasa Indonesia sebelum masuk berkas produksi; putusan gerbang tidak boleh bergantung pada laporan yang tidak dibaca peninjau; status kuning bukan lulus dan penanganannya diputuskan peninjau, bukan diabaikan.

Bukti nyata yang menjadi sumber dokumen ini (uji shot emas 6 detik, 2026-12-09):

- `~/workspace/vexy/uji-huashu/镜头表.md` — tabel shot
- `~/workspace/vexy/uji-huashu/镜01.json` — spesifikasi klip `镜01` (shot 01)
- `~/workspace/vexy/uji-huashu/output/交付说明.md` — catatan pengiriman keluaran `deliver.py`
- `~/workspace/vexy/uji-huashu/qa/镜01/qa.md` dan `qa/镜01/qa.json` — keluaran `qa.py`

Tidak ada istilah atau angka di dokumen ini yang diambil dari luar berkas-berkas di atas, kecuali nama gerbang dan makna kode keluar `storyboard_lint` / `clip_lint` yang dibaca dari skrip skill huashu-art-motion terpasang (`scripts/storyboard_lint.py`, `scripts/clip_lint.py`, `scripts/deliver.py`, `scripts/film_gate.py`) — kedua gerbang itu tidak menghasilkan berkas keluaran tersimpan pada uji ini, jadi statusnya dicatat dari definisi skripnya, bukan dari berkas uji.

---

## 1. Fungsi Lapisan Ini dan Cara Pakainya dalam Produksi Vexy

### 1.1 Fungsi

1. **Menerjemahkan, bukan menilai ulang.** Lapisan ini memetakan setiap keluaran gerbang huashu ke kalimat Bahasa Indonesia yang siap salin. Angka, ambang, dan status asli tidak diubah; yang diterjemahkan adalah bahasanya.
2. **Membuat putusan peninjau mungkin.** Peninjau (dan pemilik, Adryan, yang tidak membaca Mandarin) membaca laporan Indonesia ini, lalu memutuskan: lulus, lulus dengan catatan kuning yang dibela, atau kembali diperbaiki. Putusan itu tidak boleh diambil dari laporan Mandarin yang tidak dibaca.
3. **Memisahkan fakta dan penilaian.** Mengikuti struktur asli `deliver.py`: bagian fakta ditulis skrip dan tidak boleh diubah tangan; bagian catatan produksi diisi manusia. Lapisan Indonesia mempertahankan pemisahan itu.

### 1.2 Siapa mengisi, kapan, dari keluaran gerbang apa

| Langkah produksi | Gerbang huashu yang berjalan | Siapa mengisi templat Indonesia | Kapan |
|---|---|---|---|
| Tabel shot selesai ditulis, sebelum kode klip dibuat | `storyboard_lint` (memeriksa `镜头表.md`) | Pembuat shot | Segera setelah lint berjalan; bila merah, templat tidak dilanjutkan — tabel shot diperbaiki dulu |
| Spesifikasi klip JSON selesai ditulis | `clip_lint` (memeriksa berkas JSON klip, mis. `镜01.json`) | Pembuat shot | Segera setelah lint berjalan, sebelum render |
| Klip selesai dirender | `qa.py` (menulis `qa/<shot>/qa.md` + `qa.json`) | Pembuat shot | Setelah render klip, sebelum penggabungan ke film utuh |
| Film utuh siap dikirim | `deliver.py` (menjalankan gerbang film `film_gate`, menyalin film, menulis `交付说明.md`) | Pembuat mengisi bagian fakta terjemahan; **peninjau** mengisi keputusan, terutama untuk status kuning | Saat pengiriman; untuk film utuh hasil gabungan, gerbang film dijalankan sekali lagi di atas film utuh (perintah ini tertulis di catatan pengiriman uji: setelah digabung ke film jadi, gerbang dijalankan sekali lagi pada film jadinya) |
| Peninjauan independen | Bukan gerbang otomatis: peninjau yang tidak ikut membuat menulis kesimpulan peninjauannya sebagai berkas tersendiri (pada alur huashu: berkas `.md` di folder `审片`) | Peninjau independen | Setelah pengiriman; langkah ini wajib benar-benar dijalankan, bukan dianggap tercakup oleh lint otomatis (pelajaran proses di `ARSITEKTUR-RENDER.md` §7.1) |

Aturan pakai singkat:

- Satu templat terisi per shot untuk `storyboard_lint`, `clip_lint`, dan `qa.py`; satu templat terisi per film utuh untuk `deliver.py` / gerbang film.
- Setiap status kuning wajib disertai kalimat pembelaan dan keputusan peninjau (lihat §2.5). Templat yang membiarkan kuning tanpa kedua kalimat itu dianggap belum selesai.
- Angka disalin persis dari keluaran gerbang. Bila sebuah indikator bertanda `只给数` ("hanya memberi angka"), salin angkanya tanpa memberinya status lulus/gagal.

---

## 2. Templat Catatan Pengiriman Bahasa Indonesia (Siap Salin-Isi)

Salin seluruh blok di bawah ini ke berkas produksi, lalu isi setiap `[...]`. Kalimat di dalam tanda kutip adalah kalimat laporan siap pakai; pilih yang sesuai status nyata, hapus yang tidak dipakai.

```markdown
# Catatan Pengiriman (Indonesia) — [nama berkas film/klip]

- Shot / klip: [nama, mis. 镜01]
- Berkas sumber: [jalan berkas JSON / tabel shot]
- Tanggal dan waktu pembuatan: [salin dari keluaran gerbang]
- Durasi: [...] detik | Resolusi: [...]×[...] | fps: [...] | Codec video: [...] | Trek audio: [ada / tidak ada]
- Sidik berkas (sha256, salin persis bila diberikan gerbang): [...]

## A. storyboard_lint — pemeriksaan tabel shot

- Status: [HIJAU / KUNING / MERAH / GAGAL BACA]
- Butir temuan: [salin tiap butir, terjemahkan dengan glosarium §3]
- Kalimat laporan: [pilih dari tabel §2.1]

## B. clip_lint — pemeriksaan spesifikasi klip

- Status: [HIJAU / KUNING / MERAH]
- Butir temuan: [salin tiap butir, terjemahkan dengan glosarium §3]
- Kalimat laporan: [pilih dari tabel §2.2]

## C. qa.py — pemeriksaan teknis klip hasil render

- Berkas QA: [jalan qa.md / qa.json, dan waktu penulisannya]
- Kesalahan halaman: [...]条 → [...] butir
- Determinisme: [...] dari [...] segmen konsisten piksel demi piksel
- Loncatan: [...] titik; peristiwa kamera: [...] butir
- Petunjuk bingkai: [...] butir
- Gerakan: [...]% | Pasangan frame diam: [...]% | Waktu render rata-rata/puncak: [...]/[...] ms per frame
- Kalimat laporan: [pilih dari tabel §2.3]

## D. deliver.py / gerbang film (film_gate) — pemeriksaan film utuh

- Kesimpulan gerbang film: [HIJAU / KUNING / MERAH]
- Satu kalimat ringkasan gerbang: [terjemahkan kalimat ringkasan asli]
- Tabel indikator: [salin seluruh tabel indikator; terjemahkan nama indikatornya dengan glosarium §3; status dan nilai disalin persis]
- Cara memperbaiki menurut gerbang: [terjemahkan bagian "cara memperbaiki" bila ada]
- Kalimat laporan: [pilih dari tabel §2.4]

## E. STEMPEL KUNING (wajib diisi bila ada status kuning di bagian mana pun)

[Ikuti format §2.5: satu blok per butir kuning.]

## F. Peninjauan independen

- Peninjau: [nama / belum ditugaskan]
- Berkas kesimpulan peninjau: [jalan berkas / belum ada]
- Kesimpulan peninjau: [lulus / lulus dengan catatan / ditolak — beserta alasannya]

## G. Keputusan akhir

- Keputusan: [DITERIMA / DITERIMA DENGAN CATATAN KUNING YANG DIBELA / DIKEMBALIKAN UNTUK DIPERBAIKI / DITOLAK]
- Diputuskan oleh: [peninjau] pada [tanggal]
- Alasan keputusan: [satu–tiga kalimat]
```

### 2.1 `storyboard_lint` — status, arti, kalimat laporan

Gerbang ini memeriksa tabel shot (`镜头表.md`) sebelum kode dibuat. Kode keluar menurut skripnya: merah = 1; hanya kuning atau semua hijau = 0; berkas tidak terbaca atau tabel tidak ditemukan = 2.

| Status asli | Arti | Kalimat laporan Indonesia siap pakai |
|---|---|---|
| `绿灯` (hijau) — "结论：绿灯。可以开始做。" | Tabel shot lulus semua pemeriksaan; pembuatan boleh dimulai. | "Pemeriksaan tabel shot: HIJAU. Tabel shot lulus; pembuatan klip boleh dimulai." |
| `黄灯` (kuning) — "结论：黄灯。可以开始做；黄灯项想清楚理由，交付说明里逐条写。" | Pembuatan boleh dimulai, tetapi setiap butir kuning harus dipikirkan alasannya dan ditulis satu per satu di catatan pengiriman. | "Pemeriksaan tabel shot: KUNING. Pembuatan boleh dimulai; setiap butir kuning di bawah ini disertai alasan, dan akan ditulis kembali satu per satu di catatan pengiriman." |
| `红灯` (merah) — "结论：红灯。先改镜头表、重跑这条命令，红灯清掉之前不要开始写代码。" | Tabel shot harus diperbaiki dan lint dijalankan ulang; dilarang mulai menulis kode sebelum merah hilang. | "Pemeriksaan tabel shot: MERAH. Tabel shot dikembalikan untuk diperbaiki dan lint akan dijalankan ulang; pembuatan klip TIDAK dimulai sebelum status merah hilang." |
| Kode keluar 2 (berkas tidak terbaca / tabel tidak ditemukan) | Ini kegagalan membaca masukan, bukan penilaian atas isi tabel shot. | "Pemeriksaan tabel shot: GAGAL BACA. Berkas tabel shot tidak terbaca atau tidak ditemukan, jadi belum ada penilaian isi; periksa jalan berkasnya lalu jalankan ulang." |

Butir kuning yang dikenal gerbang ini dan relevan untuk Vexy (dari definisi skripnya): seluruh tabel tidak memiliki gerakan kamera sama sekali, semuanya berhenti dan potong — teks aslinya: "整表没有任何镜头动作，全是停和切". Kalimat laporannya: "Butir kuning tabel shot: seluruh tabel tidak memiliki gerakan kamera; semua shot berhenti (`停`) atau potong. Alasan dan keputusan peninjau dicatat di Stempel Kuning."

### 2.2 `clip_lint` — status, arti, kalimat laporan

Gerbang ini memeriksa berkas spesifikasi klip JSON (pada uji: `镜01.json`, dengan `grammar` `t3_finance_chart` dan `theme`/`色板` `paper`).

| Status asli | Arti (menurut definisi skripnya) | Kalimat laporan Indonesia siap pakai |
|---|---|---|
| `绿灯` (hijau) | Tidak ada temuan merah maupun kuning. | "Pemeriksaan spesifikasi klip: HIJAU. Spesifikasi klip lulus; render boleh berjalan." |
| `黄灯` (kuning) | Temuan tingkat peringatan: bidang di luar tabel skema (kemungkinan salah ketik atau salah tingkat), `camera` ditulis di posisi yang tidak berlaku, bagian awal/akhir kosong terlalu lama, potongan lebih dari 8 detik, atau beberapa `cue` menumpuk pada frame yang sama. Dengan opsi `--strict`, kuning juga dihitung gagal. | "Pemeriksaan spesifikasi klip: KUNING. Ada peringatan pada spesifikasi klip: [sebutkan butirnya]. Peringatan ini dicatat beserta alasannya di Stempel Kuning; render [boleh berjalan / ditahan karena mode --strict]." |
| `红灯` (merah), kode keluar 1 | Temuan fatal: `grammar` tidak ada, jenis `cue` bukan milik grammar itu, bidang wajib hilang, `at` bukan angka, palet/`finish` salah tulis, berkas gambar tidak ada, atau semua `cue` berada di luar durasi. | "Pemeriksaan spesifikasi klip: MERAH. Spesifikasi klip ditolak: [sebutkan butirnya]. Perbaiki spesifikasi dan jalankan ulang lint; render TIDAK berjalan." |

Catatan bukti: pada uji huashu tidak ada berkas keluaran `storyboard_lint` maupun `clip_lint` yang tersimpan, jadi tidak ada status nyata kedua gerbang itu untuk shot uji. Di produksi, statusnya wajib dicatat dari keluaran terminal saat gerbang dijalankan.

### 2.3 `qa.py` — status, arti, kalimat laporan

`qa.py` tidak mengeluarkan satu lampu kesimpulan; ia melaporkan ukuran teknis per segmen (pada uji: `qa/镜01/qa.md` dan `qa.json`). Lapisan Indonesia melaporkannya per butir:

| Butir keluaran | Arti | Kalimat laporan Indonesia siap pakai |
|---|---|---|
| `页面报错` (kesalahan halaman) = 0 butir | Tidak ada kesalahan halaman saat render. Angka di atas 0 berarti ada kesalahan yang harus dilihat. | "QA teknis: kesalahan halaman [...] butir." |
| `确定性` (determinisme) — segmen konsisten piksel demi piksel, pada catatan pengiriman ditulis "1/1 段逐像素一致" | Render berulang menghasilkan frame yang persis sama; render dapat dipercaya untuk diulang per potongan. | "QA teknis: determinisme [...] dari [...] segmen konsisten piksel demi piksel." |
| `跳变` (loncatan) = 0 titik | Tidak ada loncatan frame mendadak. Peristiwa kamera yang monoton dan halus dalam 2 detik (dorong/tarik/geser) tidak dihitung sebagai loncatan. | "QA teknis: loncatan [...] titik; peristiwa kamera [...] butir (gerakan dorong/tarik/geser yang monoton dan halus dalam 2 detik tidak dihitung sebagai loncatan)." |
| `框景线索` (petunjuk bingkai) | Petunjuk "pergi lihat frame ini" — teks terpotong separuh, teks bertumpuk, masuk zona subtitle, atau hampir kosong. Ini petunjuk untuk melihat, **bukan kesalahan**, dan tidak membuat QA gagal. | "QA teknis: petunjuk bingkai [...] butir (teks terpotong separuh / teks bertumpuk / masuk zona subtitle / hampir kosong). Petunjuk ini berarti 'pergi lihat frame-nya', bukan kesalahan." |
| `运动%` / `静止帧对%` (persentase gerakan / pasangan frame diam) | Ukuran seberapa banyak frame bergerak dan seberapa banyak pasangan frame yang diam, per segmen. | "QA teknis segmen [...]: gerakan [...]%, pasangan frame diam [...]%, waktu render rata-rata/puncak [...]/[...] ms per frame, mulai dingin [...] ms." |

### 2.4 `deliver.py` dan gerbang film (`film_gate`) — status, arti, kalimat laporan

`deliver.py` menjalankan gerbang film lebih dulu. Merah: film tidak disalin, catatan tidak ditulis, kode keluar 2. Hijau atau kuning: film disalin ke tujuan dan `交付说明.md` ditulis, dengan bagian fakta ditulis skrip (tidak boleh diubah tangan; mengubahnya akan ketahuan saat verifikasi `--verify`).

| Status asli | Arti | Kalimat laporan Indonesia siap pakai |
|---|---|---|
| `绿灯` (hijau) — gerbang film lulus | Film memenuhi semua gerbang yang menghalangi; pengiriman berjalan. | "Gerbang film: HIJAU. Film lulus gerbang dan telah dikirim beserta catatan pengirimannya." |
| `黄灯` (kuning) — "黄灯，可以交付但要人看" (boleh dikirim tetapi harus dilihat manusia) | Film **boleh** dikirim, tetapi **kuning bukan lulus**: setiap butir kuning wajib dijelaskan satu per satu (kode waktu + mengapa boleh begitu) dan diputuskan peninjau. | "Gerbang film: KUNING. Film dikirim, tetapi status kuning ini BUKAN lulus; setiap butir kuning dijelaskan satu per satu di Stempel Kuning dan menunggu keputusan peninjau." |
| `红灯` (merah) — "红灯，不出片" (merah, film tidak dikeluarkan) | Film tidak dikeluarkan sama sekali; `deliver.py` tidak menyalin film dan tidak menulis catatan, hanya mencetak alasan dan cara memperbaikinya. | "Gerbang film: MERAH. Film TIDAK dikeluarkan; tidak ada berkas yang dikirim. Alasan gerbang: [...]. Perbaikan yang diminta gerbang: [...]." |
| `只给数` (hanya memberi angka) | Indikator jenis laporan yang hanya menyajikan angka tanpa lampu; angka itu sendiri tidak menyatakan baik atau buruk. | "Indikator [...]: [nilai] (hanya angka laporan, tanpa status lulus/gagal)." |
| `报告` (laporan) vs `门禁` (gerbang) pada kolom jenis tabel indikator | `门禁` = indikator gerbang yang bisa menyalakan lampu merah dan menghalangi; `报告` = indikator laporan yang paling tinggi menyalakan kuning sebagai ajakan melihat, tidak menghalangi. | "Indikator ini berjenis [gerbang — dapat menghalangi / laporan — hanya mengajak melihat, tidak menghalangi]." |
| `独立审片` (peninjauan independen): "没派审片" (belum ada peninjau yang ditugaskan) | Pada catatan uji, bagian ini menyatakan belum ada berkas kesimpulan peninjau di folder peninjauan, jadi langkah peninjauan independen belum terjadi. | "Peninjauan independen: BELUM DILAKUKAN — belum ada peninjau yang ditugaskan dan belum ada berkas kesimpulan peninjau. Keputusan akhir tidak boleh diambil sebelum langkah ini berjalan." |

### 2.5 STEMPEL KUNING — cara melaporkan status kuning

Status kuning adalah status yang paling sering disalahlaporkan, jadi lapisannya dibuat kaku:

1. **Kuning tidak pernah ditulis sebagai lulus.** Kalimat yang dilarang: "lulus dengan kuning", "pada dasarnya lulus", "kuning, abaikan". Kalimat wajib: "KUNING — bukan lulus; menunggu keputusan peninjau."
2. **Satu blok per butir kuning**, tidak digabung jadi satu paragraf umum.
3. Setiap blok wajib memuat empat hal: nama indikator + nilai + ambangnya, kode waktu atau rentang yang terdampak, alasan mengapa keadaan itu terjadi pada karya ini, dan keputusan peninjau (diterima sebagai gaya / diperbaiki / ditolak) beserta nama peninjau.
4. Bila peninjau belum memutuskan, blok ditutup dengan kalimat: "Keputusan peninjau: BELUM DIPUTUSKAN — karya ini belum boleh dinyatakan selesai."

Format blok (siap salin):

```markdown
#### Stempel Kuning — [nama gerbang]: [nama indikator]

- Indikator: [...] | Nilai terukur: [...] | Ambang kuning: [...] | Ambang merah: [...] (bila ada)
- Kode waktu terdampak: [mm:ss–mm:ss / seluruh klip]
- Mengapa begini: [alasan nyata dari karya ini, bukan alasan umum]
- Pembelaan pembuat: "[kalimat pembelaan]"
- Keputusan peninjau: [DITERIMA SEBAGAI GAYA / DIPERBAIKI / DITOLAK] — oleh [nama], [tanggal]. Alasan: [...]
```

#### Alasan kuning khas dokumenter data (hanya dari bukti nyata uji-huashu)

Empat alasan di bawah ini adalah alasan yang benar-benar tercatat pada uji shot emas 6 detik. Alasan kuning lain tidak boleh ditambahkan ke daftar ini tanpa bukti dari keluaran gerbang produksi yang bersangkutan.

| # | Butir kuning nyata pada uji | Bukti persis di berkas uji | Kalimat pembelaan siap pakai (pembuat) | Kalimat keputusan yang harus menyertainya (peninjau) |
|---|---|---|---|---|
| K1 | Gerbang: proporsi frame gerak cepat 0,0 — di bawah garis kuning 0,06 (garis merah 0,035); 69% frame benar-benar diam | `交付说明.md`, bagian gerbang film: "快速运动帧占比 0.0（< 0.035 红灯，< 0.06 黄灯）" dan "69% 的帧完全停着" | "Gerakan cepat memang hampir tidak ada: karya ini grafik batang yang tumbuh satu per satu dari garis nol; gerakannya adalah pertumbuhan batang itu sendiri, bukan gerakan kamera atau gerakan cepat. Kamera pada tabel shot memang tercatat berhenti (`停`)." | "Keputusan peninjau: [DITERIMA SEBAGAI GAYA dokumenter data / DIPERBAIKI dengan menambah gerakan di dalam shot pada titik penonton harus mengalihkan pandangan]. Kuning ini tidak menghapus kewajiban memeriksa apakah penonton masih bisa mengikuti alur angka tanpa gerakan penuntun." |
| K2 | Laporan: kepadatan peristiwa visual 0,000 kali/10 detik; dirumuskan ulang di bagian catatan produksi sebagai "平均每 10 秒只有 0.0 个视觉事件" (rata-rata hanya 0,0 peristiwa visual per 10 detik) | `交付说明.md`, tabel indikator: baris `视觉事件密度` berstatus `黄灯`; dan butir isian di bagian catatan produksi | "Peristiwa visual yang dihitung gerbang memang 0,0 per 10 detik, padahal batang tumbuh pada 0,3; 1,6; 2,5; dan sorotan menyala pada 3,9 detik (dari `镜01.json`). Pembuat menyatakan pertumbuhan dan penyalaan batang itu adalah peristiwa visual karya ini, dan menerima bahwa cara gerbang menghitung peristiwa tidak menangkapnya." | "Keputusan peninjau: [DITERIMA dengan catatan bahwa peristiwa visual karya ini adalah pertumbuhan batang dan sorotan angka puncak / DIPERBAIKI]. Peninjau wajib menonton shot-nya, bukan hanya membaca angka kepadatannya." |
| K3 | Laporan: proporsi durasi bingkai halaman tetap 0,667 (67%) | `交付说明.md`, tabel indikator: baris `固定页框时长占比` berstatus `黄灯`, nilai 0,667; dan butir isian "67% 的时长被固定的页眉、页码、标题栏、logo 框着" | "Dua pertiga durasi memang dibingkai oleh bingkai halaman yang tetap (kepala halaman, nomor halaman, bilah judul, logo). Itu adalah bingkai halaman gaya dokumenter data berkertas terang yang dipilih sejak tabel shot, bukan sisa templat yang lupa dilepas." | "Keputusan peninjau: [DITERIMA SEBAGAI GAYA halaman dokumenter data / DIPERBAIKI]. Peninjau memastikan bingkai tetap itu memang bagian dari gaya yang dipilih, bukan hiasan bawaan yang tidak disadari." |
| K4 | Laporan: luas latar kosong terang (krem/putih) 0,500 (50%) | `交付说明.md`, tabel indikator: baris `浅色空底面积（米底/白底）` berstatus `黄灯`, nilai 0,500; dan butir isian "米底/白底空着的面积平均占 50%（白板等浅底风格可以如此，确认是风格不是空着）" | "Rata-rata 50% luas gambar adalah latar kosong terang. Gaya yang dipilih adalah dokumenter data bersih berkertas terang (`paper`), jadi latar terang yang luas adalah permukaannya sendiri. Pembuat menegaskan: ini gaya, bukan gambar yang kosong karena belum diisi." | "Keputusan peninjau: [DITERIMA SEBAGAI GAYA latar terang / DIPERBAIKI]. Sesuai catatan gerbang sendiri, untuk gaya latar terang seperti papan tulis keadaan ini boleh begitu — peninjau memastikan itu gaya, bukan kekosongan." |

Catatan pendamping kuning K1 yang juga tertulis di berkas uji dan wajib ikut dilaporkan bila K1 muncul: film uji berdurasi 6,0 detik, lebih pendek dari 20,0 detik, sehingga gerbang gerak cepat "只提示不拦" (hanya memberi petunjuk, tidak menghalangi) — kecuali gambar kosong, yang tetap menghalangi pada panjang berapa pun; dan setelah potongan digabung ke film utuh, gerbang dijalankan sekali lagi pada film utuhnya. Kalimat laporannya: "Catatan gerbang: klip ini lebih pendek dari 20,0 detik, jadi gerbang gerak cepat hanya memberi petunjuk dan tidak menghalangi (gambar kosong tetap menghalangi); gerbang akan dijalankan sekali lagi pada film utuh setelah penggabungan."

---

## 3. Glosarium Istilah Gerbang Mandarin → Indonesia

Dibangun hanya dari istilah yang benar-benar muncul di berkas uji (`镜头表.md`, `镜01.json`, `output/交付说明.md`, `qa/镜01/qa.md`, `qa/镜01/qa.json`). Istilah yang tidak muncul di berkas-berkas itu tidak dimasukkan. Istilah yang ambigu dalam konteks dokumen pengiriman/QA ditandai **perlu konfirmasi saat produksi**.

Jumlah istilah: **105 entri**.

### 3.1 Tabel shot dan spesifikasi klip

| Mandarin (persis seperti tertulis) | Indonesia | Penjelasan satu kalimat |
|---|---|---|
| 画风 | gaya gambar | Deskripsi gaya visual karya, pada tabel uji tertulis sebagai dokumenter data bersih bergaya grafik Economist. |
| 色板 | palet warna | Nama palet warna yang dipakai; pada uji nilainya `paper`. |
| 角色 | karakter | Daftar karakter yang tampil; pada uji nilainya `无` (tidak ada). |
| 无 | tidak ada | Penanda ketiadaan, dipakai untuk karakter pada tabel shot dan untuk trek audio pada catatan pengiriman. |
| 时间段 | rentang waktu | Kolom tabel shot berisi rentang detik tampilnya satu baris shot (pada uji: 0–6). |
| 画面里的物 | objek dalam gambar | Kolom tabel shot berisi benda yang terlihat di gambar (pada uji: lima batang grafik harga emas). |
| 它在做什么 | apa yang dilakukannya | Kolom tabel shot berisi aksi objek tersebut (pada uji: tumbuh satu per satu dari garis nol). |
| 镜头 | shot / kamera | Dalam tabel shot: kolom pergerakan kamera; dalam nama berkas dan QA: satu shot (mis. `镜01`). |
| 镜 | shot | Satuan satu shot; `镜01` adalah shot nomor 01. |
| 停 | berhenti / diam | Nilai kolom kamera pada tabel uji: kamera berhenti, tidak bergerak. |
| 屏上字 | teks di layar | Kolom tabel shot berisi teks yang tampil di gambar (pada uji: "1,6 kali"). |
| 做法 | cara pembuatan | Kolom tabel shot berisi rujukan cara membuat shot itu (pada uji: potongan t3, berkas `镜01.json`). |
| 片段 | potongan / klip | Satu potongan video yang dirender dari satu berkas spesifikasi (pada uji: potongan t3 `镜01.json`). |
| 语法 | grammar (tata animasi) — **perlu konfirmasi saat produksi** | Dalam huashu istilah ini menunjuk keluarga pola animasi (pada uji: `t3_finance_chart`), bukan tata bahasa; padanan Indonesianya harus ditegaskan di berkas produksi agar tidak dibaca sebagai tata bahasa. |

### 3.2 Catatan pengiriman dan gerbang film

| Mandarin (persis seperti tertulis) | Indonesia | Penjelasan satu kalimat |
|---|---|---|
| 交付说明 | catatan pengiriman | Dokumen pengiriman yang ditulis `deliver.py`, berisi bagian fakta dari skrip dan bagian catatan produksi dari pembuat. |
| 成片 | film jadi | Berkas video akhir yang dikirim (pada uji: `成片.mp4`). |
| 事实 | fakta | Bagian catatan yang isinya diukur dan ditulis skrip. |
| 事实段 | bagian fakta | Seluruh blok fakta pada catatan pengiriman; ditandai komentar awal/akhir dan sidik sha256, dan tidak boleh diubah tangan. |
| 生成时间 | waktu pembuatan | Cap waktu pembuatan film jadi (pada uji: 2026-12-09 18:06:57). |
| 时长 | durasi | Panjang film dalam detik (pada uji: 6,00 detik). |
| 视频 | video | Aliran video berkas akhir (pada uji: h264). |
| 音轨 | trek audio | Aliran suara berkas akhir (pada uji: `无`, tidak ada). |
| 门禁 | gerbang | Pemeriksaan yang dapat menghalangi pengeluaran film; dalam catatan uji gerbang film dinamai `film_gate`. |
| 结论 | kesimpulan | Putusan ringkas satu gerbang (pada uji gerbang film: kuning). |
| 黄灯 | lampu kuning | Status peringatan: boleh lanjut/dikirim tetapi bukan lulus dan wajib dijelaskan serta diputuskan manusia. |
| 绿灯 | lampu hijau | Status lulus pada gerbang atau indikator yang bersangkutan. |
| 红灯 | lampu merah | Status gagal yang menghalangi; pada gerbang film, film tidak dikeluarkan. |
| 只给数 | hanya memberi angka | Jenis penyajian indikator tanpa lampu; angkanya tidak menyatakan baik atau buruk. |
| 报告 | laporan | Jenis indikator yang hanya melaporkan (paling tinggi kuning), berbeda dari indikator gerbang yang bisa menghalangi. |
| 类型 | jenis | Kolom tabel indikator yang membedakan indikator gerbang dan indikator laporan. |
| 指标 | indikator | Satu ukuran terukur pada tabel gerbang film. |
| 值 | nilai | Angka terukur satu indikator pada tabel gerbang film. |
| 快速运动帧占比 | proporsi frame gerak cepat | Indikator gerbang utama: bagian frame berisi gerakan cepat; di bawah 0,035 merah, di bawah 0,06 kuning (pada uji: 0,000, kuning). |
| 一句话 | satu kalimat | Ringkasan satu kalimat dari gerbang film yang menjelaskan keadaan film dengan angkanya. |
| 镜头内 | di dalam shot | Frasa untuk gerakan yang terjadi di dalam satu shot, bukan pada perpindahan antar-shot. |
| 翻页感 | kesan membalik halaman — **perlu konfirmasi saat produksi** | Kesan karya terasa seperti membalik halaman/slide karena gerakannya terlalu sedikit; padanan dan batas pemakaiannya perlu ditegaskan saat produksi pertama Vexy. |
| 片长 | panjang film | Durasi keseluruhan film yang dinilai gerbang (pada uji: 6,0 detik). |
| 快动门禁 | gerbang gerak cepat | Nama pendek untuk gerbang proporsi frame gerak cepat. |
| 只提示不拦 | hanya memberi petunjuk, tidak menghalangi | Perlakuan gerbang gerak cepat pada film lebih pendek dari 20,0 detik: dibaca sebagai petunjuk, bukan penghalang. |
| 空画面 | gambar kosong | Gambar tanpa isi yang tetap menghalangi pada panjang film berapa pun, menurut catatan uji. |
| 怎么改 | cara memperbaikinya | Bagian saran perbaikan yang ditulis gerbang di bawah kesimpulannya. |
| 缓推 | dorong perlahan | Gerakan kamera mendekat perlahan (pada saran gerbang: 0,6–1,5 detik) untuk melihat rincian. |
| 横移 | geser menyamping | Gerakan kamera menyamping untuk berpindah pandangan di antara beberapa objek. |
| 拉远 | tarik jauh | Gerakan kamera menjauh untuk melihat keseluruhan. |
| 快推 | dorong cepat | Gerakan kamera mendekat cepat (pada catatan uji: contoh 0,28 detik) yang berperan sebagai penekanan. |
| 砸入 | hantam masuk — **perlu konfirmasi saat produksi** | Gerakan masuk mendadak yang disebut gerbang sebagai penekanan untuk pengungkapan, pembalikan, dan angka kunci; istilah gerak pastinya perlu ditegaskan saat produksi. |
| 重音 | penekanan | Momen yang diberi tekanan visual, menurut saran gerbang hanya untuk pengungkapan, pembalikan, dan angka kunci. |
| 匀速慢推 | dorong lambat berkecepatan tetap | Dorongan lambat merata yang menurut gerbang tidak dihitung sebagai gerakan penuntun (bersama pudar dan transisi). |
| 淡入淡出 | pudar masuk / pudar keluar | Transisi pudar yang menurut gerbang tidak dihitung dalam proporsi gerak cepat. |
| 转场 | transisi | Perpindahan antar-shot; menurut gerbang, transisi secepat apa pun dikeluarkan dari hitungan gerak cepat. |
| 中段近乎纯色的空画面（最长连续） | gambar kosong hampir satu warna di bagian tengah (terpanjang berurutan) | Indikator gerbang: rentang gambar kosong hampir satu warna terpanjang di bagian tengah film (pada uji: 0,000 detik, hijau). |
| 蓝紫底画面时长占比 | proporsi durasi gambar berlatar biru-ungu | Indikator gerbang: bagian durasi film yang berlatar biru-ungu (pada uji: 0,000, hijau). |
| 最差30秒窗口的快动帧占比 | proporsi frame gerak cepat pada jendela 30 detik terburuk | Indikator laporan (hanya angka) yang menunjukkan jendela 30 detik dengan gerak cepat paling sedikit (pada uji: tidak ada nilai, ditulis "—"). |
| 运动集中度（前10%帧占运动量） | konsentrasi gerakan (10% frame teratas menanggung berapa banyak gerakan) | Indikator laporan (hanya angka) tentang ketimpangan sebaran gerakan (pada uji: 0,624). |
| 慢漂帧占比 | proporsi frame hanyut lambat | Indikator laporan: bagian frame dengan gerakan hanyut lambat (pada uji: 0,254, hijau). |
| 静止帧占比（静止本身不是坏事） | proporsi frame diam (diam itu sendiri bukan hal buruk) | Indikator laporan: bagian frame yang diam (pada uji: 0,690, hanya angka), dengan catatan gerbang bahwa diam sendiri bukan kesalahan. |
| 最长连续静止 | diam berurutan terpanjang | Indikator laporan: rentang diam berurutan paling lama (pada uji: 1,670 detik, hijau). |
| 视觉事件密度 | kepadatan peristiwa visual | Indikator laporan: jumlah peristiwa visual per 10 detik (pada uji: 0,000 kali/10 detik, kuning). |
| 最长无事件间隔 | jeda tanpa peristiwa terpanjang | Indikator laporan: jeda terpanjang tanpa peristiwa visual (pada uji: 5,920 detik, hijau). |
| 死背景（扣相机后镜内不变） | latar mati (setelah gerakan kamera dikurangkan, isi di dalam shot tidak berubah) — **perlu konfirmasi saat produksi** | Indikator laporan tentang latar yang tidak berubah di dalam shot (pada uji: 0,754, hijau); cara pengurangannya teknis dan padanannya perlu ditegaskan saat produksi. |
| 死且平的空底 | latar kosong yang mati dan datar | Indikator laporan: bagian latar kosong yang sekaligus tidak berubah dan datar (pada uji: 0,453, hijau). |
| 平底色/空底面积 | luas warna latar datar / latar kosong | Indikator laporan (hanya angka) tentang luas latar satu warna atau kosong (pada uji: 0,500). |
| 浅色空底面积（米底/白底） | luas latar kosong terang (latar krem / latar putih) | Indikator laporan: luas rata-rata latar kosong berwarna terang (pada uji: 0,500, kuning; lihat stempel K4). |
| 米底 | latar krem | Latar berwarna krem, salah satu latar terang yang dimaksud indikator di atas. |
| 白底 | latar putih | Latar berwarna putih, latar terang kedua yang dimaksud indikator di atas. |
| 固定页框时长占比 | proporsi durasi bingkai halaman tetap | Indikator laporan: bagian durasi yang dibingkai bingkai halaman tetap (pada uji: 0,667, kuning; lihat stempel K3). |
| 页眉 | kepala halaman | Salah satu unsur bingkai halaman tetap yang disebut butir isian catatan produksi. |
| 页码 | nomor halaman | Unsur bingkai halaman tetap kedua yang disebut butir isian yang sama. |
| 标题栏 | bilah judul | Unsur bingkai halaman tetap ketiga yang disebut butir isian yang sama (bersama logo). |
| 匀速慢缩放镜头时长占比 | proporsi durasi shot zum lambat berkecepatan tetap | Indikator laporan: bagian durasi berisi zum lambat merata (pada uji: 0,000, hijau). |
| 推近次数（下限） | jumlah dorong dekat (batas bawah) | Indikator laporan: frekuensi dorong dekat per menit sebagai batas bawah terukur (pada uji: 0,000 kali/menit, hijau). |
| 推近占推拉事件比例 | proporsi dorong dekat terhadap peristiwa dorong-tarik | Indikator laporan (hanya angka) tentang arah gerakan zum (pada uji: 0,000). |
| 慢漂相机镜头时长占比 | proporsi durasi shot kamera hanyut lambat | Indikator laporan (hanya angka): bagian durasi shot dengan kamera hanyut lambat (pada uji: 0,000). |
| 交叉淡化占转场比例 | proporsi pudar silang terhadap transisi | Indikator laporan: bagian transisi yang berupa pudar silang (pada uji: 0,000, hijau). |
| 原地淡变占变化帧比例 | proporsi pudar di tempat terhadap frame berubah | Indikator laporan (hanya angka): bagian frame berubah yang berupa pudar tanpa perpindahan (pada uji: 0,048). |
| 最大主体块占画面 | blok subjek terbesar menanggung berapa banyak gambar | Indikator laporan (hanya angka): luas blok subjek terbesar relatif terhadap gambar (pada uji: 0,358). |
| 与示范构图相似的时长占比 | proporsi durasi yang mirip komposisi contoh | Indikator laporan (hanya angka) tentang kemiripan komposisi dengan contoh (pada uji: tidak ada nilai, ditulis "—"). |

### 3.3 QA dan peninjauan

| Mandarin (persis seperti tertulis) | Indonesia | Penjelasan satu kalimat |
|---|---|---|
| 跑过 | sudah dijalankan | Penanda pada catatan pengiriman bahwa berkas QA yang dirujuk benar-benar hasil menjalankan `qa.py` (dengan jalan berkas dan waktu penulisannya). |
| 页面报错 | kesalahan halaman | Jumlah kesalahan halaman saat render (pada uji: 0 butir). |
| 条 | butir | Satuan hitung untuk kesalahan, petunjuk, dan butir sejenis pada catatan pengiriman. |
| 确定性 | determinisme | Sifat render yang berulang menghasilkan hasil persis sama; pada QA ditandai ✓ dan selisih maksimum piksel 0. |
| 段逐像素一致 | segmen konsisten piksel demi piksel | Rumusan catatan pengiriman untuk determinisme (pada uji: 1/1 segmen). |
| 段 | segmen | Satu potongan render yang dinilai QA (pada tabel QA uji hanya ada satu segmen, bernama `uji-huashu`). |
| 跳变 | loncatan | Perubahan frame mendadak yang dihitung QA sebagai titik loncatan (pada uji: 0 titik). |
| 处 | titik | Satuan hitung untuk loncatan pada catatan pengiriman. |
| 镜头事件 | peristiwa kamera | Peristiwa gerakan kamera yang dicatat QA; gerakan monoton dan halus dalam 2 detik tidak dihitung sebagai loncatan (pada uji: 0 butir). |
| 框景 | bingkai / framing | Nama kolom QA untuk petunjuk persoalan bingkai gambar. |
| 框景线索 | petunjuk bingkai | Petunjuk "pergi lihat frame ini" dari QA — bukan kesalahan dan tidak membuat QA gagal. |
| 半截字 | teks terpotong separuh | Salah satu petunjuk bingkai: teks yang tampil hanya separuh. |
| 叠字 | teks bertumpuk | Salah satu petunjuk bingkai: teks yang menumpuk satu sama lain. |
| 进字幕带 | masuk zona subtitle | Salah satu petunjuk bingkai: unsur gambar masuk ke pita subtitle. |
| 近空白 | hampir kosong | Salah satu petunjuk bingkai: frame yang hampir tidak berisi apa pun. |
| 运动 | gerakan | Kolom QA berisi persentase frame bergerak per segmen (pada uji: 0,54%). |
| 静止帧对 | pasangan frame diam | Kolom QA berisi persentase pasangan frame berurutan yang diam (pada uji: 61,8%). |
| 均/峰 ms | rata-rata / puncak ms | Waktu render per frame rata-rata dan tertinggi pada tabel QA (pada uji: 2,5/33,4 ms). |
| 冷启动 ms | mulai dingin ms | Waktu mulai dingin render pada tabel QA (pada uji: 6 ms). |
| 独立审片 | peninjauan film independen | Langkah peninjauan oleh pihak yang tidak ikut membuat, yang kesimpulannya ditulis sebagai berkas tersendiri. |
| 审片 | peninjauan film | Kegiatan/folder peninjauan independen; pada uji foldernya tidak berisi berkas `.md`. |
| 没派审片 | belum ada peninjau yang ditugaskan | Keadaan pada catatan uji: peninjauan independen belum dilakukan sama sekali. |
| 制作说明 | catatan produksi | Bagian catatan pengiriman yang diisi pembuat, terpisah dari bagian fakta. |
| 制作者填写 | diisi pembuat | Penanda bahwa bagian catatan produksi adalah isian manusia, bukan keluaran skrip. |
| 六种做坏方式 | enam cara membuat (karya) menjadi buruk — **perlu konfirmasi saat produksi** | Judul daftar periksa diri pada bagian catatan produksi uji; isi keenam caranya tidak tertulis di berkas uji, jadi daftarnya harus diminta dari rujukan huashu saat produksi, bukan ditebak. |
| 逐条自查 | periksa diri butir demi butir | Cara mengisi daftar periksa di atas: satu per satu, bukan penilaian umum. |
| 黄灯项逐条说明 | penjelasan butir kuning satu per satu | Kewajiban pada bagian catatan produksi: setiap butir kuning dijelaskan sendiri-sendiri. |
| 时间码 | kode waktu | Penanda waktu (pada kewajiban di atas: kode waktu + alasan mengapa keadaan itu boleh begitu). |

---

## 4. Contoh Terisi Penuh — Shot Emas 6 Detik (Data Uji Huashu)

Contoh ini diisi hanya dari berkas uji yang ada. Bagian yang memang tidak ada datanya pada uji (keluaran tersimpan `storyboard_lint` dan `clip_lint`, serta peninjauan independen) dinyatakan apa adanya sebagai belum ada — persis cara templat ini harus dipakai di produksi.

```markdown
# Catatan Pengiriman (Indonesia) — 成片.mp4 (film jadi)

- Shot / klip: 镜01 (shot 01), potongan t3 dari berkas 镜01.json
- Berkas sumber: /home/hatch/workspace/vexy/uji-huashu/成片.mp4
- Tanggal dan waktu pembuatan: 2026-12-09 18:06:57
- Durasi: 6,00 detik | Resolusi: 1920×1080 | fps: 30 | Codec video: h264 | Trek audio: tidak ada
- Sidik berkas (sha256, seperti tertulis di catatan asli): c1761e8f12c75d78
- Gaya: dokumenter data bersih gaya grafik Economist — kertas terang, garis tipis,
  satu warna aksen untuk batang utama, tanpa ornamen (dari tabel shot)
- Palet: paper | Grammar: t3_finance_chart
- Isi shot: lima batang grafik harga emas (2021: 0,95; 2022: 1,02; 2023: 1,10;
  2024: 1,35; 2025: 1,55 juta rupiah per gram) tumbuh satu per satu dari garis nol;
  batang terakhir menyala dengan teks layar "1,6 kali" (1,55 ÷ 0,95).
  Sumber data tertulis di spesifikasi: "Data ilustrasi untuk uji pipa render — bukan data pasar".
- Tanda waktu gerakan (dari 镜01.json): batang indeks 0–2 pada 0,3 dtk; batang indeks 3
  pada 1,6 dtk; batang indeks 4 pada 2,5 dtk; sorotan pada 3,9 dtk.

## A. storyboard_lint — pemeriksaan tabel shot

- Status: TIDAK ADA KELUARAN TERSIMPAN pada uji ini.
- Fakta tabel shot yang dapat dibaca langsung: kolom kamera untuk satu-satunya baris
  shot bernilai 停 (berhenti) — seluruh tabel tidak memiliki gerakan kamera.
- Kalimat laporan: "Pemeriksaan tabel shot: belum ada keluaran lint tersimpan pada uji
  ini; yang tercatat dari tabelnya sendiri ialah kamera semua shot berhenti (停),
  keadaan yang oleh gerbang ini diperlakukan sebagai butir kuning (lihat Stempel Kuning K1)."

## B. clip_lint — pemeriksaan spesifikasi klip

- Status: TIDAK ADA KELUARAN TERSIMPAN pada uji ini.
- Kalimat laporan: "Pemeriksaan spesifikasi klip: belum ada keluaran lint tersimpan
  pada uji ini; spesifikasi 镜01.json diteruskan ke render dan QA tanpa catatan lint."

## C. qa.py — pemeriksaan teknis klip hasil render

- Berkas QA: /home/hatch/workspace/vexy/uji-huashu/qa/镜01/qa.json
  (ditulis 2026-12-09 18:05:00)
- Kesalahan halaman: 0 butir
- Determinisme: 1 dari 1 segmen konsisten piksel demi piksel
- Loncatan: 0 titik; peristiwa kamera: 0 butir (gerakan dorong/tarik/geser yang
  monoton dan halus dalam 2 detik tidak dihitung sebagai loncatan)
- Petunjuk bingkai: 0 butir
- Segmen uji-huashu: gerakan 0,54%, pasangan frame diam 61,8%, waktu render
  rata-rata/puncak 2,5/33,4 ms per frame, mulai dingin 6 ms
- Kalimat laporan: "QA teknis: kesalahan halaman 0 butir; determinisme 1 dari 1 segmen
  konsisten piksel demi piksel; loncatan 0 titik; petunjuk bingkai 0 butir."

## D. deliver.py / gerbang film (film_gate) — pemeriksaan film utuh

- Kesimpulan gerbang film: KUNING.
- Satu kalimat ringkasan gerbang (terjemahan): "Gerakan cepat di dalam shot terlalu
  sedikit (0,0%, garis kuning 6%), tidak jauh dari
  kesan membalik halaman. Panjang film 6,0 detik, lebih pendek dari 20,0 detik, jadi
  gerbang gerak cepat hanya memberi petunjuk dan tidak menghalangi (gambar kosong tetap
  menghalangi); setelah digabung ke film utuh, gerbang dijalankan sekali lagi pada film
  utuhnya. 69% frame benar-benar diam."
- Indikator gerbang: proporsi frame gerak cepat 0,000 (KUNING); gambar kosong hampir
  satu warna di bagian tengah, terpanjang berurutan 0,000 detik (HIJAU); proporsi durasi
  gambar berlatar biru-ungu 0,000 (HIJAU).
- Indikator laporan terpilih: proporsi frame hanyut lambat 0,254 (HIJAU); proporsi
  frame diam 0,690 (hanya angka; diam itu sendiri bukan hal buruk); diam berurutan
  terpanjang 1,670 detik (HIJAU); kepadatan peristiwa visual 0,000 kali/10 detik
  (KUNING); jeda tanpa peristiwa terpanjang 5,920 detik (HIJAU); latar mati 0,754
  (HIJAU); latar kosong yang mati dan datar 0,453 (HIJAU); luas warna latar datar/
  latar kosong 0,500 (hanya angka); luas latar kosong terang (krem/putih) 0,500
  (KUNING); proporsi durasi bingkai halaman tetap 0,667 (KUNING); konsentrasi gerakan
  0,624 (hanya angka); blok subjek terbesar 0,358 (hanya angka).
- Cara memperbaiki menurut gerbang (terjemahan ringkas): tambahkan gerakan di dalam
  shot pada titik penonton harus melihat — dorong perlahan 0,6–1,5 detik untuk rincian,
  geser menyamping untuk berpindah antar-objek, tarik jauh untuk keseluruhan; gerakan
  besar objek itu sendiri juga dihitung. Dorongan lambat merata, pudar, dan transisi
  tidak dihitung; jangan mengisi setiap shot dengan satu dorong dekat hanya demi lulus.
- Kalimat laporan: "Gerbang film: KUNING. Film dikirim, tetapi status kuning ini BUKAN
  lulus; setiap butir kuning dijelaskan satu per satu di Stempel Kuning dan menunggu
  keputusan peninjau."

## E. STEMPEL KUNING

#### Stempel Kuning — gerbang film: proporsi frame gerak cepat (K1)

- Indikator: proporsi frame gerak cepat | Nilai terukur: 0,000 (0,0%) |
  Ambang kuning: di bawah 0,06 | Ambang merah: di bawah 0,035
- Kode waktu terdampak: seluruh klip (0,0–6,0 dtk); 69% frame benar-benar diam
- Mengapa begini: kamera pada tabel shot tercatat berhenti (停); satu-satunya gerakan
  adalah pertumbuhan batang itu sendiri.
- Pembelaan pembuat: "Gerakan cepat memang hampir tidak ada: karya ini grafik batang
  yang tumbuh satu per satu dari garis nol; gerakannya adalah pertumbuhan batang itu
  sendiri, bukan gerakan kamera atau gerakan cepat."
- Catatan gerbang yang menyertai: klip 6,0 detik ini lebih pendek dari 20,0 detik,
  jadi gerbang gerak cepat hanya memberi petunjuk dan tidak menghalangi; gerbang akan
  dijalankan sekali lagi pada film utuh setelah penggabungan.
- Keputusan peninjau: BELUM DIPUTUSKAN — karya ini belum boleh dinyatakan selesai.

#### Stempel Kuning — laporan: kepadatan peristiwa visual (K2)

- Indikator: kepadatan peristiwa visual | Nilai terukur: 0,000 kali/10 detik
  (dirumuskan gerbang sebagai: rata-rata hanya 0,0 peristiwa visual per 10 detik)
- Kode waktu terdampak: seluruh klip (0,0–6,0 dtk)
- Mengapa begini: peristiwa yang terjadi adalah pertumbuhan batang pada 0,3; 1,6;
  2,5 dtk dan sorotan pada 3,9 dtk, yang tidak tertangkap hitungan peristiwa gerbang.
- Pembelaan pembuat: "Peristiwa visual karya ini adalah pertumbuhan batang dan
  sorotan angka puncak '1,6 kali'; pembuat menerima bahwa cara gerbang menghitung
  peristiwa tidak menangkapnya."
- Keputusan peninjau: BELUM DIPUTUSKAN — karya ini belum boleh dinyatakan selesai.

#### Stempel Kuning — laporan: luas latar kosong terang (K4)

- Indikator: luas latar kosong terang (latar krem / latar putih) |
  Nilai terukur: 0,500 (rata-rata 50%)
- Kode waktu terdampak: seluruh klip (0,0–6,0 dtk)
- Mengapa begini: palet yang dipilih adalah paper — dokumenter data bersih berkertas
  terang, jadi separuh luas gambar adalah permukaan kertasnya sendiri.
- Pembelaan pembuat: "Rata-rata 50% luas gambar adalah latar kosong terang. Ini gaya
  latar terang yang dipilih, bukan gambar yang kosong karena belum diisi — sesuai
  catatan gerbang sendiri, gaya latar terang seperti papan tulis boleh begitu, asal
  dipastikan itu gaya dan bukan kekosongan."
- Keputusan peninjau: BELUM DIPUTUSKAN — karya ini belum boleh dinyatakan selesai.

#### Stempel Kuning — laporan: proporsi durasi bingkai halaman tetap (K3)

- Indikator: proporsi durasi bingkai halaman tetap | Nilai terukur: 0,667 (67%)
- Kode waktu terdampak: 67% durasi klip
- Mengapa begini: selama bagian itu gambar dibingkai unsur tetap berupa kepala
  halaman, nomor halaman, bilah judul, dan logo.
- Pembelaan pembuat: "Dua pertiga durasi memang dibingkai oleh bingkai halaman yang
  tetap. Itu adalah bingkai halaman gaya dokumenter data berkertas terang yang dipilih
  sejak tabel shot, bukan sisa templat yang lupa dilepas."
- Keputusan peninjau: BELUM DIPUTUSKAN — karya ini belum boleh dinyatakan selesai.

## F. Peninjauan independen

- Peninjau: belum ditugaskan
- Berkas kesimpulan peninjau: belum ada (folder peninjauan 审片 tidak berisi berkas .md)
- Kalimat laporan: "Peninjauan independen: BELUM DILAKUKAN — belum ada peninjau yang
  ditugaskan dan belum ada berkas kesimpulan peninjau. Keputusan akhir tidak boleh
  diambil sebelum langkah ini berjalan."

## G. Keputusan akhir

- Keputusan: BELUM DIPUTUSKAN
- Alasan keputusan: gerbang film berkesimpulan KUNING (bukan lulus) dengan empat butir
  kuning yang pembelaannya sudah ditulis di Stempel Kuning, dan peninjauan independen
  belum dilakukan; kedua hal itu harus selesai sebelum shot ini dinyatakan selesai.
```

---

*Dokumen lapisan laporan — dibuat pada Fase 2 proyek Vexy. Tidak mengubah perkakas huashu-art-motion, tidak mengubah berkas uji-huashu, dan tidak menjalankan ulang gerbang apa pun; seluruh istilah dan angka dikutip dari berkas uji yang tercantum di kepala dokumen.*
