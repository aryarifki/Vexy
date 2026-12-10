# Laporan Bukti Prosedur VO Format Panjang — Vexy Fase 2

Pelaksanaan ujung-ke-ujung PROSEDUR-VO-FORMAT-PANJANG.md pada naskah boneka, 10 Desember 2026, ±03:56–04:06 WIB. Resep terkunci dipakai persis: suara Orus, model gemini-3.8-flash-lite-tts, languageCode id-ID, teks gaya baku Wealthnest (tidak diubah). Batch = 4 take paralel, satu take per kunci API (indeks kunci 1–4; nilai kunci tidak dicatat di mana pun). Saring = whisper-base faster-whisper 1.2.1 (asr-venv); verifikasi lapis kedua = whisper-medium faster-whisper atas berkas sambungan sengketa, satu kali jalan per kandidat. Tidak ada gerbang yang dilonggarkan; tidak ada time-stretch; tidak ada ekor tumbal; normalisasi jeda §8.1 tidak terpicu pada take pemenang mana pun (semua pemenang lulus drift mentah).

## Naskah Boneka (sejarah uang kertas)

Berkas: `naskah-boneka.md` di folder ini. Segmen 1 dan 2 = Bab 1; Segmen 3 = pembuka Bab 2.

- **Segmen 1** (4 kalimat, 55 kata): lahirnya uang kertas di Tiongkok — pedagang Dinasti Tang menitipkan koin tembaga dan menerima secarik kertas tanda bukti.
- **Segmen 2** (4 kalimat, 53 kata): kabar uang kertas sampai ke Eropa — Marco Polo, lalu bank di Swedia menerbitkan uang kertas Eropa pertama.
- **Segmen 3** (4 kalimat, 58 kata): era kepercayaan — dunia meninggalkan jaminan emas; nilai uang bertumpu pada kepercayaan kepada negara penerbitnya.

## Segmen 1 — Bab 1

Batch yang dijalankan: **1** (4 take, semua berhasil dibuat).

| Take | SPS rerata | Drift SPS | Penutup (K4) | Putusan saring |
|---|---|---|---|---|
| 1 | 5,385 | −7,0% | 5,79 (+7,6%) | Lolos |
| 2 | 5,481 | −3,4% | 5,77 (+5,3%) | Lolos — skor deviasi terbaik (0,0868) |
| 3 | 5,778 | +3,4% | 6,36 (+10,0%) | Lolos |
| 4 | 6,052 | −5,4% | 6,36 (+5,0%) | Lolos |

Verifikasi dua lapis dijalankan pada keempat kandidat (urutan: take 2, 4, 3, 1) karena kandidat awal tidak bersih:

- **Take 2** (calon pertama): base ketat membuktikan 1/4 kalimat. Medium sambungan: K2 0,963 lulus, K4 1,000 lulus, tetapi **K3 0,800** — teks medium terbaca "menintipkan" dan "secari kertas" melawan naskah "menitipkan" / "secarik kertas". Dua deviasi sekaligus; tidak diterima sebagai pemenang.
- **Take 4**: base 2/4; medium K2 0,846 dan K3 0,867 (pola "secari" muncul lagi). Tidak diterima.
- **Take 3**: base 1/4; medium K2 0,889, K3 0,867, K4 1,000. Tidak diterima.
- **Take 1**: base ketat 0/4 (base lemah pada naskah ini), medium sambungan 4 potongan: K1 0,917, K3 0,933 (kata "secarik" terbaca persis), K4 1,000 — ketiganya lulus token. K2 0,889, teks medium: "Para pedagang dinasititang merasa koin tembaga terlalu berat untuk dibawa menempuh perjalanan jauh." Seluruh kata isi hadir persis; satu-satunya deviasi adalah penggabungan ASR "Dinasti Tang" → "dinasititang", artefak yang muncul di **semua** take pada kedua model. Putusan standar baca produksi (§6 butir 3): **LULUS**.

**Pemenang Segmen 1: take 1** (lolos seluruh gerbang §4; verifikasi dua lapis terbersih di antara kandidat). Catatan jujur: pemenang saring murni (take 2) bukanlah pemenang akhir; pemilihan bergeser karena lapisan verifikasi, dan pergeseran itu tercatat di sini apa adanya.

