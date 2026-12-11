# Artifacts Vexy — model per-episode stage-gated

Disetujui Adryan 2026-12-11, dengan tiga koreksi GRIM yang mengikat:

1. `timescale` di manifest adalah **catatan profil, bukan gerbang**.
   `gabung.py` hanya memeriksa codec, lebar, tinggi, dan fps identik antar-chunk.
2. Prune intermediate episode **terbit** selaras aturan 14 hari;
   aset, master, dan arsip **tidak pernah auto-hapus**.
3. Manifest **menunjuk** timeline G19 dan mencatat hash-nya,
   tidak menduplikasi isi timeline. Satu sumber kebenaran per lapisan.

## Struktur

```
artifacts/
├── _shared/                 # cache lintas-episode, TIDAK di-commit
│   ├── hf-cache/            # HYPERFRAMES_CACHE_DIR privat
│   ├── tmp/                 # TMPDIR lokal (pengganti /tmp 512 MB tmpfs)
│   └── media-pool/          # musik/SFX terindeks, CATALOG.tsv
└── <niche-atau-kanal>/
    └── <ep-id>_<slug>/
        ├── manifest.json    # kontrak multi-mesin episode
        ├── 00_plan/         # RESEARCH.md, SCRIPT.md, LINES.tsv, BEATS.tsv, TIMELINE.json (G19)
        ├── 01_audio/        # takes/, VO.wav, VO.tsv, WORDS.tsv, cues.tsv, mix.wav
        ├── 02_assets/       # images/, videos/, hf-komposisi/, STYLE_LOCK, CHARACTERS.json (folder artifact kontinuitas)
        ├── 03_chunks/       # shots/ (001.mp4 + 001.json), bab-01.mp4, ...
        ├── 04_qc/           # contact_sheet.jpg, frame QC, QC_REPORT.md
        └── 05_publish/      # final_1080p30.mp4, thumbnail.jpg, metadata.md, signoff.json
```

Tahap N hanya membaca tahap < N dan menulis ke foldernya sendiri.

## Kontrak manifest.json

- `master_spec`: width/height/fps/codec/profile/audio_sr; `timescale`
  dicatat sebagai `timescale_note` (catatan profil, bukan gerbang gabung).
- `timeline`: `{path, sha256}` menunjuk `00_plan/TIMELINE.json` (G19).
  Isi timeline tidak disalin ke manifest.
- `audio`: path VO/mix + sha256 + durasi.
- `chunks[]`: id, engine (`vox-doc`/`hyperframes`/`remotion`),
  start/end, expected_frames, path, input_hash, output_sha256, status.
  `gabung.py` membaca urutan dari manifest, bukan glob nama berkas,
  dan memverifikasi output_sha256 sebelum stream-copy.
- `qc_gates`: status G1–G20 yang relevan + nilai ukur (mis. offset G4).
- `retention`: kebijakan prune (lihat bawah) + `published_at` dari signoff.
- `cold_archive`: folder Google Drive `Vexy-Artifacts-Arsip`
  (https://drive.google.com/drive/folders/1eIJbwkXpF9ZBmXdhEi-NUo8tC3HEEu7K)
  untuk aset & master sesudah terbit. Unggah hanya dari daftar eksplisit,
  tidak ada unggah biner besar otomatis.

## Aturan operasional

- **Isolasi Git**: `artifacts/*` di-.gitignore kecuali README ini.
  Ekspor ringkas source-of-truth (manifest, 00_plan, QC_REPORT) ke
  `docs/produksi/` bila perlu di-commit.
- **Penulisan atomik**: tulis ke berkas sementara lalu `os.replace()`
  sesudah verifikasi ffprobe lulus.
- **Immutable publish**: sesudah `05_publish/signoff.json` tertulis,
  folder publish read-only secara konvensi; revisi = `05_publish/v2/`.
- **Prune**: hanya intermediate (`03_chunks/`, `01_audio/takes/`,
  frame QC di `04_qc/`) episode yang sudah terbit **> 14 hari**,
  lewat `studio/artifacts/prune_artifacts.py` (dry-run default).
  Aset, master, plan, manifest, dan arsip tidak pernah auto-hapus.
- **Drive**: folder arsip dingin menampung aset & master episode terbit
  agar VM tidak penuh; episode aktif tetap lokal karena render butuh
  akses cepat dan cache bersama.

## Alat

- `python3 studio/artifacts/init_episode.py <niche> <ep-id> <slug> [--title ...]`
- `python3 studio/artifacts/prune_artifacts.py [--apply] [--days 14]`
  (tanpa `--apply` = dry-run, hanya melaporkan)
