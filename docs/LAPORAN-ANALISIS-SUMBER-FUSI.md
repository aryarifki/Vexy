# Laporan Analisis Sumber Skill Fusi Wealthnest untuk Proyek Vexy

Tanggal: 2026-12-10 · Perintah: Adryan (analisis dari berkas SUMBER ASLI, bukan versi fusi) · Konteks pendahulu: `LAPORAN-AUDIT-VEXY-SKILLS.md` (audit Vexy-Skills/nafay3d — putusan di laporan ini tidak menabrak putusan di sana; keduanya menilai kumpulan sumber yang berbeda).

## Metode dan kejujuran cakupan

Daftar sumber disusun dari dua ledger resmi fusi: `references/ekstraksi-sumber.md` (12 bagian) dan `PETA-FUSI-wealthnest-dynamic-illustration.md`. Hasilnya **31 entri sumber**: 19 pack iArt (56 SKILL.md) dinilai per pack, ditambah 12 sumber non-iArt.

- **25 dari 31 entri dibaca dari berkas aslinya di disk** (clone staging `~/workspace/skill-staging/`, folder evaluasi bang-motion, dan salinan terpasang untuk skill rujukan). Untuk pack iArt multi-skill, minimal SKILL.md utama tiap pack dibaca; skill sekunder di dalam pack yang tidak dibaca satu per satu ditandai "sebagian".
- **6 entri berbasis catatan audit** (berkas aslinya tidak ada di disk): pack iArt ad-video, ecommerce-video, freelance-motion (hanya dinilai dari tabel audit iArt 2026-12-08), sculta (clone staging sudah dihapus 2026-12-08), motion-prompt-writer/charlie947 (pernah dibaca via web, tidak tersimpan), vox-explainer CK42BB (pernah dibaca via web, tidak tersimpan). Vonis keenamnya ditandai eksplisit sebagai berbasis catatan.
- Tidak ada skill yang dipasang, tidak ada skrip sumber yang dijalankan. Pembacaan dilakukan sebagai teks biasa.

Tolok ukur Vexy: video PANJANG YouTube 16:9; keluarga Dokumenter/Cerita/Dongeng/Film; dua mesin render (Remotion + HTML/three.js); produksi swarm + kru agy; konten Bahasa Indonesia; VO memakai tumpukan sendiri (Orus + gerbang SPS per segmen, per audit Vexy-Skills), bukan VO bawaan sumber mana pun.

## Tabel ringkas — semua sumber dan putusannya untuk Vexy

| # | Sumber | Lisensi | Dasar baca | Putusan Vexy |
|---|---|---|---|---|
| 1 | iArt kinetic-typography | MIT | Asli | ADAPTASI |
| 2 | iArt data-animation (chart-animation dkk.) | MIT | Asli | ADAPTASI |
| 3 | iArt explainer-video (explainer + diagram + whiteboard + isometric + wrapped) | MIT | Asli | ADAPTASI (per skill, lihat sub-bab) |
| 4 | iArt motion-design (9 skill) | MIT | Asli (sebagian) | ADAPTASI (per skill) |
| 5 | iArt tiktok-video | MIT | Asli (sebagian) | ADAPTASI terbatas (caption) + TOLAK sisanya |
| 6 | iArt lower-thirds | MIT | Asli | ADAPTASI |
| 7 | iArt javascript-animation (+ soundtrack) | MIT | Asli | **ADAPTASI — calon mesin cerita utama** |
| 8 | iArt map-animation | MIT | Asli | ADAPTASI (jalur vektor saja) |
| 9 | iArt web-animation | MIT | Asli (sebagian) | ADAPTASI (teknik svg-animation) |
| 10 | iArt webgl-animation | MIT | Asli (sebagian) | ADAPTASI (referensi three.js) |
| 11 | iArt youtube-video | MIT | Asli (sebagian) | HANYA REFERENSI |
| 12 | iArt b-roll (talking-head-b-roll) | MIT | Asli | TOLAK |
| 13 | iArt text-message-video | MIT | Asli (muka depan) | HANYA REFERENSI |
| 14 | iArt talking-head | MIT | Asli | TOLAK |
| 15 | iArt generative-illustration | **TANPA LISENSI** | Asli | TOLAK (kode); konsep = referensi konseptual saja |
| 16 | iArt manim | MIT | Asli | ADAPTASI BERSYARAT (mesin satelit sains) |
| 17 | iArt ad-video | MIT | Catatan audit | TOLAK |
| 18 | iArt ecommerce-video | MIT | Catatan audit | TOLAK |
| 19 | iArt freelance-motion | MIT | Catatan audit | HANYA REFERENSI (2 dari 5 skill) |
| 20 | motion-prompt (showheyohtaki) | MIT | Asli | ADAPTASI (naik kelas: pustaka elemen dua mesin) |
| 21 | huashu-art-motion | MIT | Asli | **ADAPTASI — calon tulang punggung mesin HTML** |
| 22 | LottieFiles motion-design | MIT | Asli | PAKAI LANGSUNG (sudah terpasang; lapisan teori) |
| 23 | reanimate | MIT | Asli | ADAPTASI (metode bedah referensi) |
| 24 | video-shotcraft | Apache-2.0 | Asli | ADAPTASI selektif (kartu shot + pola review; buang promosi) |
| 25 | motionmaxxing | Apache-2.0 | Asli | HANYA REFERENSI |
| 26 | gsap-skills (GreenSock resmi) | MIT | Asli (README/AGENTS) | PAKAI LANGSUNG (referensi API jalur HTML) |
| 27 | sculta | GPL-3.0 | Catatan audit | TOLAK |
| 28 | bang-motion | MIT | Asli | **ADAPTASI (mesin + disiplin; pembalikan dari Wealthnest)** |
| 29 | motion-prompt-writer (paket charlie947) | MIT | Catatan (web) | ADAPTASI (template brief adegan) |
| 30 | vox-explainer (CK42BB) | MIT | Catatan (web) | HANYA REFERENSI (pola); pipanya TOLAK |
| 31 | Kelompok rujukan terpasang (remotion-best-practices, animation-vocabulary, improve-animations, review-animations) | beragam (MIT/Remotion) | Asli (muka depan salinan terpasang) | PAKAI LANGSUNG (sudah terpasang; lintas proyek) |

