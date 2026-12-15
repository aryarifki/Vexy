# Orkestrasi Render Vexy

Satu orkestrator untuk semua proyek, yang berbeda hanya resepnya. Aturan
yang sama tidak boleh hidup di dua tempat.

## Enam tahap

1. **Naskah dan VO.** Naskah dikunci. VO digenerate sekali tanpa audit
   kualitas; pemilik menyetujui atau menolak dari telinganya sendiri.
   Jeda universal disisipkan sesudahnya dari alignment kata sebenarnya:
   +0,70 detik sesudah kalimat pembuka, +0,45 detik di batas
   kalimat/bagian biasa, +0,65 detik sebelum kalimat penutup, di atas
   jeda alami take, tanpa time-stretch dan tanpa generate ulang. Titik
   sisip wajib menempel ke ujung ucapan sebenarnya dari energi suara dan
   diverifikasi mesin: energi 150 ms sesudah titik potong harus hening,
   dan total hening antar kalimat diukur. Alignment kata menjadi jam
   utama seluruh video. Potong 0,22 detik terakhir tiap take TTS di mix
   untuk membuang artefak ekor.
2. **Storyboard.** Naskah dipecah menjadi adegan/bab; tiap adegan diberi
   label alat berdasarkan kekuatan alat, bukan selera sesaat. Sampel arah
   mendahului render penuh; sisa kekurangan sampel wajib ditutup di
   produksi penuh atau dinyatakan eksplisit sebelum render penuh. Vonis
   sampel adalah vonis arah, bukan persetujuan cacat.
3. **Aset.** Model Sculta, ilustrasi, musik, dan SFX disiapkan sekali,
   bertag, dan dicatat lisensinya per berkas. Aset pustaka yang dipakai
   ulang wajib dicek frame-nya. SFX yang tayang wajib berlisensi bersih
   dengan sumber tercatat, CC0 diutamakan, dan dipilih dari karakter
   terukur berkasnya, bukan dari namanya. Musik baru digenerate lewat
   Flow Music (flowmusic.app).
4. **Render chunk.** Tiap alat merender chunk-nya di VM, 4 worker paralel,
   chunk besar, format antara seragam: resolusi dan frame rate sesuai
   resep, ruang warna sama, tanpa audio. Chromium memakai SwiftShader
   (WebGL di CPU) sampai jalur GPU terbukti bekerja; three.js adalah
   beban CPU paralel. Bila kontainer cadangan dipakai atas perintah
   eksplisit: worker Chromium maksimal 2, batas waktu per render, dan
   proses yatim dibunuh sesudah render.
5. **Perakitan.** FFmpeg menyambung chunk mengikuti timeline dan memasang
   satu mix pusat: VO berjeda universal, musik, SFX, caption dari
   alignment yang sama. Audio tidak pernah lahir per chunk dan tidak
   pernah di-concat per chunk sebagai AAC. Fade musik dihitung dari
   waktu absolut bab.
6. **QC dan vonis.** Preflight nol gagal, daftar teks layar diaudit mata,
   loudness terukur, lalu vonis mata dan telinga pemilik sebelum terbit.
   Persetujuan terbit adalah perintah terpisah dari persetujuan hasil.

## Disiplin antarmuka

- Setiap chunk tercatat di manifest dengan hash masukan dan keluaran;
  adegan yang tidak berubah tidak dirender ulang.
- Tidak ada alat yang mengarang timing sendiri; semuanya tunduk pada
  alignment VO.
- Teks layar hanya teks penonton. Label beat, nama adegan, nama berkas,
  dan istilah produksi dilarang tampil di frame, termasuk keterangan
  transisi. Daftar teks layar diaudit mata sebelum render penuh.
- Satu penyebutan visual per angka/kata kunci; teks minimum 30 px pada
  1920×1080; label sumber maksimal 64 karakter; tumpang tindih beat
  maksimal 0,10 detik; tidak ada frame residu sesudah jeda bab; tanpa
  kicker.
- Transisi antar bab memperlihatkan bab berikutnya lewat ilustrasi dan
  keterangan isinya, tanpa kata "Selanjutnya".
- Clickbait jujur: rasa penasaran boleh, fakta dan angka tidak dikarang.
  Judul dan thumbnail satu janji yang dibayar isi.
- Motionmaxxing: tidak ada frame mati, mendarat melambat, pergi
  mempercepat, tidak ada yang tumbuh dari nol, potong saat bergerak,
  tanpa page chrome, tanpa pola deck, ilustrasi/data mendominasi, gerak
  mengikuti onset nyata. Pengecualian sadar ditulis di dokumen proyek.
- Intro kanal ditempatkan sesudah bagian pembuka/hook materi, bukan di
  detik pertama: pembuka mengait penonton, lalu intro identitas, lalu
  badan video.
- Hashtag 3–5 tertarget per postingan, disesuaikan platform; YouTube
  2–3 di metadata.
