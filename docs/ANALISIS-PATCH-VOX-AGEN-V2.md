# Analisis patch Vox-Documentary v2 dari agen Adryan

Tanggal: 2026-12-11. Berkas: History_Render_4_dzmr.py, Vo_Join_5_r3wq.py, Align_6_iv1m.py, Mix_7_zt0g.py. Dibandingkan dengan ANALISIS-PATCH-VOX-AGEN.md. Uji: py_compile dan selfcheck Vo_Join/Mix/Align lulus; render sandbox History_Render 320x180 2 detik tepat 60 frame, reuse cache bekerja, shot yang sengaja dirusak terdeteksi hash dan dirender ulang; resolver Mix diuji kata sama berurutan; Mix audio hening diuji nyata dan gagal pass 2.

## Vonis ringkas

Perbaikan nyata dan besar, terutama History_Render dan Align. Belum ada yang layak tempel apa adanya tanpa syarat kecil. History_Render dan Vo_Join layak adopsi dengan 1-2 syarat, Mix perlu dua perbaikan kecil, Align layak dengan threads dikunci manual di VM.

## History_Render_4_dzmr.py

Sudah benar diperbaiki:
- Cache atomik: render ke tmp PID-scoped, verifikasi frame eksak, os.replace ke target, sidecar ditulis atomik. Reuse memverifikasi output_sha256 terhadap berkas shot nyata. Terbukti di sandbox: shot dirusak, hash tidak cocok, render ulang otomatis.
- Path traversal beat id ditutup regex ^[A-Za-z0-9_-]+$, termasuk start/end beat. Terbukti menolak ../evil.
- Encoder auto sekarang menguji kandidat hardware dengan encode 1 frame sungguhan sebelum memilih, jadi vaapi yang tidak bisa jalan akan jatuh ke libx264.

Belum/syarat:
- Preset default berubah veryfast menjadi fast, bukan medium. Klaim quality-neutral vs medium di CRF 18 tetap belum terbukti; fast lebih dekat, tetapi aturan kita tetap uji A/B dulu atau default medium.
- Kunci cache masih tidak memuat versi rumus filter/motion/eq. Mengubah rumus di kode tidak menginvalidasi shot lama.
- Master masih hanya memeriksa frame per shot, belum codec/dimensi/fps antar-shot. Shot lama beda profil bisa lolos ke concat copy.
- Encoder vaapi eksplisit (--encoder h264_vaapi) masih tanpa hwupload dan flags -crf yang tidak tepat; hanya jalur auto yang aman karena teruji gagal lalu fallback.
- Toleransi drift master tetap 0,1 detik.
- Bug kecil baru: start/end beat yang tidak ditemukan melempar ValueError traceback mentah dari list.index; workers auto memakai cpu_count//2 yang di VM bisa melebihi kuota CPU nyata bila dipilih.

Vonis: layak adopsi dengan syarat preset medium sampai A/B fast lulus, tambah versi filter ke kunci cache, cek profil antar-shot di master.

## Vo_Join_5_r3wq.py

Sudah benar diperbaiki:
- Gap hanya antarbaris, trailing gap opt-in default 0. Durasi VO.wav sama dengan akhir baris terakhir VO.tsv, terbukti selfcheck 2,5 detik eksak.

Belum/syarat:
- Ambang trim 0,004 dan fade 8 ms tepat di onset tidak berubah; risiko memotong konsonan lembut tetap, perlu dengar A/B.
- Take hening tetap durasi 0 tanpa peringatan. Terbukti uji: baris hening menghasilkan dur 0,0 dan baris berikutnya mulai sesudah gap, tanpa pesan apa pun.
- Id baris tetap tidak disanitasi untuk path takes/<id>.wav.
- Fallback wave tetap tidak mendukung 24-bit; soundfile menutupnya.

Vonis: layak adopsi dengan syarat peringatan take hening dan sanitasi id; trim menunggu vonis telinga pada contoh nyata.

## Mix_7_zt0g.py

Sudah benar diperbaiki:
- Resolver kata utuh dan frasa multi-kata, normalisasi tanda baca dan casefold, substring hanya opt-in sub:. Selfcheck membuktikan "in" tidak lagi cocok ke "Indonesia".

Belum/syarat:
- Posisi resolver tidak maju melewati kata yang cocok (pos = k, bukan k+1 atau k+n_tok). Terbukti uji: dua cue w:api berurutan sama-sama menunjuk kemunculan pertama 1,0 detik, bukan 1,0 lalu 5,0. Ini bug nyata untuk cue kata sama berurutan.
- Guard audio hening belum ada. Terbukti uji nyata: measured_I -inf masuk filter pass 2 dan ffmpeg gagal out of range.
- VO sendiri masih loudnorm satu pass -22 LUFS +2 dB; klaim tanpa pumping hanya master.
- assert berkas cue dan KIT dari lokasi berkas tidak berubah; terbukti cue relatif gagal dicari di folder induk lokasi skrip.

Vonis: belum layak apa adanya; perbaiki pos maju dan guard -inf dulu, keduanya kecil.

## Align_6_iv1m.py

Sudah benar diperbaiki:
- Model default kembali medium.
- Alignment Needleman-Wunsch sungguhan dengan skor kemiripan karakter; kata cocok mengunci timestamp Whisper persis, kata hilang/lebih diinterpolasi hanya di celah lokal antar-anchor, timestamp di-clamp ke jendela baris, guard monoton. Selfcheck membuktikan kata hilang dan kata halusinasi tidak menggeser kata sesudahnya. Ini perbaikan terbesar di berkas ini.

Belum/syarat:
- Threads default tetap min(4, cpu_count); di VM cpu_count bisa membaca host, melebihi kuota 1,5 CPU. Kunci --threads 2 manual di VM atau ubah default.
- faster-whisper tetap mengunduh model saat pertama jalan.
- initial_prompt naskah tetap bisa mendorong halusinasi sesuai naskah; QC hasil tetap perlu.
- Guard monoton memakai prev_s = ws, jadi kata bisa tumpang tindih dan durasi nol pada celah sempit; dapat diterima untuk cue, bukan untuk caption kata-per-kata ketat.

Vonis: layak adopsi dengan threads dikunci 2 di VM dan kesadaran unduhan model pertama.

## Urutan adopsi

1. History_Render, syarat preset dan kunci cache berversi.
2. Vo_Join, syarat peringatan hening dan sanitasi id.
3. Align, threads 2 di VM.
4. Mix sesudah pos resolver dan guard -inf diperbaiki.
