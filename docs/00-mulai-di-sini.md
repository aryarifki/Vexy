# Vexy — Mulai di Sini (pembaruan 2026-12-15)

Vexy adalah sistem produksi video YouTube long-form berbahasa Indonesia
dengan enam niche terkunci. Dokumen ini adalah pintu masuk panduan
reproduksi terbaru; dokumen fase sebelumnya di repo ini tetap berlaku
sebagai sejarah keputusan, dan bila ada pertentangan, dokumen bertanggal
lebih baru yang menang.

Tujuan panduan ini: orang lain dengan alat yang sama dapat membuat video
dengan hasil yang sama persis — naskah yang sama, VO yang sama, timeline
yang sama, chunk yang sama, dan gerbang QC yang sama.

## Enam niche terkunci

1. Anatomi Pasar — forensik pasar modal, hukum, dan psikologi berbasis data.
2. Dokumenter sejarah non-ekonomi.
3. Dongeng animasi misteri dan horor.
4. Forensik Hukum dan Data Publik Sehari-hari — politik hanya masuk lewat
   data kebijakan dan putusan resmi, bukan forensik politik.
5. AI praktis untuk bisnis dan produktivitas.
6. Psikologi dan filsafat praktis.

Urutan peluncuran kanal (disetujui 2026-12-14): Forensik Hukum & Data
Publik pertama, lalu AI Praktis, Psikologi, Anatomi Pasar, Sejarah, Horor.
Kanal pertama yang lahir adalah Berkas Warga (@BerkasWargaID); video
pertamanya "KTP Hilang Diminta Bayar? Tarif Resmi di Undang-Undang Rp0"
terbit publik 2026-12-14: https://youtu.be/5iG5QD1lMew dan Short-nya
https://youtube.com/shorts/hW9dje3fq_U

Status jujur per 2026-12-15: lima niche lain belum diluncurkan. Master
Anatomi Pasar V8, Tambora V2 (Sejarah), Horor v2, Psikologi v2, dan AI
Praktis sudah selesai dirender tetapi belum terbit, menunggu vonis dan
keputusan terbit pemilik proyek. Pilot enam niche lulus vonis arah
sekilas 2026-12-14; itu bukan persetujuan atas cacat yang belum terlihat
dan bukan deklarasi layak kanal.

## Arsitektur: satu orkestrator, banyak resep

Lima alat render tidak dilebur jadi satu mesin. Satu naskah, satu
timeline, dan satu manifest menjadi pusat kebenaran tiap video; tiap alat
menerima pesanan adegan dan mengembalikan chunk MP4 seragam tanpa audio.
Audio hanya lahir dari satu mix pusat.

| Alat | Tugas |
|---|---|
| Sculta | Memodelkan objek 3D, mengekspor aset (GLB) untuk three.js/Cpp 3d |
| Cpp 3d (C++) | Shot pahlawan sinematik hemat: jalan basah, kabut, refleksi, signage neon |
| three.js | Panggung ruang 2.5D, kamera terbang, objek Sculta |
| Remotion | Komposisi vertikal pendek presisi per frame, tipografi dan data |
| HyperFrames | Rangka bab video panjang 1920×1080, transisi antar bab |
| whisper.cpp | Timestamp per kata dari VO (timing, bukan tampilan) |
| CaptionPotongan | Menampilkan caption potongan 2–3 kata mengikuti alignment |
| FFmpeg | Menyambung chunk, satu mix audio pusat, QC loudness |

Resep Vexy: HyperFrames rangka bab, Cpp 3d shot pahlawan, three.js ruang,
Sculta model, whisper.cpp timing kata.

## Mesin render

VM adalah mesin render utama untuk seluruh proyek tanpa kecuali.
Kontainer hanya cadangan atas perintah eksplisit pemilik per produksi
(aturan 2026-12-15 22:30 WIB). Folder proyek persisten di mesin mana pun
wajib di penyimpanan persisten; folder temporer hanya untuk cache sesaat.

## Urutan baca

1. `docs/01-orkestrasi-render.md` — enam tahap orkestrasi dan disiplin antarmuka.
2. `docs/02-panduan-reproduksi.md` — prasyarat, versi alat, langkah ujung ke ujung.
3. `docs/03-panduan-per-niche.md` — bahasa visual terkunci tiap niche.
4. `docs/04-registri-64-gaya.md` — katalog 64 gaya.
5. `docs/05-audit-perapian-64-gaya.md` — status simpan/arsip/hapus kandidat.
6. `templates/` — manifest chunk, storyboard, daftar periksa QC.
7. `tools/preflight.py` — pemeriksa QC mesin.

Atribusi: gaya 01–62 berasal dari pustaka Vexy-Skills (ekstrak
nafay3d.com); atribusi Nafay 3D wajib dipertahankan. Gaya 63 Meja Cahaya
Arsip dan 64 Reka Adegan adalah milik proyek ini.
