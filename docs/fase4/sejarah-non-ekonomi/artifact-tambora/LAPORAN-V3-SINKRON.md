# Laporan Tambora Vox v3 sinkron (2026-12-11)

Berkas: ~/workspace/user/files/contoh-tambora-vox-documentary-sinematik-v3-sinkron.mp4
1920×1080, 30 fps, 1030 frame, 34,40 dtk, -14,94 LUFS, TP -1,19 dBTP.

## Penyebab v1/v2 tidak sinkron
Beat seragam 8×4,8 dtk, padahal narasi baru mulai 4,30 dtk (sesudah
kepala bocor instruksi) dan kalimat-kalimatnya tidak berdurasi sama.
Gambar berganti menurut jam, bukan menurut kalimat.

## Perbaikan
Alignment faster-whisper medium kata per kata, dijangkar
silence-detect. Kepala bocor 0–4,0 dtk dibuang di hening. Potong
visual memimpin kata kunci ~0,25 dtk:
desa 0 · letusan 4,85 (meletus 5,10) · suara 10,15 (Suaranya 10,37)
· stratosfer 15,30 (Abu 15,52) · globe 18,30 (lalu 18,48) ·
Eropa 20,60 (Setahun 20,79) · salju 25,75 (Salju 25,97) ·
1816 29,40 (dan 29,58). Skrip: render-v3-sinkron.py.

## Verifikasi
ASR berkas final: kalimat pertama langsung "Pada 10 april 1815…",
onset kalimat 0,00 / 9,86 / 15,36 / 20,68 / 25,18 cocok dengan beat
yang sedang tampil. Scene-detect menemukan potong 4,87 / 10,17 /
15,30 / 18,30 / 25,73 / 29,37 (potong 20,60 di bawah ambang
deteksi, terbukti dari frame kontak). Frame kontak 8 beat diperiksa
visual, urutan gambar cocok kalimat.

## Pencegahan produksi
Gerbang sinkron VO–beat terkunci di blueprint Fase 4 §5 dan
vox-hybrid/README.md: cek transkrip kepala VO, beat dari alignment
nyata, QC onset vs potong sebelum kirim.
