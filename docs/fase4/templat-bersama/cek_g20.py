#!/usr/bin/env python3
"""Pemeriksa mekanis gerbang G20 (QC vertikal 9:16)."""
import json, sys
SAFE={"x_min":90,"x_max":990,"y_min":90,"y_max":1530}
def main():
    args=sys.argv[1:]
    if not args: print("pakai: cek_g20.py <timeline.json> [--frame frame.png]"); return 2
    tl=json.load(open(args[0])); gagal=[]
    if tl.get("lebar")!=1080 or tl.get("tinggi")!=1920: gagal.append("kanvas bukan 1080x1920")
    for t in tl.get("teks_layar",[]):
        k=t["kotak"]
        if k["x"]<SAFE["x_min"] or k["x"]+k["lebar"]>SAFE["x_max"] or k["y"]<SAFE["y_min"] or k["y"]+k["tinggi"]>SAFE["y_max"]:
            gagal.append(f"teks di luar safe zone: {t['isi']!r} kotak={k}")
        kata=len(t["isi"].split()); perlu=max(1.0,kata*0.35)
        if t["selesai"]-t["mulai"]<perlu-1e-9 and not t.get("pengecualian_keterbacaan"):
            gagal.append(f"G17 gagal: {t['isi']!r} tampil {t['selesai']-t['mulai']:.2f}dtk < {perlu:.2f}dtk")
        if t.get("jenis")=="caption" and t.get("ukuran_huruf",0)<44:
            gagal.append(f"caption <44px: {t['isi']!r}")
    hook=tl.get("hook",{})
    if hook.get("mulai",99)>0.5 or hook.get("tampil_penuh",99)>3.0:
        gagal.append(f"hook tidak tampil penuh <=3dtk: {hook}")
    if "--frame" in args:
        from PIL import Image
        im=Image.open(args[args.index("--frame")+1]).convert("RGB")
        if im.size!=(1080,1920): gagal.append(f"frame bukan 1080x1920: {im.size}")
        else:
            bg=tuple(tl.get("warna_latar_rgb",[16,18,22])); px=im.load(); n=0
            for y in range(1920):
                for x in range(1080):
                    if x>990 or y>1530:
                        r,g,b=px[x,y]
                        if abs(r-bg[0])+abs(g-bg[1])+abs(b-bg[2])>60: n+=1
            print(f"piksel non-latar di rail kanan+zona bawah: {n}")
            if n>0: gagal.append(f"{n} piksel esensial di rail/zona bawah")
    if gagal:
        print("G20 GAGAL:"); [print(" -",g) for g in gagal]; return 1
    print("G20 LULUS: safe zone, hook, caption, G17" + (" dan frame bersih" if "--frame" in args else ""))
    return 0
if __name__=="__main__": sys.exit(main())
