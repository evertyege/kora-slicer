"""Test için STL modelleri üretir (küp, delikli tüp, L şekli, küre)."""
import math
import struct


def ascii_yaz(yol, ucgenler, ad="model"):
    with open(yol, "w") as f:
        f.write(f"solid {ad}\n")
        for t in ucgenler:
            f.write("  facet normal 0 0 0\n    outer loop\n")
            for v in t:
                f.write("      vertex %.6f %.6f %.6f\n" % v)
            f.write("    endloop\n  endfacet\n")
        f.write(f"endsolid {ad}\n")


def binary_yaz(yol, ucgenler):
    with open(yol, "wb") as f:
        f.write(b"kora-slicer test".ljust(80, b" "))
        f.write(struct.pack("<I", len(ucgenler)))
        for t in ucgenler:
            f.write(struct.pack("<3f", 0, 0, 0))
            for v in t:
                f.write(struct.pack("<3f", *v))
            f.write(b"\0\0")


def hacim(ucgenler):
    v = 0.0
    for a, b, c in ucgenler:
        v += (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) / 6
    return v


def kup(k=20.0):
    p = [(0, 0), (k, 0), (k, k), (0, k)]
    t = []
    for i in range(4):
        a, b = p[i], p[(i + 1) % 4]
        t.append(((a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], k)))
        t.append(((a[0], a[1], 0), (b[0], b[1], k), (a[0], a[1], k)))
    t.append(((0, 0, k), (k, 0, k), (k, k, k)))
    t.append(((0, 0, k), (k, k, k), (0, k, k)))
    t.append(((0, 0, 0), (k, k, 0), (k, 0, 0)))
    t.append(((0, 0, 0), (0, k, 0), (k, k, 0)))
    return t


def tup(r_dis=15.0, r_ic=8.0, h=12.0, n=64):
    t = []
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
        o0 = (r_dis * math.cos(a0), r_dis * math.sin(a0))
        o1 = (r_dis * math.cos(a1), r_dis * math.sin(a1))
        i0 = (r_ic * math.cos(a0), r_ic * math.sin(a0))
        i1 = (r_ic * math.cos(a1), r_ic * math.sin(a1))
        t.append(((o0[0], o0[1], 0), (o1[0], o1[1], 0), (o1[0], o1[1], h)))
        t.append(((o0[0], o0[1], 0), (o1[0], o1[1], h), (o0[0], o0[1], h)))
        t.append(((i0[0], i0[1], 0), (i1[0], i1[1], h), (i1[0], i1[1], 0)))
        t.append(((i0[0], i0[1], 0), (i0[0], i0[1], h), (i1[0], i1[1], h)))
        t.append(((o0[0], o0[1], h), (o1[0], o1[1], h), (i1[0], i1[1], h)))
        t.append(((o0[0], o0[1], h), (i1[0], i1[1], h), (i0[0], i0[1], h)))
        t.append(((o0[0], o0[1], 0), (i1[0], i1[1], 0), (o1[0], o1[1], 0)))
        t.append(((o0[0], o0[1], 0), (i0[0], i0[1], 0), (i1[0], i1[1], 0)))
    return t


def l_sekli(h=10.0):
    pts = [(0, 0), (40, 0), (40, 15), (15, 15), (15, 40), (0, 40)]
    t = []
    for i in range(len(pts)):
        a, b = pts[i], pts[(i + 1) % len(pts)]
        t.append(((a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], h)))
        t.append(((a[0], a[1], 0), (b[0], b[1], h), (a[0], a[1], h)))
    for i, j, k in [(0, 1, 2), (0, 2, 3), (0, 3, 5), (3, 4, 5)]:
        t.append(((pts[i][0], pts[i][1], h), (pts[j][0], pts[j][1], h), (pts[k][0], pts[k][1], h)))
        t.append(((pts[i][0], pts[i][1], 0), (pts[k][0], pts[k][1], 0), (pts[j][0], pts[j][1], 0)))
    return t


def kure(r=12.0, nu=48, nv=24):
    def P(i, j):
        th, ph = math.pi * j / nv, 2 * math.pi * i / nu
        return (r * math.sin(th) * math.cos(ph), r * math.sin(th) * math.sin(ph), r - r * math.cos(th))

    t = []
    for j in range(nv):
        for i in range(nu):
            a, b, c, d = P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)
            if j > 0:
                t.append((a, b, c))
            if j < nv - 1:
                t.append((a, c, d))
    if hacim(t) < 0:
        t = [(a, c, b) for a, b, c in t]
    return t
