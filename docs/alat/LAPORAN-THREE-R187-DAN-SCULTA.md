# Pembaruan three.js r187, kecukupan skill 3D, dan penilaian sculta

Tanggal: 2026-12-11. Perintah Adryan 12:16 WIB.

## 1. three.js pipa: r128 -> r187, teruji 14/14 gaya 3D

- Paket: `three@0.187.0` (rilis stabil terbaru di npm saat diperiksa,
  REVISION 187), terpin persis di `studio/hf/package.json` +
  `package-lock.json`. Skill threejs upstream menargetkan r186, jadi
  sekarang sejalan.
- Perubahan pipa di `bangun.py`: build UMD `three.min.js` tidak
  diterbitkan lagi sejak r161, jadi komposisi gaya three kini memuat
  `three.module.js` + `three.core.js` (build r187 terpisah dua berkas,
  yang pertama mengimpor yang kedua; keduanya wajib ikut, terbukti dari
  kegagalan render pertama yang 404 pada `three.core.js`). Kode adegan
  berjalan sebagai modul ES dengan `import * as THREE` di depannya dan
  `window.THREE` diisi untuk boilerplate `makeGL`. Salinan UMD r128 lama
  dihapus dari komposisi saat dibangun ulang.
- Catatan versi diperbarui di `studio/hf/README.md` dan payung skill
  `~/workspace/custom-skills/threejs/SKILL.md`; `uji-threejs.mjs` kini
  mengimpor paket r187 dan lulus (REVISION 187, seek bolak-balik persis).
- Uji ulang: ke-14 gaya 3D registri (08-21) dibangun ulang lalu dirender
  irisan 3 detik (gaya 12: 6 detik) lewat HyperFrames, diverifikasi
  ffprobe + statistik frame tengah. Semua lulus: 720x1280, 90 frame
  (12: 180), durasi tepat, frame tidak polos (luma std 27,0-71,2).
  Bukti per gaya di `hasil-asap/uji-three-r187.json`, MP4 asap di
  `hasil-asap/asap-NN-r187.mp4`. Waktu render irisan 3 detik berkisar
  25-64 detik per gaya di SwiftShader; gaya 18 Physics Toybox paling
  lambat (63,7 detik), lalu 09 Bio Glow (48,6) dan 21 Product
  Turntable (48,0).
- Kejujuran sisa: uji ini asap 3 detik, bukan render penuh 15 detik dan
  bukan vonis visual per gaya. Intensitas cahaya satuan fisik (bawaan
  sejak r155) dan manajemen warna modern bisa menggeser terang adegan
  lama; frame gaya 12 yang diperiksa visual tampil wajar, tetapi
  perbandingan terang per gaya terhadap poster lama belum dilakukan.
  Komposisi contoh Tambora di `fase4-sejarah-non-ekonomi/komposisi-atlas/`
  masih salinan r128 lama (bukan bagian pipa hf); bangun ulang dari pipa
  bila dipakai lagi. Berkas vendor harness `studio/harness/vendor/three.min.js`
  dibiarkan sebagai arsip harness pensiun, tidak lagi dipakai komposisi.

## 2. Kecukupan skill untuk render objek 3D

Sudah tertutup:

- **Geometri prosedural primitif dan medan**: skill threejs (geometry,
  fundamentals) + pola gaya 08-21 + faceless-shorts Deep Dive/Night
  File/Tall Tale. Kerucut, medan berfaset, kota data, globe, diorama
  sudah terbukti render.
- **Material dan cahaya**: threejs materials/lighting/textures, kini
  dengan API r187 penuh (MeshPhysicalMaterial, clearcoat, HDRLoader,
  satuan fisik). Skill lighting-direction dan cinematic-shot-direction
  menutup pengarahan visualnya.
- **Animasi dan kamera deterministik**: gsap (timeline paused di-seek)
  + threejs animation + threejs-animation. Kontrak seek per frame pipa
  sudah tertulis di kedua payung skill.
