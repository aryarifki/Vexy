#!/usr/bin/env python3
"""Preflight otomatis Vexy — gerbang mekanis SEBELUM render penuh HyperFrames.

Lahir 2026-12-12 dari pertanyaan Adryan mengapa Vexy tidak memakai preflight
seperti Wealthnest (wealthnest-tools/tools/preflight.py). Pemicunya cacat
nyata: master V5 Anatomi Pasar lolos gerbang G pasca-render padahal semua
22 segmen memakai tata letak template yang sama (judul kiri, daftar poin
kiri bawah, grafik kanan), tanpa adegan berilustrasi dan tanpa gerakan
kamera. Cacat kelas itu deterministik dari berkas komposisi, jadi wajib
tertangkap dalam hitungan detik sebelum frame pertama dirender, bukan
sesudah render 12 menit selesai.

Yang diperiksa dari komposisi HyperFrames (index.html canvas/DOM) +
manifest.json + timeline episode:
  sidik jari tata letak per segmen/adegan, gerakan kamera per beat,
  ilustrasi + animasi hidup per adegan, daftar poin sebagai panggung,
  teks keluar bingkai (kasar), label sumber/tanggal beat data, lisensi
  aset publishable, beat alignment nyata vs durasi seragam, kepala VO
  bebas bocoran instruksi, transisi senyap batas bab, transisi bab
  sebagai pratinjau bab berikutnya (ilustrasi tidak dipakai ulang,
  keterangan merujuk bab berikutnya), tanpa judul bab
  di frame, tanpa ticker, pointer timeline G19 + hash-nya, dan
  motionmaxxing yang terbukti mesin (perintah Adryan 2026-12-12 17:00
  WIB, blueprint §3): tanpa page chrome, tanpa frame mati beruntun
  >3 frame, tanpa pola deck judul-kiri-kartu-kanan mayoritas, dan
  keterangan tidak duplikat + tanpa teks detail kecil (audit Adryan
  2026-12-12 20:23 WIB, blueprint §3), transisi antarbeat tidak
  menimpa (tumpang tindih ilustrasi/tipografi lama-baru maks 0,10 dtk,
  audit Adryan 2026-12-12 20:31 WIB atas V8), dan tanpa sisa frame
  sesudah jeda bab (audit Adryan 2026-12-12 19:29 WIB).

Status per pemeriksaan: LULUS / GAGAL / TIDAK TERBUKTI (dengan alasan).
Pemeriksaan yang tidak bisa dibuktikan dari berkas dinyatakan TIDAK
TERBUKTI, tidak pernah lulus diam-diam. Kode keluar: 0 = tidak ada
GAGAL, 1 = ada GAGAL, 2 = masukan tidak terbaca.

Bukan pengganti gerbang G1-G20 pasca-render dan bukan penilai rasa:
apakah ilustrasinya terasa hidup, kameranya terasa sinematik, dan
musiknya sesuai vibes tetap mata/telinga Adryan.

Contoh:
  python3 ~/workspace/vexy/studio/preflight.py \
    --episode ~/workspace/vexy/artifacts/anatomi-pasar/ep02_forensik-konsentrasi-empat-emiten \
    --komposisi 02_assets/hf-komposisi
  (--komposisi relatif terhadap episode, atau path absolut folder/index.html)
"""
import argparse, hashlib, json, math, re, statistics, sys, time
from collections import Counter
from pathlib import Path

# Niche adegan: kamera bergerak + ilustrasi wajib per beat (blueprint §4-§6).
NICHE_ADEGAN = {"anatomi-pasar", "sejarah-non-ekonomi", "dokumenter-sejarah",
                "misteri-horor", "dongeng-misteri-horor"}
# Jenis visual yang murni grafik data / kartu UI, bukan adegan berilustrasi.
VISUAL_DATA = {"bars", "bar", "waffle", "grid", "table", "tabel", "timeline",
               "tape", "evidence", "doc", "split", "law", "portal", "closing",
               "chart", "grafik", "kartu", "card"}
# Penanda unsur figuratif/adegan di nama fungsi atau badan komposisi.
POLA_ILUSTRASI = re.compile(
    r"silhouette|siluet|character|karakter|sosok|desk\(|meja|monitor|paperDoc|"
    r"dokumenFisik|tower|menara|building|gedung|landscape|gunung|kapal|pohon|"
    r"orang|warga|investor\(|scene|adegan|draw[A-Z]\w*(?:Scene|Table|Calendar|"
    r"Forensic|Towers|WorkDesk|Landscape|City|Village|Mountain)", re.I)
FRASA_BOCOR = [r"bacakan sebagai", r"sebagai narator", r"nada (tegas|tenang|percaya)",
               r"tempo (sedang|lambat|cepat)", r"artikulasi jelas", r"jeda singkat di setiap"]

hasil = []  # (status, kode, pesan)
def catat(status, kode, pesan): hasil.append((status, kode, pesan))
def lulus(kode, pesan): catat("LULUS", kode, pesan)
def gagal(kode, pesan): catat("GAGAL", kode, pesan)
def takbukti(kode, pesan): catat("TIDAK TERBUKTI", kode, pesan)

# ---------- pembacaan komposisi ----------
def buang_komentar(src):
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    # komentar baris //, kecuali bagian dari URL (://)
    return re.sub(r"(?<!:)//[^\n]*", "", src)

def ekstrak_objek(src, pola_awal):
    """Ambil objek JSON sesudah pola_awal dengan raw_decode (seimbang kurung)."""
    m = re.search(pola_awal, src)
    if not m:
        return None
    i = src.find("{", m.end())
    if i < 0:
        return None
    try:
        obj, _ = json.JSONDecoder().raw_decode(src[i:])
        return obj
    except json.JSONDecodeError:
        return None

def segmen_komposisi(src):
    ep = ekstrak_objek(src, r"const\s+EP\s*=")
    if ep and isinstance(ep.get("segments"), list):
        return ep["segments"], ep.get("duration")
    return None, None

def kunci_kamera(src):
    """Keyframe kamera [t, cx, cy, skala] dari const KEYS=[...] bila ada."""
    m = re.search(r"const\s+KEYS\s*=\s*\[(.*?)\];", src, re.S)
    if not m:
        return []
    kunci = []
    for baris in re.findall(r"\[\s*([\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([\d.]+)\s*\]",
                            m.group(1)):
        kunci.append(tuple(float(x) for x in baris))
    return kunci

def durasi_komposisi(src):
    m = re.search(r'data-duration="([\d.]+)"', src)
    return float(m.group(1)) if m else None

def fungsi_adegan(src):
    """Nama fungsi draw* yang menggambar adegan (bukan primitif/latar/depan)."""
    nama = re.findall(r"function\s+(draw\w+)\s*\(", src)
    return [n for n in nama if n not in ("drawBackground",)]

# ---------- 1. SIDIK JARI TATA LETAK ----------
def nilai_sidik_jari(sidik, pengecualian=None):
    """Aturan inti: pola tata letak sama >2 segmen berturut-turut ATAU
    mayoritas (>50%) segmen berbagi pola yang sama = GAGAL, kecuali gaya
    niche memang menuntutnya dan dinyatakan eksplisit di manifest.
    Mengembalikan (lulus: bool, pesan: str)."""
    n = len(sidik)
    if n == 0:
        return False, "tidak ada segmen/adegan yang bisa disidik jari"
    hitung = Counter(sidik)
    pola, terbanyak = hitung.most_common(1)[0]
    rentet = maks = 1
    for a, b in zip(sidik, sidik[1:]):
        rentet = rentet + 1 if a == b else 1
        maks = max(maks, rentet)
    mayoritas = terbanyak > n / 2 and n >= 4
    if pengecualian and (maks > 2 or mayoritas):
        return True, (f"pola '{pola}' berulang {terbanyak}/{n} segmen (rentet maks {maks}) "
                      f"tetapi dinyatakan eksplisit di manifest: {pengecualian}")
    if maks > 2:
        return False, (f"pola tata letak '{pola}' berulang {maks} segmen berturut-turut "
                       f"({terbanyak}/{n} segmen total); template tetap antar segmen")
    if mayoritas:
        return False, (f"mayoritas segmen ({terbanyak}/{n}) berbagi pola tata letak "
                       f"yang sama '{pola}'")
    return True, (f"{len(hitung)} pola tata letak berbeda untuk {n} segmen/adegan, "
                  f"rentet sama terpanjang {maks}")

