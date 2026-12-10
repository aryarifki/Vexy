# LAPORAN RENDER SEMENTARA — Video Uji Utuh Vexy Fase 2

Tanggal: 10 Desember 2026 malam (perintah Adryan 20:43 WIB).
Berkas hasil: `~/workspace/user/files/video-uji-utuh-vexy-sementara.mp4`
(46.058.021 byte, SHA-256 `dd0574b022613efcd25d34ba6772bff7f3811b73bf1ccc3e185e17a80f31895c`).

**GARIS KERAS — render ini TIDAK menutup Fase 2.** Segmen VO 6, 7, 9 memakai
take sementara terbaik yang sudah ada (bukan take lulus gerbang). Roadmap tidak
disentuh, tidak ada yang dilabeli selesai, tidak ada push, tidak ada generasi VO
baru, tidak ada panggilan API Gemini. Tujuan malam ini satu: membuktikan pipa
render utuh (rakit → komposisi → render per bab → gabung → QC) bekerja pada
video kelas format panjang sesungguhnya, supaya Jumat tinggal urusan suara.

## 1. Take sementara terpilih (tanpa generasi baru)

Dipilih dari take yang sudah ada di `kerja-vo/` berdasarkan skor saring yang
sudah tercatat, lalu diverifikasi fidelitas dua lapis secara lokal
(whisper-medium, nol kuota) sebelum dirakit.

| Segmen | Take | SPS | Drift | Penutup | Cacat gerbang yang diketahui |
|---|---|---|---|---|---|
| 6 | b12 t3 | 5,375 | +4,7% lulus | 5,208 SPS | **GAGAL lantai penutup absolut** (< 5,30). Jendela sambung [5,364–6,297] lulus. Fidelitas 4/4 standar bacaan produksi. |
| 7 | b5 t3 | 5,565 | **+11,5% GAGAL** | 6,349 lulus | **GAGAL drift** (minimum dari 20+ take). Fidelitas gabungan 4/4. Sambung ke tetangga sementara lulus (+3,5% dari seg6, +5,0% ke seg8). |
| 9 | b2 t1 | 5,938 | +8,8% lulus | 5,307 absolut lulus tipis | **GAGAL penutup relatif** (−10,6% dari rerata take). Jendela sambung [5,407–6,164] lulus. Fidelitas 4/4; "81 hari" terkonfirmasi medium (base salah dengar 80). |

Take AI Studio segmen 6 (`seg6-aistudio-t1.wav`) dipertimbangkan dan **ditolak**
sebagai take sementara: drift +17,2%, SPS 5,152 di luar jendela sambung, meski
fidelitasnya bersih 4/4. Sembilan segmen lain memakai pemenang terkunci dari
`rakit_vo.py` (1:(1,3), 2:(6,2), 3:(2,1), 4:(1,1), 5:(1,2), 8:(1,1), 10:(1,3),
11:(1,4), 12:(1,3)).

Varian skrip dibuat agar artefak sementara tidak menyamar jadi final; berkas
asli utuh: `kerja-vo/rakit_vo_sementara.py` → `narasi-uji-sementara.wav` +
`peta-waktu-sementara.json` (segmen 6/7/9 berflag `"sementara": true`),
`kerja-vo/campur_audio_sementara.py`, `bangun_uji_sementara.py` →
`komposisi-uji-sementara/`.

## 2. Rakit dan komposisi

- Narasi 12 segmen: **332,41 dtk** (5 mnt 32 dtk, dalam kelas 5–8 menit),
  196 frasa. Jeda batas segmen 0,50 dtk, batas bab 0,85 dtk.
- Peta waktu segmen: 1: 0,00–22,94 · 2: 23,44–50,06 · 3: 50,56–73,66 ·
  4: 74,51–99,03 · 5: 99,53–124,65 · 6: 125,15–150,53 · 7: 151,38–176,08 ·
  8: 176,58–204,20 · 9: 204,70–236,78 · 10: 237,63–267,17 ·
  11: 267,67–302,73 · 12: 303,23–332,41.
