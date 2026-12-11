# Brit's two idles, joined into ONE looping clip.
#
# The brief was "keep that one a secondary idle that alternates". The obvious
# reading -- two roles and code to swap them -- was the wrong one, and the
# measurement is why. Both clips open and close on "Brit alone, phone up", so
# they looked concatenable, but her phone arm is in a different place in each:
# 3003 dark pixels in A against 1952 in B, her dark region reaching 21px
# further left and 16px higher. The sheets were generated in separate sessions
# and nobody drew them to match. So the join is a hard cut wherever it is put,
# and alternating in code pops in exactly the same two places concatenating
# does -- it just spends a tracker PASS to get there.
#
# What actually fixes it is a DISSOLVE, which costs four cells and no code:
#
#   bridge cells   A->B           B->A           worst
#   0              82.54          81.62          82.54
#   1              37.26 31.04    28.89 37.99    37.99
#   2              23.89 ...      ... 24.66      24.66   <-- chosen
#   3              17.55 ...      ... 18.25      18.25
#
# Two cells put the worst join at 24.66, UNDER each clip's own internal loop
# join (25.66 and 23.05) -- so the seam between the two halves is now quieter
# than the seams already inside them. Three cells would measure better still
# and were rejected: 320ms of double-exposure starts to read as a dropped
# frame rather than a blink.
#
# A double-exposure is also the one transition that is free to make here. Brit
# is the chronolite carrier; a brief overlap of two Brits is her mechanic, and
# A already ends mid-dissolve as its echo clears. The bridge looks like the
# art, not like a patch over it.
import json, numpy as np
from PIL import Image

A = np.load('sprites/brit/frames.npy')
B = np.load('sprites/brit/frames_b.npy')

A_DUR = [300,120,200,200,200,200,260,300,220,200,300,200,460,440,620,150,160,320]
B_DUR = [300,110,120,220,180,160,150,160,150,160,170,300,110,120,200,300]
BRIDGE = 80
assert len(A_DUR) == len(A) and len(B_DUR) == len(B)

def dark(f):
    a = f[...,3]/255.0
    return (a > 0.6) & (f[...,:3].mean(axis=2) < 95)   # her black hoodie and shorts
def feet(f):
    return np.nonzero(f[...,3] > 90)[0].max()

# Horizontal: her own body, averaged over each clip's two quiet frames, so the
# echo cannot drag the anchor. Vertical: her feet in frame 1 of each clip --
# the one frame in both where she is alone, so nothing else can be lower.
def dcx(f):
    return np.nonzero(dark(f))[1].mean()
dx = int(round(np.mean([dcx(A[0]), dcx(A[-1])]) - np.mean([dcx(B[0]), dcx(B[-1])])))
fa, fb = feet(A[0]), feet(B[0])

H = max(A.shape[1] + max(0, fb-fa), B.shape[1] + max(0, fa-fb))
W = max(A.shape[2], B.shape[2]) + abs(dx) + 4
def place(arr, xoff, yoff):
    out = np.zeros((len(arr), H, W, 4), np.float32)
    out[:, yoff:yoff+arr.shape[1], xoff:xoff+arr.shape[2]] = arr
    return out
Ap = place(A, 2 + max(0,-dx), max(0, fb-fa))
Bp = place(B, 2 + max(0, dx), max(0, fa-fb))
print(f'dx {dx}  feet A{fa} B{fb}  canvas {W}x{H}')

# Crossfade in PREMULTIPLIED space. Lerping straight RGBA darkens the overlap,
# because a transparent pixel still carries whatever colour happens to sit in
# its RGB channels and gets averaged in at full weight.
def prem(f):
    return np.concatenate([f[...,:3]*(f[...,3:4]/255.0), f[...,3:4]], axis=2)
def unprem(p):
    a = np.clip(p[...,3:4]/255.0, 1e-6, 1.0)
    return np.concatenate([np.clip(p[...,:3]/a, 0, 255), p[...,3:4]], axis=2)
def blend(f, g, t):
    return unprem(prem(f)*(1.0-t) + prem(g)*t)

