# Laporan Uji Pembuktian Per Keluarga Gaya: HyperFrames vs Harness Vexy

Tanggal: 10 Desember 2026 · Mesin: VM yang sama untuk kedua pihak ·
Melanjutkan `LAPORAN.md` (uji gaya 02 canvas kemarin: HF 94–95 dtk vs
harness 187 dtk, deterministik 624/624, SSIM 0,9752).

Semua porting dikerjakan pada salinan di folder ini dengan pembangun
umum `build_keluarga.py`: kode adegan diekstrak byte-per-byte dari
`source.html` asli (isi `<script>` utama sampai sebelum bagian PLAYER),
tidak ada logika gambar yang ditulis ulang. Kode baru di setiap porting
hanya blok kabel hf-seek yang sama (±23 baris) plus penyesuaian cangkang
per keluarga yang dicatat di bawah. Skor SFX tiap gaya dipra-render
menjadi `audio.wav` dengan `gen_audio2.py` (metode identik harness:
`SFX.render(scoreSound, dur, 48000)` dari halaman asli).

## Peta keluarga teknis ke-62 gaya

Hasil audit registri + sumber (`STYLE.three` / `STYLE.footage`, ukuran
canvas, ada/tidaknya elemen media). Temuan penting: **tidak ada satu pun
gaya di pustaka ini yang menganimasi DOM atau memakai GSAP** — seluruh
62 gaya adalah fungsi gambar canvas murni `window.seek(t)` dengan easing
tulis-tangan (GSAP hanya muncul sebagai syarat timeline root di
HyperFrames). Jadi keluarga "DOM/GSAP" sebagai keluarga mesin yang
berbeda **tidak ada**; yang ada adalah keluarga komposit media di bawah.

| Keluarga | Gaya | Jumlah | Ciri teknis |
|---|---|---|---|
| K1 Canvas 2D 16:9 bawaan | 01, 02, 03, 04, 05, 07 | 6 | canvas 1280×720, konteks 2D |
| K2 Canvas 2D vertikal | 22–45, 58–62 | 29 | canvas 720×1280, konteks 2D; di harness hidup lewat mode panggung |
| K3 three.js WebGL vertikal | 08–21 | 14 | `STYLE.three: true`, WebGL di atas canvas 720×1280 |
| K4 Komposit media / footage | 06 (16:9) + 46–57 (vertikal) | 13 | adegan mengomposit A-roll / footage (`footage: true`); 06 satu-satunya 16:9 |

Total 6 + 29 + 14 + 13 = 62. (Registri mengelompokkan 01–07 sebagai
SIAP RENDER, 08–21 BERAT-3D, 22–62 PERLU PORTING; peta ini memisahkan
06 dan 46–57 keluar dari kelompok aspeknya karena kontrak medianya
berbeda.)

## Hasil per keluarga

Waktu adalah waktu dinding pada mesin yang diam (render dijalankan
berurutan, tidak paralel). SSIM dihitung pada frame sampel melawan hasil
harness untuk potongan yang sama.

### K1 — Canvas 2D 16:9 · wakil: 05 Data Story (gaya pilot) — **LULUS**

- Potongan uji: [0, 20,8) = 624 frame, 1280×720, 30 fps (durasi asli
  gaya 21 dtk).
- Porting: blok kabel baku ±23 baris, nol perubahan kontrak lain. Satu
  perbaikan perkakas satu kali di pembangun: berkas font vendor untuk
  keluarga yang dilayani URL kit Google Fonts bernama harfiah
  `font?kit=...&skey=...` di disk; server berkas statis memotong query
  sehingga font itu 404 di HyperFrames (check gagal: 20 error runtime).
  Obatnya ganti nama aman per blok di `fonts.css` — sesudah itu check
  lulus. Ini akan menimpa gaya mana pun yang fontnya memakai berkas kit
  (di uji ini: Archivo dan Instrument Serif milik gaya 05).
- Waktu: **HF 54,2 dtk (run 1) / 56,2 dtk (run 2)** vs **harness
  78,2 dtk** → HF ±1,44× lebih cepat.
- Verifikasi: ffprobe persis 624 frame / 1280×720 / 30 fps / 20,800 dtk
  di kedua mesin dan kedua run. **Determinisme HF run-ke-run:
  624/624 frame identik (framemd5).**
- SSIM vs harness: frame 100 = 0,8977 · 300 = 0,9401 · 600 = 0,9170.
  Lebih rendah dari gaya 02 (0,96–0,98) dan sudah diperiksa sebabnya:
  bukan geser waktu (SSIM HF f100 vs harness f99 dan f101 sama-sama
  0,8976) dan bukan elemen hilang — pasangan frame berdampingan
  menunjukkan komposisi, angka counter, dan teks yang sama persis.
  Penyebabnya rasterisasi gradien radial besar + glow teks
  (shadowBlur) yang memenuhi seluruh bingkai gaya ini, berbeda halus
  antar build Chromium. Secara visual pada frame diam tidak
  terbedakan.
- Berkas bukti: `~/workspace/user/files/bukti-hf-gaya05.mp4`.