def sidik_jari_segmen(src, segmen):
    """Sidik jari per segmen dari struktur render komposisi canvas.

    Bila satu fungsi frame(seg,...) menggambar semua segmen dengan jangkar
    tetap (judul di x tetap, daftar poin di y tetap, visual di px/py tetap),
    semua segmen berbagi sidik jari yang sama apa pun jenis grafiknya —
    persis cacat V5. Bila segmen membawa field layout/scene sendiri, itu
    yang dipakai."""
    if all(s.get("layout") or s.get("scene") or s.get("adegan") for s in segmen):
        return [str(s.get("layout") or s.get("scene") or s.get("adegan")) for s in segmen]
    jangkar = []
    m = re.search(r"txt\(ln,\s*(\d+),", src)
    if m: jangkar.append(f"judul-x{m.group(1)}")
    m = re.search(r"let\s+ly\s*=\s*(\d+)", src)
    if m: jangkar.append(f"poin-y{m.group(1)}")
    m = re.search(r"px\s*=\s*(\d+),\s*py\s*=\s*(\d+)", src)
    if m: jangkar.append(f"visual-{m.group(1)},{m.group(2)}")
    satu_frame = bool(re.search(r"function\s+frame\s*\(\s*seg", src))
    if satu_frame and jangkar:
        pola = "frame-tunggal[" + "+".join(jangkar) + "]"
        return [pola] * len(segmen)
    return None  # struktur tidak terbaca -> TIDAK TERBUKTI, bukan lulus

def periksa_sidik_jari(src, segmen, manifest):
    pengecualian = (manifest.get("pengecualian_tata_letak")
                    or manifest.get("layout_exception"))
    if segmen:
        sidik = sidik_jari_segmen(src, segmen)
        if sidik is None:
            takbukti("TATA-LETAK", "struktur render per segmen tidak terbaca dari komposisi; "
                     "sidik jari tata letak tidak bisa dibuktikan mesin")
            return
    else:
        adegan = fungsi_adegan(src)
        if not adegan:
            takbukti("TATA-LETAK", "tidak ada daftar segmen maupun fungsi adegan draw* "
                     "di komposisi; sidik jari tidak bisa dibuktikan")
            return
        sidik = adegan  # tiap adegan fungsi gambarnya sendiri = pola berbeda
    ok, pesan = nilai_sidik_jari(sidik, pengecualian)
    (lulus if ok else gagal)("TATA-LETAK", pesan)

# ---------- 2. GERAKAN KAMERA ----------
def periksa_kamera(src, segmen, durasi, niche):
    kunci = kunci_kamera(src)
    gsap_kamera = bool(re.search(
        r"gsap\.(to|fromTo|timeline)[^;]{0,300}(camera|kamera|stage|world|dunia)",
        src, re.I | re.S)) or "data-camera" in src
    wajib = niche in NICHE_ADEGAN
    if kunci:
        jarak = sum(math.hypot(b[1] - a[1], b[2] - a[2]) for a, b in zip(kunci, kunci[1:]))
        skala = sum(abs(math.log(b[3] / a[3])) for a, b in zip(kunci, kunci[1:]))
        celah_maks = max((b[0] - a[0] for a, b in zip(kunci, kunci[1:])), default=0)
        cakupan = kunci[-1][0] - kunci[0][0]
        drift = bool(re.search(r"drift|tidak pernah diam|Math\.sin\(t\*", src))
        if jarak < 50 and skala < 0.05:
            gagal("KAMERA", f"{len(kunci)} keyframe kamera tetapi nyaris tidak bergerak "
                  f"(jarak total {jarak:.0f}px dunia, perubahan skala log {skala:.2f})")
            return
        pesan = (f"kamera berkeyframe {len(kunci)} titik, jarak tempuh {jarak:.0f}px dunia, "
                 f"perubahan skala log total {skala:.2f}, celah keyframe terpanjang "
                 f"{celah_maks:.1f}dtk, mencakup {cakupan:.1f}dtk"
                 + (", drift kontinu ada" if drift else ""))
        if durasi and cakupan < durasi * 0.9:
            gagal("KAMERA", pesan + f" — tidak mencakup durasi komposisi {durasi:.1f}dtk")
        elif celah_maks > 20 and not drift:
            gagal("KAMERA", pesan + " — ada beat >20dtk tanpa keyframe/drift kamera")
        else:
            lulus("KAMERA", pesan)
        return
    if gsap_kamera:
        takbukti("KAMERA", "tween kamera GSAP terdeteksi tetapi besar geraknya per beat "
                 "tidak bisa diukur dari berkas; verifikasi visual tetap wajib")
        return
    if wajib:
        n = len(segmen) if segmen else 0
        gagal("KAMERA", f"tidak ada sistem kamera (keyframe/tween kamera) di komposisi; "
              f"niche adegan '{niche}' mewajibkan gerakan kamera tiap beat"
              + (f" — {n} segmen tanpa kamera" if n else ""))
    else:
        takbukti("KAMERA", f"tidak ada sistem kamera terdeteksi; niche '{niche}' bukan "
                 "niche adegan wajib kamera, vonis gerak di mata Adryan")

# ---------- 3. ILUSTRASI + ANIMASI HIDUP ----------
def periksa_ilustrasi(src, segmen, niche):
    wajib = niche in NICHE_ADEGAN
    figuratif = sorted(set(POLA_ILUSTRASI.findall(src)))
    media = re.findall(r"<(img|video)\b[^>]*\bsrc=", src)
    if segmen:
        tanpa = [s.get("index", i) for i, s in enumerate(segmen)
                 if str(s.get("visual", "")).lower() in VISUAL_DATA
                 and not (s.get("ilustrasi") or s.get("scene") or s.get("adegan"))]
        if tanpa and wajib:
            gagal("ILUSTRASI", f"{len(tanpa)}/{len(segmen)} segmen hanya grafik data/kartu UI "
                  f"tanpa adegan berilustrasi terdaftar (segmen {tanpa[:8]}"
                  f"{'…' if len(tanpa) > 8 else ''}); jenis visual: "
                  f"{sorted(set(str(s.get('visual')) for s in segmen))}")
        elif tanpa:
            takbukti("ILUSTRASI", f"{len(tanpa)}/{len(segmen)} segmen grafik data tanpa "
                     "ilustrasi terdaftar; niche ini tidak mewajibkan adegan")
        else:
            lulus("ILUSTRASI", f"semua {len(segmen)} segmen punya ilustrasi/adegan terdaftar")
    elif figuratif or media:
        lulus("ILUSTRASI", f"unsur adegan berilustrasi terdeteksi: "
              f"{', '.join(figuratif[:8])}" + (f"; media {len(media)} berkas" if media else ""))
    elif wajib:
        gagal("ILUSTRASI", "tidak ada unsur ilustrasi/adegan figuratif maupun media "
              f"di komposisi niche adegan '{niche}'")
    else:
        takbukti("ILUSTRASI", "unsur ilustrasi tidak terdeteksi dari berkas")
    # animasi hidup: gerak fungsi waktu, bukan hanya fade masuk
    hidup = len(re.findall(r"Math\.sin\(t\*|Math\.cos\(t\*|lineDashOffset\s*=\s*-t|"
                           r"%\s*1\)|repeat\s*:\s*-1|yoyo\s*:\s*true", src))
    if hidup >= 3:
        lulus("ANIMASI-HIDUP", f"{hidup} pola gerak fungsi-waktu (aliran/osilasi/dash) di komposisi")
    elif hidup:
        takbukti("ANIMASI-HIDUP", f"hanya {hidup} pola gerak fungsi-waktu; hidup tidaknya "
                 "adegan tidak terbukti dari berkas")
    else:
        gagal("ANIMASI-HIDUP", "tidak ada gerak fungsi-waktu; adegan berpotensi diam total")

# ---------- 4. DAFTAR POIN SEBAGAI PANGGUNG ----------
def periksa_poin(src, segmen):
    if segmen:
        berpoin = [s for s in segmen if len(s.get("lines") or s.get("poin") or []) >= 2]
        penanda = bool(re.search(r"rect\(90\+slide|marker|bullet|penanda poin", src))
        if len(berpoin) > len(segmen) / 2:
            gagal("POIN-PANGGUNG", f"{len(berpoin)}/{len(segmen)} segmen berpanggung daftar "
                  f"poin (lines ≥2 per segmen{', penanda poin digambar' if penanda else ''}); "
                  "format dokumenter panjang dilarang berpanggung bullet list")
            return
        lulus("POIN-PANGGUNG", f"hanya {len(berpoin)}/{len(segmen)} segmen berdaftar poin")
        return
    if re.search(r"<ul\b|<li\b", src):
        gagal("POIN-PANGGUNG", "daftar <ul>/<li> tampil di komposisi dokumenter panjang")
    else:
        lulus("POIN-PANGGUNG", "tidak ada daftar poin sebagai panggung; teks berupa label adegan")