- **Postprocessing dan shader**: threejs postprocessing/shaders +
  shader-glsl + particle-system; addons EffectComposer/Bloom/GTAO ada
  di paket three r187 lokal. Catatan biaya: tiap pass di SwiftShader
  mahal, jadi bloom/DOF harus diukur per gaya, bukan bawaan.
- **Aset glTF**: threejs loaders/asset-pipeline + GLTFLoader lokal;
  aturan lisensi bersih dan muat lokal sebelum frame pertama sudah ada.
- **Performa**: threejs performance + aturan geometri ramping payung;
  angka nyata irisan 3 detik 25-64 detik render menunjukkan SwiftShader
  tetap botol leher utama, bukan pengetahuan skill.

Celah nyata yang tersisa:

- **Modeling objek kompleks** (boolean/CSG, bevel, shell, loft, sweep,
  objek mekanis berdetail seperti mesin, kendaraan, organ anatomi yang
  meyakinkan). Primitif three.js mentok di gabungan kotak/silinder;
  tidak ada skill modeling CAD di tumpukan sekarang. Blender story
  dorman (Blender belum terpasang, render CPU menit-panjang dinilai
  tidak realistis di VM ini).
- **Karakter 3D berig dan animasi tubuh**: faceless-shorts punya pola
  orang 3D sederhana, blender-story dorman memegang rig/retargeting.
  Untuk dongeng misteri/horor berkarakter, ini celah terbesar kedua.
- **Tekstur PBR dan lingkungan HDR siap pakai**: pengetahuan ada, tetapi
  pustaka aset berlisensi bersih (HDR, tekstur) belum dikumpulkan;
  ini pekerjaan kurasi aset, bukan skill.
- **Fisika**: gaya 18 membuktikan toybox sederhana; fisika rigid-body
  sungguhan yang deterministik per seek belum ada polanya.

## 3. sculta: menutup celah modeling, tetapi belum diaudit tuntas

Dari halaman repo (dibaca sebagai teks): `wrong-nebula/sculta` adalah
mesin modeling 3D pure-Rust untuk agen AI, alternatif headless Blender:
bahasa deklaratif Sculta-Pipe, boolean CSG manifold, bevel/shell/loft/
sweep/thread/text3d, ekspor GLB/OBJ/STL/STEP/3MF, renderer studio
zero-GPU, CLI + MCP server + SKILL.md, paket npm `sculta-3d` (WASM).
Lisensi **GPL-3.0-or-later**. Klaim README: biner ~1,7 MB, cold-start
jauh lebih cepat dari Blender headless; klaim itu belum diverifikasi
sendiri.

Penilaian: ini **bukan tumpang tindih** dengan gsap/threejs. Keduanya
menggerakkan dan merender adegan; sculta membuat mesh-nya. Ia menutup
persis celah modeling di atas dan keluaran GLB-nya langsung masuk
GLTFLoader three r187. GPL-3.0 berarti memakai binernya sebagai alat
terpisah untuk menghasilkan mesh umumnya aman untuk video kita, tetapi
menyematkan kodenya ke produk yang didistribusikan memicu kewajiban
copyleft; perlakukan sebagai alat eksternal, bukan pustaka yang
ditanam. Ia tidak menutup celah karakter berig/animasi tubuh dan tidak
mempercepat render SwiftShader.

Status audit: unduhan repo **gagal pemeriksaan risiko eksekusi sistem**,
jadi audit statis isi dan uji jalan dihentikan sesuai aturan. Rekomendasi:
pasang sebagai alat modeling eksternal (CLI/WASM) sesudah Adryan memberi
konfirmasi eksplisit untuk melanjutkan meski gagal pemeriksaan, lalu
audit statis, uji satu objek (mis. flange atau jam mekanik) ekspor GLB,
dan buktikan termuat di adegan three r187 sebelum dinyatakan masuk pipa.