### K4 — Komposit media · wakil: 06 Warm Canvas (16:9) — **LULUS BERSYARAT**

- Wakil ini dipilih karena ia satu-satunya gaya 16:9 bawaan dengan
  kontrak berbeda: adegannya mengomposit A-roll (elemen `<video>`) dan
  `window.seek`-nya menjadi asinkron bila A-roll dimuat. Tanpa A-roll
  (keadaan yang dirender harness selama ini, dan keadaan uji ini) ia
  menggambar kepala pengganti prosedural dan seek kembali sinkron.
- Potongan uji: [0, 20,8) = 624 frame, 1280×720.
- Porting: blok kabel baku ±23 baris, **nol** kabel tambahan; jalur
  asinkron tidak terpanggil tanpa A-roll, persis seperti di harness.
- Waktu: **HF 48,9 dtk** vs **harness 36,7 dtk** → HF ±1,33× **lebih
  lambat**. Satu-satunya keluarga di mana harness menang; adegan 06
  membangun lapisan-lapisan canvas besar per frame dan jalur tangkap
  screenshot HyperFrames membayar lebih mahal di sini.
- Verifikasi: ffprobe persis 624 frame / 1280×720 / 20,800 dtk.
  SSIM vs harness: 0,9922 / 0,9793 / 0,9865 — tertinggi dari semua uji
  hari ini.
- Syaratnya: komposit dengan **berkas footage sungguhan belum diuji**
  di kedua mesin (harness pun tidak pernah merender gaya footage
  dengan footage asli; kontrak `__renderFrame` untuk itu ada di pola
  acuan ai-video-editor, bukan di render.py produksi). Di HyperFrames
  jalur itu secara alami adalah klip `<video>` pada trek — model
  rumahnya sendiri — tetapi berarti pola porting berbeda (video sebagai
  klip trek, bukan di dalam adegan) dan determinisme seek asinkronnya
  belum terbukti. Untuk 12 gaya vertikal footage (46–57) vonis yang
  sama berlaku.
- Berkas bukti: `~/workspace/user/files/bukti-hf-media.mp4`.

### K3 — three.js WebGL · wakil: 15 Glass Icons — **LULUS**

- Potongan uji lebih pendek sesuai rencana: [0, 8) = 240 frame pada
  aspek bawaan 720×1280 (mengisolasi mesin WebGL; pentas panggung
  diuji terpisah oleh K2).
- Porting: blok kabel baku ±23 baris + **1 baris** `<script
  src="three.min.js">` (berkas vendor harness r128 yang sama, dilokalkan
  menggantikan tag CDN cdnjs di berkas asli).
- Waktu: **HF 70,5 dtk** vs **harness 90,9 dtk** → HF ±1,29× lebih
  cepat, keduanya di SwiftShader tanpa GPU.
- Verifikasi: ffprobe persis 240 frame / 720×1280 / 30 fps / 8,000 dtk.
  SSIM vs harness: 0,9803 / 0,9753 / 0,9761. Pemeriksaan visual frame
  120 berdampingan: ikon kaca fisik (material MeshPhysicalMaterial,
  bayangan, transparansi) tampil utuh dan sama di kedua mesin — WebGL
  berjalan di Chromium HyperFrames, tidak ada lapisan yang hilang.
- Berkas bukti: `~/workspace/user/files/bukti-hf-3d.mp4`.

### K2 — Canvas 2D vertikal · wakil: 28 Timeline Rail dipentaskan ke
1920×1080 — **LULUS**

- Padanan mode panggung harness: komposisi HyperFrames 1920×1080,
  canvas 720×1280 diskalakan CSS ke tinggi 1080 (lebar 607,5 px),
  dipusatkan, latar root = warna halaman gaya `#0f2a24`. Pembanding
  harness: `--mode panggung --warna-panggung '#0f2a24' --skala 1,5`
  (keluaran 1920×1080 yang sama).
- Potongan uji: [0, 14) = seluruh durasi gaya, 420 frame.
- Porting: blok kabel baku ±23 baris + pembungkus panggung di cangkang
  (±8 baris div/CSS). Perbedaan kontrak yang dipaksakan: harness
  menskala dengan ffmpeg (lanczos) sesudah tangkap bitmap; HyperFrames
  menskala pada tata letak CSS sebelum tangkap layar — jalur
  resampling berbeda, tercermin di SSIM (di bawah).
- Waktu: **HF 53,6 dtk** vs **harness 60,5 dtk** → HF ±1,13× lebih
  cepat.
- Verifikasi: ffprobe persis 420 frame / 1920×1080 / 30 fps /
  14,000 dtk di kedua mesin. SSIM vs harness: 0,9853 / 0,9785 /
  0,9777 — pentasnya bersih, tidak ada jalan pintas yang gagal.
