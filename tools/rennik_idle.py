"""Rennik's idle. Cut, key, register, measure."""
import numpy as np
from PIL import Image
from scipy import ndimage

def hybrid_key(rgb, thr=246, erode=2):
    mn = rgb.min(axis=2); mx = rgb.max(axis=2)
    wa = np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    near = mn > thr
    lab, n = ndimage.label(near)
    border = set(lab[0].tolist())|set(lab[-1].tolist())|set(lab[:,0].tolist())|set(lab[:,-1].tolist())
    border.discard(0)
    bg = np.isin(lab, list(border)) if border else np.zeros_like(near)
    core = ndimage.binary_erosion(~bg, np.ones((3,3)), iterations=erode)
    out = np.zeros(rgb.shape[:2]+(4,), np.float32)
    safe = np.maximum(wa,1e-3)[...,None]
    soft = np.clip((rgb - 255.0*(1.0-wa[...,None]))/safe, 0, 255)
    out[...,:3] = np.where(core[...,None], rgb, soft)
    out[...,3]  = np.where(core, 255.0, wa*255.0)
    return out

def drop_bleed(f, t=40, keep=400):
    ink = f[...,3] > t
    lab, n = ndimage.label(ink)
    if n <= 1: return 0
    sizes = ndimage.sum(ink, lab, range(1, n+1))
    main = int(np.argmax(sizes)) + 1
    removed = 0
    for k in range(1, n+1):
        if k == main or sizes[k-1] >= keep: continue
        m = lab == k
        if m[0].any() or m[-1].any() or m[:,0].any() or m[:,-1].any():
            f[m] = 0.0; removed += int(sizes[k-1])
    return removed

def cells(path, rows=2, cols=4):
    a = np.array(Image.open(path).convert('RGB')).astype(np.float32)
    H, W = a.shape[:2]; ch, cw = H//rows, W//cols
    return [hybrid_key(a[r*ch:(r+1)*ch, c*cw:(c+1)*cw]) for r in range(rows) for c in range(cols)]

F = cells('sprites/rennik/ref/SRC_idle_s1.png') + cells('sprites/rennik/ref/SRC_idle_s2.png')
for i, f in enumerate(F, 1):
    r = drop_bleed(f)
    if r: print(f'  f{i}: dropped {r}px bleed')

def bbox(f, t=40):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
    return xs.min(), xs.max(), ys.min(), ys.max()

def feet(f, t=100):
    """Bottom of the figure and how wide the contact is - detects a hop."""
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]
    bot = ys.max()
    band = ink[bot-5:bot+1]
    return bot, int(band.sum())

print(f'\n{"#":>3} {"x0":>5}{"x1":>5}{"y0":>5}{"y1":>5} {"w":>5}{"h":>5} {"bottom":>7} {"footpx":>7}')
for i, f in enumerate(F, 1):
    b = bbox(f); bt, fp = feet(f)
    print(f'{i:3d} {b[0]:5d}{b[1]:5d}{b[2]:5d}{b[3]:5d} {b[1]-b[0]+1:5d}{b[3]-b[2]+1:5d} {bt:7d} {fp:7d}')

# ---------------------------------------------------------------------------
# The sheets came back with the crouch held throughout and the ears carrying
# the motion. Played as drawn the loop had to close 16 -> 1 at a silhouette
# delta of 71.4, the worst step in the clip. Rotating so it closes on the
# 6 -> 7 step instead puts the join at 4.84 - the stillest moment there is -
# and costs nothing, since rotation only chooses WHICH existing step is the
# join. The large interior steps are ear snaps and are meant to be abrupt.
# ---------------------------------------------------------------------------
def boots(f, band=22, t=100):
    ink = f[...,3] > t
    bot = np.nonzero(ink.any(axis=1))[0].max()
    m = ink.copy(); m[:bot-band] = False
    ys, xs = np.nonzero(m)
    return xs.mean(), ys.max()

def shift_y(f, dy):
    if dy == 0: return f.copy()
    o = np.zeros_like(f)
    if dy > 0: o[dy:] = f[:-dy]
    else: o[:dy] = f[-dy:]
    return o

TARGET = 408
F = [shift_y(f, TARGET - int(boots(f)[1])) for f in F]

