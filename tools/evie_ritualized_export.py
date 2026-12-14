from PIL import Image
import numpy as np
C=np.load("evierit_reg.npy")
# A transformation, not a loop: the feed holds frame 16 because ritualized is
# in HOLD_LAST. Accelerates through the glitch, slows for each reveal, and
# gives GOING LIVE and the finished pose real weight.
DUR=[200,150,110,90, 80,100,110,90, 110,120,150,250, 140,180,200,400]
al=C[...,3]>8
ys,xs=np.nonzero(al.any(axis=0)); PAD=8
x0,x1=max(0,xs.min()-PAD),min(C.shape[2],xs.max()+1+PAD)
y0,y1=max(0,ys.min()-PAD),min(C.shape[1],ys.max()+1+PAD)
print("crop %dx%d"%(x1-x0,y1-y0))
bad=0
for i in range(16):
    m=al[i,y0:y1,x0:x1]
    e=m[0].sum()+m[-1].sum()+m[:,0].sum()+m[:,-1].sum()
    if e: print("  WARNING f%d %d px on crop edge"%(i+1,e)); bad+=1
if not bad: print("  no ink on any crop edge — the GOING LIVE / Hello chat text stayed inside")
fr=[Image.fromarray(np.clip(C[i,y0:y1,x0:x1],0,255).astype(np.uint8),"RGBA") for i in range(16)]
print("total %dms"%sum(DUR))
fr[0].save("evie_ritualized.webp",save_all=True,append_images=fr[1:],duration=DUR,
           loop=0,lossless=False,quality=92,method=6,allow_mixed=True)
g=[]
for f in fr:
    bg=Image.new("RGBA",f.size,(0,0,0,0)); bg.alpha_composite(f)
    p=bg.convert("RGB").quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    arr=np.asarray(p).copy(); arr[np.asarray(bg)[...,3]<128]=255
    q=Image.fromarray(arr,"P"); q.putpalette(p.getpalette()); g.append(q)
g[0].save("evie_ritualized.gif",save_all=True,append_images=g[1:],duration=DUR,
          loop=0,transparency=255,disposal=2,optimize=False)
print("written")