- Catatan gesekan: `hyperframes check` untuk komposisi ini **gagal
  lint** dengan error `missing_three_script` — positif palsu: lint
  memindai teks `THREE.` dari boilerplate bersama pustaka (kit
  `makeGL` yang memang ada di semua berkas gaya), padahal gaya 28
  `three: false`, tidak memuat three.js di berkas aslinya, dan tidak
  pernah memanggilnya. Runtime check-nya sendiri lulus dan render
  non-strict berjalan normal. Konsekuensi adopsi: 41 gaya vertikal
  yang membawa boilerplate sama akan menabrak lint ini; alur produksi
  harus memakai render non-strict atau menerima lint itu sebagai
  derau yang terdokumentasi.
- Berkas bukti: `~/workspace/user/files/bukti-hf-vertikal.mp4`.

## Uji irisan chunk (kelangsungan arsitektur potong–sambung) — **LULUS**

Mekanisme irisan **ada secara bawaan**: `hyperframes render --start
<detik> --end <detik>` ("The clip starts at 0 and carries the audio of
that part"). Tidak perlu komposisi per chunk dan tidak perlu offset
waktu di kabel.

- Bahan: porting gaya 02 panjang diperluas ke komposisi timeline penuh
  62,4 dtk (`proyek-penuh/`, kabel dan audio sama, audio = skor penuh
  62,4 dtk). Irisan kedua dirender dengan `--start 20.8 --end 41.6`:
  hasil 624 frame / 1280×720 / 20,800 dtk, waktu dinding 118,6 dtk.
- Bukti offset benar: frame 76 irisan (= global 700) vs frame 700
  acuan harness SSIM 0,9625; frame 0 irisan (= global 624) vs acuan
  624 SSIM 0,9744 — isi adegan berada pada saat global yang benar.
  Audio juga terbawa benar: RMS 2 detik pertama irisan −31,58 dB vs
  jendela global yang sama di acuan −31,73 dB.
- Sambung: `gabung.py` atas irisan 1 (hasil HyperFrames kemarin) +
  irisan 2 → **1.248 frame, 41,621 dtk**, verifikasi bawaan gabung.py
  COCOK pada frame dan durasi.
- Keadaan sambungan: SSIM langkah internal hasil gabung f623→f624 =
  0,97362 vs langkah internal acuan harness f623→f624 = 0,97417 —
  besar langkah di sambungan sama dengan langkah antar-frame biasa,
  tidak ada lompatan tambahan. framemd5 frame 618–630 hasil gabung
  tidak ada yang bit-identik dengan acuan (memang tidak pernah,
  lintas mesin; pola yang sama dengan uji kemarin). Satu-satunya
  kesenyapan audio yang terdeteksi silencedetect ada di t=0
  (0,18 dtk, bagian dari skor asli), tidak ada di sambungan 20,8 dtk;
  RMS 0,5-dtk menyambung mulus melintasi sambungan.
- Biaya yang jujur: merender irisan lewat --start membayar
  kompilasi/setup komposisi penuh setiap irisan, dan pada run ini
  fase encode HyperFrames tidak tumpang-tindih dengan tangkap
  (total internal 113 dtk vs 90 dtk run chunk kemarin) — waktu
  irisan tidak lebih murah daripada merender potongan mandiri.

## Putusan keseluruhan

**Harness bisa dipensiunkan sebagai mesin render — untuk keenam
puluh dua gaya.** Setiap keluarga teknis yang benar-benar ada di
pustaka mempunyai wakil yang lulus di HyperFrames dengan kode adegan
utuh: K1 (02, 05), K2 (28), K3 (15), K4 (06, bersyarat di jalur
footage asli yang memang tidak pernah dipakai jalur render mana pun
saat ini). Arsitektur potong–sambung format panjang selamat lewat
`--start/--end` bawaan + gabung.py yang sama.

Yang **tidak** ikut pensiun, dan memang bukan mesin render:

1. **Pra-render audio** — satu skrip kecil Playwright yang memanggil
   `SFX.render` halaman asli untuk menghasilkan `audio.wav` per gaya
   (pola `gen_audio2.py`). HyperFrames tidak merender skor Web Audio
   offline; langkah ini permanen selama gaya membawa skor prosedural.
2. **gabung.py** — tetap menjadi penyambung + verifikator chunk.

Catatan kecepatan yang jujur: keunggulan HyperFrames tidak seragam —
1,44× (05), 1,29× (3D), 1,13× (vertikal), 2× (02 kemarin), tetapi
**0,75× pada gaya 06** (harness lebih cepat). Rata-rata keluarga
menang tipis sampai sedang, bukan sapuan bersih. Biaya migrasi riil:
porting ±23 baris kabel × 62 gaya (terotomatisasi oleh satu pembangun,
sudah terbukti polanya), perbaikan nama berkas font kit, dan lint
positif-palsu `missing_three_script` pada gaya-gaya boilerplate.

Berkas bukti:
`~/workspace/user/files/bukti-hf-gaya05.mp4` ·
`~/workspace/user/files/bukti-hf-media.mp4` ·
`~/workspace/user/files/bukti-hf-3d.mp4` ·
`~/workspace/user/files/bukti-hf-vertikal.mp4` ·
hasil sambung irisan di `gabung-hf.mp4` (folder ini).
