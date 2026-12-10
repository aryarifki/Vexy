# Vexy

Studio video panjang YouTube milik Adryan: dokumenter, cerita, dongeng, dan film
dalam format 16:9, diproduksi dengan pipa otomatis yang diawasi manusia.
Repo ini adalah rumah proyeknya — dokumen keputusan, laporan audit, dan kode
studio. Gudang bahannya terpisah di repo
[Vexy-Skills](https://github.com/aryarifki/Vexy-Skills) (62 gaya animasi +
6 skill agen, ekstrak pustaka Nafay 3D dengan atribusi dipertahankan).

## Arsitektur

- **Dua mesin render.** Remotion adalah tulang punggung utama (warisan pipa
  Wealthnest yang sudah terbukti produksi, memegang pekerjaan presisi data).
  Jalur HTML memakai huashu-art-motion sebagai arsitektur acuan, ditambah
  harness render gaya milik studio ini yang mengubah folder gaya Vexy-Skills
  menjadi MP4 16:9 secara lokal.
- **Kru produksi.** GRIM (Muse) sebagai koordinator dan hakim mutu; papan
  swarm sebagai lapisan koordinasi pekerja; agy (Antigravity, dua kolam kuota
  Google) sebagai kru pendiri sejak Fase 2, dengan izin akses penuh ke semua
  proyek dari pemilik.
- **Suara.** Narasi memakai pipa VO yang sama dengan Wealthnest: Orus API,
  prosedur take paralel, dan gerbang mutu suku kata per detik (SPS) — untuk
  format panjang diterapkan per adegan, bukan satu take utuh.

## Status per 10 Desember 2026

- Audit Fase 1 atas Vexy-Skills selesai: 62 gaya terpetakan, 5 skill agen
  dinilai (2 adaptasi, 1 acuan, 1 dorman, 2 tolak beralasan).
- Analisis 31 sumber skill fusi Wealthnest dari berkas aslinya selesai;
  putusan per sumber ada di `docs/LAPORAN-ANALISIS-SUMBER-FUSI.md`.
- Uji penentu huashu-art-motion **LULUS**: setup resmi ±4,3 menit, render
  adegan uji 6 detik 1920×1080 dalam 25 detik, gerbang QA resmi lolos dengan
  status kuning yang dapat dipertahankan. Catatan kerasnya: seluruh perkakas
  dan laporan gerbang huashu berbahasa Mandarin.
- Harness studio terbukti pada empat gaya: 02 Chalk Talk (16:9 bawaan),
  28 Timeline Rail (diporting sungguhan ke 16:9), 31 Storybook (mode
  panggung), dan 05 Data Story (uji asap).
- Registri 62 gaya selesai: **7 SIAP RENDER** · **41 PERLU PORTING** (hari ini
  bisa dipakai lewat mode panggung) · **14 BERAT-3D** (three.js, lambat tanpa
  GPU).
- Skill `youtube-channel-strategist` ditambahkan ke Vexy-Skills sebagai skill
  keenam (commit `9632424`) dan terpasang aktif untuk perencanaan kanal.
- Dua pekerjaan **sedang berhenti** atas perintah pemilik dan hanya bergerak
  lagi atas perintahnya: (1) contoh video gaya 05 Data Story untuk penilaian
  pilot, (2) pemberlakuan akses agy tanpa batas ke semua profil (keputusan
  izinnya sudah diberikan; eksekusi teknisnya terhenti di tengah).
- Pilot pertama sudah diputuskan: dokumenter gaya **05 Data Story**, topik
  "Sejarah Uang Kertas: dari Jiaozi Dinasti Song sampai Rupiah". Kanal
  YouTube Vexy belum dibuat; itu langkah manual pemilik.

## Peta isi repo

| Jalur | Isi |
| --- | --- |
| `ROADMAP.md` | Roadmap lima fase beserta status mutakhir tiap fase. |
| `docs/LAPORAN-AUDIT-VEXY-SKILLS.md` | Audit Fase 1: putusan 5 skill agen, peta keluarga 62 gaya, jawaban fork mesin render, rekomendasi pilot. |
| `docs/LAPORAN-ANALISIS-SUMBER-FUSI.md` | Analisis 31 sumber skill fusi Wealthnest dari berkas aslinya dan putusannya untuk Vexy. |
| `studio/harness/` | Harness render gaya HTML → MP4 16:9 (`render.py`, README cara pakai, `vendor/` berisi three.js + peta font + skrip unduh vendor). |
| `studio/REGISTRI-GAYA.md` | Registri seluruh 62 gaya: keluarga, medium, aspek bawaan, status, cara memanggil. Dibangun oleh `studio/bangun_registri.py`. |
| `studio/gaya-port/` | Hasil porting gaya vertikal ke 16:9 (saat ini: 28 Timeline Rail, lengkap dengan skrip portingnya). |
| `uji-huashu/` | Artefak uji penentu huashu: tabel shot, spec adegan, catatan penyerahan resmi, dan laporan QA. |
| `bukti/` | Arsip bukti pengujian pipa render: catatan, log, dan berkas hasil tiap uji. Indeksnya di `bukti/README.md`. |
| `previews/` | Contoh hasil render seluruh 62 gaya dari uji asap pipa HyperFrames (`gaya-NN.mp4` + poster `gaya-NN.jpg`). |
| `LICENSE` | Apache License 2.0. |

## Bukti pengujian

Klaim teknis repo ini (master 1080p dua jalan, prosedur VO format
panjang, perbandingan mesin render, sampai putusan negatif render
Kaggle) dibuktikan oleh pengujian nyata yang catatan dan berkas
hasilnya disimpan di folder [`bukti/`](bukti/README.md), lengkap dengan
hasil negatif dan pekerjaan yang terhenti, apa adanya.

## Catatan reproduksi

- Berkas font biner di `studio/harness/vendor/fonts/` (±400 berkas woff2,
  ±9 MB) **tidak ikut repo ini** karena jalur push repo ini khusus teks;
  font dibangun ulang secara lokal oleh `studio/harness/vendor/unduh_vendor.py`
  dan dipetakan oleh `fonts-map.json` yang ikut terbit.
- Media hasil render produksi (`*.mp4`, folder `studio/render-keluar/`)
  tidak disimpan di repo; lihat `.gitignore`. Pengecualian yang disengaja:
  pratinjau uji asap 62 gaya di `previews/` dan berkas hasil pengujian di
  `bukti/` memang diterbitkan sebagai contoh dan arsip bukti.
