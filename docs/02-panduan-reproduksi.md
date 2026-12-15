# Panduan Reproduksi Ujung ke Ujung

Langkah ini mereproduksi cara video Vexy dibangun. Versi alat adalah pin
yang terverifikasi terpasang pada 2026-12-14/15; jangan menaikkan versi
di tengah produksi berjalan.

## Prasyarat dan versi persis

| Alat | Versi | Peran |
|---|---|---|
| HyperFrames | 0.10.43 | Rangka bab, mesin render resmi Vexy |
| GSAP | 3.15.1 | Animasi di dalam komposisi HyperFrames |
| three.js | 0.187.0 (r187) | Ruang 2.5D/WebGL |
| Remotion | 4.0.549 | Komposisi vertikal, Shorts corong |
| React / React DOM | 18.3.1 | Runtime Remotion |
| TypeScript | ^5.6.0 | Komposisi Remotion |
| Node.js | v24 | Runtime render |
| Python | 3.12 | Preflight, artifacts, QC |
| FFmpeg | 8.1.2 | Gabung chunk, mix, loudness, QC decode |
| Pillow / NumPy / SciPy | 10.2.0 / 1.26.4 / 1.11.4 | Gambar dan analisis audio/data |
| whisper.cpp | clone ggml-org/whisper.cpp | Timestamp per kata dari VO |
| yt-dlp | 2026.12.12 | Referensi dan verifikasi |
| Gemini TTS | gemini-3.8-flash-lite-tts | VO; API utama, AI Studio cadangan resmi saat kuota habis |
| Sculta | sesuai skill proyek | Model 3D, ekspor GLB |
| Cpp 3d | C++20, clang++/g++ | Shot pahlawan sinematik CPU |

Instalasi inti:

```bash
npm install hyperframes@0.10.43 gsap@3.15.1 three@0.187.0
npm install remotion@4.0.549 @remotion/cli@4.0.549 react@18.3.1 react-dom@18.3.1
pip install pillow==10.2.0 numpy==1.26.4 scipy==1.11.4 yt-dlp==2026.12.12
git clone https://github.com/ggml-org/whisper.cpp
```

Kredensial layanan apa pun tidak pernah masuk repo, chat, atau log.
Simpan di penyimpanan rahasia milikmu sendiri.

## Struktur artifacts per episode

```
artifacts/
├── _shared/                    # cache lintas episode, tidak di-commit
└── <niche-atau-kanal>/
    └── <ep-id>_<slug>/
        ├── manifest.json       # kontrak episode, pusat kebenaran
        ├── 00_plan/            # RESEARCH.md, SCRIPT.md, LINES.tsv, BEATS.tsv, TIMELINE.json
        ├── 01_audio/           # takes/, VO.wav, WORDS.tsv, cues.tsv, mix.wav
        ├── 02_assets/          # images/, videos/, komposisi, STYLE_LOCK, CHARACTERS.json
        ├── 03_chunks/          # shots/ (001.mp4 + 001.json), bab-01.mp4, ...
        ├── 04_qc/              # contact sheet, QC_REPORT.md, lembar gerbang, beban/biaya
        └── 05_publish/         # final_1080p30.mp4, thumbnail.jpg, metadata.md, signoff.json
```

Tahap N hanya membaca tahap sebelumnya dan menulis ke foldernya sendiri.
Manifest menunjuk timeline dan mencatat hash-nya, tidak menduplikasi isi
timeline. Revisi sesudah terbit adalah sub-versi baru; berkas terbit
tidak diubah. Intermediate episode terbit diprune sesudah minimal 14
hari; aset, master, dan arsip tidak pernah dihapus otomatis.

## Langkah produksi

1. **Riset dan jangkar fakta.** Setiap paket wajib punya jangkar konkret
   terverifikasi dari sumber resmi/primer. Yang belum terverifikasi
   ditandai eksplisit, tidak dikarang. Catat sumber tiap angka.
2. **Naskah.** Tulis untuk telinga: kalimat pendek, satu gagasan per
   kalimat, pembuka langsung masuk materi (cold open). Judul dan
   thumbnail clickbait jujur dirancang bersama naskah.
3. **VO sekali generate.** Satu take utuh dari model TTS terkunci,
   langsung dikirim untuk vonis telinga pemilik, tanpa audit kualitas,
   tanpa perburuan take. Periksa hanya kebocoran instruksi di kepala
   transkrip dan sinkronisasi beat; bila bocor, generate ulang segmen
   itu dan catat.
4. **Alignment dan jeda.** Jalankan whisper.cpp untuk timestamp kata.
   Sisipkan jeda universal (+0,70/+0,45/+0,65 detik) menempel ujung
   ucapan sebenarnya, verifikasi energi 150 ms sesudah titik potong
   hening dan total hening antar kalimat terukur. Potong ekor 0,22
   detik tiap take di mix. Geser semua timing sesudahnya.
5. **Storyboard dan label alat.** Pecah naskah menjadi bab dan beat.
   Tiap beat: ilustrasi/data dominan, satu penyebutan visual per angka,
   teks layar hanya teks penonton. Beri label alat per adegan
   (HyperFrames/three.js/Cpp 3d/Sculta/Remotion). Buat sampel arah
   lebih dulu untuk gaya atau arah baru.
6. **Aset.** Generate ilustrasi sinematik, model Sculta diekspor GLB,
   musik dari pustaka berlisensi atau Flow Music, SFX berlisensi bersih
   tercatat per berkas. Simpan aset bertag untuk dipakai ulang; cek
   frame sebelum pakai ulang.
7. **Render chunk.** Render di VM, 4 worker, chunk besar, tanpa audio,
   format seragam 1920×1080 30 fps untuk long-form. Catat hash masukan
   dan keluaran tiap chunk di manifest. Chunk yang tidak berubah tidak
   dirender ulang.
8. **Perakitan dan mix.** FFmpeg menyambung chunk mengikuti timeline,
   memasang satu mix pusat (VO, musik sekitar 0,15 di bawah VO, SFX),
   caption dari alignment yang sama, intro kanal sesudah pembuka.
   Ukur loudness dan true peak; target sekitar −14 LUFS untuk long-form.
9. **QC.** Jalankan `tools/preflight.py`, audit daftar teks layar dengan
   mata, cek frame kontak tiap bab dan transisi, dengarkan mix utuh.
   Isi lembar gerbang: lulus terukur, gagal dengan pengecualian tertulis,
   tidak terbukti, atau N/A tertulis. Tidak ada lulus diam-diam.
10. **Vonis dan terbit.** Master dikirim untuk vonis mata dan telinga
    pemilik. Terbit hanya atas perintah terpisah. Metadata: judul,
    deskripsi dengan sumber, hashtag 2–3 di YouTube, label konten AI
    bila berlaku, thumbnail satu hero teks sangat sedikit.

## Contoh nyata

Forensik Hukum KTP Rp0 di Berkas Warga adalah contoh ujung ke ujung yang
sudah terbit: https://youtu.be/5iG5QD1lMew dengan Short corong
https://youtube.com/shorts/hW9dje3fq_U . Intro kanal Berkas Warga dan
Wealthnest IDN membuktikan orkestrator yang sama di skala 10 detik:
Sculta memodelkan, Cpp 3d signage neon, three.js ruang, Remotion
tipografi, FFmpeg perakitan, semuanya chunk seragam dari satu timeline.
