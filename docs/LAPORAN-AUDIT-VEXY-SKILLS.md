# Laporan Audit Fase 1 — Vexy-Skills untuk Proyek Vexy

Tanggal audit: 2026-12-10 · Auditor: GRIM · Sumber: clone publik `aryarifki/Vexy-Skills` di `~/workspace/vexy/audit-vexy-skills/` (ekstrak nafay3d.com, 2026-12-09; isi clone tidak diubah, tidak ada skrip yang dijalankan, tidak ada skill yang dipasang).

## 1. Ringkasan Putusan

- **Fork mesin render: mesin HTML/three.js ADOPSI sebagai mesin render kedua Vexy** (di samping Remotion), karena mesinnya memang dirancang untuk render programatis headless. Gaya-gayanya yang diadopsi **selektif**: 7 gaya landscape adalah warga kelas satu 16:9; 55 gaya vertikal perlu porting tata letak per gaya, bukan sekadar ganti angka kanvas.
- **Dari 5 skill agen: 0 adopsi mentah, 3 adaptasi, 2 tolak.** Tidak satu pun layak dipasang apa adanya ke pipa GRIM; yang bernilai adalah pola mesin dan harness rendernya.
- **Pilot pertama yang direkomendasikan: keluarga Dokumenter/Penjelas, gaya 05 Data Story** (16:9 bawaan, 2D canvas, biaya produksi terendah), topik jembatan dari Wealthnest.
- Bukti lingkungan VM ini: ffmpeg ✓, Node v24 ✓, Python 3.12 ✓; **belum ada** biner Chromium/Chrome dan **belum ada** Blender; RAM ±8 GB dan CPU bersama terbatas, sehingga render WebGL 3D akan berjalan lewat SwiftShader (perangkat lunak, lambat) dan render Blender 3D tidak realistis untuk format panjang di VM ini.

## 2. Peta Keluarga Gaya (62 gaya)

Kanvas bawaan menentukan kelayakan 16:9: gaya **01–07 berkanvas 1280×720 (16:9 bawaan)**; gaya **08–62 berkanvas 720×1280 (vertikal)**. Mesin menggambar sebagai fungsi murni dari `t` dengan konstanta `W/H` terdeklarasi, jadi gaya vertikal *bisa* diubah kanvasnya, tetapi tata letaknya (zona teks, "middle third", ukuran kartu) dirancang untuk bingkai tinggi — mengubahnya ke 16:9 adalah pekerjaan porting tata letak per gaya, kompleksitas sedang.

### A. Dongeng / Cerita

| Gaya | Medium | Kanvas bawaan | 16:9 | Kompleksitas |
| --- | --- | --- | --- | --- |
| 31 Storybook | Ilustrasi 2D canvas | Vertikal | Porting | Rendah–sedang |
| 58 Shadow Puppets | Siluet 2D (wayang) | Vertikal | Porting | Sedang |
| 61 Woodcut Tale | Ilustrasi 2D cukil kayu | Vertikal | Porting | Sedang |
| 27 Parchment Map | Ilustrasi 2D peta perkamen | Vertikal | Porting | Sedang |
| 26 Comic Panels | Ilustrasi 2D panel komik | Vertikal | Porting | Sedang |
| 30 Evidence Board | Kolase 2D papan bukti | Vertikal | Porting | Sedang |
| 22 Paper Craft | Ilustrasi 2D kertas gunting | Vertikal | Porting | Rendah–sedang |
| 25 Zine Collage | Kolase 2D | Vertikal | Porting | Sedang |
| 32 Pixel Quest | Pixel art 2D retro | Vertikal | Porting | Sedang |

### B. Dokumenter / Penjelas

