"""Justarr idles — 16 frames each, two 2x4 sheets per clip.

Two corrections were needed on the regular idle and neither is the art's
fault in the way it first looked.

1. ANCHOR. The foot band is wrong for her. Her body leans relative to her
   feet frame to frame -- frame 1 spans x 223-372 and frame 3 spans 194-345,
   a 28 px lean on a 150 px figure -- so anchoring on the feet threw the body
   around and the silhouette step hit 170. Anchoring on the figure CENTROID
   halves it. Measured: feet 170.8 max / CoV 1.21, centroid 78.7 / 0.95,
   bbox-centre 78.7 / 0.83.

2. SCALE. The residual was not motion. Her height goes 504,505 then steps to
   ~482 for the rest of sheet 1, and 505,504,505 then ~481 for sheet 2 -- a
   5% scale jump at frames 3 and 12, not a breath. The requested breath (0 up
   to 2 and back) was not drawn at all. So the frames are normalised to a
   common height and the intended curve is imposed, the same correction used
   on Angi's float and the husk's breath.

Both states stand, so both anchor bottom-centre on the foot band, like
Maverick and John. The transformed state stands on rollerblades; the wheels
are the contact point and the band catches them fine.

No amplification on either. Her regular idle is meant to be almost nothing
happening (the point is frame 11, where the stars stay lit through her closed
eyelids), and her transformed idle gets its motion from twin tails that lag
three frames behind the body -- both are interior-led clips, like John's.

Usage: justarr_idle_build.py [reg|trans]
"""
from PIL import Image
import numpy as np
import sys

TAG = sys.argv[1] if len(sys.argv) > 1 else "reg"
SHEETS = ["trans_idle_sheet_1","trans_idle_sheet_2"] if TAG=="trans" else ["reg_idle_sheet_1","reg_idle_sheet_2"]
REF = "/home/user/Lites/sprites/justarr/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/justarr"

def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

cells = []
for name in SHEETS:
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
    band = feet - int(0.05*(feet-top))
    by, bx = np.nonzero(ink[band:feet+1])
    figs.append(dict(rgba=rgba, top=top, feet=feet, cx=bx.mean(), h=feet-top+1))

# normalise the scale step out and impose the intended breath
BREATH = [0,0,1,2,2,2,1,0, 0,0,1,1,2,2,1,0]
# Only the regular idle needs this. The transformed one's body height was
# already stable at 0.7% and its motion lives in the twin tails, not the
# torso -- imposing a breath there took its max from 68.5 to 82.6.
# AMP was 14 px on the regular idle and it was a mistake. With the figure
# anchored at the feet, a taller frame lifts her head up the frame, which
# reads as bouncing -- and she is supposed to be a schoolgirl standing still.
# The uniform scale normalisation above still runs (it removes the
# generator's 5% scale step); only the added breath is gone. Her body now
# holds level and the whole clip is carried by her eyes.
AMP = 0.0
raw = np.array([f["h"] for f in figs], float)
base = raw.min()
# Two stages, and the order matters. The generator drew her at two different
# OVERALL scales, not two stretches, so stage one is a UNIFORM resize -- a
# height-only squash kept the wrong width and left the silhouette step at 73.
# Stage two then adds the breath as a vertical-only stretch on top.
for f in figs:
    k = base/f["h"]
    if abs(k-1) > 1e-4:
        im = Image.fromarray(f["rgba"].astype(np.uint8), "RGBA")
        im = im.resize((max(1,int(round(im.width*k))), max(1,int(round(im.height*k)))), Image.LANCZOS)
        f["rgba"] = np.asarray(im).astype(np.float32)
        ink = f["rgba"][..., 3] > 40
        ys, xs = np.nonzero(ink)
        f["top"], f["feet"], f["cx"] = ys.min(), ys.max(), xs.mean()
        f["h"] = f["feet"]-f["top"]+1

for i, f in enumerate(figs):
    target = (f["h"] + BREATH[i]/2.0*AMP) if AMP > 0 else f["h"]
    k = target/f["h"]
    if abs(k-1) > 1e-4:
        im = Image.fromarray(f["rgba"].astype(np.uint8), "RGBA")
        im = im.resize((im.width, max(1, int(round(im.height*k)))), Image.LANCZOS)
        f["rgba"] = np.asarray(im).astype(np.float32)
        ink = f["rgba"][..., 3] > 40
        ys, xs = np.nonzero(ink)
        f["top"], f["feet"], f["cx"] = ys.min(), ys.max(), xs.mean()
        f["h"] = f["feet"]-f["top"]+1
print(f"[{TAG}] height normalised: raw {raw.min():.0f}-{raw.max():.0f} "
      f"({(raw.max()-raw.min())/raw.mean()*100:.1f}%) -> imposed breath, amp {AMP:.0f}px")

hs = np.array([f["h"] for f in figs], float)
ws = []
for f in figs:
    xs = np.nonzero((f["rgba"][...,3]>40).any(axis=0))[0]
    ws.append(xs.max()-xs.min()+1)
print(f"[{TAG}] figure height per frame:")
print("  sheet1 " + " ".join(f"{int(h):4d}" for h in hs[:8]))
print("  sheet2 " + " ".join(f"{int(h):4d}" for h in hs[8:]))
print(f"  height range {hs.min():.0f}-{hs.max():.0f} = {(hs.max()-hs.min())/hs.mean()*100:.1f}%")
print(f"  width  range {min(ws)}-{max(ws)} = {(max(ws)-min(ws))/np.mean(ws)*100:.1f}%  <- tails/ribbon travel")

CW, CH = (900, 680) if TAG=="trans" else (560, 680)
TX, FLOOR = CW//2, CH-24
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["cx"])); dy = int(round(FLOOR - f["feet"]))
    src = f["rgba"]; h, w, _ = src.shape
    sx0, sy0 = max(0,-dx), max(0,-dy); dx0, dy0 = max(0,dx), max(0,dy)
    ww = min(w-sx0, CW-dx0); hh = min(h-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]
np.save(f"{OUT}/reg_{TAG}.npy", canvas)

def step(a,b):
    aa,ab=a[...,3]/255.,b[...,3]/255.
    mx=np.maximum(aa,ab); mn=np.minimum(aa,ab); den=mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(canvas[i], canvas[(i+1)%16]) for i in range(16)])
sil=np.array(sil); inter=np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}")
print(f"  sheet join 8->9 {sil[7]:.1f}   loop join 16->1 {sil[15]:.1f}")