## Segmen 2 — Bab 1

Batch yang dijalankan: **1** (4 take, semua berhasil dibuat). Keempat take lolos saring:

| Take | SPS rerata | Drift SPS | Penutup (K4) | Putusan saring |
|---|---|---|---|---|
| 1 | 5,347 | −1,8% | 5,75 (+7,6%) | Lolos |
| 2 | 5,668 | −5,4% | 6,02 (+6,2%) | Lolos |
| 3 | 5,057 | +5,7% | 5,71 (+12,9%) | Lolos |
| 4 | 5,664 | −3,6% | 5,85 (+3,2%) | Lolos — skor deviasi terbaik (0,0686) |

Verifikasi take 4: base ketat membuktikan K1 dan K4. Medium sambungan: K3 0,933 lulus. K2 tercatat 0,880 dengan teks "Polo menceritakan keajaiban itu…" — kata "Marco" tampak hilang. Pemeriksaan kata mentah medium membuktikan **"Marco" benar-benar tertranskrip pada 0,000 dtk** berkas sambungan, tetapi gugur oleh filter margin pemetaan (kata pertama potongan pertama selalu terpotong filter warisan skrip induk). Artefak pengukuran yang sama terulang persis pada take 1 (diverifikasi sebagai pembanding, 32,5 dtk) dan pada Segmen 3. Dengan bukti kata mentah medium, K2 lengkap dan persis naskah. Putusan: **LULUS**.

**Pemenang Segmen 2: take 4.**

Cek sambungan Segmen 1 → 2: SPS rerata 5,385 vs 5,664, selisih **+5,2% ≤ 8% — lulus**.

## Segmen 3 — Pembuka Bab 2

Batch yang dijalankan: **1** (4 take, semua berkas berhasil dibuat, satu cacat fatal).

| Take | SPS rerata | Drift SPS | Penutup (K4) | Putusan |
|---|---|---|---|---|
| 1 | 5,777 | −7,5% | 6,51 (+12,7%) | **DITOLAK — cacat fatal (lihat Kejadian Cacat)** |
| 2 | 5,168 | −3,2% | **5,17 (−0,0%)** | **GUGUR saring: penutup di bawah lantai absolut 5,30 SPS** |
| 3 | 5,606 | +0,6% | 6,16 (+9,9%) | Lolos — skor deviasi terbaik di antara yang lolos (0,105) |
| 4 | 5,429 | +5,9% | 5,96 (+9,9%) | Lolos |

Verifikasi take 3: base ketat membuktikan K2 (0,929) dan K4 (1,000). Medium sambungan: K3 1,000 lulus. K1 tercatat 0,880 dengan teks "abad ke-20, dunia mulai meninggalkan jaminan emas…" — lagi-lagi kata pertama ("Memasuki") gugur oleh artefak filter margin yang sama; kata mentah medium menunjukkan "Memasuki" tertranskrip pada 0,000 dtk dan teks medium utuhnya persis naskah. Putusan: **LULUS**.

**Pemenang Segmen 3: take 3.**

Cek sambungan Segmen 2 → 3: SPS rerata 5,664 vs 5,606, selisih **−1,0% ≤ 8% — lulus**.

### Kewajiban catat §9 (konstanta 5,30)

- **Kalimat penutup segmen terakhir = kalimat penutup "video"** (Segmen 3, K4, take 3): **6,16 SPS absolut; +9,9% relatif** terhadap rerata take-nya (5,606 SPS). Lulus kedua lantai.
- Kasus penutup di bawah lantai absolut pada bukti ini: Segmen 3 take 2, penutup **5,17 SPS absolut, −0,0% relatif** — seluruh take-nya memang lambat (rerata 5,168), bukan penutup yang melambat sendirian. Tercatat sebagai bahan validasi ulang konstanta 5,30 sesuai §9.

## Kejadian Cacat (apa adanya, tidak disembunyikan)

