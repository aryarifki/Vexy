# Templat Vertikal Shorts 9:16

Komposisi HyperFrames 1080×1920 di `komposisi/`, disiplin vertikal
Wealthnest yang sudah terbukti: safe zone x=90..990, tidak ada yang
esensial di bawah y=1530, rail kanan bebas tombol UI, caption
chunked 56 px di sekitar 72% tinggi. Wealthnest proyek terpisah;
yang dipinjam disiplin formatnya.

Pakai per produksi: ganti `DATA` di `komposisi/index.html` (hook,
label, sumber, caption), ganti `audio.wav` dengan VO+skor Short,
daftarkan kotak teks di timeline Short, jalankan
`python3 ../cek_g20.py timeline-<produksi>.json --frame <frame.png>`
sebelum render penuh. Hook tampil penuh ≤3 detik, Related Video
wajib ke video panjangnya.

Render contoh templat:
`HYPERFRAMES_CACHE_DIR=/root/.cache/hf-uji TMPDIR=~/workspace/vexy/studio/hf/tmp ~/workspace/vexy/studio/hf/node_modules/.bin/hyperframes render komposisi --output contoh-templat-vertikal.mp4`
