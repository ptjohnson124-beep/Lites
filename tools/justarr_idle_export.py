"""Export Justarr's idles: palette lock.

reg   200 ms -- she is a schoolgirl standing still; the clip is meant to be
      almost nothing happening, and frame 11 is the only event in it.
trans 170 ms -- livelier, but the motion is the tails drifting rather than
      the body, so it should not feel hurried.
"""
from PIL import Image
import numpy as np, sys

TAG = sys.argv[1] if len(sys.argv) > 1 else "reg"

# Her regular idle runs at 200 ms, EXCEPT across the blink at frames 10-12.
# Frame 11 is the one where her eyes close and the teal stars stay lit
# through the closed lids -- the only event in the clip. At a flat 200 ms it
# went past before anyone could register it, so that frame holds more than
# twice as long and the two half-closed frames either side are stretched to
# ease into and out of it.
#
# Her FIRST blink (frames 4-6) stays at normal speed on purpose. The contrast
# between an ordinary blink and a slow one is what makes the second read as
# wrong rather than as a stylistic choice.
if TAG == "reg":
    DUR = [200]*16
    DUR[9], DUR[10], DUR[11] = 260, 460, 260     # frames 10, 11, 12
else:
    DUR = [170]*16
MS = DUR[0]
NAME = "justarr_idle" if TAG == "reg" else "justarr_transformed_idle"
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/justarr"

c = np.load(f"{SP}/reg_{TAG}.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
# Asymmetric crop: the regular sprite's antenna strand reaches the top of the
# ink box, so a symmetric 6px pad read as the head touching the frame edge.
# 34px above puts her top gap at ~6% of frame height, matching the rest of the cast.
PT, PB, PS = (34, 10, 10) if TAG == "reg" else (18, 8, 8)
y0, y1 = max(0, ys.min()-PT), min(c.shape[1], ys.max()+PB+1)
x0, x1 = max(0, xs.min()-PS), min(c.shape[2], xs.max()+PS+1)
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
ims[0].save(f"sprites/justarr/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/justarr/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/justarr/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/justarr/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  frame 11 (the eye shine) holds {DUR[10]} ms against {DUR[0]} ms elsewhere")
f0 = Image.fromarray(locked[0], "RGBA")
bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
flat = Image.alpha_composite(bg, f0).convert("RGB")
t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
g = np.asarray(t).astype(float).mean(axis=2)
print(f"edge density @90px: {(np.abs(np.diff(g,axis=0)).mean()+np.abs(np.diff(g,axis=1)).mean())/2:.2f}")
