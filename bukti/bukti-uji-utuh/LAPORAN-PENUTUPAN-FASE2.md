# Laporan Penutupan Fase 2 — Video Uji Utuh Vexy

Tanggal: 10 Desember 2026 malam. Atas pertanyaan Adryan 22:48 WIB apakah
proyek Vexy masih perlu menunggu Jumat sesudah aturan VO diperbarui:
jawabannya tidak, VO 12/12 sudah terkunci malam ini, dan penutupan
dikerjakan malam ini juga.

Berkas final: `~/workspace/user/files/video-uji-utuh-vexy.mp4`
(44.727.715 byte, SHA-256
`08ea7495108a68249449a1673fbb7d605737f39e9a3acd56a2a694a55b88859a`),
tanpa label sementara. Video uji pipa, bukan pilot, tidak diterbitkan.

## 1. Rakit final

- VO 12 segmen terkunci: 9 pemenang lama + segmen 6, 7, 9 take pertama
  AI Studio yang disetujui telinga Adryan 22:38 WIB (aturan tanpa audit
  VO, amendemen 22:40 WIB).
- Narasi rakitan **335,61 dtk** (5 mnt 36 dtk, kelas 5–8 menit), jeda
  segmen 0,50 dtk, jeda bab 0,85 dtk. Peta segmen: 1: 0,00–22,94 ·
  2: 23,44–50,06 · 3: 50,56–73,66 · 4: 74,51–99,03 · 5: 99,53–124,65 ·
  6: 125,15–149,89 · 7: 150,74–175,54 · 8: 176,04–203,66 ·
  9: 204,16–239,98 · 10: 240,83–270,37 · 11: 270,87–305,93 ·
  12: 306,43–335,61.
- Teks frasa layar dari `naskah-uji.md` (angka digit: 1675, H4, 81 hari,
  5,2 detik), bukan berkas TTS. 183 frasa.
- Musik latar gain 0,10, narasi −1 dB headroom, 48 kHz stereo.
  Puncak akhir −1,0 dB (volumedetect).

## 2. Render empat bab dan gabungan

Irisan sejajar frame di tengah jeda bab, HyperFrames 1920×1080 30 fps
CRF 18:

| Bab | Rentang (dtk) | Frame | Waktu render |
|---|---|---|---|
| 1 | [0 – 74,1) | 2.223 | 15 mnt 15,4 dtk (CPU berbagi dua produksi Wealthnest) |
| 2 | [74,1 – 150,3) | 2.286 | 5 mnt 59,6 dtk |
| 3 | [150,3 – 240,4) | 2.703 | 6 mnt 57,7 dtk |
| 4 | [240,4 – 335,61) | 2.856 | 7 mnt 14,4 dtk |

Total render 2.127 dtk; laju bersih Bab 2–4: 4,6–4,7 dtk render per
detik video. Gabung `gabung.py`: **10.068 frame = 10.068 persis**,
durasi hasil 335,632 dtk vs jumlah chunk 335,600 dtk (+0,032 dtk, dalam
toleransi ±0,1). ffprobe: H.264 1920×1080 30 fps + AAC 48 kHz stereo.

## 3. QC G1–G16

| Gerbang | Putusan | Bukti |
|---|---|---|
| G1 Sapu teks Tingkat A | **LULUS** | Lembar 4 fps awal, tiga transisi bab, akhir (`render-final/frame-qc/lembar-g1-*.jpg`) ditinjau visual: kartu opak penuh potong keras, nol glif tertindih, hitung-naik berjalan sesudah kartu. Cacat crossfade render sementara tertutup. |
| G2 Sapu teks Tingkat B | **LULUS** | 336 frame 1 fps, 6 lembar ditinjau: nol NaN, nol frame rusak, semua jangkar benar (1300, 1386, 1656, 1675, GARIS BUJUR, 1714, 20.000, 1759, 81 HARI vs 5,2 DETIK, 1868, 1967, 9.192.631.770, 1969, 5 DETIK/BULAN, DELAPAN ABAD), teks frasa angka digit dari naskah. |
| G3 Paham bisu per bab | **MENUNGGU vonis Adryan** | Peninjau naif adalah penilaian pemilik; stills tersedia. Bukan kegagalan. |
| G4 Offset A/V ≤40 ms | **LULUS** (korelasi) | Offset tunak **+21,33 ms** di delapan titik ukur sepanjang video termasuk kedua sisi ketiga sambungan; tanpa langkah/drift kumulatif. Satu bacaan mentah di sambungan 150,3 dtk (+2.383 ms) adalah artefak templat di jeda bab hening; pengukuran jendela narasi di 145 dan 155 dtk sama-sama +21,33 ms. Metode korelasi kini metode utama dokumen QC. |
| G5 Sambungan bersih | **LULUS** | RMS jendela terendah ±0,5 dtk sambungan −39,9/−38,8/−73,9 dBFS (jeda bab berbed musik), tanpa klik; puncak akhir −1,0 dB. |
| G6 Kesinambungan antar-chunk | **LULUS** | Frame batas ketiga sambungan kontinu (`lembar-g6-batas.jpg`), satu komposisi yang sama. |
| G7 Durasi kelas 5–8 menit | **LULUS** | 335,632 dtk. |
| G8 Frame gabung = jumlah chunk | **LULUS** | 10.068 = 10.068 persis. |
| G9 Audio AAC re-encode | **LULUS** | ffprobe AAC 48 kHz; gabung.py selalu re-encode. |
| G10 Sidik jari struktur | **TERCATAT** | Di `naskah-uji.md`; pembanding awal. |
| G11 Anti-slide | **LULUS dengan catatan** | freezedetect 3 tahan mapan 2,27/2,50/2,53 dtk (compare seg9, tahun seg11, DELAPAN ABAD seg12) — jangkar bertahan by design, bukan slide show. |
| G12 Kemasan jujur | **LULUS** | Angka kartu/jangkar cocok naskah bab. |
| G13 VO terkunci | **LULUS menurut aturan berlaku** | 12/12 terkunci; segmen 6/7/9 vonis telinga Adryan (tanpa audit). SPS penutup video 6,32 tercatat. Timbre keseluruhan menunggu dengar Adryan atas berkas final. |
| G14 Level musik | **LULUS ukur** | Musik 20,3 dB di bawah narasi (RMS jeda bab −37,7 dBFS vs narasi −17,4 dBFS). |
| G15 Parameter master | **LULUS** | 1920×1080, 30 fps, H.264 + AAC pada berkas akhir utuh. |
| G16 Remotion/Kaggle | **TIDAK BERLAKU** | Produksi lokal murni HyperFrames. |

## 4. Dokumen yang ditutup malam ini

- Tabel biaya ARSITEKTUR-RENDER §6: laju gaya 05 1080p natif 4,6–4,7
  dtk/dtk, total render video uji 2.127 dtk, overhead audio per irisan
  ±42 dtk, QC penuh tercatat.
- Putusan konstanta penutup 5,30 di PROSEDUR-VO §14: tidak lagi gerbang
  (amendemen tanpa audit), catatan kalibrasi historis; data penutup
  video 6,32 dan penutup segmen 9 final 5,18 yang disetujui telinga.
- Revisi metode G4 di QC-FORMAT-PANJANG §4: korelasi silang metode
  utama, ASR sanity check; catatan hasil §9.2.
- Roadmap Fase 2 menjadi SELESAI polos.

## 5. Yang menunggu Adryan (bukan pekerjaan belum selesai)

G3 paham bisu dan pendengaran timbre berkas final adalah penilaian
pemilik. Sampel gaya 05 dan pilot Fase 3 menunggu perintahnya.