# ---------- 5. TEKS KELUAR BINGKAI (KASAR) ----------
def periksa_teks(src, segmen):
    penjaga = bool(re.search(r"function\s+fit\(|measureText", src))
    luber = []
    if segmen:
        for s in segmen:
            for ln in (s.get("headline") or "").split("\n"):
                # kasar: Archivo Black ±0,62em per glif pada 62px, kotak 650px
                if len(ln) * 62 * 0.62 > 650 and not penjaga:
                    luber.append(f"segmen {s.get('index')} judul '{ln}'")
            for ln in s.get("lines") or []:
                if len(ln) * 33 * 0.52 > 740 and not re.search(r"function\s+wrap\(", src):
                    luber.append(f"segmen {s.get('index')} poin '{ln}'")
    else:
        for teks in re.findall(r'plate\([^,]+,[^,]+,"([^"]+)",\s*(\d+)', src):
            if len(teks[0]) * int(teks[1]) * 0.62 > 1920:
                luber.append(f"label '{teks[0]}'")
    if luber:
        gagal("TEKS-BINGKAI", "teks berpotensi keluar kotaknya (estimasi kasar): "
              + "; ".join(luber[:6]))
    else:
        lulus("TEKS-BINGKAI", "estimasi kasar lebar teks muat"
              + (" dan penjaga fit/measureText ada di komposisi" if penjaga else "")
              + "; ketepatan glif tetap sapu teks G1/G2 pasca-render")

# ---------- 6. LABEL SUMBER/TANGGAL BEAT DATA ----------
def periksa_label(src, segmen):
    pola_sumber = re.compile(r"sumber|pengumuman|resmi|data resmi|\b20\d\d\b|"
                             r"\d{1,2}\s+(Jan|Feb|Mar|Apr|Mei|Jun|Jul|Agu|Sep|Okt|Nov|Des)", re.I)
    if segmen:
        global_label = bool(re.search(r'"[^"]*(Sumber:|sumber:)[^"]*"', src))
        tanpa = []
        for s in segmen:
            teks = " ".join([s.get("headline") or "", s.get("stat") or ""]
                            + list(s.get("lines") or []))
            if re.search(r"\d\s*%|\d{2,}", teks) and not pola_sumber.search(teks) \
                    and not global_label:
                tanpa.append(s.get("index"))
        if tanpa:
            gagal("LABEL-SUMBER", f"segmen berangka tanpa label sumber/tanggal: {tanpa}")
        else:
            lulus("LABEL-SUMBER", "setiap segmen berangka memuat sumber/tanggal di teksnya"
                  + (" atau footer sumber global" if global_label else ""))
        return
    label = re.findall(r'plate\([^,]+,[^,]+,"([^"]+)"', src)
    bersumber = [t for t in label if pola_sumber.search(t)]
    if bersumber:
        takbukti("LABEL-SUMBER", f"label sumber/tanggal ada di komposisi ({bersumber[:3]}) "
                 "tetapi keterikatan per beat data tidak bisa dibuktikan tanpa daftar segmen")
    else:
        gagal("LABEL-SUMBER", "tidak ada label sumber/tanggal sama sekali di komposisi")

# ---------- 7. LISENSI ASET ----------
def periksa_lisensi(episode, manifest):
    entri = []
    for a in manifest.get("assets") or []:
        path = a.get("path", "")
        berkas = episode / path
        if path.endswith(".json") and berkas.exists():
            try:
                data = json.loads(berkas.read_text())
                entri += data.get("aset") or data.get("assets") or []
                continue
            except Exception:
                pass
        entri.append(a)
    if not entri:
        takbukti("LISENSI", "manifest tidak mendaftarkan aset; lisensi tidak terbukti")
        return
    buruk = [a.get("id") or a.get("path") or "?" for a in entri
             if a.get("publishable") is not True or not (a.get("lisensi") or a.get("license"))]
    if buruk:
        gagal("LISENSI", f"{len(buruk)}/{len(entri)} aset final belum publishable/berlisensi "
              f"tercatat: {buruk[:8]}")
    else:
        lulus("LISENSI", f"semua {len(entri)} aset terdaftar publishable dengan lisensi tercatat")

# ---------- 8. BEAT ALIGNMENT NYATA ----------
def periksa_alignment(src, segmen, timeline):
    durasi = []
    if segmen:
        durasi = [s["end"] - s["start"] for s in segmen
                  if isinstance(s.get("end"), (int, float))
                  and isinstance(s.get("start"), (int, float))]
    kunci = kunci_kamera(src)
    if not durasi and len(kunci) >= 3:
        durasi = [b[0] - a[0] for a, b in zip(kunci, kunci[1:])]
    elif not durasi and timeline and timeline.get("segments"):
        durasi = [s["end"] - s["start"] for s in timeline["segments"]
                  if isinstance(s.get("end"), (int, float))]
    if len(durasi) < 3:
        takbukti("ALIGNMENT", "durasi beat tidak cukup terbaca untuk menilai keseragaman")
        return
    rerata = statistics.mean(durasi)
    simpangan = statistics.pstdev(durasi)
    seragam = sum(1 for d in durasi if abs(d - rerata) < 0.05)
    if simpangan < 0.05 or seragam > len(durasi) * 0.8:
        gagal("ALIGNMENT", f"durasi beat nyaris seragam (rerata {rerata:.2f}dtk, "
              f"simpangan {simpangan:.3f}dtk); beat wajib dari alignment VO nyata")
    else:
        lulus("ALIGNMENT", f"durasi {len(durasi)} beat bervariasi alami "
              f"(rerata {rerata:.1f}dtk, simpangan {simpangan:.1f}dtk, "
              f"rentang {min(durasi):.1f}–{max(durasi):.1f}dtk)")

# ---------- 9. KEPALA VO BEBAS BOCORAN ----------
def periksa_kepala_vo(timeline):
    kepala = (timeline or {}).get("kepala_vo")
    if not kepala:
        takbukti("KEPALA-VO", "transkrip kepala VO tidak tersedia di timeline; "
                 "kebocoran instruksi tidak terbukti bersih")
        return
    bocor = []
    for seg_id, v in kepala.items():
        teks = (v.get("kepala_asr") or "") if isinstance(v, dict) else str(v)
        if isinstance(v, dict) and v.get("bocor_instruksi"):
            bocor.append(f"{seg_id} ditandai bocor di timeline")
        for pola in FRASA_BOCOR:
            if re.search(pola, teks, re.I):
                bocor.append(f"{seg_id} memuat frasa instruksi '{pola}'")
    if bocor:
        gagal("KEPALA-VO", "; ".join(bocor[:6]))
    else:
        lulus("KEPALA-VO", f"kepala {len(kepala)} take bebas frasa instruksi gaya TTS "
              "(cek kebocoran, bukan audit kualitas VO)")

# ---------- 10. TRANSISI SENYAP + JUDUL BAB + TICKER ----------
def periksa_transisi(src, segmen, durasi):
    if segmen:
        batas = [s for s in segmen if s.get("gap_kind") == "chapter"]
        pendek = [s.get("index") for s in batas if (s.get("gap_after") or 0) < 3]
        if batas and not pendek:
            lulus("TRANSISI-SENYAP", f"{len(batas)} batas bab bertransisi "
                  f"{sorted(set(s.get('gap_after') for s in batas))}dtk terdaftar")
        elif batas:
            gagal("TRANSISI-SENYAP", f"batas bab bertransisi <3dtk: segmen {pendek}")
        else:
            takbukti("TRANSISI-SENYAP", "tidak ada batas bab terdaftar di segmen komposisi")
        return
    m = re.search(r"t\s*>=\s*([\d.]+)\).{0,400}?(dim|meredup|swell)", src, re.S)
    if m and durasi and float(m.group(1)) < durasi:
        lulus("TRANSISI-SENYAP", f"transisi redup/swell terdaftar mulai {m.group(1)}dtk "
              f"dalam cakupan komposisi {durasi:.1f}dtk (cakupan sampel, bukan seluruh episode)")
    else:
        takbukti("TRANSISI-SENYAP", "transisi senyap batas bab tidak terbaca dari komposisi")

