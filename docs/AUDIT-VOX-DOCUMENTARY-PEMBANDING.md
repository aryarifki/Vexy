# Audit pembanding Vox-Documentary

Tanggal: 2026-12-11. Repo `aryarifki/Vox-Documentary` dibaca read-only, tidak diubah.

## Klaim terbukti

- `history_render.py:114-117,136`: scale Lanczos + crop + zoompan `d=1` dengan input `-loop 1`, sehingga filter scale/crop berjalan per frame. Perbaikan zoompan `d={frames}` tanpa `-loop 1` benar secara teknis.
- Eksekusi shot serial, preset default `medium`, threads default 3 (`history_render.py:185-187`, loop shot di main).
- Master dua tahap lewat `silent_join.mp4` lalu mux audio dengan `-shortest` (`history_render.py:160-166`), walau berkas antara dihapus di finally.
- Cache reuse hanya memeriksa durasi dan dimensi (`history_render.py:124-127`), bukan hash input. Revisi gambar dengan durasi sama akan memakai shot lama tanpa `--force`.
- Default fps 24 (`history_render.py:184`), sedangkan Vexy 30 fps.
- `mix.py:201` menambah 1,0 detik ke durasi VO secara default. Karena `read_beats` menuntut akhir timeline cocok dengan durasi audio ±1 frame, memakai mix.wav yang lebih panjang 1 detik dari BEATS.tsv akan gagal validasi kecuali beat terakhir memang diperpanjang.
- `vo_join.py:15,39-41`: sample rate 44.100 Hz dan resample `np.interp` bila sample rate take berbeda, tanpa micro-fade sesudah trim. Risiko klik lebih kecil daripada yang digambarkan karena antarbaris ada gap hening, tetapi trim keras tetap bisa memotong onset/ekor.
- Dua `align.py` memang duplikat: versi vox-doc hardcode bahasa `hi` dan model medium, versi vox-doc-sound sudah punya `--lang` dan `--model` tetapi default-nya tetap `hi`. Keduanya spawn ffmpeg per baris untuk memotong PCM.
- `mix.py:141,145`: loudnorm satu pass, bukan two-pass linear.

## Usulan yang layak diadopsi, urutan prioritas

1. Zoompan `d={frames}` tanpa `-loop 1`. Dampak terbesar, perubahan terkecil. Angka 5-10x belum terbukti dan harus diukur, karena encode x264 tetap berjalan per frame.
2. Hash-cache sidecar per shot. Mencegah shot basi, fondasi render ulang selektif.
3. Profil chunk 1920x1080 30 fps yang identik antar-chunk agar sah digabung `gabung.py`. Catatan: `gabung.py` hanya memeriksa codec, lebar, tinggi, fps; klaim wajib timescale 15360 dan profile/level tertentu tidak terbukti dari kode gabung.py, walau menyamakan parameter tetap praktik baik untuk stream-copy.
4. Single-pass mux concat + audio, hilangkan `-shortest`, pertahankan cek durasi akhir.
5. Audio 48 kHz, resample berkualitas, micro-fade 8 ms, tail opt-in default 0, loudnorm two-pass.
6. Konsolidasi align.py satu skrip `--lang id`, decode PCM sekali.
7. STYLE_LOCK dan injeksi kartu tokoh sebagai pelengkap folder artifact Adryan, bukan pengganti. Folder artifact adalah sumber kebenaran konsistensi; injeksi prompt hanya menyalurkannya.
8. pHash untuk duplikat nyaris kembar dan OCR gate sebagai penanda untuk diperiksa manusia, bukan penolakan otomatis, karena prasasti historis yang sah bisa terdeteksi sebagai teks.

## Usulan yang perlu kehati-hatian

- Preset `veryfast` CRF 18-19: lebih cepat, tetapi bukan quality-neutral secara ketat. Pada CRF sama berkas lebih besar dan detail halus bisa berubah. Uji A/B frame dan ukuran dulu sebelum jadi default; aturan render Vexy/Wealthnest hanya mengizinkan percepatan yang netral kualitas.
- Worker paralel: di VM 1,5 CPU paralelisasi shot tidak menolong dan berisiko memori. Kunci workers 1, threads 2 di VM; paralel hanya untuk mesin lokal Adryan.
- Encoder hardware: tidak ada di VM, hanya opsi mesin lokal. Kualitas per bit NVENC/QSV di bawah x264 pada bitrate sama, jadi bukan default kualitas.
- OpenCV warpAffine pipe: gerakan lebih mulus dari zoompan dan menghindari jitter sub-piksel, tetapi menambah dependensi dan kode. Lakukan hanya bila zoompan cepat masih menunjukkan jitter pada contoh nyata.
- Konversi gambar ke PNG di history_images.py:117-121 sebenarnya disengaja agar ekstensi tidak berbohong soal format; menyimpannya apa adanya perlu penamaan ulang yang benar, bukan sekadar berhenti konversi.

## Pola hybrid

Disetujui: Vox-Documentary untuk adegan rekonstruksi sinematik manusia dan peristiwa, HyperFrames/GSAP/three r187/sculta untuk peta, medan, skala, garis waktu, dan data, disambung lewat chunk 30 fps dan `gabung.py` dengan verifikasi frame eksak. Itu pembagian kerja yang sama dengan rekomendasi sebelumnya, dan audit agen Adryan memperkuatnya dari sisi kode.

## Kesimpulan

Audit agen itu akurat pada temuan kodenya, baris-baris yang dikutip cocok dengan isi repo. Yang berlebihan hanya angka percepatan yang belum diukur dan sebagian klaim kontrak gabung.py. Patch refactor-nya layak diterima sebagai pembanding, dengan urutan adopsi di atas dan uji ukur sebelum preset diturunkan.
