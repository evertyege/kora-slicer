#!/usr/bin/env python3
"""G-code önizleme ve doğrulama (yazıcıya göndermeden önce kontrol için).

Kullanım:  python araclar/gcode_onizle.py cikti.gcode [katman ...] [-o onizleme.png]
Özet yazdırır (katman sayısı, filament, sınırlar); katman numaraları verilirse çizer (matplotlib gerekir).
"""
import argparse
import math
import sys


def oku(yol):
    x = y = 0.0
    katmanlar = {}
    simdiki = None
    toplam_e = 0.0
    yol_mm = 0.0
    sinir = [1e9, 1e9, -1e9, -1e9]
    with open(yol, encoding="utf-8") as f:
        for ham in f:
            if ham.startswith(";LAYER:"):
                simdiki = int(ham.split(":")[1])
                katmanlar[simdiki] = []
                continue
            satir = ham.split(";")[0].strip()
            if not satir:
                continue
            w = satir.split()
            if w[0] not in ("G0", "G1"):
                continue
            nx, ny, e = x, y, 0.0
            for t in w[1:]:
                if t[0] == "X":
                    nx = float(t[1:])
                elif t[0] == "Y":
                    ny = float(t[1:])
                elif t[0] == "E":
                    e = float(t[1:])
            if e > 0 and (nx != x or ny != y) and simdiki is not None:
                katmanlar[simdiki].append((x, y, nx, ny))
                toplam_e += e
                yol_mm += math.hypot(nx - x, ny - y)
                sinir = [min(sinir[0], x, nx), min(sinir[1], y, ny), max(sinir[2], x, nx), max(sinir[3], y, ny)]
            x, y = nx, ny
    return katmanlar, toplam_e, yol_mm, sinir


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("gcode")
    ap.add_argument("katmanlar", nargs="*", type=int)
    ap.add_argument("-o", "--cikti", default="onizleme.png")
    a = ap.parse_args()
    katmanlar, e, yol_mm, sinir = oku(a.gcode)
    print(f"Katman: {len(katmanlar)}  Ekstrüzyon yolu: {yol_mm:.0f} mm  Filament: {e / 1000:.2f} m")
    print("Basılan alan (mm): x %.1f..%.1f  y %.1f..%.1f" % (sinir[0], sinir[2], sinir[1], sinir[3]))
    if a.katmanlar:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, eksenler = plt.subplots(1, len(a.katmanlar), figsize=(5 * len(a.katmanlar), 5), squeeze=False)
        for ax, k in zip(eksenler[0], a.katmanlar):
            if k not in katmanlar:
                sys.exit(f"Katman {k} yok (0..{len(katmanlar) - 1})")
            for x1, y1, x2, y2 in katmanlar[k]:
                ax.plot([x1, x2], [y1, y2], "k-", lw=0.6)
            ax.set_aspect("equal")
            ax.set_title(f"katman {k}")
        plt.savefig(a.cikti, dpi=90)
        print("Yazıldı:", a.cikti)


if __name__ == "__main__":
    main()