- Musik latar `musik-latar.wav` gain 0,10, fade 2 dtk, 48 kHz stereo.
- Komposisi gaya 05 natif 1920×1080, `index.html` 51.894 byte,
  `audio.wav` 63.822.766 byte, `data-duration="332.41"`.

## 3. Render per bab

`render.py` pipa hf hanya merender komposisi gaya bernomor di
`studio/hf/komposisi/`; komposisi uji ada di `bukti-uji-utuh/`, jadi CLI
HyperFrames dipanggil langsung ke komposisi uji dengan lingkungan produksi yang
sama (`HYPERFRAMES_CACHE_DIR=/root/.cache/hf-uji`,
`TMPDIR=~/workspace/vexy/studio/hf/tmp`, `--fps 30 --crf 18 --start/--end`).
Batas irisan sejajar frame, dipilih di tengah jeda bab.

| Bab | Rentang (dtk) | Frame | Durasi | Waktu render | Ukuran |
|---|---|---|---|---|---|
| 1 | [0 – 74,5) | 2.235 | 74,500 dtk | 5 mnt 45,8 dtk | 9,6 MB |
| 2 | [74,5 – 151,367) | 2.306 | 76,867 dtk | 6 mnt 4,6 dtk | 10,1 MB |
| 3 | [151,367 – 237,633) | 2.588 | 86,267 dtk | 6 mnt 41,7 dtk → **ulang 7 mnt 40,5 dtk** | 11,7 MB |
| 4 | [237,633 – 332,41) | 2.843 | 94,767 dtk | 8 mnt 18,8 dtk → **ulang 8 mnt 26,7 dtk** | 12,6 MB |

Laju render ±4,6–5,3 dtk render per detik video pada 1080p natif. Catatan
biaya: tahap audio HyperFrames memproses seluruh `audio.wav` 332 dtk pada
setiap irisan (±42 dtk overhead per irisan) — overhead tetap yang layak dicatat
di tabel biaya.

### Cacat ditemukan dan diperbaiki di tengah jalan: counter "NaN"

QC frame menemukan jangkar counter menampilkan **"NaN"** di segmen 8
(seharusnya 20.000) dan segmen 11 (seharusnya 9.192.631.770). Akar masalah di
`adegan-uji.js`: `anchorCounter` membaca `ph.dur` yang tidak pernah diisi
`bangun_uji.py`, sehingga `Math.min(3.2, undefined*0.8)` = NaN. Perbaikan satu
baris di berkas asli (durasi diturunkan dari `ph.until - ph.t0`, default 6),
komposisi dibangun ulang, **Bab 3 dan Bab 4 dirender ulang** (Bab 1–2 tidak
punya jangkar counter). Sesudah perbaikan kedua counter tampil benar dengan
pemisah ribuan Indonesia dan beranimasi naik (terverifikasi frame t=186–198,2
dan t=286–294). Perbaikan ini ikut terbawa ke render final Jumat karena
dilakukan di `adegan-uji.js` asli, bukan di salinan sementara.

## 4. Gabungan dan sambungan

`gabung.py` (video stream-copy, audio selalu re-encode AAC 192k):

- Total chunk: **9.972 frame, 332,400 dtk**. Hasil gabung: **9.972 frame
  (persis), 332,439 dtk** (selisih +0,039 dtk, dalam toleransi ±0,1 dtk).
- ffprobe hasil: H.264 1920×1080 30 fps + AAC 48 kHz stereo.

### Offset audio–video di sambungan (G4, toleransi desain 40 ms)

Dua metode, dilaporkan dua-duanya apa adanya:

1. **Korelasi silang vs `audio.wav` sumber** (presisi sampel): offset tunak
   **+21,33 ms di seluruh video** (tepat 1.024 sampel @48 kHz = satu frame
   priming AAC dari re-encode akhir; audio tertinggal dari video sebesar itu
   secara seragam). Di 0,5 dtk pertama sesudah tiap sambungan bab, bacaan
   korelasi membengkak karena smear priming chunk: sambungan 74,5 dtk →
   +38,67 ms; 151,367 dtk → +40,00 ms; 237,633 dtk → +26,67 ms. Pada j+0,75
   dtk ketiganya kembali tepat +21,33 ms. **Tidak ada langkah offset dan tidak
   ada drift kumulatif di sambungan**; bacaan terburuk +40,00 ms tidak melewati
   toleransi (gagal hanya bila > 40 ms). Geseran priming +21,33 ms sistematis
   dan bisa dihilangkan di produksi final (potong 1.024 sampel / encode sadar
   edit-list).