# ---------- 10b. TRANSISI = PRATINJAU BAB BERIKUTNYA ----------
def nilai_transisi_pratinjau(transisi):
    """transisi: list (ilustrasi, keterangan) per gap bab, outro dikecualikan.
    Aturan Adryan 2026-12-12: ilustrasi transisi mengikuti bab berikutnya,
    satu ilustrasi dipakai ulang untuk semua gap = cacat (V7: satu donut
    untuk tujuh transisi, hanya angka/label berganti).
    Mengembalikan (status_ilustrasi, pesan, status_keterangan, pesan_ket)."""
    n = len(transisi)
    if n == 0:
        return ("TIDAK TERBUKTI", "tidak ada transisi bab terbaca dari komposisi",
                "TIDAK TERBUKTI", "keterangan transisi tidak terbaca")
    ilustrasi = [str(t[0]) if t[0] else "(tanpa ilustrasi pratinjau terdaftar)"
                 for t in transisi]
    hitung = Counter(ilustrasi)
    terbanyak = hitung.most_common(1)[0][1]
    if n >= 2 and len(hitung) == 1:
        st, pesan = ("GAGAL", f"satu ilustrasi transisi yang sama dipakai ulang untuk "
                     f"semua {n} gap bab ('{ilustrasi[0]}'); transisi wajib pratinjau "
                     "bab berikutnya dengan ilustrasi mengikuti materinya")
    elif n >= 4 and terbanyak > n / 2:
        st, pesan = ("GAGAL", f"ilustrasi transisi '{hitung.most_common(1)[0][0]}' dipakai "
                     f"{terbanyak}/{n} gap bab (mayoritas); pratinjau bab berikutnya "
                     "tidak boleh didominasi satu ilustrasi")
    elif n == 1:
        st, pesan = ("TIDAK TERBUKTI", "hanya satu transisi bab; pemakaian ulang "
                     "ilustrasi tidak bisa dinilai")
    else:
        st, pesan = ("LULUS", f"{len(hitung)} ilustrasi pratinjau berbeda untuk "
                     f"{n} transisi bab: {sorted(hitung)}")
    # Keputusan Adryan 2026-12-12 19:31 WIB: kata "Selanjutnya" dilarang
    # di transisi antar bab (video memang lanjut); hanya boleh di akhir
    # video series. Keterangan cukup isi bab berikutnya itu sendiri.
    ket = [str(t[1] or "").strip() for t in transisi]
    terlarang = [k for k in ket if re.search(r"\bselanjutnya\b", k, re.I)]
    terisi = [k for k in ket if k]
    if terlarang:
        stk, pesank = ("GAGAL", f"{len(terlarang)}/{n} keterangan transisi memakai kata "
                       "'Selanjutnya' di jeda antar bab; dilarang sejak keputusan "
                       "Adryan 2026-12-12 19:31 WIB, cukup keterangan isi bab "
                       "berikutnya itu sendiri")
    elif len(terisi) == n:
        stk, pesank = ("LULUS", f"semua {n} keterangan transisi terisi isi bab "
                       "berikutnya tanpa kata 'Selanjutnya' (kesesuaian isi "
                       "dengan bab sesudahnya dinilai mata Adryan)")
    elif terisi:
        stk, pesank = ("TIDAK TERBUKTI", f"hanya {len(terisi)}/{n} transisi berketerangan "
                       "isi bab berikutnya; sisanya tanpa keterangan terbaca")
    else:
        stk, pesank = ("TIDAK TERBUKTI", "tidak ada keterangan transisi terbaca dari "
                       "berkas; pratinjau bab berikutnya dinilai mata Adryan")
    return st, pesan, stk, pesank

def transisi_komposisi(src, segmen, durasi):
    """Kumpulkan (ilustrasi, keterangan) transisi bab dari komposisi.
    Jalur canvas: beat gap SCENES["gap"](..., {"preview": ..., "keterangan": ...});
    beat gap terakhir yang berakhir di ujung komposisi adalah outro, bukan
    transisi bab, jadi dikecualikan. Jalur segmen: field transisi_* pada
    segmen gap_kind chapter."""
    transisi = []
    for baris in src.splitlines():
        if 'SCENES["gap"]' not in baris and "SCENES['gap']" not in baris:
            continue
        m_end = re.search(r"end:\s*([\d.]+)", baris)
        if durasi and m_end and float(m_end.group(1)) >= durasi - 0.5:
            continue  # outro penutup, bukan pratinjau bab berikutnya
        m_prev = re.search(r'"preview"\s*:\s*"([^"]+)"', baris)
        m_ket = re.search(r'"keterangan"\s*:\s*"([^"]*)"', baris)
        transisi.append((m_prev.group(1) if m_prev else None,
                         m_ket.group(1) if m_ket else ""))
    if not transisi and segmen:
        for s in segmen:
            if s.get("gap_kind") == "chapter":
                transisi.append((s.get("transisi_ilustrasi") or s.get("preview"),
                                 s.get("transisi_keterangan") or s.get("keterangan") or ""))
    return transisi

def periksa_transisi_pratinjau(src, segmen, durasi):
    st, pesan, stk, pesank = nilai_transisi_pratinjau(
        transisi_komposisi(src, segmen, durasi))
    catat(st, "TRANSISI-PRATINJAU", pesan)
    catat(stk, "TRANSISI-KETERANGAN", pesank)

def periksa_judul_ticker(src):
    teks = re.findall(r'"([^"\n]{2,80})"', src)
    judul_bab = [t for t in teks if re.match(r"\s*(bab|chapter)\s+\d+", t, re.I)]
    if judul_bab:
        gagal("JUDUL-BAB", f"judul bab tampil di frame: {judul_bab[:4]}")
    else:
        lulus("JUDUL-BAB", "tidak ada teks judul bab yang digambar di frame")
    if re.search(r"marquee|ticker", src, re.I):
        gagal("TICKER", "unsur ticker/marquee terdeteksi di komposisi")
    else:
        lulus("TICKER", "tidak ada ticker teks berjalan di komposisi")

# ---------- 12. MOTIONMAXXING: PAGE CHROME / FRAME MATI / POLA DECK ----------
# Perintah Adryan 2026-12-12 17:00 WIB: motionmaxxing berlaku semua proyek,
# semua format dan gaya Vexy (blueprint §3). Di sini hanya bagian yang
# terbukti mesin dari berkas komposisi. Aturan rasa motionmaxxing lain
# (ease mendarat/pergi, tidak tumbuh dari nol, potong saat bergerak,
# transform > fade, latar bertekstur, satu hero, end hold 0,6-1,4 dtk,
# gerakan median ~10 frame) tidak dibuktikan preflight dan tetap mata
# Adryan; ketiadaannya di sini bukan lulus diam-diam atas aturan itu.
# Pengecualian sadar (blueprint §3): label sumber data wajib tampil bukan
# page chrome, keterangan isi bab berikutnya bukan page chrome,
# transisi senyap antar bab bukan frame mati, karaoke per kata video lirik
# bukan frame mati/fade di mana-mana.
PENGECUALIAN_CHROME = re.compile(r"sumber\s*:|label sumber|selanjutnya", re.I)

def _string_literal(src):
    return re.findall(r'"([^"\n]{1,120})"|\'([^\'\n]{1,120})\'', src)

