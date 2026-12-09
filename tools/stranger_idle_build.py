"""Mr. Stranger's idle -- 16 frames, two 2x4 sheets.

The cleanest sheet pair in the project, and that is the prompt's doing. It
led with an explicit DO-NOT-MOVE list (feet, legs, boots, coat, both metal
hands, the drawn sword, head, shoulders) instead of asking for restraint in
adjectives, and the generator held all of it:

    figure height   480-485   = 1.0%   (every other character needed a scale
                                        normalisation pass; this one does not)
    foot line       483-486   = 3 px
    foot-band x     215.0-217.4 = 2.4 px
    figure width    186-208   = 11%    <- the gold arm and the cloth tails,
                                          which is the entire animation

So registration is the simple case: anchor the foot band bottom-centre, like
Maverick and John, and leave everything else alone.

NOTHING IS NORMALISED OR AMPLIFIED, deliberately, on both counts:

- No scale normalisation. The 1% height drift is under 2 px on a 483 px
  figure and under 1 px at the size he is actually drawn. Resampling all 16
  frames to chase it would cost more in softness than it buys in precision.
  That calculus is the opposite of Justarr's, where the generator put in a
  real 5% step that read as a bounce.
- No imposed breath. He is holding himself still on purpose -- the clip is
  about a man at semi-ritualized refusing to move while the collar tightens
  on him -- so the breath stays at whatever was drawn. This is John's
  reasoning: being nearly motionless IS the performance, and amplifying it
  would be arguing with the character.

The motion lives entirely in the interior: the gold arm off the brace, the
cloth tails lagging three frames behind it, the collar ratcheting, the blade
in his chest lighting up. Interior motion is free against the silhouette
budget, which is why a clip this static can still carry an event.

Usage: stranger_idle_build.py
"""
from PIL import Image
import numpy as np
from scipy import ndimage

REF = "/home/user/Lites/sprites/stranger/ref/"
OUT = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/stranger"
SHEETS = ["idle_sheet_1", "idle_sheet_2"]

def key(rgb):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    a = np.maximum(np.clip((251.0-mn)/8.0, 0, 1), np.clip((mx-mn-4.0)/6.0, 0, 1))
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(a, 1e-3)[..., None]
    out[..., :3] = np.clip((rgb - 255.0*(1.0-a[..., None]))/safe, 0, 255)
    out[..., 3] = a*255.0
    return out

def clean(r):
    """Neighbouring cells' ink, if any. This pair is almost free of it."""
    ink = r[..., 3] > 40
    lab, n = ndimage.label(ink)
    if n == 0: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    border = set(lab[0].tolist()) | set(lab[-1].tolist()) | \
             set(lab[:, 0].tolist()) | set(lab[:, -1].tolist())
    border.discard(0)
    kill = np.zeros(n+1, bool)
    for c in border:
        c = int(c)
        if c != main: kill[c] = True
    rm = kill[lab]; r[rm] = 0.0
    return int(rm.sum())

cells = []
for name in SHEETS:
    A = np.asarray(Image.open(REF+name+".png").convert("RGB")).astype(np.float32)
    H, W, _ = A.shape; ch, cw = H//2, W//4
    for r in range(2):
        for c in range(4):
            cells.append(key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw]))
print("bleed removed:", [clean(r) for r in cells])

figs = []
for rgba in cells:
    ink = rgba[..., 3] > 40
    ys, xs = np.nonzero(ink)
    feet = int(ys.max()); top = int(ys.min())
    by, bx = np.nonzero(ink[feet-18:feet+1])      # the boots
    figs.append(dict(rgba=rgba, top=top, feet=feet, cx=bx.mean(),
                     h=feet-top+1, w=xs.max()-xs.min()+1))

h = np.array([f["h"] for f in figs], float)
ft = np.array([f["feet"] for f in figs], float)
cx = np.array([f["cx"] for f in figs], float)
w = np.array([f["w"] for f in figs], float)
print(f"\nheight   {h.min():.0f}-{h.max():.0f}  ({(h.max()-h.min())/h.mean()*100:.1f}%)  -> left alone")
print(f"foot line {ft.min():.0f}-{ft.max():.0f}  ({ft.max()-ft.min():.0f}px)  -> anchored")
print(f"foot-band x {cx.min():.1f}-{cx.max():.1f}  ({cx.max()-cx.min():.1f}px)  -> anchored")
print(f"width    {w.min():.0f}-{w.max():.0f}  ({(w.max()-w.min())/w.mean()*100:.1f}%)  <- the gold arm and the tails")

CW, CH = 560, 620
TX, FLOOR = CW//2, CH-40
canvas = np.zeros((16, CH, CW, 4), np.float32)
for i, f in enumerate(figs):
    dx = int(round(TX - f["cx"])); dy = int(round(FLOOR - f["feet"]))
    src = f["rgba"]; h_, w_, _ = src.shape
    sx0, sy0 = max(0, -dx), max(0, -dy); dx0, dy0 = max(0, dx), max(0, dy)
    ww = min(w_-sx0, CW-dx0); hh = min(h_-sy0, CH-dy0)
    canvas[i, dy0:dy0+hh, dx0:dx0+ww] = src[sy0:sy0+hh, sx0:sx0+ww]
np.save(f"{OUT}/reg_idle.npy", canvas)

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.
    mx = np.maximum(aa, ab); mn = np.minimum(aa, ab); den = mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[..., :3]-b[..., :3]).mean(axis=2)*mn*mx).sum()/den)
sil, inter = zip(*[step(canvas[i], canvas[(i+1) % 16]) for i in range(16)])
sil = np.array(sil); inter = np.array(inter)
print(f"\nSILHOUETTE median {np.median(sil):.1f}  max {sil.max():.1f}  CoV {sil.std()/sil.mean():.2f}")
print(f"INTERIOR   median {np.median(inter):.1f}  max {inter.max():.1f}  <- where this clip lives")
print(f"  sheet join 8->9 {sil[7]:.1f}   loop join 16->1 {sil[15]:.1f}")
print("  silhouette per step: " + " ".join(f"{v:.0f}" for v in sil))
