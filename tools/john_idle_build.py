"""John idle — 16 frames, two 2x4 sheets.

He stands, so this anchors bottom-centre on the boot band, like Maverick.

DELIBERATELY NO AMPLIFICATION. The husk's breath was amplified from 5.1% to
9.7% of figure height because a big animal under-delivered it. John is the
opposite case: being nearly motionless IS the design. He is a man standing
very still because moving makes it worse, and the animation lives in the
corruption -- the crack flickering, the chest glow running opposite to his
breath, the vapour redrawn every frame.

So the silhouette step is expected to come in LOW, under the cast band, and
that is correct rather than a fault. Interior is the number to watch.
"""
from PIL import Image
import numpy as np

REF = "/home/user/Lites/sprites/john/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/john"

def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

cells = []
for name in ["idle_sheet_1", "idle_sheet_2"]:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))

figs = []
for rgba in cells:
    ink = rgba[..., 3] > 40
    ys, xs = np.nonzero(ink)
    top, feet = ys.min(), ys.max()
    band = feet - int(0.06*(feet-top))
    by, bx = np.nonzero(ink[band:feet+1])
    figs.append(dict(rgba=rgba, top=top, feet=feet, cx=bx.mean(), h=feet-top+1))

hs = np.array([f["h"] for f in figs], float)
print("figure height per frame (his breath is meant to be tiny):")
print("  sheet1 " + " ".join(f"{int(h):4d}" for h in hs[:8]))
print("  sheet2 " + " ".join(f"{int(h):4d}" for h in hs[8:]))
print(f"  range {hs.min():.0f}-{hs.max():.0f} = {(hs.max()-hs.min())/hs.mean()*100:.1f}% of height "
      f"(husk 9.7% after amplifying, Angi 9.7%)")
fe = np.array([f["feet"] for f in figs])
print(f"  feet {fe.min()}-{fe.max()} ({fe.max()-fe.min()} px of drift)")

CW, CH = 620, 620
TX, FLOOR = CW//2, CH-26
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["cx"])); dy = int(round(FLOOR - f["feet"]))
    src = f["rgba"]; h, w, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy); dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w-sx0, CW-dx0); hh = min(h-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]
np.save(f"{OUT}/reg.npy", canvas)

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)

sil, inter = zip(*[step(canvas[i], canvas[(i+1) % 16]) for i in range(16)])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"   LOW is correct here -- he is standing still on purpose")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}  <- this is the animation")
print(f"\n  sheet join  8->9  sil {sil[7]:5.1f}  int {inter[7]:5.1f}")
print(f"  loop join  16->1  sil {sil[15]:5.1f}  int {inter[15]:5.1f}")
for i in range(16):
    tag = "  <- sheet join" if i == 7 else ("  <- loop join" if i == 15 else "")
    print(f"  {i+1:2d}->{(i+1)%16+1:2d}  sil {sil[i]:5.1f}  int {inter[i]:5.1f}  {'#'*int(inter[i]/1.5)}{tag}")