def temuan_page_chrome(src, segmen):
    """Page chrome motionmaxxing dari teks/struktur komposisi.
    Mengembalikan daftar temuan (jenis, rincian). Label sumber data dan
    keterangan isi bab berikutnya dikecualikan terang-terangan."""
    temuan = []
    # (1) kicker/eyebrow di atas headline: field beat/segmen non-kosong,
    #     atau kelas/id DOM kicker/eyebrow.
    for nama in ("kicker", "eyebrow"):
        nilai = [v for v in re.findall(rf'\b{nama}\s*:\s*"([^"]*)"', src)
                 if v.strip() and not PENGECUALIAN_CHROME.search(v)]
        if segmen:
            nilai += [str(s[nama]) for s in segmen
                      if s.get(nama) and not PENGECUALIAN_CHROME.search(str(s[nama]))]
        if nilai:
            temuan.append((f"{nama} di atas headline",
                           f"{len(nilai)} beat/segmen berkicker non-kosong, "
                           f"mis. {nilai[:3]}"))
        elif re.search(rf'(class|id)\s*=\s*"[^"]*\b{nama}\b', src):
            temuan.append((f"{nama} di atas headline", f"unsur DOM .{nama} di komposisi"))
    # (2) counter "NN / NN" dan timecode sebagai teks tampil berdiri sendiri.
    for ganda in _string_literal(src):
        teks = (ganda[0] or ganda[1]).strip()
        if PENGECUALIAN_CHROME.search(teks):
            continue
        m = re.fullmatch(r"(\d{1,2})(\s*)/(\s*)(\d{1,2})", teks)
        if m and (m.group(1).startswith("0") or m.group(4).startswith("0")
                  or m.group(2) or m.group(3)):
            temuan.append(("counter halaman", f'teks "{teks}"'))
        elif re.fullmatch(r"\d{1,2}:\d{2}(:\d{2}){0,2}", teks):
            temuan.append(("timecode", f'teks "{teks}"'))
    for nama in ("counter", "pageCounter", "slideCounter", "timecode",
                 "cornerLabel", "progressBar", "episodeProgress"):
        if re.search(rf'\b{nama}\b', src):
            temuan.append((f"unsur {nama}", f"penanda {nama} di struktur komposisi"))
    if re.search(r'(class|id)\s*=\s*"[^"]*\b(progress-bar|corner-label|page-counter)\b', src):
        temuan.append(("progress bar/label sudut DOM", "kelas/id chrome di komposisi"))
    # (3) progress bar episode: lebar sebanding t/durasi total.
    if re.search(r"(rect|fillRect)\([^)]*\bt\s*/\s*(DUR|duration|total\w*)", src):
        temuan.append(("progress bar episode",
                       "lebar batang sebanding t/durasi total digambar di frame"))
    # (4) label sudut: teks kapital kecil di strip atas dekat tepi, di atas
    #     headline. Label sumber/keterangan bab berikutnya dikecualikan di atas.
    for teks, x, y, sisa in re.findall(
            r'txt\(\s*"([^"]{4,80})"\s*,\s*(\d+)\s*,\s*(\d+)\s*,([^)]{0,60})\)', src):
        x, y = int(x), int(y)
        huruf = [ch for ch in teks if ch.isalpha()]
        kapital = huruf and sum(ch.isupper() for ch in huruf) / len(huruf) > 0.8
        ukuran = re.search(r"\((\d+)\)|(\d+)px", sisa)
        kecil = (not ukuran) or int(ukuran.group(1) or ukuran.group(2)) <= 32
        if 24 <= y <= 72 and (40 <= x <= 160 or x >= 1600) and kapital and kecil \
                and not PENGECUALIAN_CHROME.search(teks):
            temuan.append(("label sudut", f'teks "{teks}" di ({x},{y})'))
    # rapikan duplikat jenis+rincian yang sama
    unik, terlihat = [], set()
    for t in temuan:
        if t not in terlihat:
            terlihat.add(t); unik.append(t)
    return unik

def periksa_page_chrome(src, segmen):
    temuan = temuan_page_chrome(src, segmen)
    if temuan:
        gagal("PAGE-CHROME", "page chrome motionmaxxing terdeteksi: "
              + "; ".join(f"{j} ({r})" for j, r in temuan[:6])
              + " — label sumber data dan keterangan bab berikutnya sudah dikecualikan")
    else:
        lulus("PAGE-CHROME", "tidak ada label sudut/counter \"NN / NN\"/timecode/"
              "kicker/progress bar terdeteksi dari teks/struktur komposisi "
              "(label sumber dan keterangan bab berikutnya dikecualikan)")

def _badan_fungsi(src, nama):
    m = re.search(rf"function\s+{nama}\s*\([^)]*\)\s*\{{", src)
    if not m:
        return ""
    i, kedalaman = m.end(), 1
    while i < len(src) and kedalaman:
        kedalaman += {"{": 1, "}": -1}.get(src[i], 0)
        i += 1
    return src[m.end():i]

def gerak_kontinu_latar_kamera(src):
    """Gerak fungsi-waktu kontinu pada latar/kamera yang dipanggil render:
    frame berubah tiap frame secara konstruksi. Ini membuktikan tidak ada
    frame mati literal, bukan kualitas gerak hero-nya."""
    for nama in ("background", "drawBackground", "base", "camera", "kamera"):
        badan = _badan_fungsi(src, nama)
        if badan and re.search(r"Math\.(sin|cos)\(t\*|\(t\*[\d.]+\)\s*%|"
                               r"lineDashOffset\s*=\s*-t|\bt\*[\d.]+\s*%", badan) \
                and len(re.findall(rf"\b{nama}\s*\(", src)) >= 2:
            return nama
    return None

def nilai_frame_mati(interval_gerak, durasi, pengecualian=(), kontinu=None,
                     ambang=3 / 30):
    """Rentang tanpa gerak >3 frame @30fps di luar pengecualian terdaftar
    (transisi senyap antar bab, end hold) = GAGAL bila terbukti dari data
    gerak/keyframe; data tidak cukup = TIDAK TERBUKTI, bukan lulus."""
    if not durasi or durasi <= 0:
        return "TIDAK TERBUKTI", "durasi komposisi tidak terbaca; frame mati tidak terbukti"
    if kontinu:
        return ("LULUS", f"gerak fungsi-waktu kontinu pada {kontinu}() yang dipanggil "
                "render; frame tidak identik beruntun >3 frame secara konstruksi "
                "(kualitas gerak hero tetap mata Adryan, bukan dibuktikan di sini)")
    if not interval_gerak:
        return ("TIDAK TERBUKTI", "tidak ada data gerak/keyframe yang cukup di berkas "
                "komposisi untuk membuktikan atau menyangkal frame mati >3 frame")
    tertutup = sorted([(max(0.0, a), min(durasi, b)) for a, b in
                       list(interval_gerak) + list(pengecualian) if b > a])
    celah, ujung = [], 0.0
    for a, b in tertutup:
        if a - ujung > ambang + 1e-9:
            celah.append((ujung, a))
        ujung = max(ujung, b)
    if durasi - ujung > ambang + 1e-9:
        celah.append((ujung, durasi))
    if celah:
        terpanjang = sorted(celah, key=lambda c: c[1] - c[0], reverse=True)[:4]
        return ("GAGAL", "rentang tanpa perubahan gerak >3 frame @30fps di luar "
                "transisi senyap/end hold terdaftar: "
                + ", ".join(f"{a:.2f}-{b:.2f}dtk ({b-a:.2f}dtk)" for a, b in terpanjang))
    return ("LULUS", f"data gerak/keyframe menutup {durasi:.1f}dtk tanpa rentang "
            "diam >3 frame di luar pengecualian terdaftar")

def interval_pengecualian_frame(src, segmen, durasi):
    """Transisi senyap antar bab + end hold maks 1,4 dtk (motionmaxxing)."""
    interval = []
    if segmen:
        for s in segmen:
            if s.get("gap_kind") == "chapter" and s.get("end") is not None:
                interval.append((s.get("vo_end") or s.get("start") or 0, s["end"]))
    for baris in src.splitlines():
        if 'SCENES["gap"]' in baris or "SCENES['gap']" in baris:
            m = re.search(r"\{start:\s*([\d.]+)\s*,\s*end:\s*([\d.]+)", baris)
            if m:
                interval.append((float(m.group(1)), float(m.group(2))))
    if durasi:
        interval.append((max(0.0, durasi - 1.4), durasi))  # end hold 0,6-1,4 dtk
    return interval

def periksa_frame_mati(src, segmen, durasi, manifest):
    gaya = str(manifest.get("gaya") or manifest.get("style") or manifest.get("aturan_prompt") or "")
    if re.search(r"lirik", gaya, re.I) \
            or manifest.get("pengecualian_frame_mati"):
        takbukti("FRAME-MATI", "karaoke per kata video lirik / pengecualian frame-mati "
                 "terdaftar di manifest adalah pengecualian sadar motionmaxxing "
                 "(blueprint §3); hidupnya gerak ilustrasi dinilai mata Adryan, "
                 "bukan lulus mesin")
        return
    kunci = kunci_kamera(src)
    interval = [(a[0], b[0]) for a, b in zip(kunci, kunci[1:]) if a[1:] != b[1:]]
    # keyframe identik beruntun adalah data diam eksplisit; gerak lain yang
    # tidak terpetakan waktunya membuat vonis mati tidak terbukti.
    hidup_lain = len(re.findall(r"Math\.sin\(t\*|Math\.cos\(t\*|"
                                r"lineDashOffset\s*=\s*-t|repeat\s*:\s*-1", src))
    status, pesan = nilai_frame_mati(
        interval, durasi, interval_pengecualian_frame(src, segmen, durasi),
        kontinu=gerak_kontinu_latar_kamera(src))
    if status == "GAGAL" and hidup_lain:
        status, pesan = ("TIDAK TERBUKTI",
                         pesan + f" — tetapi ada {hidup_lain} pola gerak fungsi-waktu "
                         "lain yang waktunya tidak terpetakan dari berkas, jadi frame "
                         "mati tidak terbukti; verifikasi visual wajib")
    catat(status, "FRAME-MATI", pesan)