| Gaya | Medium | Kanvas bawaan | 16:9 | Kompleksitas |
| --- | --- | --- | --- | --- |
| 01 Creator Motion Graphics | Tipografi kinetik 2D | **1280×720** | **Bawaan** | Rendah |
| 03 Clean Tech | Tipografi kinetik + kartu UI 2D | **1280×720** | **Bawaan** | Rendah |
| 05 Data Story | Data/grafik 2D | **1280×720** | **Bawaan** | Rendah |
| 04 Software Walkthrough | Layar & UI 2D | **1280×720** | **Bawaan** | Rendah |
| 07 Pop Info | Ilustrasi 2D infografik | **1280×720** | **Bawaan** | Rendah–sedang |
| 02 Chalk Talk | Gambar tangan 2D (kapur) | **1280×720** | **Bawaan** | Rendah |
| 34 Swiss Grid | Tipografi kinetik 2D | Vertikal | Porting | Rendah |
| 23 Marker Board | Gambar tangan 2D | Vertikal | Porting | Rendah |
| 24 Blueprint | Gambar tangan/teknis 2D | Vertikal | Porting | Rendah–sedang |
| 28 Timeline Rail | Data 2D lini masa | Vertikal | Porting | Rendah |
| 29 Isotype | Data 2D piktogram | Vertikal | Porting | Rendah |
| 35 Math Canvas | Data 2D matematika | Vertikal | Porting | Sedang |
| 36 Tactics Board | Data 2D papan taktik | Vertikal | Porting | Rendah |
| 37 Market Tape | Data 2D pita pasar | Vertikal | Porting | Rendah |
| 08 Clay Diorama | **3D three.js (clay)** | Vertikal | Porting | Tinggi (WebGL) |
| 09 Bio Glow | 3D three.js | Vertikal | Porting | Tinggi |
| 10 Cosmic Scale | 3D three.js | Vertikal | Porting | Tinggi |
| 11 Exploded View | 3D three.js | Vertikal | Porting | Tinggi |
| 12 Low-Poly Atlas | 3D three.js | Vertikal | Porting | Tinggi |
| 13 Size Lineup | 3D three.js | Vertikal | Porting | Sedang–tinggi |
| 14 Data City | 3D three.js | Vertikal | Porting | Tinggi |
| 15 Glass Icons | 3D three.js | Vertikal | Porting | Sedang–tinggi |
| 16 Iso Cutaway | 3D three.js | Vertikal | Porting | Tinggi |
| 17 Globe Arcs | 3D three.js | Vertikal | Porting | Sedang–tinggi |
| 18 Physics Toybox | 3D three.js fisika | Vertikal | Porting | Tinggi |
| 19 Deep Layers | 3D three.js | Vertikal | Porting | Tinggi |
| 20 Synth Grid | 3D three.js | Vertikal | Porting | Tinggi |
| 21 Product Turntable | 3D three.js | Vertikal | Porting | Sedang–tinggi |

### C. Film Pendek / Animasi Naratif

| Gaya | Medium | Kanvas bawaan | 16:9 | Kompleksitas |
| --- | --- | --- | --- | --- |
| 60 Rubber Hose Reel | Animasi karakter 2D gaya 1930-an | Vertikal | Porting | Sedang–tinggi |
| 59 Visual Novel | Karakter 2D + kotak dialog | Vertikal | Porting | Sedang |
| 62 Neon Line | Gambar garis neon 2D | Vertikal | Porting | Sedang |
| 41 Chat Story | Naratif UI percakapan | Vertikal | Porting | Rendah |
| (mesin) blender-story-shorts | 3D Blender karakter berakting | 9:16/16:9/1:1 | Bawaan (di skill) | Sangat tinggi |

### D. Lain-lain (bukan gaya mandiri untuk format panjang)

- **Edit Overlay (48–57, kecuali 56)**: Punch Captions, Karaoke Subs, Callout Kit, Lower Thirds, Headline Backdrop, Stack Split, Sticker Pop, Glitch Pack, VHS Camcorder — lapisan di atas footage orang, berguna nanti sebagai kit overlay, bukan mesin cerita. 56 Doc Cinema adalah perkecualian yang relevan untuk dokumenter berbasis footage.
- **Shorts Format (38–40, 42–47)**: Quiz Countdown, Top 5 Countdown, Tier List, Versus Split, Myth or Fact, Recipe Steps, Quote Cinema, Breaking Desk, Podcast Clip — format vertikal pendek; hanya 06 Warm Canvas (Talking Head, 1280×720) yang relevan sebagai pasangan ai-video-editor.

