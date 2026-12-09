#!/usr/bin/env python3
"""Porting 28-timeline-rail: rel vertikal (720x1280) -> rel horizontal (1280x720).

Perubahan (seminimal mungkin, mesin & gaya visual tidak diubah):
 1. Kanvas STYLE + atribut canvas + CSS stage: 720x1280 -> 1280x720.
 2. Halaman konten PG: dari tinggi (W x panjang) menjadi lebar (panjang x H);
    kamera menggeser X, bukan Y (SCROLL ditulis ulang dengan pemberhentian
    yang sama pada waktu yang sama, node diratakan ke tengah layar).
 3. Rel: garis vertikal x=92 -> garis horizontal y=560; node berjajar di X;
    kartu pindah ke ATAS rel (dengan batang penghubung), ikon & teks ikut.
 4. Chip odometer tahun: pindah ke pojok kanan atas layar 1280.
 5. Blok takeaway: gradien & dua baris kata disesuaikan ke tinggi 720.
"""
from pathlib import Path

f = Path(__file__).with_name("source.html")
s = f.read_text(encoding="utf-8")

GANTI = [
    # 1. kanvas
    ("aspect-ratio: 720 / 1280; width: min(100%, calc(74vh * 720 / 1280))",
     "aspect-ratio: 1280 / 720; width: min(100%, calc(74vh * 1280 / 720))"),
    ('<canvas id="stage" width="720" height="1280"',
     '<canvas id="stage" width="1280" height="720"'),
    ("W: 720, H: 1280", "W: 1280, H: 720"),
    # 2. konstanta tata letak + tabel scroll (sumbu X)
    ("const Y0 = 420, GAP = 420, X = 92;",
     "const Y0 = 560, GAP = 560, X = 460;"),
    ("const SCROLL = [[0, 0], [1.4, 0], [2.0, Y0 - 520], [3.8, Y0 - 520], [4.4, Y0 + GAP - 520], [6.2, Y0 + GAP - 520], [6.8, Y0 + 2 * GAP - 520], [8.6, Y0 + 2 * GAP - 520], [9.2, Y0 + 3 * GAP - 520], [11.0, Y0 + 3 * GAP - 520], [11.6, Y0 + 3 * GAP - 300], [TL.D, Y0 + 3 * GAP - 300]];",
     "const SCROLL = [[0, 0], [1.4, 0], [2.0, X - 600], [3.8, X - 600], [4.4, X + GAP - 600], [6.2, X + GAP - 600], [6.8, X + 2 * GAP - 600], [8.6, X + 2 * GAP - 600], [9.2, X + 3 * GAP - 600], [11.0, X + 3 * GAP - 600], [11.6, X + 3 * GAP - 640], [TL.D, X + 3 * GAP - 640]];"),
    ("const PG = CM.layer(W, Y0 + 4 * GAP + 400);",
     "const PG = CM.layer(X + 4 * GAP + 400, H);"),
    # 3. content(): judul, rel, node, kartu
    ("wordLine(c, [['THE', TL.title[0]], ['PHONE', TL.title[0] + 0.12]], 44, 150, HEAD(80), C.card, t);",
     "wordLine(c, [['THE', TL.title[0]], ['PHONE', TL.title[0] + 0.12]], 64, 140, HEAD(80), C.card, t);"),
    ("wordLine(c, [['IN', TL.title[1]], ['150', TL.title[1] + 0.1], ['YEARS', TL.title[1] + 0.2]], 44, 236, HEAD(64), C.gold, t);",
     "wordLine(c, [['IN', TL.title[1]], ['150', TL.title[1] + 0.1], ['YEARS', TL.title[1] + 0.2]], 64, 226, HEAD(64), C.gold, t);"),
    ("c.strokeStyle = C.rail; c.lineWidth = 4; c.beginPath(); c.moveTo(X, 300); c.lineTo(X, PG.height - 120); c.stroke();",
     "c.strokeStyle = C.rail; c.lineWidth = 4; c.beginPath(); c.moveTo(140, Y0); c.lineTo(PG.width - 140, Y0); c.stroke();"),
    ("EVENTS.forEach(([yr, s, ic], i) => { const y = Y0 + i * GAP, t0 = TL.cards[i], on = t > t0 - 0.1, cur = on && (i === 3 || t < TL.cards[i + 1] - 0.1), p = ez.back(span(t, t0, t0 + 0.5), 1.4);",
     "EVENTS.forEach(([yr, s, ic], i) => { const x = X + i * GAP, y = Y0, t0 = TL.cards[i], on = t > t0 - 0.1, cur = on && (i === 3 || t < TL.cards[i + 1] - 0.1), p = ez.back(span(t, t0, t0 + 0.5), 1.4);"),
    ("if (cur) { c.fillStyle = rg(c, X, y, 0, 46, [[0, 'rgba(232,176,75,0.7)'], [1, 'rgba(232,176,75,0)']]); c.fillRect(X - 50, y - 50, 100, 100); }",
     "if (cur) { c.fillStyle = rg(c, x, y, 0, 46, [[0, 'rgba(232,176,75,0.7)'], [1, 'rgba(232,176,75,0)']]); c.fillRect(x - 50, y - 50, 100, 100); }"),
    ("c.beginPath(); c.arc(X, y, 14, 0, TAU); c.fill(); c.stroke();",
     "c.beginPath(); c.arc(x, y, 14, 0, TAU); c.fill(); c.stroke();"),
    ("c.translate(0, (1 - p) * -60); c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 24; c.shadowOffsetY = 10; rr(c, 140, y - 120, 540, 240, 26);",
     "c.translate(0, (1 - p) * -40); c.strokeStyle = C.rail; c.lineWidth = 3; c.beginPath(); c.moveTo(x, y - 16); c.lineTo(x, y - 68); c.stroke(); c.shadowColor = 'rgba(0,0,0,0.35)'; c.shadowBlur = 24; c.shadowOffsetY = 10; rr(c, x - 250, y - 320, 500, 250, 26);"),
    ("txt(c, String(yr), 176, y - 40, { f: YR(66), c: C.gold }); const words = s.split(' '); let line = '', ly = y + 20;",
     "txt(c, String(yr), x - 214, y - 240, { f: YR(66), c: C.gold }); const words = s.split(' '); let line = '', ly = y - 180;"),
    ("lines.forEach((l, k) => txt(c, l.trim(), 178, ly + k * 36, { f: BODY(28), c: C.mute }));",
     "lines.forEach((l, k) => txt(c, l.trim(), x - 212, ly + k * 36, { f: BODY(28), c: C.mute }));"),
    ("icon(c, ic, 600, y - 10); c.restore(); });",
     "icon(c, ic, x + 170, y - 210); c.restore(); });"),
    # 4+5. explainer(): geser X, chip odometer, takeaway
    ("const pc = PG.getContext('2d'); content(pc, t); const [sy] = track(SCROLL, t); c.drawImage(PG, 0, -sy);",
     "const pc = PG.getContext('2d'); content(pc, t); const [sx] = track(SCROLL, t); c.drawImage(PG, -sx, 0);"),
    ("rr(c, 500, 40, 190, 76, 18);", "rr(c, W - 230, 40, 190, 76, 18);"),
    ("c.beginPath(); c.rect(500, 40, 190, 76); c.clip();",
     "c.beginPath(); c.rect(W - 230, 40, 190, 76); c.clip();"),
    ("txt(c, String(y), 595, 98, { f: YR(52), c: C.gold, a: 'center' });",
     "txt(c, String(y), W - 135, 98, { f: YR(52), c: C.gold, a: 'center' });"),
    ("c.fillStyle = lg(c, 0, 880, 0, H, [[0, 'rgba(15,42,36,0)'], [0.3, 'rgba(15,42,36,0.95)']]); c.fillRect(0, 880, W, H - 880);",
     "c.fillStyle = lg(c, 0, 400, 0, H, [[0, 'rgba(15,42,36,0)'], [0.3, 'rgba(15,42,36,0.95)']]); c.fillRect(0, 400, W, H - 400);"),
    ("wordLine(c, [['From', TL.take[0]], ['wires', TL.take[0] + 0.1]], 360, 1090, HEAD(64), C.card, t, { a: 'center' }); wordLine(c, [['to', TL.take[1]], ['pockets.', TL.take[1] + 0.12, C.gold]], 360, 1176, HEAD(64), C.card, t, { a: 'center' });",
     "wordLine(c, [['From', TL.take[0]], ['wires', TL.take[0] + 0.1]], W / 2, 520, HEAD(64), C.card, t, { a: 'center' }); wordLine(c, [['to', TL.take[1]], ['pockets.', TL.take[1] + 0.12, C.gold]], W / 2, 606, HEAD(64), C.card, t, { a: 'center' });"),
]

for lama, baru in GANTI:
    if s.count(lama) != 1:
        raise SystemExit(f"POLA GAGAL ({s.count(lama)}x): {lama[:70]}...")
    s = s.replace(lama, baru)
f.write_text(s, encoding="utf-8")
print("porting OK:", len(GANTI), "titik ubah")