def nilai_pola_deck(pola):
    """Pola deck motionmaxxing: judul kiri + kartu/visual kanan berulang
    mayoritas segmen/beat berjudul = GAGAL. Beda dari TATA-LETAK: yang itu
    menilai pengulangan pola apa pun; yang ini menilai komposisi deck
    spesifik ini walau jenis ilustrasinya berganti-ganti."""
    n = len(pola)
    if n < 4:
        return ("TIDAK TERBUKTI", f"hanya {n} segmen/beat berjudul terbaca; "
                "mayoritas pola deck tidak bisa dinilai")
    hitung = Counter(pola)
    deck = hitung.get("judul-kiri-kartu-kanan", 0)
    rincian = ", ".join(f"{k} {v}" for k, v in hitung.most_common())
    if deck > n / 2:
        return ("GAGAL", f"pola deck judul-kiri-kartu-kanan {deck}/{n} segmen/beat "
                f"berjudul (mayoritas; rincian {rincian}); motionmaxxing melarang "
                "pola deck walau ilustrasinya berganti")
    return ("LULUS", f"pola deck judul-kiri-kartu-kanan {deck}/{n} segmen/beat "
            f"berjudul, bukan mayoritas (rincian {rincian})")

def pola_deck_komposisi(src, segmen):
    # Beat canvas layout L/R/C + head: L = judul kiri visual kanan,
    # R = cerminnya, C = tengah. Beat tanpa head (transisi) dikecualikan.
    pola = []
    for tata, head in re.findall(
            r'layout:\s*"([LRC])"[^}]{0,200}?head:\s*\[([^\]]*)\]', src):
        if not head.strip():
            continue
        pola.append({"L": "judul-kiri-kartu-kanan",
                     "R": "judul-kanan-kartu-kiri",
                     "C": "tengah"}[tata])
    if pola:
        return pola
    if segmen:
        if all(s.get("layout") or s.get("scene") or s.get("adegan") for s in segmen):
            peta = {"l": "judul-kiri-kartu-kanan", "left": "judul-kiri-kartu-kanan",
                    "judul-kiri": "judul-kiri-kartu-kanan",
                    "r": "judul-kanan-kartu-kiri", "right": "judul-kanan-kartu-kiri",
                    "c": "tengah", "center": "tengah", "tengah": "tengah"}
            return [peta.get(str(s.get("layout") or s.get("scene")
                                 or s.get("adegan")).lower(), "lain") for s in segmen]
        # satu frame(seg) jangkar tetap: judul x kiri + visual x kanan = deck
        m_judul = re.search(r"txt\(ln,\s*(\d+),", src)
        m_visual = re.search(r"px\s*=\s*(\d+),\s*py\s*=\s*(\d+)", src)
        if re.search(r"function\s+frame\s*\(\s*seg", src) and m_judul and m_visual:
            if int(m_judul.group(1)) < 480 and int(m_visual.group(1)) > 720:
                return ["judul-kiri-kartu-kanan"] * len(segmen)
            return ["lain"] * len(segmen)
    return []

def periksa_pola_deck(src, segmen):
    status, pesan = nilai_pola_deck(pola_deck_komposisi(src, segmen))
    catat(status, "POLA-DECK", pesan + " (beda dari TATA-LETAK: pola deck "
          "spesifik motionmaxxing, bukan pengulangan pola apa pun)")


# ---------- 13. KETERANGAN TIDAK DUPLIKAT + TANPA TEKS DETAIL KECIL ----------
# Audit Adryan 2026-12-12 20:23 WIB atas sampel psikologi ("71% vs 32%"
# di judul lalu "71%"/"32%" lagi sebagai label) dan Anatomi Pasar:
# keterangan double dan tulisan detail kecil yang seharusnya tidak masuk
# video. Aturan blueprint §3: satu angka/kata satu penyebutan visual per
# beat; detail lengkap tempatnya deskripsi/paket terbit dan berkas fakta,
# di frame cukup label sumber ringkas yang terbaca.
KATA_HENTI = set("yang dan dari untuk dengan bukan adalah ini itu pada dalam "
                 "atau juga akan telah sebagai oleh karena maka jadi ada "
                 "tidak hanya lebih sangat para tiap satu dua".split())

def _angka_teks(s):
    return {n.rstrip("%") for n in re.findall(r"\d+(?:[.,]\d+)?%?", str(s))}

def _kata_isi(s):
    return {w for w in re.findall(r"[a-zà-ÿ]{4,}", str(s).lower())
            if w not in KATA_HENTI}

def nilai_teks_double(beats):
    """beats: list dict lapisan teks per beat {head, poin, label, sumber}.
    Angka yang sama di dua lapisan, atau >=2 kata isi headline berulang
    di poin/label, adalah keterangan duplikat = GAGAL. Kicker tidak
    dinilai di sini (sudah dilarang PAGE-CHROME)."""
    if not beats:
        return ("TIDAK TERBUKTI", "lapisan teks per beat tidak terbaca dari "
                "timeline/komposisi; duplikasi keterangan tidak terbukti")
    temuan = []
    for i, b in enumerate(beats):
        lapisan = {k: str(b.get(k) or "") for k in
                   ("head", "poin", "label", "sumber")}
        for a, c in (("head", "poin"), ("head", "label"), ("poin", "label"),
                     ("head", "sumber"), ("label", "sumber")):
            sama = _angka_teks(lapisan[a]) & _angka_teks(lapisan[c])
            # angka satu digit di sumber (tanggal) bukan duplikasi berarti
            sama = {n for n in sama if len(n.replace(",", "").replace(".", "")) > 1
                    or c != "sumber"}
            if sama:
                temuan.append(f"beat {i} angka {sorted(sama)} di {a}+{c} "
                              f"('{lapisan['head'][:40]}')")
        ulang = _kata_isi(lapisan["head"]) & _kata_isi(
            lapisan["poin"] + " " + lapisan["label"])
        if len(ulang) >= 2:
            temuan.append(f"beat {i} kata headline berulang di poin/label: "
                          f"{sorted(ulang)} ('{lapisan['head'][:40]}')")
    if temuan:
        return ("GAGAL", f"{len(temuan)} keterangan duplikat antarlapisan "
                "teks satu beat: " + "; ".join(temuan[:6])
                + " — satu angka/kata satu penyebutan visual per beat")
    return ("LULUS", f"tidak ada angka/kata headline yang berulang antar"
            f"lapisan teks pada {len(beats)} beat terbaca")

def beat_teks(src, timeline):
    """Lapisan teks per beat dari timeline beats (psikologi) atau baris
    beat komposisi canvas (Anatomi Pasar)."""
    beats = []
    for b in (timeline or {}).get("beats") or []:
        cfg = b.get("cfg") or {}
        label = " ".join(str(v) for v in cfg.values()
                         if isinstance(v, str))
        for kunci in ("v", "v2", "pct"):
            if isinstance(cfg.get(kunci), (int, float)) and cfg[kunci] > 1:
                label += f" {cfg[kunci]:g}%"
        beats.append({"head": b.get("head") or "", "poin": "",
                      "label": label, "sumber": b.get("sub") or ""})
    if beats:
        return beats
    for baris in src.splitlines():
        if "{start:" not in baris:
            continue
        head = " ".join(re.findall(
            r'"([^"]*)"', (re.search(r"head:\[([^\]]*)\]", baris)
                           or [None, ""])[1]))
        poin = " ".join(re.findall(
            r'"([^"]*)"', (re.search(r"poin:\[([^\]]*)\]", baris)
                           or [None, ""])[1]))
        sumber = (re.search(r'sumber:"([^"]*)"', baris) or [None, ""])[1]
        cfg = baris.split("draw:", 1)[1] if "draw:" in baris else ""
        label = " ".join(s for s in re.findall(r'"([^"]{2,80})"', cfg)
                         if not s.startswith("#"))
        for kunci in ("pct", "v", "v2"):
            m = re.search(rf'"{kunci}":\s*([\d.]+)', cfg)
            if m and float(m.group(1)) > 1:
                label += f" {float(m.group(1)):g}%"
        beats.append({"head": head, "poin": poin, "label": label,
                      "sumber": sumber})
    return beats

def temuan_teks_kecil(src, beats):
    """Teks detail kecil: ukuran font gambar teks <30px pada frame
    1920x1080, atau label sumber/detail >64 karakter (detail lengkap
    tempatnya deskripsi/berkas fakta, bukan frame)."""
    temuan = []
    ukuran = [int(n) for n in re.findall(r"\b(1\d|2\d)px\b", src)]
    # argumen ukuran plate/sub/txt numerik kecil
    ukuran += [int(n) for n in re.findall(
        r"\b(?:plate|sub)\([^)]*,\s*(1\d|2\d)\s*[,)]", src)]
    if ukuran:
        temuan.append(f"font teks {min(ukuran)}-{max(ukuran)}px "
                      f"({len(ukuran)} pemakaian <30px) tidak terbaca "
                      "penonton di frame 1920x1080")
    panjang = [b["sumber"] for b in beats if len(b.get("sumber") or "") > 64]
    if panjang:
        temuan.append(f"{len(panjang)} label sumber/detail >64 karakter, "
                      f"mis. '{panjang[0][:70]}…' — ringkas di frame, "
                      "detail lengkap ke deskripsi/berkas fakta")
    return temuan