ORDER = [7,8,9,10,11,12,13,14,15,16,1,2,3,4,5,6]
# Re-timed faster. He is impatient, so the clip should feel restless; the
# first pass ran 3760 ms and read as measured rather than twitchy. Frames in
# the middle of a slow change are cut shortest, poses held before an ear snap
# keep a little more so the snap registers, and the two scratch frames and the
# frame before the loop join keep the most, since those are the only moments
# he is actually still.
# The glasses gesture runs positions 14, 15, 16 and 1 - measured as skin
# pixels in the upper third, which peak at 935, 711, 932 and 791 against a
# ~500 baseline - so it carries straight across the loop join. Position 15 is
# the adjust itself: its largest lens blob drops to 263px against ~600
# elsewhere, so the glint genuinely changes there and was simply too brief to
# read. Those four frames now hold 1070 ms between them instead of 740.
# The twitchy ear section is trimmed to pay for most of it, so the clip only
# grows 170 ms overall and still reads restless. Position 16 can afford the
# longest hold of all because it is the loop join, the stillest step at 4.84.
# Positions 8 to 12 are a SPRING, found by measuring head-to-ground height
# rather than the figure's bottom - his toes never leave the ground, so the
# bottom is flat at 405-411 and says nothing, while his head travels 363 ->
# 394 -> 378, a 31px range, 8.1% of his height. Timed as a spring: the
# compressed frame HOLDS to load, the extension is the fastest frame in the
# clip at 90 ms so it snaps, and the apex HOLDS so the top of it registers.
DUR   = [200,130,120,130,150,150,140,200, 90,190,130,150,150,240,300,330]
assert len(ORDER) == len(DUR) == 16 and all(d % 10 == 0 for d in DUR)
S = [F[i-1] for i in ORDER]

def step(a,b):
    aa,ba = a[...,3]/255., b[...,3]/255.
    mx=np.maximum(aa,ba); mn=np.minimum(aa,ba); den=mx.sum()
    return ((np.abs(aa-ba)*255.*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

print(f'\n{"pos":>4}{"drawn":>7}{"ms":>6}{"sil":>8}{"int":>8}')
sils=[]
for i in range(16):
    j=(i+1)%16
    s,it = step(S[i],S[j]); sils.append(s)
    tag='  <-- LOOP JOIN' if i==15 else ''
    print(f'{i+1:4d}{ORDER[i]:7d}{DUR[i]:6d}{s:8.2f}{it:8.2f}{tag}')
a=np.array(sils)
print(f'\nmedian {np.median(a):.2f}  max {a.max():.2f}  CoV {a.std()/a.mean():.2f}  total {sum(DUR)} ms')

# His ears reach the top of the cell, so cropping alone cannot give the ~6%
# top gap the rest of the cast has (Maverick 6.9, Justarr 6.6). The canvas is
# padded above instead of cropped, with the amount solved for rather than
# guessed: gap = TOPFRAC * (content + gap + PB).
B = np.array([bbox(f) for f in S])
x0,x1,y0,y1 = B[:,0].min(), B[:,1].max(), B[:,2].min(), B[:,3].max()
PB,PS,TOPFRAC = 10,12,0.065
H,W = S[0].shape[:2]
cx0,cx1 = max(0,x0-PS), min(W-1,x1+PS)
cy1 = min(H-1, y1+PB)
content = cy1 - y0 + 1
gap = int(round(TOPFRAC*(content)/(1.0-TOPFRAC)))
C=[]
for f in S:
    body = f[y0:cy1+1, cx0:cx1+1]
    pad = np.zeros((gap, body.shape[1], 4), np.float32)
    C.append(np.concatenate([pad, body], axis=0))
print(f'crop {C[0].shape[1]}x{C[0].shape[0]}  top gap {gap} ({100*gap/C[0].shape[0]:.1f}%)')

ims=[Image.fromarray(np.clip(f,0,255).astype(np.uint8),'RGBA') for f in C]
ims[0].save('sprites/rennik/rennik_idle.webp', save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True, quality=100, method=4)
gif=[Image.alpha_composite(Image.new('RGBA',im.size,(255,255,255,255)),im).convert('P',palette=Image.ADAPTIVE,colors=255) for im in ims]
gif[0].save('sprites/rennik/rennik_idle.gif', save_all=True, append_images=gif[1:],
            duration=DUR, loop=0, disposal=2, optimize=True)
print('wrote rennik_idle.webp / .gif')
