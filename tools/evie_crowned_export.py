from PIL import Image
import numpy as np
C=np.load("eviecrown_reg.npy")
# The flash (5) is cut to 60ms so it reads as a camera flash rather than a
# glitch -- it is one bright frame among fifteen dark ones and the biggest
# single step in the clip. The selfie pose (4) and the reaction peak (12) hold.
DUR=[150,140,150,140, 130,160,140,150, 90,130,220,150, 140,150,150,160]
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
if not bad: print("  no ink on any crop edge — the floating icons stayed inside")
fr=[Image.fromarray(np.clip(C[i,y0:y1,x0:x1],0,255).astype(np.uint8),"RGBA") for i in range(16)]
print("total %dms (%.1f fps)"%(sum(DUR),16000/sum(DUR)))
fr[0].save("evie_crowned.webp",save_all=True,append_images=fr[1:],duration=DUR,
           loop=0,lossless=False,quality=92,method=6,allow_mixed=True)
g=[]
for f in fr:
    bg=Image.new("RGBA",f.size,(0,0,0,0)); bg.alpha_composite(f)
    p=bg.convert("RGB").quantize(colors=255,method=Image.Quantize.MAXCOVERAGE)
    arr=np.asarray(p).copy(); arr[np.asarray(bg)[...,3]<128]=255
    q=Image.fromarray(arr,"P"); q.putpalette(p.getpalette()); g.append(q)
g[0].save("evie_crowned.gif",save_all=True,append_images=g[1:],duration=DUR,
          loop=0,transparency=255,disposal=2,optimize=False)
print("written")
