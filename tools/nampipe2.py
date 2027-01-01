#!/usr/bin/env python3
"""Cut -> register -> strip bleed -> measure one sheet. Usage: nampipe.py <stem> <nframes>"""
import sys, os, glob
import numpy as np
from PIL import Image
from scipy import ndimage

stem, N = sys.argv[1], int(sys.argv[2])
a = np.asarray(Image.open(stem+"_sheet.png").convert("RGBA")).astype(int)
H, W = a.shape[:2]
al = a[...,3]
print("%s  sheet %dx%d  transparent %.1f%%" % (stem, W, H, 100*(al<5).mean()))

import json
_cf = stem+"_cuts.json"
if os.path.exists(_cf):
    cuts = json.load(open(_cf))
    print("  using explicit cuts from "+_cf)
else:
    col = (al>12).sum(axis=0); w = W/N
    cuts = [0]
    for i in range(1, N):
        c = int(i*w); lo = max(0, c-int(w*0.12)); hi = min(W, c+int(w*0.12))
        cuts.append(lo + int(np.argmin(col[lo:hi])))
    cuts.append(W)
assert len(cuts) == N+1, "cut count %d != %d" % (len(cuts)-1, N)

raw = [a[:, cuts[i]:cuts[i+1]] for i in range(N)]
PAD = 90
Wm = max(c.shape[1] for c in raw)+2*PAD; Hm = H+2*PAD
C = []
for c in raw:
    o = np.zeros((Hm, Wm, 4), int); x0 = (Wm-c.shape[1])//2
    o[PAD:PAD+c.shape[0], x0:x0+c.shape[1]] = c; C.append(o)

def band(c, frac=0.13):
    m0 = c[...,3] > 12
    ys, xs = np.nonzero(m0)
    y1 = ys.max(); y0 = int(y1 - frac*(y1-ys.min()))
    m = np.zeros(m0.shape, float); m[y0:y1+1] = m0[y0:y1+1]; return m

ref = band(C[0]); A = [C[0]]
for i in range(1, N):
    b = band(C[i]); best = None
    for dy in range(-26, 27):
        for dx in range(-34, 35):
            sc = (np.roll(np.roll(b, dy, 0), dx, 1)*ref).sum()
            if best is None or sc > best[0]: best = (sc, dy, dx)
    A.append(np.roll(np.roll(C[i], best[1], 0), best[2], 1))

clean = []; tot_strip = 0
EDGE = os.environ.get("EDGE_ONLY") == "1"
for x in A:
    m = x[...,3] > 12
    lab, n = ndimage.label(m)
    sz = np.array(ndimage.sum(np.ones_like(lab), lab, range(1, n+1)))
    main = int(sz.argmax())+1
    keep = (lab == main)
    if EDGE:
        # clips with deliberately detached matter (blood spray, debris): a component
        # is only a neighbour if it runs off the left or right edge of the crop
        cols = np.nonzero(m.any(axis=0))[0]
        L, R = cols.min(), cols.max()
        for i, s in enumerate(sz):
            if i+1 == main: continue
            c = (lab == i+1)
            cc = np.nonzero(c.any(axis=0))[0]
            if cc.min() <= L+1 or cc.max() >= R-1: tot_strip += int(s)
            else: keep |= c
    else:
        grow = ndimage.binary_dilation(lab == main, iterations=6)
        for i, s in enumerate(sz):
            if i+1 == main: continue
            c = (lab == i+1)
            if (c & grow).any(): keep |= c
            else: tot_strip += int(s)
    y = x.copy(); y[~keep] = 0; clean.append(y)

S = np.zeros(clean[0].shape[:2], bool)
for x in clean: S |= (x[...,3] > 12)
ys, xs = np.nonzero(S); M = 3
y0, y1 = ys.min()-M, ys.max()+1+M; x0, x1 = xs.min()-M, xs.max()+1+M
od = stem+"_reg"; os.makedirs(od, exist_ok=True)
for i, x in enumerate(clean):
    Image.fromarray(x[y0:y1, x0:x1].astype(np.uint8)).save("%s/f%02d.png" % (od, i+1))
print("  canvas %dx%d   stripped %d px of neighbour bleed" % (x1-x0, y1-y0, tot_strip))

F = [np.asarray(Image.open(f).convert("RGBA")).astype(float) for f in sorted(glob.glob(od+"/f*.png"))]
def parts(i, j):
    x, y = F[i], F[j]
    ai, aj = x[...,3]/255., y[...,3]/255.
    mn = np.minimum(ai, aj); mx = np.maximum(ai, aj); den = max(mx.sum(), 1)
    return ((np.abs(ai-aj)*255*mx).sum()/den,
            (np.abs(x[...,:3]-y[...,:3]).mean(axis=2)*mn*mx).sum()/den)
sl, il, st = [], [], []
for i in range(N):
    s, it = parts(i, (i+1) % N); sl.append(s); il.append(it); st.append(s+it)
iv = np.array(st[:-1])
print("  silhouette %5.1f  interior %5.1f  TOTAL %5.1f" % (np.mean(sl), np.mean(il), np.mean(st)))
print("  steps: mean %.1f median %.1f min %.1f max %.1f | last-to-first %.1f (ratio %.2f)" %
      (iv.mean(), np.median(iv), iv.min(), iv.max(), st[-1], st[-1]/np.median(iv)))
print("  per-frame: " + " ".join("%d" % round(x) for x in st))