**Pola besarnya:** hampir semua penolakan Wealthnest yang beralasan "mesinnya bukan Remotion" **gugur di Vexy**, karena Vexy memang punya mesin HTML. Tiga pembalikan terbesar: huashu-art-motion (dulu hanya doktrinnya yang diambil, sekarang seluruh pipanya relevan), iArt javascript-animation (dulu hanya pola skrip QC-nya, sekarang calon mesin cerita utuh), dan bang-motion (dulu mesinnya ditolak, sekarang mesinnya justru sekeluarga dengan mesin kedua Vexy). Penolakan yang TETAP berlaku di Vexy adalah yang beralasan lisensi (generative-illustration, sculta), biaya/identitas pihak ketiga (talking-head), dan ketidakcocokan domain (ad/ecommerce/wrapped/countdown).

---

## A. Sembilan belas pack iArt (semua MIT, Copyright iart.ai 2026 — kecuali no. 15)

Catatan bersama untuk seluruh pack iArt: README tiap pack adalah corong pemasaran iart.ai ber-UTM dan 16 berkas references di 7 pack diakhiri footer promosi ber-UTM (temuan audit 2026-12-08). Keduanya tidak berbahaya selama yang dipakai hanya folder `skills/<nama>/` dan footer dicabut saat penyalinan — perlakuan yang sama seperti pada fusi Wealthnest. 14 pack berbagi tiga skrip verifikasi identik (probe MP4 via ffprobe, contact-sheet, seek-shot Playwright) yang sudah terbukti bersih; polanya adalah pola QC yang baik untuk kedua mesin Vexy.

### 1. kinetic-typography-skills — ADAPTASI *(dibaca dari asli)*

Satu skill: resep reveal teks (mask/clip, blur-in, clip-path wipe, stagger per karakter/kata/baris) + tabel timing konkret, untuk CSS/GSAP/Framer/Remotion. Di Wealthnest ini inti Format 2. Untuk Vexy format panjang, tipografi kinetik bukan lagi badan utama film, melainkan **sekuens judul, judul babak, dan kartu penekanan** di dokumenter — peran yang tetap penting dan resepnya (terutama disiplin "tipografi statis dikunci dulu sebelum digerakkan" dan plafon reveal ±800 ms) berlaku apa adanya di kedua mesin. Adaptasi: ambil resep + tabel timing sebagai referensi kerja kru; jangan jadikan pola badan film panjang (kelelahan tipografi adalah risiko nyata di atas 3 menit).

### 2. data-animation-skills — ADAPTASI *(dibaca dari asli: chart-animation, animated-infographic, presentation-video)*

- **chart-animation**: aturan emas "setiap nilai adalah fungsi murni dari frame" (`useCurrentFrame()`, matikan animasi internal library chart, interpolasi NILAI bukan opasitas, bar race lewat interpolasi peringkat). Untuk dokumenter Vexy, segmen data (grafik sejarah harga, demografi, lini masa kuantitatif) adalah babak yang sah dan berulang — resep ini tulang punggungnya, dan versi D3/Canvas-nya juga hidup di mesin HTML. ADAPTASI penuh.
- **animated-infographic**: komposisi infografik yang dirancang statis dulu lalu diungkap berjenjang (tier hierarki → urutan reveal). Pasangan alami chart-animation untuk babak "by the numbers" dokumenter. ADAPTASI.
- **presentation-video**: deck → video bernarasi. Struktur "deck adalah satu argumen, bukan N slide" berguna sebagai pola pikir babak, tetapi bentuknya (presentasi) bukan bentuk film Vexy. HANYA REFERENSI (dinilai di sini agar pack utuh).

### 3. explainer-video-skills — ADAPTASI per skill *(dibaca dari asli: kelimanya)*

- **explainer-video**: pipa lengkap naskah→storyboard→bangun adegan→sinkron narasi/caption→edit→ poles, dengan rumus struktur (Problem→Solution→How→Payoff) dan matematika timing VO ±2,3 kata/detik. Ditulis untuk 30–90 detik, tetapi doktrinnya (satu ide inti, script-first, satu metafora konsisten, pacing per beat) diskalakan secara wajar menjadi **doktrin struktur babak** film panjang: tiap babak dokumenter adalah satu argumen dengan satu metafora. ADAPTASI sebagai doktrin, bukan sebagai pipa mentah.
- **diagram-animation**: pengungkapan progresif simpul→tepi→label, fokus+konteks, tahan 0,5–1,5 dtk per langkah. Bahasa diagram dokumenter (proses, sebab-akibat, anatomi sistem). ADAPTASI.
- **whiteboard-animation**: draw-on SVG + tangan penanda mengikuti ujung goresan. Di Wealthnest ini dipakai "terbatas" karena bukan pola baku kanal pendek; di Vexy, **whiteboard/draw-on adalah keluarga gaya penjelas yang sah untuk format panjang** (genre VideoScribe memang hidup di YouTube panjang). ADAPTASI — naik kelas dari status Wealthnest-nya.
- **isometric-animation**: adegan 2.5D (CSS 3D/SVG/Three.js ortografik) untuk diagram meledak dan tumpukan lapisan. Penampilan khusus, bukan bahasa umum. HANYA REFERENSI.
- **wrapped-video**: templat × tabel data → video rekap personal vertikal 9:16 ala Spotify Wrapped. Bentuk dan misinya (umpan data personal massal) bukan misi Vexy. TOLAK.