2. **Metode dokumen QC §4 (ASR bertimestamp kata vs peta waktu)**: kata
   pertama seg4 −160 ms, seg7 −300 ms, seg10 +20 ms. Angka ini didominasi
   derau timestamp whisper-base (±100–300 ms, cenderung awal sesudah jeda),
   bukan offset pipa yang sebenarnya (+21,33 ms terukur korelasi). **Temuan
   dokumen:** metode G4 sebagaimana tertulis tidak mampu menyelesaikan
   toleransi 40 ms; usul revisi QC-FORMAT-PANJANG.md: korelasi silang vs
   sumber sebagai metode utama, ASR sebagai sanity check.

### Keheningan dan klik di sambungan (G5)

RMS jendela 20 ms terendah di ±0,5 dtk sambungan: −41,4 / −54,0 / −39,9 dBFS
(itu jeda bab 0,85 dtk yang memang dirancang, terisi bed musik — bukan
keheningan tak disengaja). Tidak ada bukti klik: puncak final per kanal
0,907 / 0,943, nol sampel > 0,99. Catatan headroom: take narasi berpuncak
0,9995 (≈0 dBFS); sesudah campur musik, `audio.wav` menyentuh langit-langit
persis 1,0000 pada 101 sampel (terjepit int16, tidak terdengar), tetapi
produksi final sebaiknya memberi headroom kecil (mis. narasi −1 dB) di
`campur_audio`.

### Level musik (G14)

RMS jeda bab (musik saja) −36,8 dBFS vs RMS narasi seg1 −14,9 dBFS: musik
**21,9 dB di bawah narasi**. Ducking dinamis tidak dipakai (gain tetap 0,10);
penilaian dengar per bab tetap jatah manusia.

## 5. Tabel QC G1–G16 (jujur, dengan tanda sementara)

