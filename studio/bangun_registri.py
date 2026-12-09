#!/usr/bin/env python3
"""Bangun studio/REGISTRI-GAYA.md dari index.json + style.json clone audit,
digabung peta keluarga/medium dari LAPORAN-AUDIT-VEXY-SKILLS.md."""
import json
from pathlib import Path

AKAR = Path.home() / "workspace/vexy/audit-vexy-skills/prompts/styles"
KELUAR = Path.home() / "workspace/vexy/studio/REGISTRI-GAYA.md"
HARNESS = "~/.local/bin/uv run --with playwright python ~/workspace/vexy/studio/harness/render.py"

# Keluarga Vexy per nomor gaya (dari laporan audit Fase 1, bagian 2)
KELUARGA = {}
for n in (31, 58, 61, 27, 26, 30, 22, 25, 32):
    KELUARGA[n] = "Dongeng / Cerita"
for n in (1, 3, 5, 4, 7, 2, 34, 23, 24, 28, 29, 35, 36, 37,
          8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 56):
    KELUARGA[n] = "Dokumenter / Penjelas"
for n in (60, 59, 62, 41):
    KELUARGA[n] = "Film Pendek / Naratif"
for n in (6, 48, 49, 50, 51, 52, 53, 54, 55, 57,
          38, 39, 40, 42, 43, 44, 45, 46, 47, 33):
    KELUARGA[n] = "Lain-lain (overlay / format pendek / khusus)"

MEDIUM = {  # ringkas, dari style.json family + tabel audit
    "Kinetic Type": "Tipografi kinetik 2D", "Hand-Drawn": "Gambar tangan 2D",
    "Screen and UI": "Layar & UI 2D", "Data": "Data/grafik 2D",
    "Talking Head": "Talking head 2D + footage", "Illustrated": "Ilustrasi 2D",
    "3D": "3D three.js", "Retro": "Retro 2D", "Shorts Format": "Format pendek 2D",
    "Edit Overlay": "Lapisan overlay 2D", "Character Story": "Karakter 2D",
}

idx = json.loads((AKAR / "index.json").read_text(encoding="utf-8"))
baris = []
for e in idx:
    num = int(e["num"])
    sj = json.loads((AKAR / e["path"].split("/")[-1] / "style.json")
                    .read_text(encoding="utf-8")) if False else \
        json.loads((Path.home() / "workspace/vexy/audit-vexy-skills" /
                    e["path"] / "style.json").read_text(encoding="utf-8"))
    three = bool(sj.get("three"))
    landscape = e["canvas"] == "1280x720"
    if three:
        status = "BERAT-3D"
        cara = "mode `panggung` (SwiftShader, lambat) — porting + render berat"
    elif landscape:
        status = "SIAP RENDER"
        cara = "mode `kanvas` langsung"
    else:
        status = "PERLU PORTING"
        cara = "sementara mode `panggung`; 16:9 penuh perlu porting tata letak"
    baris.append((num, e["id"], e["name"], KELUARGA[num],
                  MEDIUM.get(sj.get("family"), sj.get("family", "-")),
                  e["canvas"], status, cara, e["path"]))

siap = sum(1 for b in baris if b[6] == "SIAP RENDER")
port = sum(1 for b in baris if b[6] == "PERLU PORTING")
berat = sum(1 for b in baris if b[6] == "BERAT-3D")

out = []
out.append("# Registri Gaya Vexy — 62 Gaya dari Pustaka Vexy-Skills")
out.append("")
out.append("Sumber: clone `aryarifki/Vexy-Skills` (ekstrak nafay3d.com, atribusi "
           "Nafay 3D wajib dipertahankan) di `~/workspace/vexy/audit-vexy-skills/`. "
           "Semua gaya dirender lewat harness yang sama "
           "(`studio/harness/render.py`, lihat `harness/README.md`).")
out.append("")
out.append(f"Ringkasan status: **{siap} SIAP RENDER** (16:9 bawaan) · "
           f"**{port} PERLU PORTING** (vertikal 2D — bisa langsung dipakai "
           f"lewat mode panggung) · **{berat} BERAT-3D** (three.js, "
           "render SwiftShader lambat).")
out.append("")
out.append("Pola panggilan umum:")
out.append("")
out.append("```bash")
out.append(f"{HARNESS} \\")
out.append("    --gaya ~/workspace/vexy/audit-vexy-skills/<path> \\")
out.append("    --keluar <out.mp4> --durasi 6 [--mode kanvas|panggung]")
out.append("```")
out.append("")
out.append("| # | ID | Nama | Keluarga Vexy | Medium | Aspek bawaan | Status | Cara memanggil |")
out.append("|---|---|---|---|---|---|---|---|")
for num, gid, nama, kel, med, canvas, status, cara, path in baris:
    out.append(f"| {num:02d} | `{gid}` | {nama} | {kel} | {med} | "
               f"{canvas.replace('x', '×')} | {status} | {cara} |")
out.append("")
out.append("Catatan:")
out.append("")
out.append("- **SIAP RENDER** — `--mode kanvas`, keluaran persis 1280×720.")
out.append("- **PERLU PORTING** — `--mode panggung --warna-panggung <warna latar gaya>` "
           "menghasilkan MP4 16:9 hari ini juga; porting tata letak penuh mengikuti "
           "contoh `studio/gaya-port/28-timeline-rail-landscape/` (rel vertikal → "
           "horizontal, 22 titik ubah, `porting.py` terdokumentasi). Gaya yang sudah "
           "diporting didaftarkan di bawah registri ini.")
out.append("- **BERAT-3D** — tetap bisa dirender harness (three.js di-vendor lokal), "
           "tetapi WebGL jatuh ke SwiftShader tanpa GPU: benar, lambat. Jadwalkan "
           "sebagai render latar, bukan interaktif.")
out.append("- Gaya 48–55 dan 57 adalah lapisan overlay di atas footage, dan 38–47 "
           "format pendek vertikal; keduanya tetap terdaftar dan bisa dirender, "
           "tetapi bukan mesin cerita format panjang.")
out.append("")
out.append("## Gaya yang sudah diporting ke 16:9")
out.append("")
out.append("| Gaya | Lokasi porting | Bukti render |")
out.append("|---|---|---|")
out.append("| 28 Timeline Rail | `studio/gaya-port/28-timeline-rail-landscape/` | "
           "`bukti-gaya-28.mp4` |")
out.append("")
KELUAR.write_text("\n".join(out), encoding="utf-8")
print("registri tertulis:", len(baris), "gaya;", siap, "siap,",
      port, "porting,", berat, "berat-3D")