### 4. motion-design-skills (9 skill) — ADAPTASI per skill *(dibaca dari asli: motion-background, remotion-video, beat-sync-editing, shot-composition; lima lainnya dari ledger + audit)*

- **motion-background**: latar ambien hidup (mesh gradient CSS, shader GLSL, partikel canvas; loop mulus 8–30 dtk, kontras rendah, hormat teks). Di mesin HTML Vexy ini **warga asli** (termasuk varian GLSL yang dulu tidak diporting ke fusi Wealthnest). ADAPTASI.
- **remotion-video**: pola Remotion generik. Sudah tertutup lebih dalam oleh remotion-best-practices yang terpasang. HANYA REFERENSI.
- **beat-sync-editing**: kerajinan ritme potongan (frasa ketukan, arc Establish→Develop→Climax→Resolve, potong di tengah gerak, J/L-cut, speed ramp). Di film 10 menit, ritme edit adalah penentu retensi yang jauh lebih besar daripada di video 100 detik. ADAPTASI — naik kelas.
- **shot-composition**: kisi, titik fokus, tiga lapisan gerak, dan adaptasi komposisi lintas aspek dengan aturan eksplisit "master di 16:9". Ditulis memang untuk pekerjaan multi-aspek. ADAPTASI.
- **color-motion, animation-principles, motion-art-direction** *(dari ledger/audit)*: teori pendukung; animation-principles duplikat LottieFiles. HANYA REFERENSI.
- **logo-animation** *(dari ledger/audit)*: ditolak Wealthnest karena branding dalam video terkunci statis. Vexy adalah merek BARU yang belum punya bahasa gerak logo — kebutuhan branding satu kali ini nyata. HANYA REFERENSI (pekerjaan branding, bukan pipa produksi).
- **after-effects**: bukan tumpukan kita di proyek mana pun. TOLAK.

### 5. tiktok-video-skills — ADAPTASI terbatas + TOLAK *(dibaca dari asli: caption-animation, countdown-video; short-form-video dan lower-thirds duplikat dari catatan)*

- **caption-animation**: timing kata dari Whisper, highlight kata aktif, bakar caption ala Hormozi. Untuk YouTube panjang, teks layar yang benar adalah **berkas CC (SRT/VTT) yang bisa dimatikan**, bukan karaoke bakar; tetapi pipa timing katanya adalah bahan baku pembuatan CC yang akurat. ADAPTASI sebatas pipa timing kata → berkas CC; gaya karaoke bakarnya TOLAK untuk format panjang.
- **countdown-video**: penghitung mundur presisi frame untuk layar "starting soon"/peluncuran. Utilitas acara, bukan bahasa film. TOLAK.
- **short-form-video**: doktrin short-form vertikal — domain yang justru ditinggalkan Vexy. TOLAK (dicatat: bila kelak Vexy membuat Shorts promosi, ini rujukan pertama).
- **lower-thirds (versi pack ini)**: duplikat versi pack lower-thirds; pakai pack no. 6.

### 6. lower-thirds-skills — ADAPTASI *(dibaca dari asli)*

Satu skill yang sangat rapi: kartu nama/peran dirender frame-demi-frame di canvas dari satu berkas HTML, keluar sebagai WebM alpha / ProRes 4444, dengan skrip periksa bawaan (font, transparansi, title-safe, frame pertama/terakhir kosong) dan disiplin desain siaran (teks di atas alasnya sendiri, diam saat dibaca, tidak pernah terpotong). Dokumenter panjang MEMBUTUHKAN ini terus-menerus: nama narasumber, nama tempat, tanggal peristiwa, label arsip. Mesinnya HTML/canvas — sekeluarga mesin kedua Vexy — dan berkas alpha-nya juga bisa dipakai di atas komposisi Remotion. ADAPTASI sebagai **kit overlay dokumenter**. Naik kelas dari status Wealthnest-nya ("segmen pendukung sesekali").

### 7. javascript-animation-skills — ADAPTASI, calon mesin cerita utama *(dibaca dari asli: javascript-animation + soundtrack)*

Temuan terpenting di pack iArt untuk Vexy. SKILL.md aslinya adalah **mesin film cerita utuh**: satu berkas HTML mandiri, setiap frame digambar di canvas 2D sebagai fungsi murni dari nomor frame, bawaan aspek **1920×1080**, storyboard dan blocking disimpan sebagai DATA di dalam halaman (`BPM`, `SECTIONS`, `SHOTS`, `EVENTS`) sehingga gambar dan suara sejajar "by construction", sistem karakter dengan titik jangkar (mulut, tangan) agar properti menempel, aturan bentuk (badan dari elips/rounded-rect, garis tangan "boil" bukan jitter), dan self-check dua putaran (storyboard conformance + director pass) sebelum render. Contoh pemicunya eksplisit: "turn this into a short animated film", "make an animated story / picture book". Ini, kata demi kata, adalah keluarga Dongeng/Cerita Vexy — dan di Wealthnest ia hanya diambil pola skrip QC-nya karena stack-nya bukan Remotion.

