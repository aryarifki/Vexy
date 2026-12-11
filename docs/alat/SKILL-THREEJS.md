---
name: threejs
description: "Three.js untuk adegan 3D deterministik di pipa HyperFrames Vexy: medan, diorama, atlas, partikel, cahaya. Pakai saat membangun atau memperbaiki gaya 3D three.js (08 Clay Diorama, 09 Bio Glow, 10 Cosmic Scale, 11 Exploded View, 12 Low-Poly Atlas, 13 Size Lineup, 14 Data City, 15 Glass Icons, 16 Iso Cutaway, 17 Globe Arcs, 18 Physics Toybox, 19 Deep Layers, 21 Product Turntable) atau adegan 3D baru."
---

# Three.js — payung pipa Vexy

Sumber: https://github.com/cloudai-x/threejs-skills commit `0e18186`, lisensi MIT
(lihat `LICENSE`, README upstream di `README-UPSTREAM.md`). Tiga belas skill upstream
utuh di `skills/`: fundamentals, geometry, materials, lighting, textures, animation,
loaders, shaders, postprocessing, interaction, performance, react-three-fiber,
asset-pipeline. Baca skill topiknya sebelum menulis kode topik itu.

## Versi (diperbarui 2026-12-11)

Skill upstream menargetkan **three.js r186** (`three@0.186`). Pustaka lokal
pipa Vexy kini **three r187** (`three@0.187.0`, terpin di
`~/workspace/vexy/studio/hf/package.json`), jadi API modern upstream berlaku:
`renderer.outputColorSpace`, satuan fisik cahaya, `HDRLoader`, `Timer`,
`BatchedMesh`, node materials/WebGPU bila renderer-nya mendukung. Build r187
terpisah dua berkas (`three.module.js` mengimpor `./three.core.js`) dan
keduanya disalin `bangun.py` ke tiap komposisi 3D; kode adegan berjalan
sebagai modul ES. UMD `three.min.js` r128 lama sudah pensiun dari pipa
(berkas vendor harness lama tidak lagi dipakai komposisi).

Catatan cahaya: sejak r155 intensitas cahaya memakai satuan fisik secara
bawaan, jadi adegan lama r128 bisa tampil beda terang. Ke-14 gaya 3D
registri (08-21) diuji ulang render sesudah pembaruan; lihat
`~/workspace/vexy/studio/hf/hasil-asap/uji-three-r187.json`.

## Aturan pipa HyperFrames (mengalahkan contoh upstream)

1. **Deterministik, seek per frame.** Renderer HyperFrames memanggil frame pada
   waktu t tertentu, bisa maju-mundur. Semua gerak adalah fungsi murni dari t:
   `renderAt(t)` menetapkan posisi/rotasi/skala/kamera dari t, lalu
   `renderer.render(scene, camera)`. Dilarang `requestAnimationFrame` bebas,
   `Clock.getDelta()` akumulatif, dan fisika yang bergantung riwayat frame.
   Pola yang sama dengan skill `gsap`: timeline paused yang di-`seek()`.
2. **Tanpa acak tak berbiji.** Partikel, medan, bintang memakai PRNG berbiji tetap
   (mulberry32 dan sejenisnya) yang dihitung sekali saat bangun adegan, bukan
   `Math.random()` per frame.
3. **Lokal, bukan CDN.** Muat `three.module.js` lokal komposisi sebagai modul ES. Contoh upstream yang
   mengimpor dari CDN/jsDelivr tidak dipakai apa adanya.
4. **SwiftShader lambat.** Render 3D di pipa ini berjalan di perangkat lunak.
   Jaga geometri ramping: satukan geometri statis, instancing untuk pengulangan,
   tekstur kecil, bayangan seperlunya (peta bayangan kecil atau tanpa bayangan),
   antialias sesuai kebutuhan. Ukur biaya render per gaya (gerbang S4 Fase 4).
5. **Cue dari timeline JSON G19**, bukan ScrollTrigger/interaksi. Skill
   `threejs-interaction` dan raycasting hanya untuk pratinjau interaktif, bukan
   video final. Label rekonstruksi dan gerbang G17 keterbacaan teks tetap berlaku
   untuk teks di atas adegan 3D.
6. **Aset eksternal** (glTF, HDR, tekstur) hanya dari sumber berlisensi bersih
   dengan sumber dicatat per berkas, dimuat dari berkas lokal komposisi, bukan URL
   hidup saat render. Loader asinkron harus selesai sebelum frame pertama
   dirender; renderer tidak boleh menangkap adegan setengah termuat.
7. **Partikel titik** di three tampil sebagai kotak bila memakai `PointsMaterial`
   tanpa tekstur lingkaran; buat tekstur sprite lingkaran prosedural (canvas)
   bila titik bundar dibutuhkan. (Cacat nyata contoh Tambora 2026-12-11.)

## Uji

`uji-threejs.mjs` membangun adegan sungguhan dari paket three r187 pipa Vexy
(kerucut medan, cincin, partikel berbiji), menjalankan `renderAt(t)` seek
bolak-balik, dan memeriksa nilai persis sama pada t yang sama. Jalankan:
`node uji-threejs.mjs`.
