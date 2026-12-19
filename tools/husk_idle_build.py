"""Temper Husk idle — 16 frames, two 2x4 sheets.

Registration differs again. Maverick stands, so he anchors on the boot
centroid. Angi floats, so she anchors on her ground shadow. The husk stands
on talons and was drawn with no shadow at all, so it anchors bottom-centre on
the TALON BAND -- and unlike Angi's float, nothing here should be re-timed:
the breath IS the animation and it was drawn correctly.

Evidence it was: figure height climbs 426 -> 436 px across sheet 1 as it
fills, and width 349 -> 409 as the wings and chest feathers spread with it.
The feet never move, 435-442 across all sixteen frames.
"""
from PIL import Image
import numpy as np

REF = "/home/user/Lites/sprites/temper_husk/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/husk"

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
    # anchor on the talon band: the bottom 7% of the figure, where it meets the floor
    band = feet - int(0.07*(feet-top))
    by, bx = np.nonzero(ink[band:feet+1])
    figs.append(dict(rgba=rgba, top=top, feet=feet, cx=bx.mean()+0.0, h=feet-top+1))

hs = np.array([f["h"] for f in figs], float)
ws = []
for f in figs:
    xs = np.nonzero((f["rgba"][..., 3] > 40).any(axis=0))[0]
    ws.append(xs.max()-xs.min()+1)
print("breath, as drawn (figure height per frame):")
print("  sheet1 " + " ".join(f"{int(h):4d}" for h in hs[:8]))
print("  sheet2 " + " ".join(f"{int(h):4d}" for h in hs[8:]))
print("spread (figure width per frame):")
print("  sheet1 " + " ".join(f"{w:4d}" for w in ws[:8]))
print("  sheet2 " + " ".join(f"{w:4d}" for w in ws[8:]))
print(f"  height varies {hs.min():.0f}-{hs.max():.0f} ({(hs.max()-hs.min())/hs.mean()*100:.1f}%), "
      f"width {min(ws)}-{max(ws)} ({(max(ws)-min(ws))/np.mean(ws)*100:.1f}%)")

# The breath was drawn, but under-delivered and mismatched at the loop: frame
# 16 came back the SHORTEST (416 px) while frame 1 sits mid-breath (427),
# though both were specified as the bottom of the breath. So the intended
# curve is imposed and amplified, by scaling each frame vertically about its
# own feet -- which is what a chest filling actually does to an outline.
#
# Drawn range was 5.1% of figure height; this takes it to roughly 10%.
BREATH = [0,1,2,3,4,4,3,2, 2,1,0,0,1,2,1,0]   # joins matched: 2->2 and 0->0
AMP = 42.0

base = min(f["h"] for f in figs)
for i, f in enumerate(figs):
    target = base + BREATH[i]/4.0*AMP
    k = target/f["h"]
    if abs(k-1) > 1e-4:
        im = Image.fromarray(f["rgba"].astype(np.uint8), "RGBA")
        im = im.resize((im.width, max(1, int(round(im.height*k)))), Image.LANCZOS)
        f["rgba"] = np.asarray(im).astype(np.float32)
        ink = f["rgba"][..., 3] > 40
        ys, xs = np.nonzero(ink)
        f["top"], f["feet"] = ys.min(), ys.max()
        bnd = f["feet"] - int(0.07*(f["feet"]-f["top"]))
        by, bx = np.nonzero(ink[bnd:f["feet"]+1])
        f["cx"] = bx.mean(); f["h"] = f["feet"]-f["top"]+1
hs2 = np.array([f["h"] for f in figs], float)
print("after imposing and amplifying the breath:")
print("  sheet1 " + " ".join(f"{int(h):4d}" for h in hs2[:8]))
print("  sheet2 " + " ".join(f"{int(h):4d}" for h in hs2[8:]))
print(f"  range {hs2.min():.0f}-{hs2.max():.0f} = {(hs2.max()-hs2.min())/hs2.mean()*100:.1f}% of height")

CW, CH = 620, 600
TX, FLOOR = CW//2, CH-22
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
print(f"   (a creature should sit HIGH in the 25-45 band; ceiling 70)")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}")
print(f"\n  sheet join  8->9  {sil[7]:.1f}")
print(f"  loop join  16->1  {sil[15]:.1f}")
for i in range(16):
    tag = "  <- sheet join" if i == 7 else ("  <- loop join" if i == 15 else "")
    print(f"  {i+1:2d}->{(i+1)%16+1:2d}  {sil[i]:5.1f}  {'#'*int(sil[i]/1.5)}{tag}")
