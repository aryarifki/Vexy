# Pipa Render Produksi Vexy — HyperFrames

Sejak **10 Desember 2026** (keputusan Adryan), mesin render resmi
Project Vexy adalah **HyperFrames 0.10.29**. Harness lama
(`studio/harness/render.py`) **DIPENSIUNKAN** sebagai mesin render;
yang tetap hidup darinya hanya `gabung.py` (penyambung + verifikator
chunk) dan folder `vendor/` (three.js r128 + font Google lokal).

Bukti yang mendasari keputusan ini: `~/workspace/vexy/uji-hyperframes/
LAPORAN.md` dan `LAPORAN-KELUARGA.md` — HyperFrames lebih cepat pada
hampir semua keluarga (1,13×–2×; satu-satunya pengecualian gaya 06
pada 0,75×), deterministik penuh run-ke-run (624/624 frame identik),
dan seluruh 62 gaya pustaka Vexy-Skills terporting dengan pola kabel
yang sama. Uji asap ke-62 gaya lewat pipa ini tercatat di
`TABEL-UJI-ASAP-62.md`.

## Isi folder

| Berkas | Fungsi |
|---|---|
| `bangun.py` | Pembangun komposisi: nomor gaya -> komposisi HyperFrames siap render di `komposisi/<folder-gaya>/` |
| `audio.py` | Pra-render audio: skor SFX gaya -> `audio.wav` di folder komposisinya |
| `render.py` | Pembungkus render irisan (`--start/--end`) + penyerahan chunk ke `gabung.py` |
| `uji_asap.py` | Uji asap per gaya/keluarga (bangun + audio + render potongan + verifikasi) |
| `komposisi/` | Komposisi hasil bangun per gaya (teks; aset biner dibangun ulang oleh `bangun.py`/`audio.py`) |
| `hasil-asap/` | Keluaran uji asap: MP4 potongan, JSON + log per gaya (lokal, tidak diterbitkan) |
| `TABEL-UJI-ASAP-62.md` | Tabel bukti ke-62 gaya |
| `package.json` | Pin `hyperframes@0.10.29` (jalankan `npm install` sekali di folder ini) |

## Cara porting (bangun.py)

Kode adegan **tidak ditulis ulang**: `bangun.py` mengekstrak isi
`<script>` utama `source.html` asli byte-per-byte (sampai sebelum
bagian PLAYER) ke dalam cangkang komposisi HyperFrames. Satu-satunya
kode baru adalah blok kabel hf-seek (±23 baris):

- Kontrak waktu harness lama adalah model tarik (`window.seek(t)`);
  HyperFrames memakai model dorong (peristiwa `hf-seek` dengan
  `e.detail.time`). Satu listener memanggil fungsi gambar asli.
- Timeline GSAP kosong didaftarkan pada `window.__timelines` hanya
  untuk memenuhi kontrak root-timeline HyperFrames.
- Font dimuat dari `@font-face` lokal (vendor harness), bukan CDN,
  agar render deterministik. Berkas font kit Google Fonts yang bernama
  harfiah `font?kit=...&skey=...` di disk **diganti nama aman** oleh
  pembangun (server berkas statis memotong query sehingga nama asli
  menghasilkan 404 — ditemukan pada uji gaya 05).
- Gaya three.js mendapat `<script src="three.min.js">` lokal (r128
  dari vendor harness) menggantikan tag CDN aslinya.
- Gaya vertikal dirender pada aspek bawaannya. Varian panggung 16:9
  (canvas vertikal diskalakan CSS ke tinggi 1080 di tengah panggung
  1920×1080) dibangun dengan `bangun.py NN --panggung '<warna latar>'`
  ke folder `komposisi/<folder>-panggung/`.

```bash
python3 bangun.py 05            # satu gaya
python3 bangun.py --semua       # ke-62 gaya
```

## Cara audio (audio.py)

