# Tambora v3 — sculta + three r187 + GSAP

Hasil: `~/workspace/user/files/contoh-tambora-sculta-three-r187-gsap-v3.mp4`
1920×1080, 30 fps, 39,4 detik, H.264+AAC, 19,2 MB. Naskah, VO Gacrux take1,
audio campuran, chip atlas, dan label rekonstruksi sama dengan versi atlas lama.

## Yang berubah dari versi Low-Poly Atlas lama

- **Sculta**: medan bukan lagi heightfield prosedural PlaneGeometry berwarna
  per faset. Pulau, kerucut Tambora, bukit, dan pantai dimodelkan loft
  berprofil tak beraturan di `tambora-v3.sculta`, kawah dipotong boolean
  `cut(sphere)`, cakram lava emissive terpisah; ekspor GLB strict, 10 bagian
  semua watertight NM=0, dimuat GLTFLoader.
- **Three r187**: modul ES `three.module.js`+`three.core.js` REVISION 187,
  MeshStandardMaterial flat-shading, ACES tone mapping, sRGB output, bayangan
  matahari PCFSoft, laut standard material berkilau. Versi lama r128
  MeshLambertMaterial tanpa bayangan.
- **GSAP 3.15**: kamera orbit, letusan, cincin suara, payung abu, dan
  pendinginan 1816 digerakkan satu timeline GSAP paused yang di-`seek(t)`
  deterministik per frame, menggantikan fungsi easing manual versi lama.
- **Partikel**: abu dan salju memakai sprite lingkaran lembut (tekstur radial),
  memperbaiki cacat partikel kotak versi lama.

## QC

Frame detik 2/11/18/28/36 diperiksa visual (`render-v3/kontak-v3.png`).
Iterasi uji 8–14 detik menunjukkan gunung terlalu merah oleh cahaya kawah dan
mantel abu menambal; keduanya diperbaiki sebelum render penuh (glow 900→260,
mantel dibuang, pantai dan petak hutan ditambah).

Sisa jujur: pulau terbaca lebih seperti lempeng hijau datar daripada medan
berbukit versi lama, petak hutan tampak seperti cakram hijau, dan payung abu
di akhir membentuk pita gelap di atas frame. Render penuh 29 menit 20 detik
di SwiftShader (screenshot capture), jauh lebih lambat daripada versi lama.