## 3. Tabel Nilai 5 Skill Agen

| Skill | Tugas | Dependensi run pertama | Model/API berbayar | Risiko keamanan | Putusan |
| --- | --- | --- | --- | --- | --- |
| `faceless-shorts` | Short vertikal faceless dari topik: naskah, VO Kokoro lokal, caption sinkron kata, 6 gaya gambar-kode, render headless Chrome + ffmpeg | Node 22+, Chrome, venv Python (numpy, scipy, kokoro-onnx, faster-whisper); unduh model ±0,9 GB (Kokoro ±340 MB dari rilis GitHub kokoro-onnx, Whisper small.en ±0,5 GB) | Tidak ada (semua lokal/gratis). **Pengecualian: fitur unggah YouTube via Zapier** (layanan eksternal, butuh koneksi akun) | Sedang-rendah: unduhan model dari sumber resmi; bagian Zapier (§5b SKILL.md) menyambungkan akun YouTube ke layanan pihak ketiga dan mengharuskan berkas di-host di URL publik sementara — **wajib dicabut**. Suara Kokoro bawaan berorientasi Inggris; tidak ada suara Indonesia | **ADAPTASI** — pola mesinnya (capture headless + caption per kata + QA contact sheet) persis tumpukan VM kita, tetapi hanya 9:16, VO harus diganti tumpukan VO kita, dan jalur Zapier dibuang |
| `ai-video-editor` | Mengedit rekaman talking-head milik pengguna: potong senyap/retake via Whisper, grafis gerak 7 gaya landscape, render 16:9 | pip: faster-whisper, playwright, numpy, pillow + unduh Chromium headless ±150 MB; ffmpeg terpisah | Tidak ada | Rendah: instalasi pip standar, tanpa kredensial, tanpa unggahan. Dukungan bahasa hanya Inggris/Hindi | **ADAPTASI** — bukan mesin inti Vexy (Vexy faceless), tetapi harness render 16:9-nya (transcribe → cut → render, Playwright) adalah bukti hidup pola render gaya landscape dan layak diadopsi sebagai harness acuan + opsi format talking-head kelak |
| `blender-story-shorts` | Cerita animasi 3D (Pixar/Zack D. Films): karakter berakting, pustaka 43 klip animasi CC0, render Blender headless; mendukung long-form 16:9 | **Blender 4.4+ (belum ada di VM)**, ffmpeg, Python 3.10–3.12; unduh Kokoro ±350 MB | Opsional: ForgeGUI (konektor berbayar, kredit per karakter/prop/musik) dan ElevenLabs (API key via env/berkas kunci; skripnya sendiri melarang mencetak kunci) | Rendah–sedang: unduhan model resmi; kunci API ditangani dengan pola yang benar; risiko utama bukan keamanan melainkan **komputasi** — render 3D menit-panjang di CPU bersama VM ini tidak realistis | **ADAPTASI BERSYARAT (tunda)** — satu-satunya mesin film 3D naratif sejati dan calon keluarga Film Pendek, tetapi diblokir kebutuhan Blender + tenaga render; nilai lagi setelah ada jalur render yang layak (mis. Kaggle), jangan jadikan pilot pertama |
| `roblox-story-shorts` | Cerita "In this world…" di dalam Roblox Studio, sinematik deterministik, hasil akhir **direkam manual oleh pengguna via OBS** | Roblox Studio + Roblox Studio MCP (aplikasi desktop), OBS, Python + Kokoro/Whisper | Opsional ForgeGUI; aset gratis Creator Store | Sedang secara operasional: seluruh alur bergantung pada aplikasi desktop di luar VM dan satu-satunya langkah kunci (rekaman mulus 60 fps) adalah pekerjaan manual manusia | **TOLAK** — tidak dapat berjalan di VM ini sama sekali dan bertentangan dengan prinsip pipa otomatis GRIM; hanya relevan bila suatu hari ada kanal Roblox khusus |
| `stream-clips` | Memotong livestream/VOD **milik orang lain** menjadi klip vertikal siap unggah (unduh via yt-dlp, Whisper, skor momen, "brain" CLI agen eksternal) | venv sendiri: faster-whisper, opencv, pillow, yt-dlp; butuh deno/node; unduh model Whisper ±220 MB | Tidak ada API key; "brain" memakai langganan CLI agen yang terpasang (Claude Code/Codex/Gemini CLI/OpenCode) | **Tinggi untuk misi Vexy**: mengunduh dan mengunggah ulang konten kreator lain (wilayah abu-abu ToS/hak cipta), di luar ruang lingkup produksi orisinal Vexy | **TOLAK** — bukan mesin produksi orisinal; tidak ada tempatnya di pipa Vexy |