1. **Segmen 3, batch 1, take 1 (kunci indeks 1): model menyuarakan blok gaya.** Transkrip ASR diawali teks DIRECTOR'S NOTES itu sendiri ("Bacakan sebagai narrator edukasi keuangan berbahasa Indonesia untuk penonton muda, nada tegas, tenang, dan percaya diri…"). Bukti terukur: 92 kata ASR melawan 58 kata naskah, durasi berkas 44,0 dtk melawan ±27–29 dtk pada take lain, rasio sejajar hanya 0,7333. Take **ditolak**. Catatan blind spot yang jujur: take ini sempat tercatat "lolos" pada gerbang SPS saring, karena penyaringan timing menambatkan pengukuran ke bagian transkrip di dalam berkas; sinyal penangkapnya adalah jumlah kata ASR dan rasio sejajar, bukan gerbang SPS. Verifikasi dua lapis adalah jaring yang akan menangkapnya bila ia menang saring.
2. **Segmen 3, batch 1, take 2: gugur gerbang** — penutup 5,17 SPS < lantai absolut 5,30 (drift dan lantai relatif sebenarnya lulus). Gerbang bekerja sebagaimana dirancang.
3. **Artefak filter margin pada pemetaan medium** (bukan cacat take): kata pertama potongan sengketa pertama selalu gugur dari pemetaan karena stempel waktu whisper 0,000 berada di luar jendela filter [offset+0,30 …]. Terjadi pada Segmen 2 K2 ("Marco", dua kandidat berbeda) dan Segmen 3 K1 ("Memasuki"). Dalam ketiga kasus, kata itu terbukti hadir pada keluaran medium mentah. Pola ini diwarisi dari skrip verifikasi induk; pada produksi sungguhan ia akan memicu sengketa semu pada setiap kalimat sengketa yang kebetulan menjadi potongan pertama.
4. **Artefak ASR sistematis**: "Dinasti Tang" selalu tergabung/rusak eja oleh base maupun medium di semua take; "secarik" terbaca "secari/secara" pada 3 dari 4 take Segmen 1 (take pemenang terbaca persis oleh medium). Keduanya dinilai dengan standar baca produksi, bukan skor token mentah, sesuai §6.
5. Tidak ada take yang menyuarakan teks gaya selain kejadian nomor 1; tidak ada kegagalan HTTP pada 12 panggilan generasi (3 segmen × 4 take, semua batch pertama — tidak ada segmen yang membutuhkan batch kedua, tambal, atau normalisasi jeda).

## Waktu Nyata Terukur (per segmen, per tahap)

Perkiraan dokumen: ±185 dtk (±3 menit) per segmen bersih (batch ±24, saring ≤±74, verifikasi ≤±87).

| Segmen | Batch | Saring (base, 4 take) | Verifikasi dua lapis | Total terukur | vs perkiraan ±185 dtk |
|---|---|---|---|---|---|
| 1 | 6,9 dtk | 43,5 dtk | 251,8 dtk (4 kandidat: 74,7 + 49,9 + 82,1 + 45,1) | **302,2 dtk (±5,0 mnt)** | Lewat — sebabnya verifikasi 4 kandidat, bukan 1 |
| 2 | 10,3 dtk | 17,8 dtk | 59,5 dtk (take 4: 27,0 + pembanding take 1: 32,5) | **87,6 dtk (±1,5 mnt)** | Di bawah perkiraan |
| 3 | 8,5 dtk | 22,8 dtk | 30,4 dtk (1 kandidat) | **61,7 dtk (±1,0 mnt)** | Di bawah perkiraan |

Catatan waktu: batch paralel jauh lebih cepat dari perkiraan dokumen (7–10 dtk melawan ±24 dtk) karena segmen pendek (53–58 kata). Biaya verifikasi didominasi muat model medium (10–29 dtk per proses baru) dan ASR medium atas berkas sambungan. Bila hanya pemenang saring yang diverifikasi dan ia bersih, biaya per segmen pada bukti ini adalah 62–88 dtk; Segmen 1 membengkak murni karena tiga kandidat pertama tidak bersih di lapisan verifikasi.

## Berkas Rakitan Akhir