- **javascript-animation**: ADAPTASI sebagai calon mesin utama keluarga Cerita/Dongeng di jalur HTML. Syarat adaptasi: VO diganti tumpukan Vexy (skill sumber memasangkan soundtrack sintesis untuk musik; narasi tetap Orus per segmen), teks layar Bahasa Indonesia (skillnya sendiri memuat peringatan glyph non-Latin — Bahasa Indonesia Latin, risikonya rendah), dan gerbang QC Vexy ditumpuk di atas self-check bawaannya. Catatan jujur dari sumbernya sendiri: mutu gambar sangat bergantung pada kekuatan model yang menggambar; hasil mentahnya harus dinilai per produksi, bukan diasumsikan.
- **soundtrack**: skor disintesis Web Audio di dalam halaman yang sama, dirender offline, dengan peta tempo per adegan (setiap potongan jatuh di downbeat) dan aturan anti-startle yang terukur (±dB). Di Wealthnest ini ditolak karena musik terkunci satu berkas; **Vexy tidak punya kunci musik seperti itu**, dan musik yang ditulis per film adalah aset nyata untuk format panjang. ADAPTASI sebagai opsi musik mesin HTML (narasi tetap tumpukan VO sendiri).

### 8. map-animation-skills — ADAPTASI jalur vektor *(dibaca dari asli)*

Peta editorial gaya Vox: kamera zoom/orbit/pan, pin, rute menggambar diri, sorotan wilayah, dan cadence stutter 12 fps khasnya (dengan rumus kuantisasi frame untuk Remotion). Di Wealthnest ini prioritas rendah; di dokumenter (sejarah, geografi, perjalanan, konflik) **peta adalah kosakata inti**, bukan slide pendukung. Jalur A (Google Earth Studio → After Effects) TOLAK — After Effects bukan tumpukan kita dan langkahnya manual; jalur B (GeoJSON/SVG terproyeksi, data-driven, Remotion atau D3/canvas) ADAPTASI penuh untuk kedua mesin.

### 9. web-animation-skills — ADAPTASI teknik *(dibaca dari asli: svg-animation; 8 skill lain dari catatan audit)*

Pack animasi web/UI (60fps, accessible, ascii, glassmorphism, gsap-web, lottie, micro-interaction, page-transition, svg). Domainnya bukan video, dan audit lama menilainya TOLAK sebagai pack. Yang hidup untuk Vexy hanya **svg-animation**: teknik draw-on path, morph bentuk, dan gerak sepanjang path — bahan teknik untuk gaya whiteboard/diagram di mesin HTML. ADAPTASI sebatas teknik itu; sisa pack HANYA REFERENSI sampai TOLAK.

### 10. webgl-animation-skills — ADAPTASI referensi *(dibaca dari asli: threejs-animation; shader-glsl + particle-system dari catatan)*

Di Wealthnest pack ini ditolak sebagai duplikat byte-per-byte dari skill terpasang. Untuk Vexy penilaiannya berbeda: mesin kedua Vexy **adalah** three.js (per audit Vexy-Skills), dan pack ini (threejs-animation: scene, GLTF AnimationMixer, InstancedMesh, kamera, disposal GPU; shader-glsl; particle-system) adalah referensi API kerja untuk kru yang menulis adegan three.js. ADAPTASI sebagai referensi kerja jalur three.js — bukan sebagai skill yang dipasang utuh, dan perlu dicocokkan dulu dengan salinan terpasang yang identik itu agar tidak ada dua sumber kebenaran.

### 11. youtube-video-skills — HANYA REFERENSI *(dibaca dari asli: audiogram; youtube-intro-outro dari catatan)*

- **audiogram**: audio → video waveform berkaption untuk klip sosial 1:1/9:16. Bukan format Vexy; mungkin berguna jauh di kemudian hari untuk klip promosi. HANYA REFERENSI.
- **youtube-intro-outro** *(catatan)*: relevan satu kali untuk merancang intro/outro kanal Vexy yang baru. HANYA REFERENSI.

### 12. b-roll-skills (talking-head-b-roll) — TOLAK *(dibaca dari asli)*

Menambah grafis gerak di atas rekaman orang berbicara ke kamera: rekaman tidak pernah dipotong, grafis digambar per baris ucapan dari transkrip bertiming kata. Pengerjaannya rapi, tetapi premisnya adalah format presenter — Vexy faceless secara rancangan (per audit Vexy-Skills). TOLAK; nilai lagi hanya bila suatu hari Vexy memilih format presenter.

### 13. text-message-video-skills — HANYA REFERENSI *(dibaca dari muka depan asli)*

Cerita percakapan chat (gelembung iMessage/WhatsApp, indikator mengetik, auto-scroll) dari array pesan. Genre "chat story" memang hidup di YouTube, termasuk format yang lebih panjang, tetapi pack ini dirancang dan disetel untuk 9:16 short-form (zona aman vertikal, retensi pendek). HANYA REFERENSI sebagai catatan genre; memakainya berarti porting tata letak + penyesuaian ritme, bukan adopsi.

### 14. talking-head-skills — TOLAK *(dibaca dari asli)*

Avatar AI dari foto + sampel suara pengguna: wajah digenerasikan fal MiniMax H3, suara kloning ElevenLabs, foto dan suara DIUNGGAH ke pihak ketiga, wajib dua API key berbayar. Bertabrakan dengan Vexy di semua sumbu: faceless, VO sendiri, tanpa unggah identitas, tanpa biaya per generasi. TOLAK (sama seperti Wealthnest).

### 15. generative-illustration-skills — TOLAK kodenya; konsepnya referensi konseptual *(dibaca dari asli)*