## 4. Jawaban Fork Mesin Render (dengan bukti)

**Putusan: mesin HTML/three.js BISA dirender menjadi video 16:9 secara programatis di VM ini, dan layak diadopsi sebagai mesin render kedua Vexy. Ia bukan sekadar referensi visual.** Bukti konkret dari `knowledge/01-animation-engine.md`:

1. **Determinisme per frame (§2):** "Every frame is a pure function of time `t`"; keacakan hanya dari RNG ber-seed (`CM.rng`), tidak pernah `Math.random` — syarat utama render frame-by-frame yang dapat direproduksi.
2. **Render hooks eksplisit (§6):** player mengekspos `window.seek = (t) => explainer(ctx, clamp(t, 0, DURATION))`, `window.DURATION`, `window.scoreSound`, dan `window.SFX` "for offline rendering".
3. **Sinyal siap headless (§6):** font dimuat via `document.fonts` lalu `window.__ready = true` — "a headless renderer waits for that flag".
4. **Audio offline (§4, §6):** `SFX.render(score, dur, sr)` memakai `OfflineAudioContext` dan mengembalikan PCM stereo untuk di-mux; seluruh suara disintesis Web Audio, tanpa berkas audio.
5. **Resep render terdokumentasi (§6):** loop headless Chrome `page.evaluate(window.seek, i/30)` → tangkap canvas per frame → ffmpeg image sequence; dan `skills/ai-video-editor` **mengimplementasikan persis pola ini** dengan Playwright untuk keluaran 16:9.

Syarat dan batas yang harus dicatat:

- **Hanya 7 dari 62 gaya yang 16:9 bawaan** (01–07). Gaya 08–62 menyatakan `STYLE = { W: 720, H: 1280, ... }` dan tata letaknya dirancang untuk bingkai tinggi; memakainya di 16:9 berarti porting tata letak per gaya (pekerjaan nyata, bukan ganti konstanta).
- **VM belum punya Chromium** — Playwright mengunduhnya (±150 MB, pola yang sudah dipakai ai-video-editor). ffmpeg dan Node sudah ada.
- **Ketergantungan CDN saat runtime:** gaya 3D memuat `three.min.js` (r128) dari CDN dan font dari Google Fonts; untuk render yang dapat direproduksi dan offline, keduanya **wajib di-vendor** ke dalam repo Vexy (three.js berlisensi MIT dan sebagian sudah ter-vendor di contoh faceless-shorts).
- **WebGL tanpa GPU:** headless Chromium di VM ini jatuh ke SwiftShader; gaya three.js tetap ter-render tetapi lambat. Gaya 2D canvas (keluarga pilot) murah dan aman.

## 5. Gaya Pahlawan + Rekomendasi Pilot

Lima gaya pahlawan calon pilot:

| Gaya | Keluarga | Alasan |
| --- | --- | --- |
| **05 Data Story** | Dokumenter/Penjelas | 16:9 bawaan, 2D canvas murah, bahasa visual data cocok untuk topik jembatan Wealthnest (uang, pasar, sejarah ekonomi); nol porting |
| **01 Creator Motion Graphics** | Dokumenter/Penjelas | 16:9 bawaan, tipografi kinetik paling serbaguna untuk penjelas umum; nol porting |
| **31 Storybook** | Dongeng/Cerita | Wajah paling "dongeng" di pustaka; Playfair italic + ilustrasi 2D hangat; porting tata letak adalah satu-satunya biaya |
| **58 Shadow Puppets** | Dongeng/Cerita | Siluet wayang — resonansi budaya Indonesia paling kuat di seluruh katalog, pembeda yang tidak dimiliki kanal dongeng generik; 2D, tanpa WebGL |
| **08 Clay Diorama** | Dokumenter/Penjelas (3D) | Kekuatan visual tertinggi (dunia clay three.js, kamera orbit, tilt-shift); disimpan sebagai pahlawan fase berikutnya karena biaya porting + render SwiftShader |

**Rekomendasi pilot pertama: keluarga Dokumenter/Penjelas, gaya 05 Data Story, topik contoh "Sejarah Uang Kertas: dari Jiaozi Dinasti Song sampai Rupiah" (±8–12 menit, 16:9).** Alasannya: (1) satu-satunya kombinasi dengan nol porting dan nol risiko render, sehingga pilot menguji *pipa* (naskah panjang per babak, VO per segmen dengan gerbang SPS, papan swarm, render headless) bukan menguji gaya; (2) topiknya jembatan persis seperti Fase 0 — penonton Wealthnest yang ada adalah penonton uji yang sah; (3) bila pipa terbukti, gaya pahlawan berikutnya (Storybook/Shadow Puppets untuk dongeng, Clay Diorama untuk 3D) tinggal mengganti kulitnya.

## 6. Risiko & Lisensi / Atribusi

- **Atribusi wajib dipertahankan.** NOTICE repo sumber menyatakan konten diekstrak dari nafay3d.com (Nafay 3D); Style Library menyatakan promptnya "free to use for your own videos", dan skill diterbitkan sebagai unduhan gratis. Setiap gaya yang diadopsi Vexy wajib membawa kredit Nafay 3D (NOTICE + penyebutan di deskripsi/repo Vexy).
- **Lisensi berlapis:** perkakas repo Vexy-Skills MIT; aset pihak ketiga di dalam skill tetap pada lisensinya — pustaka animasi UAL **CC0**, three.js **MIT**, Google Fonts **OFL 1.1**, Kokoro **Apache-2.0**, Whisper **MIT**. Repo Vexy sendiri memakai Apache-2.0; pencampuran ini sah selama berkas lisensi/atribusi bawaan tidak dibuang saat redistribusi.
- **Risiko reproduktibilitas:** three.js dan font dimuat dari CDN saat runtime pada gaya sumber — vendor keduanya sebelum produksi pertama, atau render dapat berubah/gagal tanpa jaringan.
- **Risiko suara:** Kokoro (mesin VO bawaan 4 dari 5 skill) berorientasi Inggris; narasi Bahasa Indonesia tetap memakai tumpukan VO Vexy/GRIM (Orus + gerbang SPS per segmen), bukan Kokoro bawaan.
- **Risiko yang ditolak bersama skillnya:** jalur unggah Zapier (faceless-shorts) dan pengunduhan konten pihak ketiga (stream-clips) tidak ikut masuk pipa dalam bentuk apa pun.
- **Risiko komputasi:** RAM VM ±8 GB dengan ruang bebas tipis saat audit berjalan; gelombang render headless paralel harus dibatasi (1–2 pekerja render bersamaan) sampai ada jalur Kaggle untuk mesin HTML ini.
