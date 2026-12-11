# Analisis patch Vox-Documentary dari agen Adryan

Tanggal: 2026-12-11. Berkas: Mix_0_ucjs.py, Align_1_pc66.py, Vo_Join_2_zwcx.py, History_Render_3_qqn3.py. Analisis statis, py_compile lulus keempatnya, selfcheck mix/align/vo_join lulus, uji render sandbox History_Render 320x180 2 detik menghasilkan tepat 60 frame dan cache reuse bekerja.

## Vonis ringkas

Layak adopsi sebagai dasar, belum layak tempel apa adanya. History_Render dan Vo_Join paling matang, Mix benar arahnya, Align paling perlu penyesuaian kualitas dan sumber daya.

## History_Render_3_qqn3.py

Benar: zoompan d={frames} tanpa -loop 1, default 1920x1080 30fps, workers 1 threads 2 cocok VM, hash-cache sidecar SHA-256 isi sumber, single-pass mux tanpa -shortest, verifikasi frame eksak per shot dan master, manifest chunk, path gambar/video relatif divalidasi.

Bug dan risiko:
- Default preset veryfast CRF 18 belum quality-neutral terhadap medium; perlu uji A/B sebelum default produksi.
- Cache reuse hanya percaya sidecar, tidak memverifikasi berkas shot yang ada. Shot rusak/terpotong dengan sidecar cocok akan di-reuse; render tidak atomik (langsung ke target), crash saat --force bisa meninggalkan shot parsial dengan sidecar lama yang kuncinya cocok.
- Kunci cache tidak memuat versi kode/filter eq/rumus motion, jadi perubahan rumus di masa depan tidak menginvalidasi cache.
- Master hanya memeriksa frame per shot, bukan codec/dimensi/fps/parameter antar-shot; shot lama beda profil bisa lolos ke concat copy lalu gagal atau ditolak gabung.py.
- Beat id tidak disanitasi untuk path; id mengandung ../ bisa menulis keluar history/shots. Risiko rendah di mesin sendiri, tetap harus ditutup.
- Encoder hardware: vaapi tanpa hwupload hampir pasti gagal, profil high untuk semua encoder belum tentu diterima; default libx264 aman, auto hanya mesin lokal.
- OpenCV mengabaikan EXIF orientation dan alpha, INTER_LINEAR lebih lunak; opsional saja.
- Toleransi drift master 0,1 detik longgar untuk standar sinkron kita; frame eksak sudah benar, durasi audio perlu cek lebih ketat.
- Klaim 5-10x dan wajib timescale 15360 tetap belum terbukti, sama seperti audit sebelumnya.

## Mix_0_ucjs.py

Benar: tail default 0 menutup bug +1 detik, loudnorm two-pass linear untuk master, parse JSON pengukuran, durasi dipad/trim eksak sebelum loudnorm.

Bug dan risiko:
- VO sendiri masih loudnorm satu pass -22 LUFS +2 dB, jadi klaim tanpa pumping hanya berlaku master, bukan rantai VO.
- Audio hening menghasilkan measured -inf yang akan menggagalkan filter pass 2; perlu guard.
- Resolver kata memakai substring, rawan cocok palsu, dan posisi tidak maju melewati kata yang cocok sehingga cue kata sama berurutan bisa menunjuk kata yang sama.
- Cue kosong, kolom hilang, loop mulai sesudah durasi akhir tidak divalidasi; assert hilang bila Python -O.
- KIT dihitung dari lokasi berkas; bila berkas ditaruh bukan di scripts/ katalog dan aset tidak ketemu.

## Align_1_pc66.py

Benar: decode PCM 16 kHz sekali, slicing NumPy, --lang default id, konsolidasi dua salinan.

Bug dan risiko:
- Default model small turun kelas dari medium aslinya; untuk bahasa Indonesia dan nama asing akurasi kata bisa turun. Jadikan medium default produksi atau uji ukur dulu.
- Threads default sampai 4 melebihi CPU VM 1,5; kunci 2 di VM.
- faster-whisper mengunduh model dari jaringan saat pertama jalan; itu unduhan kode/model yang harus disadari, bukan offline murni.
- spread() memetakan kata secara proporsional indeks, bukan alignment sungguhan; timestamp duplikat dan kata di luar jendela baris tidak di-clamp ke start/end baris.
- initial_prompt dari teks naskah membantu, tetapi bisa membuat Whisper mengarang sesuai naskah; hasil tetap perlu QC.

## Vo_Join_2_zwcx.py

Benar: 48 kHz, resample_poly polyphase menggantikan np.interp, micro-fade cos 8 ms, fallback soundfile/wave.

Bug dan risiko:
- Ambang trim 0,004 bisa memotong konsonan lembut dan napas awal; fade tepat di onset hasil trim bisa melunakkan plosif. Perlu dengar A/B telinga Adryan, aturan VO tanpa audit tetap berlaku untuk take produksi.
- Gap ditambahkan juga sesudah baris terakhir, jadi durasi VO.wav lebih panjang dari akhir baris terakhir di VO.tsv sebesar gap; timeline beat harus memperhitungkannya atau gap terakhir dibuang.
- Take hening menghasilkan durasi 0 tanpa peringatan.
- Fallback wave tidak mendukung WAV 24-bit/float; soundfile menutupnya bila terpasang.
- Id baris tidak disanitasi untuk path, sama seperti beat id.

## Keamanan

Tidak ada shell=True, eval, exec, atau jaringan di kode selain unduhan model faster-whisper saat runtime. Semua subprocess berupa daftar argumen. Risiko utama path traversal id dan berkas cue absolut, relevan hanya bila TSV berasal dari pihak lain.

## Urutan adopsi yang disarankan

1. History_Render dengan preset dikembalikan medium sampai A/B veryfast lulus, cache atomik tmp+rename dan verifikasi shot saat reuse, sanitasi id, cek profil antar-shot di master.
2. Vo_Join dengan gap terakhir dibuang atau dinyatakan eksplisit, peringatan take hening.
3. Mix dengan guard -inf dan resolver kata persis, bukan substring.
4. Align dengan model dan threads disesuaikan VM, clamp timestamp ke jendela baris.
