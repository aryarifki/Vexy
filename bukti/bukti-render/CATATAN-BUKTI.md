# Catatan Bukti Fase 2 — Mode Chunk Harness Vexy

Tanggal: 2026-12-10. Gaya uji: 02-chalk-talk (Chalk Talk, 1280×720).

## Jalur yang tercapai: skala ×3 → 62,4 detik

Timeline gaya 02 asli hanya 20,8 detik, jadi bukti ±60 detik memakai
**salinan khusus bukti** di `gaya-02-panjang/` (salinan utuh folder gaya;
gaya asli tidak disentuh). Garis waktu salinan diskala ×3 dengan skrip
`skala3x.py` (di folder ini; setiap penggantian diasersi, gagal = berhenti
keras).

### Apa yang diubah (semua penanda waktu ×3)

- Blok data `TL`: `D: 20.8 → 62.4` dan semua pasangan `[a, b]` segmen
  (title1 … note) dikali 3 — semua literal angka di blok TL adalah waktu.
- Kunci `CAM`: elemen pertama tiap kunci (waktu) dikali 3; posisi kamera
  dan zoom tidak berubah. Kunci terakhir menjadi `[62.4, 1950, 360, 1.05]`.
- Laju counter: jendela `cnt` ikut ×3, jadi laju langkah `cntStep`
  `* 10 → * (10/3)` per detik (jumlah langkah tetap 14, sama seperti
  asli), pembagi di `cntVal` dan `drawCounter` disesuaikan, jendela
  gambar-ulang per langkah `0,06 → 0,18` detik.
- Skor suara (`scoreSound`): hampir semua waktu dibaca dari `TL` sehingga
  ikut otomatis. Literal absolut yang diskala manual: ketukan pembuka
  `0,05/0,15 → 0,15/0,45`; desis geser kamera `8,4 → 25,2` (dur
  `1,0 → 3,0`, rampa `ff` `[[0,300],[0.5,900],[1.0,300]] →
  [[0,300],[1.5,900],[3.0,300]]`, attack `a: 0.45 → 1.35`); putaran tick
  counter `t += 0,1 → 0,3` dan `scratch(t, t+0,05) → (t, t+0,15)`.
  Nada ruang memakai `TL.D`, ikut otomatis.
- Kosmetik UI pemutar salinan: `max` scrub `20.8 → 62.4`, teks meta
  `20.8 s → 62.4 s`, label waktu `20.80 → 62.40`, posisi awal `T = 12.6 →
  37.8`.

### Yang sengaja TIDAK diubah (mikro-tekstur, bukan penanda segmen)

Durasi envelope bunyi individual (mis. `dur: 0.09` ketukan), tekstur
scratch per 0,018–0,038 detik, waktu jatuh debu 0,9 detik, laju grain
film 12/detik, dan semua geometri gambar. Akibatnya salinan adalah
rentangan waktu segmen yang setia, bukan perlambatan seragam per-tekstur.

### Verifikasi DURATION = 62,4

- Probe halaman salinan lewat Playwright (skrip probe sekali pakai):
  `window.__ready === true`, `window.DURATION = 62.4` terbaca persis.
- Setiap log render salinan mencetak `DURATION=62.4`.
- Frame tengah tidak kosong: frame hasil gabung pada t = 31,2
  (`frame-tengah-31.2.png`) mempunyai kecerahan rata-rata YAVG = 74,82
  (signalstats) — papan penuh tulisan kapur, sebanding frame sambungan
  (YAVG = 80,05).

### Friksi penskalaan (jujur)

Percobaan pertama `skala3x.py` memakai regex angka polos pada blok TL
sehingga digit di dalam **nama kunci ikut dikali 3** (`title1 → title3`,
`eq1 → eq3`, dst.) dan halaman mati dengan
`TypeError: Cannot read properties of undefined (reading '0')` di `A()`
(terbukti dari stack trace probe). Diperbaiki dengan lookbehind
`(?<![\w.])` agar hanya literal nilai yang diskala; salinan dibuat ulang
dari gaya asli, transformasi dijalankan lagi, dan probe membuktikan
`DURATION = 62.4` tanpa error. Gaya asli tidak pernah tersentuh.

## Render chunk

Perintah (satu per satu, mode kanvas, 30 fps), masing-masing ±3 menit:

```
render.py --gaya gaya-02-panjang --keluar chunk1.mp4 --mulai 0    --sampai 20.8
render.py --gaya gaya-02-panjang --keluar chunk2.mp4 --mulai 20.8 --sampai 41.6
render.py --gaya gaya-02-panjang --keluar chunk3.mp4 --mulai 41.6 --sampai 62.4
render.py --gaya gaya-02-panjang --keluar acuan-19.8-22.8.mp4 --mulai 19.8 --sampai 22.8
render.py --gaya gaya-02-panjang --keluar acuan-40.6-42.6.mp4 --mulai 40.6 --sampai 42.6
```

ffprobe (`probe-chunk.txt`): tiap chunk utama **624 frame video**,
durasi **20,800 dtk**, 1280×720, h264, 30/1 fps, audio AAC 48000 Hz
stereo. Acuan: 90 frame / 3,000 dtk dan 60 frame / 2,000 dtk. Log render
mencetak `CHUNK: [mulai, sampai) frame=624 fps=30` per chunk.

