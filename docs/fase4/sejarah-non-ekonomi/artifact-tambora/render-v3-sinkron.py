#!/usr/bin/env python3
"""Tambora Vox v3: beat dari alignment kata VO nyata (faster-whisper medium,
dijangkar silence-detect), bukan durasi seragam. Kepala bocor instruksi
0-4,0 dtk dibuang (trim di hening), onset bergeser -4,0 dtk.
Pemetaan beat->kata kunci (onset asli -> sesudah trim -> potong visual
memimpin ~0,25 dtk):
 1 desa tenang      Pada 4,30 -> 0,30   potong 0
 2 letusan          meletus 9,10 -> 5,10 potong 4,85
 3 suara 2.600 km   Suaranya 14,37 -> 10,37 potong 10,15
 4 stratosfer       Abu 19,52 -> 15,52  potong 15,30
 5 globe            lalu 22,48 -> 18,48 potong 18,30
 6 Eropa/Amerika    Setahun 24,79 -> 20,79 potong 20,60
 7 salju Juni       Salju 29,97 -> 25,97 potong 25,75
 8 1816             dan 33,58 -> 29,58  potong 29,40
Akhir VO 38,36 -> 34,36.
"""
import subprocess, os
BASE = os.path.expanduser("~/workspace/vexy/fase4-sejarah-non-ekonomi")
IMG = f"{BASE}/artifact-tambora/gambar-terpilih"
OUT = os.path.expanduser("~/workspace/user/files/contoh-tambora-vox-documentary-sinematik-v3-sinkron.mp4")
CUTS = [0, 4.85, 10.15, 15.30, 18.30, 20.60, 25.75, 29.40, 34.37]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

inputs, filters = [], []
for i in range(8):
    inputs += ["-i", f"{IMG}/beat-{i+1}.jpg"]
    frames = round((CUTS[i+1]-CUTS[i])*30)
    f = (f"[{i}:v]scale=2560:1440,zoompan=z='min(1+0.0009*on,1.10)'"
         f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1920x1080:fps=30,"
         f"drawtext=fontfile={FONT}:text='REKONSTRUKSI':fontsize=30:fontcolor=white@0.75"
         f":x=48:y=h-72:shadowcolor=black@0.6:shadowx=2:shadowy=2")
    if i == 0:
        f += (f",drawtext=fontfile={SERIF}:text='10 APRIL 1815 · SUMBAWA':fontsize=44"
              f":fontcolor=white@0.92:x=64:y=64:shadowcolor=black@0.7:shadowx=2:shadowy=2")
    if i == 7:
        f += (f",drawtext=fontfile={SERIF}:text='1816':fontsize=64"
              f":fontcolor=white@0.92:x=64:y=64:shadowcolor=black@0.7:shadowx=2:shadowy=2")
    filters.append(f + f",setsar=1[v{i}]")
filters.append("".join(f"[v{i}]" for i in range(8)) + "concat=n=8:v=1:a=0[vout]")
inputs += ["-i", f"{BASE}/vo-tambora-gacrux-take1.wav", "-i", f"{BASE}/skor-tambora.wav"]
filters.append("[8:a]atrim=start=4.0,asetpts=PTS-STARTPTS[vo]")
filters.append("[9:a]atrim=start=0:end=34.37,asetpts=PTS-STARTPTS,volume=-24.3dB[skor]")
filters.append("[vo][skor]amix=inputs=2:duration=first:normalize=0,"
               "loudnorm=I=-14.5:TP=-1.5:LRA=11[aout]")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
    "-filter_complex", ";".join(filters), "-map", "[vout]", "-map", "[aout]",
    "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
    "-movflags", "+faststart", OUT]
subprocess.run(cmd, check=True)
print(OUT)