def periksa_teks_double_kecil(src, timeline):
    beats = beat_teks(src, timeline)
    status, pesan = nilai_teks_double(beats)
    catat(status, "TEKS-DOUBLE", pesan)
    temuan = temuan_teks_kecil(src, beats)
    if temuan:
        gagal("TEKS-KECIL", "; ".join(temuan))
    elif beats:
        lulus("TEKS-KECIL", "tidak ada font teks <30px dan label sumber "
              "ringkas (<=64 karakter) pada beat terbaca")
    else:
        takbukti("TEKS-KECIL", "beat tidak terbaca; teks detail kecil "
                 "tidak terbukti dari berkas")

# ---------- 14. TRANSISI ANTARBEAT TIDAK MENIMPA + TANPA SISA JEDA ----------
# Audit Adryan 2026-12-12 20:31 WIB atas Anatomi Pasar V8: "transisi
# ilustrasi & typography di V8 juga menimpa bagian sebelumnya walaupun
# tipis". Terbukti: crossfade antarbeat 0,62 dtk di semua 147 transisi,
# ilustrasi + judul lama dan baru tampil bersamaan. Keputusan Adryan
# 20:34 WIB: perbaiki dan tetapkan semua niche + generate selanjutnya;
# V8 sendiri tidak digenerate ulang. Batas terukur blueprint §3:
# tumpang tindih ilustrasi/tipografi beat lama dan baru maks 0,10 dtk
# (3 frame @30fps); judul lama wajib hilang sebelum judul baru masuk.
# Yang sah: potong saat bergerak, atau geser transform berurutan (lama
# keluar selesai, baru masuk), satu hero per frame.
BATAS_TIMPA = 0.10  # detik, 3 frame pada 30 fps

def temuan_transisi_timpa(src):
    """Durasi crossfade antarbeat yang terbaca dari pola komposisi canvas:
    (a) tr=smooth(seg(lt,0,X)) dengan alpha 1-tr dan tr digambar bersama
        (pola V8: seg(lt, 0, 0.62));
    (b) sejak<Y lalu beat prev dan cur digambar bersama dengan alpha
        1-p / p (pola sampel psikologi v4: sejak<0.45);
    (c) konstanta bernama crossfade/fadeBeat bernilai durasi.
    Mengembalikan daftar (durasi, pola)."""
    temuan = []
    for m in re.finditer(r"\btr\s*=[^;\n]{0,40}?smooth\(seg\(lt,\s*0,\s*([\d.]+)\)\)", src):
        if "1-tr" in src or "1 - tr" in src:
            temuan.append((float(m.group(1)), "crossfade tr seg(lt,0,X) alpha 1-tr/tr"))
    for m in re.finditer(r"sejak\s*<\s*([\d.]+)", src):
        jendela = src[m.start():m.start() + 600]
        if re.search(r"drawBeat\(prev[^)]*1\s*-\s*p", jendela) \
                and "drawBeat(cur" in jendela:
            temuan.append((float(m.group(1)),
                           "crossfade sejak<Y drawBeat(prev,1-p)+drawBeat(cur)"))
    for m in re.finditer(r"\b(?:CROSSFADE|FADE_BEAT|fadeBeat|crossfadeBeat)"
                         r"\w*\s*=\s*([\d.]+)", src):
        temuan.append((float(m.group(1)), "konstanta crossfade antarbeat"))
    # satu pola yang sama disebut berkali-kali dihitung sekali per durasi
    unik, terlihat = [], set()
    for d, p in temuan:
        if (d, p) not in terlihat:
            terlihat.add((d, p)); unik.append((d, p))
    return unik

def nilai_transisi_timpa(temuan, ada_beat):
    if not ada_beat:
        return ("TIDAK TERBUKTI", "struktur beat komposisi tidak terbaca; "
                "tumpang tindih transisi antarbeat tidak terbukti")
    buruk = [(d, p) for d, p in temuan if d > BATAS_TIMPA + 1e-9]
    if buruk:
        return ("GAGAL", "transisi antarbeat menimpa: "
                + "; ".join(f"{p} selama {d:.2f}dtk" for d, p in buruk)
                + f" — batas tumpang tindih ilustrasi/tipografi lama-baru "
                f"maks {BATAS_TIMPA:.2f}dtk (3 frame @30fps); potong saat "
                "bergerak atau geser transform berurutan, judul lama "
                "hilang sebelum judul baru masuk, satu hero per frame")
    if temuan:
        return ("LULUS", "crossfade antarbeat terpanjang "
                f"{max(d for d, _ in temuan):.2f}dtk, dalam batas "
                f"{BATAS_TIMPA:.2f}dtk")
    return ("LULUS", "tidak ada pola crossfade antarbeat yang menggambar "
            "beat lama dan baru bersamaan terdeteksi dari komposisi "
            "(potong/geser transform berurutan; vonis rasa tetap mata Adryan)")

def periksa_transisi_timpa(src, segmen):
    ada_beat = bool(segmen) or bool(re.search(r"const\s+BEATS\s*=", src)) \
        or "{start:" in src
    status, pesan = nilai_transisi_timpa(temuan_transisi_timpa(src), ada_beat)
    catat(status, "TRANSISI-TIMPA", pesan)

def nilai_sisa_jeda(celah, pengisi, lintas):
    """celah: detik antara akhir jeda bab dan cue beat bab berikutnya
    (None bila jeda tidak terbaca). pengisi: adegan bab berikutnya
    mengisi celah itu. lintas: crossfade lintas jeda menggambar bab
    lama sesudah jeda."""
    if celah is None:
        return ("TIDAK TERBUKTI", "jeda bab (TRANS/gap) tidak terbaca dari "
                "komposisi; sisa frame sesudah jeda tidak terbukti")
    if lintas:
        return ("GAGAL", "crossfade lintas jeda menggambar adegan bab lama "
                "sesudah jeda bab selesai (sisa frame tertinggal); "
                "dilarang blueprint §3")
    if celah > BATAS_TIMPA and not pengisi:
        return ("GAGAL", f"celah {celah:.2f}dtk antara akhir jeda bab dan "
                "cue beat bab berikutnya tanpa adegan bab berikutnya "
                "mengisinya; adegan bab lama berpotensi tampil lagi "
                "sebagai sisa frame")
    return ("LULUS", f"celah sesudah jeda bab {max(celah, 0):.2f}dtk "
            + ("diisi adegan bab berikutnya" if pengisi else "dalam batas")
            + ", tanpa crossfade lintas jeda terdeteksi")

def periksa_sisa_jeda(src):
    m = re.search(r'const\s+TRANS\s*=\s*\{[^}]*"mulai":\s*([\d.]+)[^}]*'
                  r'"selesai":\s*([\d.]+)', src)
    if not m:
        takbukti("SISA-JEDA", nilai_sisa_jeda(None, False, False)[1])
        return
    selesai = float(m.group(2))
    cues = [float(x) for x in re.findall(r'"cue":\s*([\d.]+)', src)]
    sesudah = [c for c in cues if c >= selesai]
    celah = (min(sesudah) - selesai) if sesudah else 0.0
    # pengisi: cabang eksplisit t>=TRANS.selesai menggambar beat berikutnya,
    # atau beat berikutnya masuk sebelum jeda selesai tanpa menimpa kartu
    pengisi = bool(re.search(r"t\s*>=\s*TRANS\.selesai", src))
    # lintas jeda: crossfade antarbeat tanpa penjaga lintas jeda padahal
    # ada beat sebelum dan sesudah jeda
    ada_timpa = bool(temuan_transisi_timpa(src))
    penjaga = "lintasJeda" in src or "lintas_jeda" in src
    lintas = ada_timpa and not penjaga and bool(
        [c for c in cues if c < float(m.group(1))]) and bool(sesudah)
    status, pesan = nilai_sisa_jeda(celah, pengisi, lintas)
    catat(status, "SISA-JEDA", pesan)