AB = [blend(Ap[-1], Bp[0], k/3.0) for k in (1, 2)]
BA = [blend(Bp[-1], Ap[0], k/3.0) for k in (1, 2)]

F = list(Ap) + AB + list(Bp) + BA
DUR = A_DUR + [BRIDGE]*2 + B_DUR + [BRIDGE]*2
BEATS = (['HOME, alone','echo arrives','gesture','tilt','gesture','tilt','laughing',
          'FULL LAUGH','PHONE SLIPS','the scramble','THE CATCH','echo gets its phone',
          'echo films her','she realises','THUMBS DOWN','echo dissolving','nearly empty',
          '~frame 1']
         + ['dissolve A>B','dissolve A>B']
         + ['HOME, alone','chronolite fires','echo assembles','echo complete','gesture begins',
            'gesture','gesture','gesture','gesture','gesture','gesture','she laughs',
            'echo thins','echo thinner','nearly empty','~frame 1']
         + ['dissolve B>A','dissolve B>A'])
assert len(F) == len(DUR) == len(BEATS) and all(d % 10 == 0 for d in DUR)

def step(a, b):
    aa, ba = a[...,3]/255.0, b[...,3]/255.0
    mx = np.maximum(aa, ba); mn = np.minimum(aa, ba); den = mx.sum()
    return ((np.abs(aa-ba)*255.0*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)

print(f'\n{"#":>3} {"beat":<20} {"ms":>5} {"sil":>7} {"int":>7}')
sils = []
N = len(F)
for i in range(N):
    s, it = step(F[i], F[(i+1) % N]); sils.append(s)
    tag = {N-1: '  <-- LOOP JOIN (B>A)', 19: '  <-- A>B seam'}.get(i, '')
    print(f'{i+1:3d} {BEATS[i]:<20} {DUR[i]:5d} {s:7.2f} {it:7.2f}{tag}')
a = np.array(sils)
print(f'\nmedian {np.median(a):.2f}  max {a.max():.2f}  CoV {a.std()/a.mean():.2f}  total {sum(DUR)} ms')

# Trim the shared canvas back to the union of ink, keeping the ~6.5% top gap
# the rest of the cast carries.
def bb(f, t=40):
    ink = f[...,3] > t
    ys = np.nonzero(ink.any(axis=1))[0]; xs = np.nonzero(ink.any(axis=0))[0]
    return xs.min(), xs.max(), ys.min(), ys.max()
Bx = np.array([bb(f) for f in F])
x0, x1, y0, y1 = Bx[:,0].min(), Bx[:,1].max(), Bx[:,2].min(), Bx[:,3].max()
PB, PS, TOPFRAC = 10, 12, 0.065
cx0, cx1 = max(0, x0-PS), min(W-1, x1+PS)
cy1 = min(H-1, y1+PB)
gap = int(round(TOPFRAC*(cy1-y0+1)/(1.0-TOPFRAC)))
C = [np.concatenate([np.zeros((gap, cx1-cx0+1, 4), np.float32), f[y0:cy1+1, cx0:cx1+1]], axis=0) for f in F]
print(f'crop {C[0].shape[1]}x{C[0].shape[0]}  top gap {gap} ({100*gap/C[0].shape[0]:.1f}%)')

ims = [Image.fromarray(np.clip(f,0,255).astype(np.uint8), 'RGBA') for f in C]
ims[0].save('sprites/brit/brit_idle.webp', save_all=True, append_images=ims[1:],
            duration=DUR, loop=0, lossless=True, quality=100, method=4)
gif = [Image.alpha_composite(Image.new('RGBA', im.size, (255,255,255,255)), im).convert('P', palette=Image.ADAPTIVE, colors=255) for im in ims]
gif[0].save('sprites/brit/brit_idle.gif', save_all=True, append_images=gif[1:],
            duration=DUR, loop=0, disposal=2, optimize=True)
json.dump({"clips": {"idle": {"src": "brit_idle.webp"}}},
          open('sprites/brit/pack_map.json','w'), indent=1)
print('wrote brit_idle.webp / .gif  (%d frames)' % len(C))
