# Laporan Status Video Uji Utuh — Penutupan Fase 2 Vexy

Tanggal: 10 Desember 2026. Status: **TERHENTI SEBAGIAN — narasi tidak utuh, video tidak diproduksi pada putaran ini.** Berkas `video-uji-utuh-vexy.mp4` **tidak ada** dan tidak diklaim ada. Ini video UJI pipa (bukan pilot Fase 3, tidak untuk diterbitkan).

## Yang selesai

- **Naskah lengkap**: "Sejarah Jam Mekanik: Delapan Abad Mengejar Detik" — 12 segmen / 4 bab, 57–60 kata per segmen, 710 kata total; judul dan ringkasan satu kalimat per bab; sidik jari struktur satu baris tercatat sebagai pembanding awal gerbang G10. Berkas: `naskah-uji.md` di folder ini.
- **VO 4 dari 12 segmen lulus penuh** (saring SPS + verifikasi dua lapis): segmen 1, 3, 4, 5. Rincian per segmen, kejadian cacat, dan waktu per tahap: `LAPORAN-VO-UJI.md` di folder ini dan PROSEDUR-VO-FORMAT-PANJANG.md §10.2.
- **Temuan skala utuh yang nyata**: gerbang rasio kata ASR menangkap 3 take blok-gaya sebelum penilaian SPS; kegagalan drift massal pada 3 dari 7 segmen yang digenerasi; satu cek sambungan gagal (+9,0% pada segmen 3→4); artefak filter margin medium terulang dan ditangani dari teks mentah.

## Yang menghentikan pekerjaan

Mulai segmen 4, API Gemini TTS mengembalikan **HTTP 429 "kuota terlampaui" berulang** lintas kunci (kunci #3, lalu #4, #1, #2; latensi take membengkak ke ±46 dtk sebelum gagal). Polanya batas laju penyedia, bukan kunci mati. Sesuai aturan berhenti keras 429, tidak ada panggilan API lanjutan, tidak ada percobaan ulang, dan tidak ada penjadwalan pengganti pada putaran ini. Sisa pekerjaan berpindah ke penyelesaian susulan sesudah kuota pulih, diorganisasi ulang oleh GRIM/pemilik.

## Yang belum dikerjakan (daftar terbuka persis)

1. Batch 2 untuk segmen 2, 6, 7 (seluruh take batch 1 gugur drift; normalisasi jeda §8.1 tidak terpicu secara sah).
2. Generasi + saring + verifikasi segmen 8–12 (naskah siap).
3. Perbaikan sambungan segmen 3→4 (+9,0% > ambang 8%): satu segmen diulang.
4. Rakitan narasi utuh + peta waktu (`narasi-uji.wav`, `peta-waktu.json` belum dibuat — sengaja, karena narasi utuh tidak ada).
5. Catatan kewajiban §9: SPS absolut + relatif penutup video (segmen 12) — belum tercatat.
6. Pembangunan gaya 05 versi uji (adegan per segmen), manifes render, render chunk 1080p Jalan A oleh agy, gabung, dan campuran audio akhir — belum dimulai.
7. QC G1–G16 atas berkas akhir — belum dijalankan (tidak ada berkas akhir). Status per gerbang tercatat di QC-FORMAT-PANJANG.md §9.1.

## Biaya terukur sampai penghentian

| Tahap | Waktu |
|---|---|
| VO (7 segmen digenerasi: batch 89,8 + saring 202,3 + verifikasi 159,1 dtk) | **451,2 dtk** |
| Render | tidak dijalankan |
| QC | tidak dijalankan |

## Berkas di folder ini

- `naskah-uji.md` — naskah lengkap + sidik jari struktur.
- `LAPORAN-VO-UJI.md` — laporan VO per segmen dari pekerja VO.
- `kerja-vo/` — skrip teradaptasi, take, dan JSON saring/verifikasi per segmen.
