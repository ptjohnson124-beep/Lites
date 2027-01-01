from PIL import Image
import numpy as np
C=np.load("pair_reg.npy")
# This clip is NOT a loop -- it is added to the feed's HOLD_LAST, so it plays
# her coming down once and then rests on frame 9 for as long as "Hearing Him"
# holds. Timed as a journey: recognition (5) and the quiet (8) get the beats.
DUR=[180,160,190,200,240,180,220,300,300]
al=C[...,3]>8
ys,xs=np.nonzero(al.any(axis=0)); PAD=8
x0,x1=max(0,xs.min()-PAD),min(C.shape[2],xs.max()+1+PAD)
y0,y1=max(0,ys.min()-PAD),min(C.shape[1],ys.max()+1+PAD)
print("crop %dx%d"%(x1-x0,y1-y0))
for i in range(9):
    m=al[i,y0:y1,x0:x1]
    e=m[0].sum()+m[-1].sum()+m[:,0].sum()+m[:,-1].sum()
    if e: print("  WARNING f%d %d px on crop edge"%(i+1,e))
fr=[Image.fromarray(np.clip(C[i,y0:y1,x0:x1],0,255).astype(np.uint8),"RGBA") for i in range(9)]
print("total %dms"%sum(DUR))
fr[0].save("namesin_hearing.webp",save_all=True,append_images=fr[1:],duration=DUR,
           loop=0,lossless=False,quality=92,method=6,allow_mixed=True)
g=[]
for f in fr:
    bg=Image.new("RGBA",f.size,(0,0,0,0)); bg.alpha_composite(f)
    p=bg.convert("RGB").quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    arr=np.asarray(p).copy(); arr[np.asarray(bg)[...,3]<128]=255
    q=Image.fromarray(arr,"P"); q.putpalette(p.getpalette()); g.append(q)
g[0].save("namesin_hearing.gif",save_all=True,append_images=g[1:],duration=DUR,
          loop=0,transparency=255,disposal=2,optimize=False)
print("written")