# ---------- 15. TEKS LAYAR HANYA UNTUK PENONTON ----------
# Audit Adryan 2026-12-14 15:37 WIB atas master horor: teks seperti
# "nama kedua"/"buku disobek" (label beat/catatan produksi) tampil di
# frame. Aturan blueprint §3: teks layar wajib teks penonton; label
# beat internal, nama adegan, nama berkas, istilah produksi dilarang
# tampil termasuk keterangan transisi. Mesin hanya membuktikan bagian
# yang terbaca berkas: teks layar yang sama/nyaris sama dengan label
# internal timeline, atau pola produksi yang dikenal. Rasa "ini label
# catatan produksi" pada frasa pendek biasa tidak terbukti mesin dan
# tetap audit mata atas daftar teks layar sebelum render.
POLA_TEKS_INTERNAL = [
    (r"\.(?:mp4|mov|png|jpe?g|webp|json|md|wav|mp3|tsx?|html)\b",
     "nama berkas"),
    (r"\b[a-z]+(?:_[a-z0-9]+)+\b", "identifier snake_case"),
    (r"\b(?:seg|beat|chunk|scene|adegan)[-_ ]?\d+\b", "nomor segmen/beat"),
    (r"\b(?:placeholder|lorem ipsum|todo|fixme|render|preflight|"
     r"storyboard|label beat|nama adegan|catatan produksi)\b",
     "istilah produksi"),
]

def _normal_teks(s):
    return re.sub(r"[^a-z0-9à-ÿ ]+", " ", str(s).lower()).split()

def teks_layar(src, timeline):
    """Teks yang dirancang tampil: head/sub/cfg.txt beat timeline,
    keterangan transisi, dan literal head/keterangan komposisi."""
    layar = []
    for b in (timeline or {}).get("beats") or []:
        layar += [b.get("head") or "", b.get("sub") or ""]
        cfg = b.get("cfg") or {}
        if isinstance(cfg.get("txt"), str):
            layar += cfg["txt"].split("|")
    for t in (timeline or {}).get("transisi") or []:
        layar.append(t.get("keterangan") or "")
    layar += re.findall(r'keterangan:\s*"([^"]+)"', src)
    for grup in re.findall(r"head:\[([^\]]*)\]", src):
        layar += re.findall(r'"([^"]+)"', grup)
    return [s.strip() for s in layar if s and s.strip()]

def label_internal(timeline):
    """Label yang hanya untuk produksi: id segmen/episode, slug
    ilustrasi transisi, nama adegan majemuk/beridentifier."""
    label = []
    tl = timeline or {}
    if tl.get("episode_id"):
        label.append(str(tl["episode_id"]))
    for s in tl.get("segments") or []:
        if s.get("id"):
            label.append(str(s["id"]))
    for b in tl.get("beats") or []:
        for kunci in ("scene", "seg", "id"):
            v = str(b.get(kunci) or "")
            # nama adegan satu kata biasa (sungai, kursi) bisa sah
            # sebagai kata penonton; yang internal adalah bentuk
            # majemuk/beridentifier/bernomor.
            if v and ("-" in v or "_" in v or any(c.isdigit() for c in v)):
                label.append(v)
    for t in tl.get("transisi") or []:
        if t.get("ilustrasi"):
            label.append(str(t["ilustrasi"]))
    return label

def nilai_teks_internal(layar, internal):
    if not layar:
        return ("TIDAK TERBUKTI", "teks layar tidak terbaca dari "
                "timeline/komposisi; kebocoran label internal tidak "
                "terbukti mesin, audit mata daftar teks layar wajib")
    temuan = []
    internal_norm = [" ".join(_normal_teks(x)) for x in internal]
    for teks in layar:
        rendah = teks.lower()
        for pola, jenis in POLA_TEKS_INTERNAL:
            if re.search(pola, rendah):
                temuan.append(f"'{teks[:50]}' ({jenis})")
                break
        norm = " ".join(_normal_teks(teks))
        for lab in internal_norm:
            if lab and len(lab) >= 5 and (norm == lab or lab in norm):
                temuan.append(f"'{teks[:50]}' sama/nyaris label "
                              f"internal '{lab}'")
                break
    if temuan:
        unik = sorted(set(temuan))
        return ("GAGAL", f"{len(unik)} teks layar berlabel internal/"
                "produksi: " + "; ".join(unik[:6])
                + " — teks layar wajib teks penonton (blueprint §3)")
    return ("LULUS", f"tidak ada teks layar yang sama label internal/"
            f"pola produksi pada {len(layar)} teks terbaca; rasa label "
            "catatan produksi pada frasa pendek tetap audit mata "
            "sebelum render")

def periksa_teks_internal(src, timeline):
    status, pesan = nilai_teks_internal(teks_layar(src, timeline),
                                        label_internal(timeline))
    catat(status, "TEKS-INTERNAL", pesan)

# ---------- 11. POINTER TIMELINE G19 ----------
def periksa_timeline(episode, manifest):
    tl = manifest.get("timeline") or {}
    path, sha = tl.get("path"), tl.get("sha256")
    if not path:
        takbukti("TIMELINE-G19", "manifest tidak menunjuk timeline G19")
        return None
    berkas = episode / path
    if not berkas.exists():
        gagal("TIMELINE-G19", f"timeline ditunjuk manifest tidak ada: {path}")
        return None
    if sha and hashlib.sha256(berkas.read_bytes()).hexdigest() != sha:
        gagal("TIMELINE-G19", f"hash timeline {path} tidak cocok dengan manifest; "
              "manifest dan timeline sudah berpisah")
    else:
        lulus("TIMELINE-G19", f"manifest menunjuk {path}" + (" dan hash-nya cocok" if sha else ""))
    try:
        return json.loads(berkas.read_text())
    except Exception:
        return None

def main():
    ap = argparse.ArgumentParser(description="Preflight otomatis Vexy sebelum render penuh")
    ap.add_argument("--episode", required=True, help="folder episode artifacts")
    ap.add_argument("--komposisi", required=True,
                    help="folder komposisi HyperFrames atau index.html (relatif episode/absolut)")
    ap.add_argument("--niche", help="timpa niche dari manifest")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    a = ap.parse_args()
    mulai = time.time()
    episode = Path(a.episode).expanduser()
    komp = Path(a.komposisi).expanduser()
    if not komp.is_absolute():
        komp = episode / komp
    if komp.is_dir():
        komp = komp / "index.html"
    try:
        manifest = json.loads((episode / "manifest.json").read_text())
        src = buang_komentar(komp.read_text())
    except Exception as e:
        print(f"MASUKAN TIDAK TERBACA: {e}", file=sys.stderr)
        return 2
    niche = a.niche or manifest.get("niche") or "?"
    segmen, durasi_ep = segmen_komposisi(src)
    durasi = durasi_komposisi(src) or durasi_ep
    timeline = periksa_timeline(episode, manifest)
    periksa_sidik_jari(src, segmen, manifest)
    periksa_kamera(src, segmen, durasi, niche)
    periksa_ilustrasi(src, segmen, niche)
    periksa_poin(src, segmen)
    periksa_teks(src, segmen)
    periksa_label(src, segmen)
    periksa_lisensi(episode, manifest)
    periksa_alignment(src, segmen, timeline)
    periksa_kepala_vo(timeline)
    periksa_transisi(src, segmen, durasi)
    periksa_transisi_pratinjau(src, segmen, durasi)
    periksa_judul_ticker(src)
    periksa_page_chrome(src, segmen)
    periksa_frame_mati(src, segmen, durasi, manifest)
    periksa_pola_deck(src, segmen)
    periksa_teks_double_kecil(src, timeline)
    periksa_transisi_timpa(src, segmen)
    periksa_sisa_jeda(src)
    periksa_teks_internal(src, timeline)
    lama = time.time() - mulai
    n_gagal = sum(1 for s, _, _ in hasil if s == "GAGAL")
    if a.json:
        print(json.dumps({"lama_detik": round(lama, 3), "gagal": n_gagal, "niche": niche,
                          "komposisi": str(komp),
                          "hasil": [{"status": s, "kode": k, "pesan": p}
                                    for s, k, p in hasil]},
                         ensure_ascii=False, indent=1))
    else:
        for s, k, p in hasil:
            print(f"[{s}] {k}: {p}")
        print(f"\nPREFLIGHT VEXY {'GAGAL' if n_gagal else 'LULUS'} — {n_gagal} gagal, "
              f"{sum(1 for s,_,_ in hasil if s=='LULUS')} lulus, "
              f"{sum(1 for s,_,_ in hasil if s.startswith('TIDAK'))} tidak terbukti, "
              f"dalam {lama:.2f} detik.")
        print("Di luar cakupan preflight (tetap mata/telinga Adryan): ilustrasi terasa "
              "hidup, kamera terasa sinematik, vibes musik, paham-bisu, dan aturan rasa "
              "motionmaxxing (ease, tumbuh-dari-nol, transform "
              "vs fade, latar bertekstur, satu hero, end hold). Gerbang G1-G20 "
              "pasca-render tetap verifikasi, bukan pengganti preflight.")
    return 1 if n_gagal else 0

if __name__ == "__main__":
    sys.exit(main())