HyperFrames **tidak** merender skor Web Audio offline; ia hanya
menempatkan berkas media. Karena itu skor SFX prosedural tiap gaya
wajib dipra-render menjadi `audio.wav` (48 kHz stereo, durasi penuh
gaya) dengan metode yang identik dengan harness lama: halaman asli
disajikan lokal, lalu `SFX.render(scoreSound, dur, 48000,
{voiceover: false})` dipanggil dari Playwright.

```bash
~/.local/bin/uv run --with playwright python audio.py 05
~/.local/bin/uv run --with playwright python audio.py --semua
```

## Cara render (render.py)

```bash
# irisan [0, 20.8) dari gaya 05
python3 render.py 05 --start 0 --end 20.8 --keluar chunk-05-a.mp4
# render penuh
python3 render.py 05 --keluar penuh-05.mp4
# sambung chunk (diserahkan ke gabung.py harness, yang tetap hidup)
python3 render.py gabung --masuk a.mp4 b.mp4 c.mp4 --keluar final.mp4
```

- Irisan memakai fasilitas resmi `hyperframes render --start/--end`:
  klip hasil mulai dari 0 dan membawa audio bagian itu. Komposisi
  tidak perlu dipecah per chunk.
- Kualitas bawaan `looks` dengan **CRF 18** (disamakan dengan keluaran
  harness lama; bawaan HyperFrames sendiri CRF 16).
- Sesudah irisan dirender, `gabung.py` menyambung dengan aturan lama
  yang tetap berlaku: video stream-copy hanya bila parameter semua
  chunk identik, **audio selalu di-encode ulang ke AAC**, dan hasil
  diverifikasi terhadap total frame + durasi.

### Perbaikan lingkungan yang wajib di VM ini

`render.py` sudah menyetel keduanya; dicatat di sini agar tidak hilang:

1. **`HYPERFRAMES_CACHE_DIR=/root/.cache/hf-uji`** — HyperFrames
   menolak cache bawaan karena `/home/hatch` mode 2770 grup nogroup
   (dianggap bisa diubah akun lain) sehingga `check`/`render` gagal
   keras. Direktori cache harus privat di seluruh rantai induknya.
   Di direktori itulah Chromium HyperFrames (291 MB) tersimpan.
2. **`TMPDIR=<studio>/hf/tmp`** — `/tmp` VM ini tmpfs 512 MB dan
   render menolak mulai ("Low disk space"). TMPDIR diarahkan ke disk.

### Lint `missing_three_script` adalah positif palsu

Semua berkas gaya membawa boilerplate kit bersama yang menyebut teks
`THREE.` (fungsi `makeGL`), termasuk gaya dengan `three: false` yang
tidak pernah memuat three.js. Aturan lint HyperFrames memindai teks
itu dan melaporkan error `missing_three_script`. Buktinya positif
palsu: runtime check lulus dan render (non-strict, bawaan
`render.py`) berjalan normal pada semua gaya terdampak — lihat
`TABEL-UJI-ASAP-62.md`. Tidak ada cara resmi di 0.10.29 untuk mematikan
satu aturan lint per proyek (CLI lint tidak menyediakan konfigurasi
aturan), jadi derau ini diterima dan didokumentasikan di sini, bukan
dibungkam dengan tambalan.

## Folder `previews/` di repo

Hasil render ke-62 gaya diterbitkan sebagai aset pratinjau di repo
(root repo: `previews/gaya-NN.mp4` + `previews/gaya-NN.jpg`) agar
pemakai repo Vexy bisa langsung melihat contoh hasil tiap gaya tanpa
merender sendiri. `REGISTRI-GAYA.md` menautkan pratinjau dan poster
tiap gaya sehingga registri berfungsi sebagai galeri. Berkas pratinjau
berasal dari keluaran uji asap pipa ini (potongan [0,10) untuk
K1/K4, [0,6) untuk K2/K3, pada aspek bawaan gaya); poster adalah satu
frame representatif terekstrak dari potongan yang sama.
