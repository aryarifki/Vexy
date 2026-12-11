# Fase 4 — Templat Bersama Enam Niche

Tahap 0 stabilisasi Fase 4, dikerjakan 2026-12-11 atas perintah
Adryan. Induk: `../SISTEM-PRODUKSI-ENAM-NICHE.md` v1.1 §2, §3, §10
tahap 0. Dokumen ini tidak menyatakan Fase 4 selesai; ia mengunci
artefak bersama agar enam niche memakai pipa yang sama.

## Isi

| Artefak | Berkas | Status |
|---|---|---|
| Kamus pelafalan awal enam niche | `KAMUS-PELAFALAN-ENAM-NICHE.md` + `.json` | Draf awal, tumbuh per produksi; varian TTS divonis telinga Adryan pada take |
| Suara dan persona gaya baca enam niche | `PERSONA-ORUS-ENAM-NICHE.md` | Enam suara berbeda (Charon, Gacrux, Enceladus, Kore, Achird, Sulafat), draf dikunci sesudah vonis telinga contohnya |
| Templat vertikal Shorts 9:16 | `templat-vertikal-shorts/` | Komposisi HyperFrames 1080×1920 + contoh render teruji G20 |
| Templat paket terbit + disclosure | `TEMPLAT-PAKET-TERBIT.md` | Siap pakai per produksi |
| Gerbang G20 + pemeriksa mekanis | `GERBANG-G20.md`, `cek_g20.py` | Pemeriksa timeline + frame render |
| Templat berkas fakta & timeline per niche | `templat-per-niche/<niche>/` | Enam pasang, turunan templat Fase 2 |
| Daftar periksa S1–S6 per niche | `DAFTAR-PERIKSA-S1-S6.md` | Semua belum tercentang kecuali bukti format yang sudah ada |

## Aturan yang mengikat semua artefak

- VO faceless suara berbeda per niche (koreksi 2026-12-11 11:08 WIB;
  Orus tidak wajib di Vexy, Wealthnest tetap Orus),
  `gemini-3.8-flash-lite-tts`, satu generate per
  segmen langsung kirim batch per bab/audio utuh berpenanda segmen,
  tanpa audit GRIM, vonis telinga Adryan satu-satunya penilai.
- Angka video hasil hitungan/sumber sungguhan; angka karangan
  dilarang. Berkas fakta (G18) mendahului naskah.
- Satu timeline JSON sumber kebenaran (G19); teks layar terdaftar
  lulus keterbacaan G17 sebelum render.
- Disclosure konten sintetis/AI wajib di paket terbit; label
  rekonstruksi di layar tidak menggantikannya.
- Wealthnest proyek terpisah; yang dipinjam hanya disiplin format
  vertikalnya (safe zone, rail, caption).
- Tidak ada kanal dibuat, tidak ada yang diterbitkan dari tahap ini.
