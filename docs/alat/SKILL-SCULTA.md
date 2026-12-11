---
name: sculta
description: "Modeling objek 3D kompleks untuk pipa Vexy dengan sculta (boolean CSG manifold, bevel, shell, loft, sweep, gear, thread) lalu ekspor GLB ke three r187 HyperFrames. Pakai saat adegan butuh objek berdetail yang geometri prosedural three.js tidak sanggup buat bersih: mesin, kendaraan, enklosur, flensa, roda gigi, baut, pipa melengkung, teks 3D."
---

# Sculta — alat modeling eksternal pipa Vexy

Sumber: https://github.com/wrong-nebula/sculta commit `739a894`, versi 0.4.6,
lisensi **GPL-3.0-or-later** (`tool/LICENSE`). Karena GPL, sculta diperlakukan
sebagai **alat eksternal**: dijalankan sebagai CLI terpisah, hasil GLB-nya yang
masuk pipa. Kode sculta tidak ditanam/diimpor ke kode Vexy atau Wealthnest.
Skill upstream utuh di `SKILL-UPSTREAM.md` (baca sebelum menulis DSL),
README upstream di `README-UPSTREAM.md`.

Terpasang 2026-12-11 sesudah dua konfirmasi eksplisit Adryan melewati gerbang
pemeriksaan risiko eksekusi. Bentuk terpasang: CLI WASM resmi repo
(`tool/bin/sculta.mjs` + `tool/lib/` + `tool/wasm/sculta.wasm` 1,66 MB,
tanpa dependensi npm). Biner native Rust tidak dibangun karena VM tidak
punya cargo; jalur WASM ini yang sama dengan paket npm `sculta-3d`.

## Cara pakai

```bash
node ~/workspace/custom-skills/sculta/tool/bin/sculta.mjs eval --scene --strict \
  --out objek.glb --render objek.png objek.sculta
node ~/workspace/custom-skills/sculta/tool/bin/sculta.mjs spec            # referensi DSL
node ~/workspace/custom-skills/sculta/tool/bin/sculta.mjs spec --topic deform
```

- `--scene` wajib untuk rakitan multi-bagian; tanpa itu hanya bagian
  terakhir yang diekspor.
- `--strict` (bawaan) menolak mesh tidak watertight; jangan matikan untuk
  aset produksi. Bukti sehat di keluaran JSON: `watertight:true`,
  `non_manifold_edges:0` per bagian.
- DSL Z-up, satuan meter bawaan (`units("mm")` untuk part mm). Ekspor GLB
  mengonversi ke Y-up glTF dan meter, terbukti di uji: tinggi model 4,0
  tampil sebagai bbox Y 0..4,0 di three r187.
- Material `mat("nama", color=(r,g,b) sRGB, metallic=, roughness=)` ikut
  terbawa ke GLB sebagai MeshStandardMaterial; alpha/transmission/emissive
  juga didukung upstream.
- Penolong sementara awali `_` agar tidak masuk ekspor scene.
- Boolean: pemotong dibuat lebih tinggi dari target; sambungan `add`
  ditumpang-tindihkan sedikit, jangan menempel pas.
- Bevel sebelum shell untuk enklosur berongga.

## Masuk ke komposisi HyperFrames

1. Salin GLB ke folder komposisi.
2. Salin `GLTFLoader.js` dari
   `~/workspace/vexy/studio/hf/node_modules/three/examples/jsm/loaders/`
   plus `BufferGeometryUtils.js` dan `SkeletonUtils.js` dari `.../utils/`,
   lalu ubah import `'three'` menjadi `'./three.module.js'` dan import
   utils menjadi berkas lokal (contoh jadi di `uji/komposisi/`).
3. Muat di `window.__hf.buildReady` agar frame pertama tidak kosong:
   `const gltf = await new GLTFLoader().loadAsync('objek.glb')`.
4. Gerak tetap fungsi murni dari t lewat listener `hf-seek`, sama seperti
   gaya 3D lain. GLB statis; animasi bagian per nama node
   (`gltf.scene.getObjectByName(...)`).

## Bukti uji 2026-12-11 (folder `uji/`)

Objek `menara-uji.sculta`: pelat box + `bevel(vertical, segs=3)` + boolean
`cut` 5 lubang, menara `loft` 5 penampang segi-8 + `cut` lubang melintang,
kubah `sphere | intersect(cyl)`. Hasil:

- eval strict 183 ms, 3 bagian semua watertight NM=0, genus pelat 5
  (5 lubang), menara 1 (lubang melintang), kubah 0.
- GLB 45.204 byte, 1.544 tris; ekspor ulang hash SHA256 identik
  (deterministik).
- `uji-muat-r187.mjs`: GLTFLoader three REVISION 187 memuat 3 mesh
  bernama kubah/menara/pelat, bbox 3,20×4,00×3,20.
- Render HyperFrames irisan 3 detik 1280×720 90 frame selesai 21,4 detik
  (`render-r187.mp4`), frame tengah diperiksa visual: bevel, lubang,
  loft, dan material terbaca benar.

## Batasan

- Bukan karakter berig/skinning untuk horor; itu celah terpisah.
- Tidak mempercepat render; botol leher tetap SwiftShader. Jaga tris
  ramping (`segs` secukupnya, `decimate` bila perlu).
- Ekspor `.blend` memanggil Blender eksternal (`bin/blend-bridge.mjs`);
  jangan pakai jalur itu di VM ini, cukup GLB.
- Server HTTP (`sculta-server`) dan MCP tidak dipasang/dijalankan;
  CLI eval saja yang dipakai pipa.
- Audit statis: 8 crate Rust ±84.600 baris, dependensi inti hanya
  serde/serde_json/thiserror/smallvec; jaringan hanya di crate server
  opt-in; `Command::new` hanya jembatan Blender dan tes. JS pembungkus
  tanpa dependensi, tanpa eval JS (yang ada `session.eval` DSL sculta ke
  WASM), fetch hanya untuk memuat WASM di jalur browser/edge.
