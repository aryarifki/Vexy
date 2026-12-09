# Registri Gaya Vexy — 62 Gaya dari Pustaka Vexy-Skills

Sumber: clone `aryarifki/Vexy-Skills` (ekstrak nafay3d.com, atribusi Nafay 3D wajib dipertahankan) di `~/workspace/vexy/audit-vexy-skills/`. Semua gaya dirender lewat harness yang sama (`studio/harness/render.py`, lihat `harness/README.md`).

Ringkasan status: **7 SIAP RENDER** (16:9 bawaan) · **41 PERLU PORTING** (vertikal 2D — bisa langsung dipakai lewat mode panggung) · **14 BERAT-3D** (three.js, render SwiftShader lambat).

Pola panggilan umum:

```bash
~/.local/bin/uv run --with playwright python ~/workspace/vexy/studio/harness/render.py \
    --gaya ~/workspace/vexy/audit-vexy-skills/<path> \
    --keluar <out.mp4> --durasi 6 [--mode kanvas|panggung]
```

| # | ID | Nama | Keluarga Vexy | Medium | Aspek bawaan | Status | Cara memanggil |
|---|---|---|---|---|---|---|---|
| 01 | `creator-motion` | Creator Motion Graphics | Dokumenter / Penjelas | Tipografi kinetik 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 02 | `chalk-talk` | Chalk Talk | Dokumenter / Penjelas | Gambar tangan 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 03 | `clean-tech` | Clean Tech | Dokumenter / Penjelas | Tipografi kinetik 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 04 | `software-walkthrough` | Software Walkthrough | Dokumenter / Penjelas | Layar & UI 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 05 | `data-story` | Data Story | Dokumenter / Penjelas | Data/grafik 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 06 | `warm-canvas` | Warm Canvas | Lain-lain (overlay / format pendek / khusus) | Talking head 2D + footage | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 07 | `pop-info` | Pop Info | Dokumenter / Penjelas | Ilustrasi 2D | 1280×720 | SIAP RENDER | mode `kanvas` langsung |
| 08 | `clay-diorama` | Clay Diorama | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 09 | `bio-glow` | Bio Glow | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 10 | `cosmic-scale` | Cosmic Scale | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 11 | `exploded-view` | Exploded View | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 12 | `low-poly-atlas` | Low-Poly Atlas | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 13 | `size-lineup` | Size Lineup | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 14 | `data-city` | Data City | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 15 | `glass-icons` | Glass Icons | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 16 | `iso-cutaway` | Iso Cutaway | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 17 | `globe-arcs` | Globe Arcs | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 18 | `physics-toybox` | Physics Toybox | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 19 | `deep-layers` | Deep Layers | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 20 | `synth-grid` | Synth Grid | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 21 | `product-turntable` | Product Turntable | Dokumenter / Penjelas | 3D three.js | 720×1280 | BERAT-3D | mode `panggung` (SwiftShader, lambat) — porting + render berat |
| 22 | `paper-craft` | Paper Craft | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 23 | `marker-board` | Marker Board | Dokumenter / Penjelas | Gambar tangan 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 24 | `blueprint` | Blueprint | Dokumenter / Penjelas | Gambar tangan 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 25 | `zine-collage` | Zine Collage | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 26 | `comic-panels` | Comic Panels | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 27 | `parchment-map` | Parchment Map | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 28 | `timeline-rail` | Timeline Rail | Dokumenter / Penjelas | Data/grafik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 29 | `isotype` | Isotype | Dokumenter / Penjelas | Data/grafik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 30 | `evidence-board` | Evidence Board | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 31 | `storybook` | Storybook | Dongeng / Cerita | Ilustrasi 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 32 | `pixel-quest` | Pixel Quest | Dongeng / Cerita | Retro 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 33 | `terminal` | Terminal | Lain-lain (overlay / format pendek / khusus) | Retro 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 34 | `swiss-grid` | Swiss Grid | Dokumenter / Penjelas | Tipografi kinetik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 35 | `math-canvas` | Math Canvas | Dokumenter / Penjelas | Data/grafik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 36 | `tactics-board` | Tactics Board | Dokumenter / Penjelas | Data/grafik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 37 | `market-tape` | Market Tape | Dokumenter / Penjelas | Data/grafik 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 38 | `quiz-countdown` | Quiz Countdown | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 39 | `top-5-countdown` | Top 5 Countdown | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 40 | `tier-list` | Tier List | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 41 | `chat-story` | Chat Story | Film Pendek / Naratif | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 42 | `versus-split` | Versus Split | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 43 | `myth-or-fact` | Myth or Fact | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 44 | `recipe-steps` | Recipe Steps | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 45 | `quote-cinema` | Quote Cinema | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 46 | `breaking-desk` | Breaking Desk | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 47 | `podcast-clip` | Podcast Clip | Lain-lain (overlay / format pendek / khusus) | Format pendek 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 48 | `punch-captions` | Punch Captions | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 49 | `karaoke-subs` | Karaoke Subs | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 50 | `callout-kit` | Callout Kit | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 51 | `lower-thirds` | Lower Thirds | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 52 | `headline-backdrop` | Headline Backdrop | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 53 | `stack-split` | Stack Split | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 54 | `sticker-pop` | Sticker Pop | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 55 | `glitch-pack` | Glitch Pack | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 56 | `doc-cinema` | Doc Cinema | Dokumenter / Penjelas | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 57 | `vhs-camcorder` | VHS Camcorder | Lain-lain (overlay / format pendek / khusus) | Lapisan overlay 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 58 | `shadow-puppets` | Shadow Puppets | Dongeng / Cerita | Karakter 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 59 | `visual-novel` | Visual Novel | Film Pendek / Naratif | Karakter 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 60 | `rubber-hose-reel` | Rubber Hose Reel | Film Pendek / Naratif | Karakter 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 61 | `woodcut-tale` | Woodcut Tale | Dongeng / Cerita | Karakter 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |
| 62 | `neon-line` | Neon Line | Film Pendek / Naratif | Karakter 2D | 720×1280 | PERLU PORTING | sementara mode `panggung`; 16:9 penuh perlu porting tata letak |

Catatan:

- **SIAP RENDER** — `--mode kanvas`, keluaran persis 1280×720.
- **PERLU PORTING** — `--mode panggung --warna-panggung <warna latar gaya>` menghasilkan MP4 16:9 hari ini juga; porting tata letak penuh mengikuti contoh `studio/gaya-port/28-timeline-rail-landscape/` (rel vertikal → horizontal, 22 titik ubah, `porting.py` terdokumentasi). Gaya yang sudah diporting didaftarkan di bawah registri ini.
- **BERAT-3D** — tetap bisa dirender harness (three.js di-vendor lokal), tetapi WebGL jatuh ke SwiftShader tanpa GPU: benar, lambat. Jadwalkan sebagai render latar, bukan interaktif.
- Gaya 48–55 dan 57 adalah lapisan overlay di atas footage, dan 38–47 format pendek vertikal; keduanya tetap terdaftar dan bisa dirender, tetapi bukan mesin cerita format panjang.

## Gaya yang sudah diporting ke 16:9

| Gaya | Lokasi porting | Bukti render |
|---|---|---|
| 28 Timeline Rail | `studio/gaya-port/28-timeline-rail-landscape/` | `bukti-gaya-28.mp4` |
