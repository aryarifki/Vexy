# Gerbang G20 — QC Vertikal 9:16 Short Corong

Ditambahkan blueprint v1.1 §3. Berlaku untuk setiap Short corong
enam niche; Short masuk syarat stabil S2.

## Aturan terukur (kanvas 1080×1920)
1. Teks dan angka penting hanya di dalam safe zone
   **x=90..990, y=90..1530**.
2. Rail kanan (x>990) dan zona bawah (y>1530) bebas teks/angka
   penting: wilayah tombol UI, judul, dan Related Video YouTube.
3. Hook tampil penuh **≤3 detik** dari awal Short.
4. Caption chunked terbaca di layar ponsel: ukuran huruf caption
   **≥44 px** pada kanvas 1080, kontras di atas latar, satu chunk
   2–3 kata pada satu waktu.
5. Teks layar terdaftar di timeline Short dan lulus G17
   (tampil ≥ maks(1,0 dtk; kata × 0,35 dtk)).

## Pemeriksa mekanis
`cek_g20.py` memeriksa dua lapis:
- Timeline: setiap kotak teks layar di dalam safe zone, hook mulai
  ≤0,5 dtk dan tampil penuh ≤3 dtk, huruf caption ≥44 px, G17.
- Frame render: piksel non-latar di rail kanan dan zona bawah
  dihitung; templat yang benar menghasilkan nol piksel esensial di
  kedua zona (latar polos templat dikecualikan lewat warna latar
  yang dinyatakan di timeline).

Contoh jalan:
`python3 cek_g20.py templat-vertikal-shorts/timeline-contoh.json --frame templat-vertikal-shorts/frame-contoh.png`
Keluar 0 bila lulus, 1 bila gagal, dengan rincian per aturan.
Pemeriksa ini tidak menggantikan tonton manusia di layar ponsel
pada video uji (S2/S5).
