"""Export Angi's idle: crop, palette lock, 200 ms.

200 ms rather than Maverick's 170: this is a slow ominous float, not a
hyperactive teenager, and 16 x 200 gives a 3.2 s cycle.

No post bounce here. Maverick needed one because his heels column was
ignored across four generations; Angi's float was drawn and then re-timed in
the build step, so the silhouette already sits at a median of 32 inside the
cast band.
"""
from PIL import Image
import numpy as np

import sys
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/angi"

# 200 ms for the half-ritualized float; 220 for the Cantor, which is heavier
# and more finished and should feel slower still.
TAG = sys.argv[1] if len(sys.argv) > 1 else "idle"
if TAG == "transform":
    # a one-shot. It tightens as the machine closes on her, then settles and
    # holds on the last frame, which the feed hands back to the idle from.
    DUR = [180,150,130,120,110,110,110,110, 110,110,110,120,140,170,220,320]
    NAME = "angi_transform"
    LOOP = 1
elif TAG == "ritual_idle":
    DUR = [220]*16; NAME = "angi_ritualized_idle"; LOOP = 0
else:
    DUR = [200]*16; NAME = "angi_idle"; LOOP = 0
MS = DUR[0]

c = np.load(f"{SP}/reg_{TAG}.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0)); P = 6
y0, y1 = max(0, ys.min()-P), min(c.shape[1], ys.max()+P+1)
x0, x1 = max(0, xs.min()-P), min(c.shape[2], xs.max()+P+1)
crop = c[:, y0:y1, x0:x1]
print("crop %dx%d" % (crop.shape[2], crop.shape[1]))

def build_palette(frames, n=128):
    samp = np.concatenate([f[..., :3][f[..., 3] > 8] for f in frames])
    if len(samp) > 3_000_000:
        samp = samp[np.random.default_rng(0).choice(len(samp), 3_000_000, replace=False)]
    mont = Image.fromarray(samp.reshape(-1, 1, 3).astype(np.uint8))
    p = mont.quantize(colors=n, method=Image.Quantize.MEDIANCUT, kmeans=4)
    return np.array(p.getpalette()[:n*3], dtype=int).reshape(n, 3)

pal = build_palette(list(crop))
def snap(f):
    rgb = f[..., :3].reshape(-1, 3)
    d = ((rgb[:, None, :]-pal[None, :, :])**2).sum(axis=2)
    out = np.zeros(f.shape, np.uint8)
    out[..., :3] = pal[d.argmin(axis=1)].reshape(f.shape[0], f.shape[1], 3)
    out[..., 3] = (f[..., 3] > 40)*255
    return out

locked = np.stack([snap(f) for f in crop])
print("colours after lock: %d" % len(set(map(tuple, (locked[..., :3][locked[..., 3] > 0]//16)))))

ims = [Image.fromarray(locked[i], "RGBA") for i in range(16)]
ims[0].save(f"sprites/angi/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=LOOP, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/angi/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=LOOP, disposal=2, optimize=False)

raw = open(f"sprites/angi/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/angi/{NAME}.webp"); tot = 0
for k in range(w.n_frames):
    w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (sum of DUR = {sum(DUR)}), ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")

def step(a, b):
    aa, ab = a[..., 3]/255., b[..., 3]/255.; mx = np.maximum(aa, ab)
    return (np.abs(aa-ab)*255*mx).sum()/mx.sum()
rng = range(15) if TAG == "transform" else range(16)
s = np.array([step(locked[i].astype(float), locked[(i+1) % 16].astype(float)) for i in rng])
if TAG == "transform":
    print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  (one-shot, no loop)"
          % (np.median(s), s.max(), s.std()/s.mean(), s[7]))
else:
    print("final: median %.1f  max %.1f  CoV %.2f  | sheet join %.1f  loop join %.1f"
          % (np.median(s), s.max(), s.std()/s.mean(), s[7], s[15]))
# edge density at display size, the one acceptance test that proved real
f0 = Image.fromarray(locked[0], "RGBA")
bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
flat = Image.alpha_composite(bg, f0).convert("RGB")
t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
g = np.asarray(t).astype(float).mean(axis=2)
ed = (np.abs(np.diff(g, axis=0)).mean()+np.abs(np.diff(g, axis=1)).mean())/2
print(f"edge density @90px: {ed:.2f}   (Maverick 19.2, target under 22)")