| Gerbang | Putusan malam ini | Bukti / catatan |
|---|---|---|
| G1 Sapu teks Tingkat A (≤0,25 dtk) | **GAGAL di adegan transisi kartu** | 10 dtk pertama, 3 transisi bab + kartu, 10 dtk terakhir disapu 4 fps (122 frame, lembar `render-sementara/frame-qc/lembar-g1*.jpg`). Setiap kartu bab/judul crossfade di atas adegan segmen: selama fade-in/out ±0,5 dtk judul kartu bertindih glif jangkar (mis. "1642" di atas "Bandul Mengubah Segalanya", "GARIS BUJUR" di atas judul kartu, judul utama di atas label "1 JAM" t≈2,25). Di luar transisi bersih. Bonus temuan: hitung-naik tahun jangkar berjalan di balik kartu 2,4 dtk sehingga penonton melewatkan sebagian besar animasinya. Perlu keputusan desain sebelum final (tunda jangkar sampai kartu selesai, atau kartu buram penuh sampai fade cepat). **Konsekuensi: bila diperbaiki, Jumat render ulang keempat bab, bukan hanya Bab 2+3.** |
| G2 Sapu teks Tingkat B (1 fps) | **LULUS** (sesudah perbaikan NaN) | 332 frame 1 fps ditinjau per lembar (`lembar-g2-1..7.jpg`): nol NaN, nol frame kosong/rusak, semua jangkar benar (1300, 15 MENIT/HARI, 1386, 1656, 15 MENIT vs 15 DETIK, 60×, 1675, GARIS BUJUR, RATUSAN KM, 1714, 20.000, 1759, 81 HARI vs 5,2 DETIK, 1868, 1967, 9.192.631.770, 1969, 5 DETIK/BULAN, DELAPAN ABAD). Catatan: frasa layar segmen 6/8/9/10/11/12 menampilkan angka dieja kata ("tahun seribu enam ratus tujuh puluh lima", "jam ha empat") karena teks frasa diambil dari berkas teks TTS, bukan naskah. Untuk final, teks peta waktu harus dari `naskah-uji.md` (angka digit). |
| G3 Paham bisu per bab | **MENUNGGU** | Tidak ada peninjau naif; pekerja sudah membaca naskah. Stills tersedia di lembar frame. |
| G4 Offset A/V ≤ 40 ms per sambungan | **LULUS** (korelasi); metode dokumen terbukti terlalu kasar | Tunak +21,33 ms; terburuk sesaat sesudah sambungan +40,00 ms (tidak > 40). ASR: −160/−300/+20 ms = derau metode. Lihat §4. |
| G5 Sambungan bersih | **LULUS** | Tanpa klik; jeda bab terisi musik. Lihat §4. |
| G6 Kesinambungan antar-chunk | **LULUS** | Frame batas ketiga sambungan (`lembar-g6-batas.jpg`) kontinu: frame pudar gelap yang sama di kedua sisi, tanpa lompatan/kedip/duplikasi. Palet/font satu komposisi yang sama. |
| G7 Durasi kelas 5–8 menit | **LULUS** | 332,439 dtk. |
| G8 Frame gabung = jumlah chunk | **LULUS** | 9.972 = 9.972 persis, verifikasi bawaan gabung.py. |
| G9 Audio AAC re-encode | **LULUS** | ffprobe AAC 48 kHz; gabung.py selalu re-encode 192k. |
| G10 Sidik jari struktur | **TERCATAT** | Sidik jari di `naskah-uji.md`; video uji pertama, jadi pembanding awal. |
| G11 Anti-slide | **LULUS dengan catatan** | freezedetect (−60 dB, ≥2 dtk): 2 tahan mapan — 229,79–231,92 (2,13 dtk, compare seg9 mapan) dan 270,12–272,62 (2,50 dtk, tahun seg11 mapan). Bukan slide show; jangkar tahun memang bertahan sepanjang segmen by design. Tahan ketiga (197 dtk) hilang sesudah perbaikan counter. |
| G12 Kemasan jujur | **LULUS** | Angka kartu/jangkar cocok naskah bab (dicek tekstual + frame G2). Klaim kartu ⊆ isi bab. |
| G13 VO lulus prosedur | **SEMENTARA** | 9/12 segmen lulus terkunci; segmen 6 gagal lantai penutup, 7 gagal drift, 9 gagal penutup relatif (tabel §1). SPS penutup video (seg12) 6,32 tercatat. Timbre manusia: **MENUNGGU** telinga Adryan. |
| G14 Level musik | **LULUS ukur, MENUNGGU dengar** | 21,9 dB di bawah narasi; gain tetap, tanpa ducking. |
| G15 Parameter master | **LULUS** | 1920×1080, 30 fps, H.264 + AAC (ffprobe berkas akhir utuh — pertama kali terbukti di tingkat video penuh, bukan chunk). |
| G16 Remotion/Kaggle | **TIDAK BERLAKU** | Produksi lokal murni HyperFrames; cabang Kaggle sudah ditutup negatif final. |

## 6. Yang terbukti malam ini

1. Pipa utuh bekerja pada skala sesungguhnya: rakit 12 segmen + peta waktu →
   campur musik → komposisi gaya 05 1080p natif → render 4 irisan bab sejajar
   frame → gabung persis frame → QC terukur. Total render pertama ±26,8 menit
   untuk video 5,5 menit.
2. Sambungan antar-bab bersih secara frame (G6/G8), audio (G5), dan offset
   (G4 korelasi) — tidak ada drift kumulatif antar-chunk.
3. Dua cacat komposisi tertangkap sebelum final: counter NaN (sudah
   diperbaiki di sumber + render ulang Bab 3–4) dan crossfade kartu
   bertindih glif (belum diperbaiki, perlu keputusan desain).
4. Metode G4 di dokumen QC terbukti tidak cukup presisi untuk toleransinya
   sendiri; data korelasi malam ini bahan revisinya.

## 7. Sisa persis untuk penutupan final Jumat

