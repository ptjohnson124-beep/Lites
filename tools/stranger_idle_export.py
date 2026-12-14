"""Export Mr. Stranger's idle: palette lock, and the slowest clip in the file.

220 ms base -- slower than John's 210, which held the record until now. The
rate is the characterisation: he is a man holding himself at semi-ritualized
on purpose, and nothing about him should look eager.

The timing is flat for seven frames and then does one thing:

  1-7    220    nothing happens, and that is the point. The gold arm drifts,
                the cloth tails lag behind it, the collar starts to spark.
  8      200    a slight quickening -- the only tell that something is coming
  9      110    THE CLAMP. The collar snaps a notch tight. This is the
                fastest frame in the clip by a factor of two, because a
                clamp is sudden; it is over before he can decide anything.
  10-11  400    HELD. Nearly four times the base rate. The collar is lit,
                the blade in his chest is lit to the top, the gold arm is
                locked rigid, and his eye is closed. He does not flinch.
                This is the whole clip.
  12     260    the release, easing out
  13     240    still easing
  14-16  220    back to the base rate, and frame 16 hands off to frame 1

Snap-then-hold is the shape: 110 ms in and 800 ms sitting in it. A clamp
that eased in would read as him choosing it, and the point of the brace is
that the pressure is not something he chooses -- only whether he moves.
"""
from PIL import Image
import numpy as np

DUR = [220, 220, 220, 220, 220, 220, 220, 200, 110, 400, 400, 260, 240, 220, 220, 220]
NAME = "stranger_idle"
SP = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/stranger"

c = np.load(f"{SP}/reg_idle.npy")
al = c[..., 3] > 40
ys, xs = np.nonzero(al.any(axis=0))
PT, PB, PS = 26, 10, 12
y0, y1 = max(0, ys.min()-PT), min(c.shape[1], ys.max()+PB+1)
x0, x1 = max(0, xs.min()-PS), min(c.shape[2], xs.max()+PS+1)
crop = c[:, y0:y1, x0:x1]
print("crop %dx%d   top gap %d = %.1f%%" % (crop.shape[2], crop.shape[1], PT, PT/crop.shape[1]*100))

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
ims[0].save(f"sprites/stranger/{NAME}.webp", save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True)
gi = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT) for im in ims]
gi[0].save(f"sprites/stranger/{NAME}.gif", save_all=True, append_images=gi[1:],
           duration=DUR, loop=0, disposal=2, optimize=False)
raw = open(f"sprites/stranger/{NAME}.webp", "rb").read()
w = Image.open(f"sprites/stranger/{NAME}.webp"); tot = 0
for k in range(w.n_frames): w.seek(k); w.load(); tot += w.info.get("duration", 0)
print(f"webp {w.n_frames} frames, {tot} ms total (DUR sums to {sum(DUR)}), "
      f"ANMF {raw.count(b'ANMF')}, {len(raw)/1024:.0f} KB")
print(f"  the clamp: frame 9 snaps in {DUR[8]} ms, frames 10-11 hold {DUR[9]+DUR[10]} ms against a {DUR[0]} ms base")

# does the chest light actually survive the shrink? that was the open question
for idx in (0, 9):
    f0 = Image.fromarray(locked[idx], "RGBA")
    bg = Image.new("RGBA", f0.size, (255, 255, 255, 255))
    flat = Image.alpha_composite(bg, f0).convert("RGB")
    t = flat.resize((int(flat.width*90/flat.height), 90), Image.LANCZOS)
    g = np.asarray(t).astype(float).mean(axis=2)
    ed = (np.abs(np.diff(g, axis=0)).mean()+np.abs(np.diff(g, axis=1)).mean())/2
    h90, w90 = g.shape
    chest = g[int(h90*0.14):int(h90*0.30), int(w90*0.35):int(w90*0.70)]
    print(f"  frame {idx+1:2d}: edge density @90px {ed:5.2f}   chest brightest pixel {chest.max():5.1f}")