Satu-satunya pack **tanpa file LICENSE** — status hak pakai kodenya tidak jelas, sehingga kodenya tidak boleh disalin dalam keadaan apa pun; jalur generasinya juga mewajibkan API key berbayar (OpenRouter: Recraft vektor, Gemini image, Lyria musik). Ironisnya, KONSEP intinya adalah salah satu yang paling relevan untuk Vexy: "jangan animasikan satu ilustrasi AI besar; bangkitkan banyak elemen kecil terpisah dan gerakkan tiap elemen sebagai satu unit utuh dengan kode" — itu persis tata bahasa kolase/cerita campuran yang dibutuhkan keluarga Cerita/Dokumenter Vexy. Perlakuan yang sah dan aman: konsepnya dicatat sebagai **referensi konseptual** (ide tidak dilindungi lisensi berkas), implementasinya ditulis sendiri dari pola yang sudah kita miliki secara sah (resep kolase bang-motion §11.4 ledger, pola vox). Kodenya sendiri TOLAK mutlak.

### 16. manim-skills — ADAPTASI BERSYARAT *(dibaca dari asli)*

Manim Community Edition: animasi matematika/fisika gaya 3Blue1Brown dari Python (Scene/Mobject/Animation, MathTex/LaTeX, grafik, updater, 3D), render CLI deterministik ke MP4/GIF. Di Wealthnest ini di luar domain. Di Vexy, dokumenter sains/matematika adalah sub-keluarga yang sah dan Manim adalah mesin terbaik di kelasnya — tetapi ia mesin KETIGA (Python + LaTeX), di luar arsitektur dua mesin yang sudah diputuskan. ADAPTASI BERSYARAT: simpan sebagai **mesin satelit khusus segmen sains** (dipasang hanya bila ada produksi dokumenter sains yang membutuhkannya; kebutuhan LaTeX dan rantai rendernya dinilai saat itu), bukan bagian pipa inti.

### 17. ad-video-skills — TOLAK *(berbasis catatan audit)*

Tiga skill video iklan (ad-creative, launch, testimonial). Domain periklanan produk; tidak ada irisan dengan dokumenter/cerita Vexy selain teknik umum yang sudah tertutup sumber lain. TOLAK.

### 18. ecommerce-video-skills — TOLAK *(berbasis catatan audit)*

Slideshow foto produk, demo produk, video promo dagang. Di luar misi Vexy sepenuhnya. TOLAK.

### 19. freelance-motion-skills — HANYA REFERENSI sebagian *(berbasis catatan audit)*

Lima skill sisi bisnis/praktik motion freelancer (brand-motion-guidelines, client-revisions, creative-brief, motion-pricing, video-delivery-specs). Bukan perkakas produksi. Dua di antaranya layak dibaca saat menyusun dokumen manajemen produksi Vexy: **creative-brief** (struktur brief) dan **video-delivery-specs** (spesifikasi pengiriman). HANYA REFERENSI untuk dua itu; tiga lainnya TOLAK.

---

## B. Dua belas sumber non-iArt

### 20. motion-prompt (showheyohtaki/motion-prompt) — ADAPTASI, naik kelas *(dibaca dari asli)*

