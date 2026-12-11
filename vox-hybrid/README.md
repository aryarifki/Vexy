# Vox-Hybrid — adopsi patch Vox-Documentary ke pipa Vexy

Tanggal adopsi: 2026-12-11, perintah Adryan 15:40 WIB.
Sumber: patch v2 agen Adryan (History_Render_4, Vo_Join_5, Align_6,
Mix_7), dianalisis di `../ANALISIS-PATCH-VOX-AGEN-V2.md`.

## Berkas

- `history_render.py` — render beat sinematik 1920×1080 30 fps,
  zoompan cepat, cache hash atomik, single-pass mux, manifest chunk.
- `vo_join.py` — gabung take VO 48 kHz, micro-fade, durasi TSV eksak.
- `align.py` — alignment kata Needleman-Wunsch, model medium.
- `mix.py` — cue resolver kata utuh, loudnorm master two-pass.

## Syarat kecil yang ditutup saat adopsi (teruji sandbox 2026-12-11)

1. Preset default `medium`, bukan fast, sampai A/B fast terbukti
   quality-neutral.
2. Kunci cache memuat `FILTER_VERSION`; naikkan bila rumus
   motion/filter berubah.
3. Master memeriksa codec/dimensi/fps antar-shot sebelum concat copy;
   shot beda profil ditolak (terbukti uji shot 160×90 ditolak).
4. Take hening di vo_join memberi peringatan keras stderr; id baris
   disanitasi regex.
5. Threads Align default 2 (kuota VM 1,5 CPU).
6. Resolver Mix maju melewati kata cocok (`pos = k + n_tok`);
   selfcheck kata sama berurutan lulus.
7. Guard audio hening Mix: measured loudnorm non-finite jatuh ke
   1-pass dengan peringatan, bukan gagal pass 2 (terbukti uji).

Uji: py_compile keempatnya, selfcheck vo_join/mix, render sandbox
2 detik tepat 60 frame preset medium, master OK, penolakan profil.

## Gerbang sinkron VO–beat (terkunci 2026-12-11, insiden Tambora)

1. Cek transkrip ASR kepala VO sebelum campuran: instruksi gaya TTS
   bisa ikut terucap di detik awal (Tambora: "…untuk narasi bahasa
   Indonesia" 0–3,3 dtk). Ini cek kebocoran, bukan audit kualitas
   take. Kepala bocor dibuang di hening sebelum kalimat pertama.
2. Beat dari alignment nyata (align.py → WORDS.tsv, jangkar
   silence-detect), dilarang durasi seragam. Potong visual memimpin
   kata kunci ~0,2–0,3 dtk. Contoh acuan:
   `../fase4-sejarah-non-ekonomi/artifact-tambora/render-v3-sinkron.py`.
3. QC sebelum kirim: ASR berkas final, onset kalimat vs titik
   potong beat dicatat; gambar tak cocok kalimat = gagal.

## Belum ditutup

- A/B preset fast vs medium.
- Trim vo_join risiko konsonan lembut, menunggu vonis telinga.
- VO di mix masih loudnorm satu pass.
- Model Whisper Align diunduh saat pertama jalan.
- Encoder vaapi eksplisit tanpa hwupload; pakai auto/libx264 di VM.
