---
name: gsap
description: GSAP animation skills resmi GreenSock (core, timeline, ScrollTrigger, plugins, utils, React, frameworks, performance), disesuaikan untuk pipa HyperFrames Vexy dan Wealthnest. Gunakan saat menulis/memperbaiki animasi GSAP, timeline deterministik untuk render video, easing, stagger, atau animasi DOM/SVG di komposisi HyperFrames.
license: MIT
---

# GSAP — skill animasi untuk Vexy & Wealthnest

Sumber: https://github.com/greensock/gsap-skills (repo resmi GreenSock),
commit `aed9cfd3277740755f6bfc1155c7aa645403b760`, lisensi MIT
(lihat `LICENSE` di folder ini; GSAP dan semua pluginnya kini gratis
termasuk komersial menurut README upstream, salinannya di
`README-UPSTREAM.md`).

Dipasang 2026-12-11 atas perintah Adryan, sesudah dua konfirmasi
eksplisit melewati gerbang pemeriksaan risiko eksekusi. Audit statis:
delapan `SKILL.md` murni markdown (total ±1.850 baris), contoh
vanilla/React/Vue/Nuxt tanpa `eval`/`exec`/akses berkas/jaringan di
kode; satu-satunya jaringan adalah import CDN jsDelivr GSAP 3.15.0 di
contoh vanilla, dan `postinstall: nuxt prepare` di contoh Nuxt
(tidak dijalankan di sini).

## Isi paket

Delapan skill upstream utuh di `skills/`:

- `skills/gsap-core/` — `gsap.to/from/fromTo`, easing, stagger, defaults, matchMedia.
- `skills/gsap-timeline/` — timeline, posisi, label, nesting.
- `skills/gsap-scrolltrigger/` — animasi berbasis scroll (web; bukan render video).
- `skills/gsap-plugins/` — Flip, Draggable, SplitText, MorphSVG, DrawSVG, dll.
- `skills/gsap-utils/` — `gsap.utils` (clamp, mapRange, snap, random, dll).
- `skills/gsap-react/` — `useGSAP`, `gsap.context()`, cleanup React.
- `skills/gsap-frameworks/` — Vue, Nuxt, Svelte, dan framework lain.
- `skills/gsap-performance/` — performa animasi, transform, will-change.

Contoh upstream di `examples/` (vanilla, react, vue, nuxt) hanya
referensi pola; jangan `npm install` contoh itu tanpa kebutuhan nyata.

## Penyesuaian pipa HyperFrames (Vexy) & Wealthnest

1. **Deterministik untuk render.** Komposisi HyperFrames dirender frame
   demi frame; timeline GSAP harus bisa di-`seek()` ke waktu mana pun
   dan menghasilkan frame yang sama. Bangun satu timeline utama
   `gsap.timeline({ paused: true })`, daftarkan ke kontrak HyperFrames
   komposisi itu, dan biarkan renderer yang menggerakkan waktu.
   Jangan mengandalkan `requestAnimationFrame`, `setTimeout`, atau
   waktu dinding untuk gerak yang masuk frame.
2. **Tanpa ScrollTrigger di video.** ScrollTrigger untuk halaman web
   yang di-scroll; di komposisi video tidak ada scroll. Ganti pemicu
   scroll dengan posisi/label timeline yang sejajar cue narasi
   (timeline JSON G19 adalah sumber kebenaran cue).
3. **GSAP lokal, bukan CDN.** Pipa Vexy sudah membawa `gsap.min.js`
   3.15.0 lokal (`~/workspace/vexy/studio/hf/gsap.min.js` dan salinan
   per komposisi). Pakai berkas lokal itu; jangan import CDN saat
   render agar hasil tidak bergantung jaringan dan versi terkunci.
4. **Easing dan stagger dari skill core.** Untuk masuk elemen
   ilustrasi/tipografi pakai pola `gsap-core` (ease, stagger, defaults)
   dan `gsap-timeline` (label per beat). Gerbang yang berlaku tetap:
   G17 keterbacaan teks layar, metronome ban Wealthnest (kata tampil
   mengikuti onset ASR, bukan spasi rata), dan QC frame sebelum kirim.
5. **Plugin seperlunya.** SplitText/MorphSVG/DrawSVG berguna untuk
   tipografi kinetik dan ilustrasi garis; periksa dulu plugin itu
   tersedia di bundel lokal komposisi sebelum memakainya, jangan
   mengasumsikan semua plugin ikut `gsap.min.js` inti.
6. **Performa render.** Ikuti `gsap-performance`: animasikan
   `transform` dan `opacity`, hindari layout thrash; komposisi 3D
   three.js tetap jalur gaya 3D registri, GSAP menggerakkan kamera/
   parameternya lewat timeline yang sama.
7. **React/Wealthnest.** Untuk komponen React (kit Wealthnest) pakai
   pola `gsap-react`: `useGSAP` dengan scope ref dan cleanup;
   animasi yang masuk render video tetap harus deterministik per
   butir 1.

## Uji pemasangan

`uji-gsap.mjs` di folder ini menjalankan timeline GSAP sungguhan
(memakai `gsap.min.js` lokal pipa Vexy) di Node: tween objek, stagger,
label, dan `seek()` deterministik, lalu memeriksa nilai hasil.
Jalankan: `node ~/workspace/custom-skills/gsap/uji-gsap.mjs`.