1. **VO segmen 7, 6, 9** sesudah reset kuota (hampir pasti Jumat 11 Desember
   ±15:00 WIB): eksperimen kalimat prima segmen 7 (`gen_prime7.py` /
   `potong_prime7.py`) digenerasi **pertama** saat jendela buka, lalu segmen
   6 dan 9. Gerbang tidak berubah. (Jalur AI Studio sah sebagai cadangan
   sesuai keputusan 21:20 WIB; gerbang sama.)
2. Rakit ulang WAV + peta waktu final dengan take lulus; teks frasa peta waktu
   dari `naskah-uji.md`, bukan teks TTS (perbaiki angka dieja di layar).
3. Keputusan desain kartu bab (G1) lalu terapkan; konsekuensinya render ulang
   **keempat bab** bila kartu diperbaiki (Bab 1 ikut), atau Bab 2+3 saja bila
   crossfade diterima apa adanya secara eksplisit.
4. Headroom audio kecil di campur (narasi −1 dB) dan, bila mau, hilangkan
   geseran priming +21,33 ms.
5. QC akhir G1–G16 penuh pada berkas final, termasuk G3 paham bisu dan
   pendengaran timbre (G13) oleh Adryan.
6. Tabel biaya ARSITEKTUR-RENDER §6 dilengkapi angka malam ini (laju render
   1080p natif, overhead audio per irisan ±42 dtk); putusan penutup di
   PROSEDUR-VO; revisi metode G4 di QC-FORMAT-PANJANG §4.
7. Roadmap ditulis SELESAI polos hanya sesudah 1–6 beres; push; serahkan
   `video-uji-utuh-vexy.mp4` (tanpa label sementara); segarkan
   `bukti/bukti-uji-utuh/` di repo.

Fase 2 **belum selesai**. Berkas malam ini bukti render, bukan penutupan.

## 7. Perbaikan transisi kartu G1 (keputusan Adryan 2026-12-10 22:11 WIB: perbaiki)

Cacat G1 di §5 (setiap kartu bab/judul crossfade menindih glif jangkar ±0,5 dtk, hitung-naik tahun berjalan di balik kartu) diperbaiki di sumber komposisi uji `adegan-uji.js` pada malam yang sama, dengan desain potong bersih:

- Kartu **opak penuh** selama seluruh jendelanya dan masuk/keluar dengan **potong keras**; yang memudar hanya teks kartu (masuk 0,5 dtk, keluar 0,4 dtk) di atas latar opak itu.
- Selama kartu aktif, segmen di bawahnya **tidak digambar sama sekali** (`explainer` memilih kartu atau segmen, tidak pernah keduanya), sehingga tidak ada satu frame pun yang memuat glif kartu dan glif segmen bersamaan.
- Animasi jangkar yang dijadwalkan mulai di dalam jendela kartu **ditunda sampai kartu selesai + 0,15 dtk** (`drawSeg`), jadi hitung-naik tahun/counter tidak lagi berjalan di balik kartu dan penonton melihat animasinya utuh sesudah kartu.

Verifikasi malam ini berupa render irisan pendek dari komposisi sementara yang dibangun ulang pada dua jendela kartu yang mewakili keempatnya (jalur kode yang sama untuk kartu Bab 3 dan Bab 4): kartu judul [0–5,5) dtk dan kartu Bab 2 [73,8–79,5) dtk, berkas di `render-sementara/verifikasi-kartu/` (`kartu-judul.mp4`, `kartu-bab2.mp4`, lembar frame 4 fps `lembar-judul.jpg` dan `lembar-bab2.jpg`). Tinjauan visual frame: teks kartu memudar masuk/keluar di atas latar opak tanpa glif segmen di bawahnya, potong keras ke segmen, dan hitung-naik tahun Bab 2 (1621→1656) berjalan utuh sesudah kartu selesai, bukan lagi di baliknya. Nol frame bertindih glif pada kedua irisan. Ini verifikasi perbaikan, bukan render ulang empat bab. **Konsekuensi Jumat yang mengikat: sesudah VO final segmen 6/7/9 terkunci, render ulang KEEMPAT bab** (Bab 1 ikut karena kartu judulnya berubah), bukan hanya Bab 2+3. Asumsi render sebagian gugur oleh keputusan perbaikan ini.