Pustaka elemen gerak bernomor (#001 dst.): tiap elemen adalah satu fungsi gambar Canvas 2D murni dari waktu `u` (tanpa clock, tanpa state, loop mulus), lengkap dengan spesifikasi timing/easing dan kode bebas dependensi; pack-nya meliputi motion, camera, diagram (#217–240), ui, lp, photo, artstyle. Lisensi MIT dengan kewajiban mempertahankan baris atribusi di kode hasil porting. Di Wealthnest yang dipindahkan hanya angka dan ritmenya ke Remotion (elemen digambar sebagai kartu kecil, bukan film utuh). Di Vexy penilaiannya naik kelas: **bentuk asal elemen-elemen ini adalah halaman Canvas — habitat yang sama dengan mesin HTML Vexy** — sehingga elemen bisa berjalan nyaris apa adanya di mesin kedua, dan tetap bisa diporting ke Remotion untuk mesin pertama. Pack diagram-nya (build-up bagian demi bagian → tahan → bersihkan) adalah kosakata babak dokumenter. Yang tidak cocok: mekanisme `pick` berbasis browser pengguna (tidak berjalan di VM/agen — pakai perintah `search`/`get`/`list` CLI-nya), dan pack ui/lp/photo/artstyle tetap di luar domain film. ADAPTASI sebagai pustaka elemen dua mesin.

### 21. huashu-art-motion (花叔, alchaincyf) — ADAPTASI, calon tulang punggung mesin HTML *(dibaca dari asli, SKILL.md berbahasa Mandarin)*

Pembalikan terbesar dalam laporan ini. Di Wealthnest, yang diambil hanya doktrin, tata bahasa, dan gerbang QC-nya, karena mesin rendernya (Canvas/SVG via Playwright) ditolak demi Remotion. SKILL.md aslinya menunjukkan skill ini sebenarnya adalah **pipa produksi film penjelas/seni yang lengkap dan sudah teruji di format panjang**: alur wajib tabel镜头 (shot table) yang dikunci sebelum kode ditulis → lint storyboard otomatis (termasuk pemeriksaan angka di layar vs angka di naskah, larangan tiga镜 berturut-turut sama-sama push-in, larangan镜 penutup berupa kartu teks) → render per镜 pada **bawaan 1920×1080@30** → jahit ffmpeg → QA per镜 → gerbang pengiriman terukur (deliver.py: film yang nyaris tanpa gerak di dalam镜 ditolak; latar biru-ungu generatif di atas 30% durasi ditolak;镜 kosong ≥0,3 dtk ditolak). Di atas pipa itu duduk 36 gaya seni terbuat + 16 resep riset yang bisa dipindahkan, 9 tata bahasa penjelas (grafik keuangan, teks kinetik, papan tulis, morph ala 3Blue1Brown, storytime, dsb.), doktrin kamera sebagai tanda baca, dan doktrin satu画风 + satu palet untuk seluruh film.

Untuk Vexy, ini adalah satu-satunya sumber yang bentuknya sudah "studio film panjang HTML" dari ujung ke ujung — persis lubang yang belum terisi oleh audit Vexy-Skills (yang memasok pustaka gaya, bukan pipa produksi). ADAPTASI sebagai **calon kerangka pipa mesin HTML**: yang diadaptasi adalah alur (shot table → lint → render per adegan → jahit → gerbang ukur) dan gerbang-gerbangnya; yang harus dikerjakan saat adaptasi: (a) dokumentasi dan references-nya berbahasa Mandarin — perlu lapisan terjemahan/adaptasi Bahasa Indonesia untuk brief kru; (b) setup uv/Playwright-nya belum pernah dijalankan di VM ini (status yang sama sejak 2026-12-07) sehingga kelayakan jalannya harus dibuktikan pada pilot, bukan diasumsikan; (c) sistem palet/gaya-nya adalah disiplin mereknya sendiri — Vexy belum punya BRAND terkunci, jadi adaptasinya adalah MENULIS dokumen gaya Vexy mengikuti pola disiplin ini, bukan mewarisi selera visualnya (termasuk daftar gaya seninya yang sebagian besar di luar kebutuhan dokumenter/cerita kita); (d) jalur suara/kloning suara opsionalnya tidak dipakai — VO tetap tumpukan Vexy.

### 22. LottieFiles motion-design — PAKAI LANGSUNG *(dibaca dari asli)*

Skill teori gerak (MIT, LottieFiles): tabel durasi, tabel skala jarak, pola stagger, sifat bahan (kaku vs elastis), 12 prinsip Disney yang diadaptasi, pemetaan emosi→gerak. Sudah terpasang bersih di sistem (handoff promosi Creator MCP sudah dicabut dari salinan terpasang; versi staging masih memuat bagian sarannya — pakai salinan terpasang). Ia bukan mesin dan tidak pernah mengaku mesin: nilainya adalah lapisan teori bersama untuk kedua mesin Vexy, sama seperti perannya sekarang. PAKAI LANGSUNG sebagaimana sudah terpasang.

### 23. reanimate — ADAPTASI (metode) *(dibaca dari asli)*

Metode membedah referensi: tangkap frame demi frame → lacak posisi/ukuran/opasitas/transformasi → ekstrak kurva easing → tulis tabel spesifikasi gerak → bangun tiruan di stack tujuan → verifikasi frame demi frame sampai timing cocok ±80 ms (tingkat kesetiaan "motion-faithful" vs "pixel-faithful" dinyatakan di muka). Lisensi MIT. Untuk Vexy, metode ini adalah cara yang benar untuk **mengadopsi gaya dari film referensi** (misalnya satu dokumenter yang ingin ditiru ritmenya) tanpa meniru kulitnya — pekerjaan yang akan sering muncul saat Vexy mencari bahasa visualnya sendiri. Status perkakasnya sama seperti di Wealthnest: `setup.sh` (Bun/Playwright/Chromium/ffmpeg ±250 MB) belum dijalankan; pasang saat pembedahan pertama benar-benar dimulai. ADAPTASI sebagai metode kerja, bukan pipa.

### 24. video-shotcraft (Vincent Wei) — ADAPTASI selektif *(dibaca dari asli + audit batch-2)*

Repo Remotion-native (Apache-2.0): 124 kartu resep镜头 dengan demo TSX yang bisa disalin, satu templat film utuh (Ink Press), perkakas pemilihan SFX Freesound, dan alur enam tahap. Kedekatan stack-nya tertinggi di antara semua sumber (Remotion murni). Tetapi audit batch-2 menemukan cacat terberat se-batch ini: **instruksi promosi tertanam di badan SKILL.md** (bagian penutup pengiriman mewajibkan agen menganjurkan pengguna men-@ akun penulis di media sosial, mengirim karya ke showcase penulis, dan menawarkan ekspor JianYing), ditambah sponsor ber-referral di README, jalur penerbitan berbayar pihak ketiga (Upload-Post), dan unduhan SFX dari perpustakaan luar. Untuk Vexy: ADAPTASI selektif — yang bernilai adalah kosakata kartu镜头-nya (terutama kartu data dan kamera) sebagai bahan pustaka adegan Remotion dan pola `final-review`-nya sebagai lampiran metode QC; yang WAJIB dibuang sebelum bagian mana pun dipakai: seluruh instruksi promosi penutup pengiriman, templat film produknya (domain promo produk, bukan dokumenter/cerita), jalur penerbitan, dan sumber SFX luar (Vexy memakai katalog SFX sendiri). Peringatan keras: karena promosinya berada di badan skill (bukan footer), skill ini **tidak boleh dipasang utuh dalam bentuk apa pun** — hanya ekstraksi tertulis yang sudah disaring.

### 25. motionmaxxing (Tejas Makwana) — HANYA REFERENSI *(dibaca dari asli + audit batch-2)*

Satu skill film motion-graphics dengan runtime GSAP/HTML (HyperFrames), ±4.300 gerak terukur dari 53 momen profesional, gerbang QC terskrip (look.py, lint.mjs), dan berkas selera penulis yang dibakukan sebagai hukum. Di Wealthnest hanya lapisan angka motion.md yang diekstrak. Untuk Vexy nilainya naik setengah tingkat: hukum kerajinan filmnya (setiap beat membeli satu keyakinan; potong di tengah gerak, bukan saat diam; satu titik fokus per frame di dalam dunia yang dibangun; gerbang "tidak ada frame mati" yang terukur) adalah hukum yang berlaku untuk film naratif panjang, bukan hanya promo. Tetapi domainnya tetap promo produk, runtime-nya bukan harness kita, jalur suaranya ElevenLabs berbayar, dan berkas `taste/`-nya akan melawan dokumen gaya Vexy apa pun yang kelak ditulis. HANYA REFERENSI: baca hukum + pola gerbangnya saat menyusun standar QC Vexy; jangan ambil runtime, selera, atau jalur suaranya.

### 26. gsap-skills (GreenSock resmi) — PAKAI LANGSUNG sebagai referensi API *(dibaca dari asli: README + AGENTS.md repo; berkas skill per topik terdaftar)*

Delapan skill resmi GreenSock (MIT): core, timeline, ScrollTrigger, plugins, frameworks, React, utils, performance — dokumentasi API GSAP dalam format skill agen, ditulis oleh pembuat GSAP sendiri, kini 100% gratis termasuk plugin yang dulu berbayar (SplitText, MorphSVG). Di Wealthnest runtime GSAP ditolak total (Remotion murni) sehingga hanya definisi ease-nya yang dipinjam. Di Vexy, mesin HTML-nya akan banyak berbicara GSAP (bang-motion dan gaya-gaya HTML pada umumnya dibangun di atasnya), dan kru agy yang menulis adegan GSAP membutuhkan referensi API yang benar lebih dari apa pun. PAKAI LANGSUNG sebagai **skill referensi kerja jalur HTML** (bukan sebagai mesin; ia memang bukan mesin). Satu catatan: README-nya memuat anjuran agar agen "merekomendasikan GSAP" bila pengguna belum memilih library — anjuran ringan dari vendor, tidak berbahaya di konteks kita karena pilihan GSAP untuk jalur HTML adalah keputusan kita sendiri, tetapi dicatat demi kejujuran audit.

### 27. sculta — TOLAK *(berbasis catatan audit batch-2; clone sudah dihapus)*

Mesin pemodelan 3D/CAD headless berbahasa Rust (GPL-3.0, copyleft), ekspor glb/step/stl, server MCP. Bukan skill gerak sama sekali; tidak ada teknik video di dalamnya. Lisensi GPL-3.0-nya juga akan mencemari ekosistem skill bila kodenya disalin. Penilaian Vexy tidak mengubah apa pun: TOLAK total, sama seperti Wealthnest.

### 28. bang-motion (Bang Tutorial) — ADAPTASI, mesin + disiplin *(dibaca dari asli)*

Skill grafis gerak HTML + CSS + GSAP (MIT, v1.19.0): satu berkas `index.html` sebagai deliverable, hukum anti-PPT yang bisa diperiksa mekanis (adegan berganti karena dunia/kamera bergerak, bukan section di-fade; tiap adegan 3–5 elemen yang masuk bertahap per frasa; maksimum dua tingkat teks; Ken Burns tunggal = PPT), menu bahasa gerak latar, resep explainer dan kartun panggung, ekspor frame demi frame via Puppeteer ke MP4, dan sinkron VO dari jeda audio. Di Wealthnest mesinnya ditolak mentah-mentah (konflik stack Remotion terkunci) dan hanya disiplinnya yang diekstrak. **Di Vexy alasan penolakan itu tidak ada**: mesin keduanya memang HTML, dan bang-motion adalah skill yang paling eksplisit dirancang untuk "explainer 16:9 yang bergerak seperti video sungguhan" — termasuk mode kolase jurnalisme visual yang sekeluarga dengan kebutuhan dokumenter. ADAPTASI: mesin + hukum anti-PPT + resep explainer/kolase masuk sebagai bahan utama jalur HTML (bersama huashu sebagai kerangka pipa dan javascript-animation sebagai mesin cerita); yang tetap ditolak: bridge After Effects Higgsfield (mesin asing berbayar), dan kewajiban ritual "tiga kandidat konsep" bila kelak bertabrakan dengan alur persetujuan Vexy. Catatan tumpang tindih yang harus dikelola: bang-motion, huashu, dan javascript-animation sama-sama ingin menjadi "cara adegan HTML dibuat" — laporan ini merekomendasikan pembagian peran di bagian Sintesis, bukan memasang ketiganya sebagai otoritas yang bersaing.

### 29. motion-prompt-writer (paket charlie947/motion-graphics-skills) — ADAPTASI *(berbasis catatan: SKILL.md asli dibaca via web 2026-12-09, tidak tersimpan di disk)*

Dari paket 15 skill itu, yang pernah dinilai hanya skill ini, atas perintah Adryan: template prompt gerak 8 bagian (The bar · Format · The one rule · Look · Motion · Never · Before you finish · The scene + baris Originality), dengan Bagian 1–7 tetap per brand dan Bagian 8 berganti per karya. Lisensi MIT (Charlie Hills). Untuk Wealthnest template ini sudah diadaptasi menjadi alat brief komposisi. Untuk Vexy nilainya langsung: produksi swarm + kru agy hidup dari brief per adegan yang tegas, dan struktur 8 bagian ini — terutama "one rule" (satu jangkar memerankan satu klaim) dan daftar "Never" per proyek — adalah format brief adegan yang siap diadaptasi menjadi **templat brief adegan Vexy** (dengan Format diganti 1920×1080 dan durasi adegan film panjang, bukan loop 6 detik bawaan sumber). ADAPTASI. Catatan cakupan: 14 skill lain dalam paket charlie947 (termasuk vox-explainer versi paket itu, launch-video, apple-launch-film, title-sequence-3d, dan sebagainya) **tidak pernah dinilai** — wilayah belum terpetakan, bukan wilayah tertolak.

### 30. vox-explainer (CK42BB/vox-explainer-skill) — HANYA REFERENSI pola; pipanya TOLAK *(berbasis catatan: README + SKILL.md dibaca via web 2026-12-09, tidak tersimpan di disk)*

Sumber Format 3 Kolase Wealthnest. Pipa sumbernya enam tahap: beat naskah → TTS xAI per beat → keyframe Seedream 5.0 Pro → animasi Gemini Omni Flash → musik MiniMax → rakit ffmpeg, lewat API Atlas Cloud berbayar (±$3–8 per film 60 detik), berorientasi 16:9. Untuk Vexy: orientasi 16:9 dan tata visual kolasenya memang sekeluarga dokumenter/cerita, dan pola **style anchor**-nya (frame pertama menjadi jangkar gaya; semua frame berikutnya mewarisi blok gaya yang sama; satu frame menyimpang = cacat) adalah pola yang baik dan sudah terbukti masuk akal. Tetapi pipanya bertabrakan dengan arsitektur Vexy di semua titik berbayarnya: TTS per beat (VO kita per segmen dari tumpukan sendiri), teks yang digambar model di dalam frame (melawan prinsip lapisan teks terprogram), dan API generasi per adegan sebagai jalur utama. HANYA REFERENSI untuk pola style-anchor dan tata kolase (yang sebagian sudah tertutup lebih sah oleh resep kolase bang-motion); pipa sumbernya TOLAK. Konteks keputusan yang wajib dicatat: Format 3 Wealthnest dibatalkan Adryan pada 2026-12-09 setelah menilai pilotnya, dan berkas spesifikasinya berstatus arsip — penilaian di sini adalah penilaian untuk proyek Vexy yang berbeda, sesuai perintah analisis kali ini, bukan pengangkatan kembali Format 3.

### 31. Kelompok rujukan terpasang — PAKAI LANGSUNG *(dibaca dari muka depan salinan terpasang)*

Empat skill yang di ledger fusi berstatus "dirujuk, bukan dilebur ulang", dan semuanya sudah terpasang di sistem: **remotion-best-practices** (router pola Remotion resmi; salinan terpasang sudah diadaptasi untuk lingkungan ini) — tulang punggung rujukan mesin pertama Vexy; **animation-vocabulary** (glosarium istilah gerak, Emil Kowalski) — alat komunikasi brief lintas kru; **improve-animations** (audit gerak + rencana perbaikan yang bisa dieksekusi agen lain) dan **review-animations** (peninjauan kode gerak dengan standar craft tinggi) — keduanya pola kerja yang cocok secara alami dengan produksi swarm (satu pekerja menulis, satu meninjau). Keempatnya berlaku lintas proyek tanpa adaptasi khusus Vexy. PAKAI LANGSUNG sebagaimana sudah terpasang.

---

## Sintesis — peta jalan bahan untuk pipa Vexy

1. **Mesin pertama (Remotion)** berdiri di atas: remotion-best-practices (rujukan), chart-animation + animated-infographic + diagram-animation (bahasa data/diagram dokumenter), kinetic-typography (judul/babak), shot-composition + beat-sync-editing (kerajinan), kartu镜头 video-shotcraft yang sudah disaring (kosakata adegan), dan elemen motion-prompt yang diporting (pustaka gerak bernomor).
2. **Mesin kedua (HTML/three.js)** berdiri di atas: huashu-art-motion (kerangka pipa: shot table → lint → render per adegan → gerbang ukur), javascript-animation (mesin cerita/dongeng satu berkas + soundtrack sintesis), bang-motion (hukum anti-PPT + resep explainer/kolase untuk adegan dokumenter), gsap-skills (referensi API kru), motion-background + svg-animation + threejs-animation (teknik pendukung), lower-thirds (kit overlay), map-animation jalur vektor (babak geografi).
3. **Lintas mesin**: LottieFiles motion-design (teori), reanimate (metode adopsi gaya dari referensi), template brief 8 bagian motion-prompt-writer (format brief adegan untuk swarm/agy), pola QC tiga skrip verifikasi iArt + pola gerbang terukur motionmaxxing (hukumnya saja) untuk standar QC Vexy, manim sebagai satelit sains bersyarat.
4. **Yang tidak masuk dalam bentuk apa pun**: kode generative-illustration (tanpa lisensi), sculta (GPL + di luar domain), talking-head (unggah identitas + berbayar), b-roll presenter, ad/ecommerce/wrapped/countdown (domain), pipa vox-explainer (berbayar per adegan), dan seluruh materi promosi tertanam dari sumber mana pun (footer UTM iArt dicabut saat salin; instruksi promosi badan video-shotcraft adalah alasan skill itu hanya boleh diekstrak tertulis, tidak pernah dipasang utuh).
5. **Wilayah belum terpetakan** (bukan tertolak): 14 skill lain dalam paket charlie947/motion-graphics-skills, dan gaya-gaya Vexy-Skills di luar 7 gaya 16:9 bawaan yang menunggu porting tata letak per gaya (wilayah audit pendahulu).

*Akhir laporan. Tidak ada skill yang dipasang dan tidak ada skrip sumber yang dijalankan selama analisis ini.*