## Gabung

```
python3 gabung.py --masuk chunk1.mp4 chunk2.mp4 chunk3.mp4 \
    --keluar ~/workspace/user/files/bukti-render-panjang-vexy.mp4
```

Keluaran (`log-gabung.txt`): parameter ketiga chunk identik; total chunk
1872 frame / 62,400 dtk; hasil **1872 frame / 62,421 dtk**;
`VERIFIKASI frame: COCOK`, `VERIFIKASI durasi: selisih +0,021 dtk
(toleransi ±0,1) COCOK`, exit 0. Selisih +0,021 dtk adalah padding AAC
hasil encode ulang pada sambungan (stream video persis 62,400 dtk).

## Verifikasi sambungan

### Frame dan SSIM

Frame diekstrak dari hasil gabung pada t = 20,8−1/30, 20,8, 20,8+1/30
(frame 623/624/625) dan 41,6−1/30, 41,6, 41,6+1/30 (frame 1247/1248/1249)
— berkas `frame-gabung-*.png`. Acuan: frame lokal 30 pada kedua berkas
acuan (`frame-acuan-20.8.png`, `frame-acuan-41.6.png`).

- **Sambungan bit-exact**: MD5 `frame-gabung-624.png` ==
  `frame-chunk2-awal.png` (`e8aa7391…`) dan MD5 `frame-gabung-1248.png`
  == `frame-chunk3-awal.png` (`de559fb3…`). Stream-copy concat menaruh
  frame pertama tiap chunk persis pada posisinya: nol frame bergeser,
  nol frame hilang/terduplikasi di kedua sambungan.
- SSIM hasil gabung vs acuan pada t yang sama: **0,9831** (t = 20,8) dan
  **0,9856** (t = 41,6) — di bawah target 0,99, dan penyebabnya terbukti
  bukan sambungan: SSIM frame awal chunk (IDR) vs acuan (frame-P) memberi
  angka yang **persis sama** (0,983051 / 0,985617), jadi seluruh selisih
  berasal dari kuantisasi encode acuan sendiri (frame-P vs IDR pada
  tekstur kapur + grain), bukan dari penggabungan. Sebagai kontrol, SSIM
  dua frame tetangga berbeda waktu dalam hasil gabung (623 vs 624) hanya
  0,9742 — frame pada t yang sama lintas render justru lebih mirip
  daripada frame tetangga. Isi frame berubah cepat di kedua titik
  (tulisan sedang digambar + grain film 12/dtk), sehingga 0,99 tidak
  tercapai pada jalur perbandingan ini; sambungannya sendiri lossless
  (dibuktikan MD5 di atas).

### Frame beku (freezedetect)

`freezedetect noise=-60dB d=2` atas seluruh hasil gabung:
**0 kejadian** freeze_start/freeze_end (`freezedetect.txt`) — tidak ada
beku ≥ 2 detik di mana pun, termasuk tepat di 20,8 dan 41,6. (Grain film
yang berubah 12×/detik membuat ambang −60 dB memang sulit tercapai;
yang penting: tidak ada beku karena sambungan.)

### Audio sambungan

astats per jendela 0,5 dtk sebelum/sesudah tiap sambungan, hasil gabung
vs acuan (`audio-sambungan.txt`):

| Jendela | Gabung RMS / Peak (dB) | Acuan RMS / Peak (dB) |
|---|---|---|
| 20,3–20,8 | −35,83 / −16,15 | −35,24 / −16,26 |
| 20,8–21,3 | −34,60 / −16,21 | −34,72 / −16,30 |
| 41,1–41,6 | −36,03 / −17,86 | −36,68 / −18,36 |
| 41,6–42,1 | −37,86 / −19,13 | −38,10 / −18,33 |

Level berkesinambungan melintasi kedua sambungan (selisih antar-jendela
seorde dengan acuan; beda gabung-vs-acuan ≤ ±1,3 dB dari satu generasi
encode AAC tambahan). `silencedetect noise=-50dB d=0,2`
(`audio-silencedetect.txt`): **tidak ada hening ≥ 0,2 dtk** pada jendela
±0,5 dtk di kedua sambungan, sama seperti acuan. Tidak ada lonjakan klik:
peak sesudah sambungan tidak melampaui peak sebelum/di acuan.

## Regresi mode lama

Render ulang gaya 02 asli persis seperti bukti lama dibuat
(`--durasi 5`, tanpa `--mulai/--sampai`), dibandingkan dengan
`~/workspace/user/files/bukti-gaya-02.mp4`:

| Spesifikasi | Bukti lama | Render ulang |
|---|---|---|
| Codec video | h264 | h264 |
| Resolusi | 1280×720 | 1280×720 |
| FPS | 30/1 | 30/1 |
| Frame video | 150 | 150 |
| Durasi | 5,000 dtk | 5,000 dtk |
| Audio | AAC 48000 Hz stereo | AAC 48000 Hz stereo |

Identik. Berkas sementara regresi sudah dihapus. Mode lama tidak berubah
perilaku.
