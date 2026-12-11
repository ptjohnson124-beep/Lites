#!/usr/bin/env python3
"""Build one clip from its registered frames. Usage: nambuild.py <stem> <out> <total_ms> <loop|once>"""
import sys, glob
import numpy as np
from PIL import Image
stem, out, TOTAL, mode = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
A = [Image.open(f).convert("RGBA") for f in sorted(glob.glob(stem+"_reg/f*.png"))]
Nn = np.array([np.asarray(x).astype(float) for x in A]); n = len(A)
def step(i, j):
    x, y = Nn[i], Nn[j]
    ai, aj = x[...,3]/255., y[...,3]/255.
    mn = np.minimum(ai, aj); mx = np.maximum(ai, aj)
    return ((np.abs(x[...,:3]-y[...,:3]).mean(axis=2)*mn + np.abs(ai-aj)*255)*mx).sum()/max(mx.sum(), 1)
if mode == "loop":
    st = np.array([step(i, (i+1) % n) for i in range(n)])
else:
    st = np.array([step(i, i+1) for i in range(n-1)] + [0.0]); st[-1] = st[:-1].mean()
LO, HI = max(50, int(TOTAL*0.040/10)*10), int(TOTAL*0.095/10)*10
w = np.clip(st, 10, None)**-0.75; w = w/w.sum()
dur = [int(round(min(HI, max(LO, TOTAL*x))/10.)) * 10 for x in w]
s = TOTAL/sum(dur); dur = [int(round(min(HI, max(LO, d*s))/10.)) * 10 for d in dur]
A[0].save(out+".webp", save_all=True, append_images=A[1:], duration=dur, loop=0,
          lossless=True, quality=100, method=6, disposal=2)
G = []
for im in A:
    bg = Image.new("RGBA", im.size, (0,0,0,0)); bg.alpha_composite(im)
    q = bg.convert("RGB").quantize(colors=255, method=Image.Quantize.MAXCOVERAGE)
    al = np.asarray(bg)[...,3]; idx = np.asarray(q).copy(); idx[al <= 12] = 255
    g = Image.fromarray(idx, mode="P"); g.putpalette(q.getpalette()[:765]+[0,0,0]); g.info["transparency"] = 255
    G.append(g)
G[0].save(out+".gif", save_all=True, append_images=G[1:], duration=dur, loop=0,
          transparency=255, disposal=2, optimize=False)
tw = []
for p in [out+".webp", out+".gif"]:
    im = Image.open(p); d = []
    for i in range(im.n_frames):
        im.seek(i); im.load(); d.append(im.info["duration"])
    tw.append(sum(d))
anmf = open(out+".webp", "rb").read().count(b"ANMF")
W = [np.asarray(Image.open(out+".webp").convert("RGBA"))]
im = Image.open(out+".webp"); gi = Image.open(out+".gif"); errs = []
for i in range(n):
    im.seek(i); im.load(); gi.seek(i); gi.load()
    a1 = np.asarray(im.convert("RGBA")).astype(int); a2 = np.asarray(gi.convert("RGBA")).astype(int)
    m = a1[...,3] > 12
    errs.append(np.abs(a1[...,:3]-a2[...,:3])[m].mean())
print("%-16s %3dx%-3d n=%2d  webp %4dms  gif %4dms  %s  ANMF %d  GIFerr %.2f"
      % (out, A[0].size[0], A[0].size[1], n, tw[0], tw[1],
         "MATCH" if tw[0] == tw[1] else "MISMATCH", anmf, np.mean(errs)))