`~/workspace/user/files/bukti-vo-panjang-vexy.wav` — 24 kHz, mono, 16-bit, **durasi total 76,365 dtk**, tanpa time-stretch (pemenang disambung apa adanya; hening tepi take ternyata nol pada ambang −45 dB sehingga tidak ada pemangkasan tepi).

Verifikasi jeda pada berkas rakitan (ffmpeg silencedetect, ambang −40 dB, durasi minimum 0,3 dtk):

| Batas | Posisi terukur | Durasi hening terukur | Target |
|---|---|---|---|
| Segmen 1 → 2 (antar-segmen) | 24,382–24,882 dtk | **0,500 dtk** | ±0,5 dtk — sesuai |
| Segmen 2 → 3 (batas bab) | 48,813–49,663 dtk | **0,850 dtk** | 0,7–1,0 dtk — sesuai (dipilih 0,85) |

Jeda internal antar-kalimat di dalam segmen adalah jeda asli take pemenang (rentang terukur 0,34–0,94 dtk pada silencedetect yang sama) dan tidak disentuh, sesuai perlindungan §8.

## Konsistensi Timbre Antar-Segmen

Syarat utama prosedur terpenuhi: resep identik persis untuk semua segmen (suara Orus, model yang sama, teks gaya yang sama, bahasa id-ID), dan kedua cek sambungan laju lulus (+5,2% dan −1,0%, ambang ≤8%). **Pendengaran manusia pada titik sambung TIDAK dilakukan** — pekerja ini tidak dapat mendengarkan audio; penilaian timbre sebatas identitas resep dan konsistensi laju terukur. Pemeriksaan dengar oleh manusia tetap terbuka sebagai langkah validasi sebelum prosedur ini dipakai produksi.

## Friksi Jujur

1. **Lapisan verifikasi adalah biaya dan titik keputusan terbesar**, bukan batch atau saring. Pada Segmen 1, keempat take lolos seluruh gerbang SPS tetapi tidak satu pun bersih pada skor token gabungan; putusan akhir bertumpu pada standar baca produksi atas teks medium, persis seperti yang prosedur tetapkan, tetapi itu berarti "lulus saring" jauh dari "siap pakai" pada naskah dengan kata-kata yang lemah di telinga ASR ("Dinasti Tang", "secarik").
2. **Saring timing punya blind spot nyata**: take yang menyuarakan blok gaya bisa lolos gerbang SPS (kejadian cacat 1). Jumlah kata ASR vs kata naskah dan rasio sejajar — keduanya sudah dihasilkan tahap saring — adalah penangkap murah yang layak dipertimbangkan menjadi gerbang eksplisit; pada bukti ini keduanya hanya terbaca sebagai data pendamping.
3. **Artefak filter margin** (kejadian cacat 3) akan terus memproduksi sengketa semu pada potongan pertama berkas sambungan sampai jendela pemetaannya disesuaikan; pada bukti ini ia menambah satu putaran verifikasi pembanding di Segmen 2.
4. Waktu per segmen sangat bervariasi (62–302 dtk) dan penggeraknya adalah jumlah kandidat yang harus diverifikasi, bukan panjang segmen. Perkiraan dokumen ±3 menit/segmen bertahan sebagai rata-rata kasar (rata-rata bukti ini 150 dtk/segmen), tetapi variansnya besar.
5. Muat model medium berulang per proses (10–29 dtk) adalah pemborosan tetap; menjalankan verifikasi beberapa kandidat dalam satu proses akan memangkasnya, tetapi itu perubahan perkakas, bukan prosedur.

## Berkas Bukti

- Naskah: `~/workspace/vexy/fase2/bukti-vo/naskah-boneka.md`
- Audio akhir: `~/workspace/user/files/bukti-vo-panjang-vexy.wav`
- Bahan kerja per segmen (take, JSON saring, JSON verifikasi, berkas sengketa, log rakit): `~/workspace/vexy/fase2/bukti-vo/kerja/seg1|seg2|seg3/`
- Skrip yang dipakai: `kerja/gen_batch.py`, `kerja/saring_seg.py`, `kerja/verif_seg.py`, `kerja/rakit.py` (adaptasi pola skrip Wealthnest `tts_api_batch.py`, `output-strk/saring_strk.py`, `output-strk/verif_strk.py`)
