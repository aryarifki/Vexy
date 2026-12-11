#!/usr/bin/env python3
"""Contoh suara enam niche Vexy — satu generate per niche, tanpa audit.
Kunci dari berkas ekspor, tidak pernah dicetak; rotasi hanya bila 429/503."""
import base64, json, re, struct, sys, urllib.request, urllib.error
from pathlib import Path

EXPORT = Path.home() / "workspace/user/files/API-KEYS-EXPORT-deb-arya-20261208_0_podz.md"
raw = EXPORT.read_text(encoding="utf-8")
keys = {}
for m in re.finditer(r"GEMINI_API_KEY_(\d)\s*=\s*(\S+)", raw):
    keys[int(m.group(1))] = m.group(2).strip().strip("`")
if not keys:
    sys.exit("tidak ada kunci Gemini di berkas ekspor")
print(f"kunci ditemukan: {sorted(keys)}", flush=True)

MODEL = "gemini-3.8-flash-lite-tts"
OUT = Path.home() / "workspace/user/files"

SAMPLES = [
    ("anatomi-pasar", "Charon",
     "Bacakan sebagai narator forensik pasar modal berbahasa Indonesia. Nada tegas, analitis, dan tenang, seperti pemeriksa yang membacakan temuan data di atas meja bukti. Tekankan angka dan kata kerja bukti, beri jeda singkat sebelum kesimpulan, tanpa nada menjual dan tanpa janji keuntungan.",
     "Harga bergerak sebelum berita keluar. Pertanyaannya bukan siapa yang beruntung, melainkan siapa yang sudah tahu. Di meja ini kita membuka datanya: pergerakan i-ha-es-ge, antrean be-be-ce-a, dan jejak broker tep yang tertinggal di tape. Setiap klaim diuji dengan bektes, bukan dengan cerita. Karena di pasar, bukti selalu meninggalkan sidik jari."),
    ("sejarah-non-ekonomi", "Gacrux",
     "Bacakan sebagai narator dokumenter sejarah berbahasa Indonesia. Nada tenang, berwibawa, dan berjarak, seperti membacakan dokumen arsip di ruang sunyi. Tempo sedang cenderung lambat, jeda lebih panjang di pergantian zaman, tanpa dramatisasi berlebihan.",
     "Jauh sebelum peta modern digambar, dua kerajaan besar pernah menguasai jalur laut dan darat Nusantara. Sri-wijaya menjaga selatnya, maja-pahit membentangkan pengaruhnya ke seberang lautan. Berabad kemudian, dipo-negoro mengangkat senjata melawan ve-o-ce dan pemerintah kolonial. Sejarah tidak pernah benar-benar diam. Ia hanya menunggu dibaca kembali dari arsipnya."),
    ("misteri-horor", "Enceladus",
     "Bacakan sebagai pencerita misteri berbahasa Indonesia. Nada lambat, rendah, dan berjeda, membiarkan keheningan bekerja sebelum kalimat berikutnya. Ketegangan dari tempo dan pilihan kata, bukan dari berteriak; dialog dibedakan lewat jeda dan tekanan, tetap satu suara.",
     "Di kampung itu, tidak ada yang berani menyebut namanya setelah magrib. Bukan karena mereka percaya pada folklor lama. Melainkan karena setiap orang yang menyebutnya, mendengar namanya sendiri dipanggil dari arah sumur tua. Malam ini, siluet itu kembali berdiri di sana. Dan kali ini, ia tidak sendirian."),
    ("forensik-hukum-data-publik", "Kore",
     "Bacakan sebagai narator forensik hukum dan data publik berbahasa Indonesia. Nada datar, prosedural, dan jernih, seperti membacakan pasal lalu menunjukkan datanya. Istilah hukum disebut persis lalu diterjemahkan konkret, tanpa nada menuduh dan tanpa sensasi berita.",
     "Sebuah putusan baru benar-benar selesai ketika ia in-krah, berkekuatan hukum tetap. Sebelum titik itu, semua pihak masih bisa melawan. Di kanal ini kita membaca ka-u-ha-pe apa adanya, lalu memeriksa datanya: a-pe-be-de daerahmu, angka be-pe-es, dan dokumen resmi yang bisa kamu buka sendiri. Hukum yang jernih tidak perlu diteriakkan."),
    ("ai-praktis-bisnis-produktivitas", "Achird",
     "Bacakan sebagai pemandu AI praktis berbahasa Indonesia. Nada cepat, praktis, dan ramah, seperti rekan kerja menunjukkan alur yang benar-benar jalan. Langkah disebut berurutan dan tegas, angka hasil dibaca jelas, tanpa janji sulap.",
     "Pekerjaan berulang itu bisa selesai sebelum kopimu dingin. Hubungkan a-pe-i, jalankan skreping untuk mengumpulkan datanya, lalu tulis promp yang tepat agar hasilnya masuk rapi ke spred-sit. Satu work-flo sederhana bisa memangkas dua jam kerja manual menjadi sepuluh menit. Di sini kita bangun alurnya langkah demi langkah, sampai benar-benar jalan."),
    ("psikologi-filsafat-praktis", "Sulafat",
     "Bacakan sebagai narator psikologi dan filsafat praktis berbahasa Indonesia. Nada hangat, reflektif, dan jernih, seperti mengajak penonton memeriksa keputusannya sendiri. Pertanyaan diberi jeda untuk dipikirkan, bukti dibaca tegas, tanpa nada khotbah motivasi.",
     "Kamu merasa keputusanmu rasional. Tetapi bias kognitif bekerja justru ketika kamu merasa paling yakin. Otak memakai heu-ristik, jalan pintas yang cepat tetapi sering keliru. Para pemikir sto-ikisme mengajarkan hal yang sama dua ribu tahun lalu: periksa dulu penilaianmu, sebelum menyalahkan keadaan. Pertanyaannya sederhana. Keputusan terakhirmu, benar-benar milikmu?"),
]

def call(key, voice, style, text):
    prompt = f"### DIRECTOR'S NOTES\n{style}\n\n### TRANSCRIPT\n{text}"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}},
                "languageCode": "id-ID",
            },
        },
    }
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        data = json.loads(r.read())
    part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    return base64.b64decode(part["data"])

def wav_wrap(pcm, path, rate=24000):
    hdr = b"RIFF" + struct.pack("<I", 36 + len(pcm)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, rate, rate * 2, 2, 16) + b"data" + struct.pack("<I", len(pcm))
    path.write_bytes(hdr + pcm)

key_ids = sorted(keys)
ki = 0
for slug, voice, style, text in SAMPLES:
    out = OUT / f"vo-contoh-{slug}-{voice.lower()}.wav"
    done = False
    for attempt in range(len(key_ids)):
        kid = key_ids[(ki + attempt) % len(key_ids)]
        try:
            pcm = call(keys[kid], voice, style, text)
            wav_wrap(pcm, out)
            print(f"OK {slug} voice={voice} key={kid} seconds={len(pcm)/2/24000:.1f} file={out.name}", flush=True)
            ki = (ki + attempt + 1) % len(key_ids)
            done = True
            break
        except urllib.error.HTTPError as e:
            print(f"FAIL {slug} voice={voice} key={kid} http={e.code}", flush=True)
            if e.code not in (429, 503):
                break
        except Exception as e:
            print(f"FAIL {slug} voice={voice} key={kid} err={type(e).__name__}", flush=True)
            break
    if not done:
        print(f"GAGAL {slug} {voice}", flush=True)
print("DONE")
