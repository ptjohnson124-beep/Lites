"""Maverick idle — one 4x4 sheet of 16 frames: cut, register, measure.

The two-sheet attempt put every bad cut at a boundary between images
(39.9 at the sheet join, 59.2 at the loop join, against a 23.8 median
inside them). One image removes both joins.
"""
from PIL import Image
import numpy as np

SHEET="sprites/maverick/ref/idle_4x4.png"
OUT="/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/mav"

def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    out=np.zeros(rgb.shape[:2]+(4,),np.float32)
    safe=np.maximum(a,1e-3)[...,None]
    out[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/safe,0,255)
    out[...,3]=a*255.0
    return out

A=np.asarray(Image.open(SHEET).convert("RGB")).astype(np.float32)
H,W,_=A.shape; cw,ch=W//4,H//4
cells=[]
for r in range(4):
    for c in range(4):
        cells.append(dict(row=r, rgba=key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw])))

def figure(rgba):
    ink=rgba[...,3]>40
    rows=ink.sum(axis=1); nz=np.nonzero(rows>3)[0]
    return ink, int(nz.min()), int(nz.max())

for c in cells:
    c["ink"],c["top"],c["sole"]=figure(c["rgba"]); c["h"]=c["sole"]-c["top"]+1

grp={}
for c in cells: grp.setdefault(c["row"],[]).append(c["h"])
tgt=float(np.mean([c["h"] for c in cells]))
scale={k: tgt/float(np.mean(v)) for k,v in grp.items()}
print("target %.1f px" % tgt)
for k in sorted(scale): print("  row %d  mean %6.1f  x%.4f" % (k,np.mean(grp[k]),scale[k]))
for c in cells:
    s=scale[c["row"]]
    if abs(s-1)>1e-4:
        h,w,_=c["rgba"].shape
        im=Image.fromarray(c["rgba"].astype(np.uint8),"RGBA").resize(
            (max(1,int(round(w*s))),max(1,int(round(h*s)))),Image.LANCZOS)
        c["rgba"]=np.asarray(im).astype(np.float32)
    c["ink"],c["top"],c["sole"]=figure(c["rgba"]); c["h"]=c["sole"]-c["top"]+1
hs=np.array([c["h"] for c in cells],float)
print("after correction: spread %.2f%%" % ((hs.max()-hs.min())/hs.mean()*100))

CW,CH=460,430; TX,TY=230,400
canvas=np.zeros((16,CH,CW,4),np.float32)
for i,c in enumerate(cells):
    ink,top,sole=c["ink"],c["top"],c["sole"]
    band=max(0,sole-int(0.08*(sole-top)))
    fy,fx=np.nonzero(ink[band:sole+1])
    dx=int(round(TX-fx.mean())); dy=int(round(TY-sole))
    h,w,_=c["rgba"].shape
    sx0,sy0=max(0,-dx),max(0,-dy); dx0,dy0=max(0,dx),max(0,dy)
    ww=min(w-sx0,CW-dx0); hh=min(h-sy0,CH-dy0)
    canvas[i,dy0:dy0+hh,dx0:dx0+ww]=c["rgba"][sy0:sy0+hh,sx0:sx0+ww]
np.save(f"{OUT}/reg4.npy",canvas)

def step(a,b):
    aa,ab=a[...,3]/255.,b[...,3]/255.
    mx=np.maximum(aa,ab); mn=np.minimum(aa,ab); den=mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)
sil,inter=zip(*[step(canvas[i],canvas[(i+1)%16]) for i in range(16)])
sil=np.array(sil); inter=np.array(inter)
print("\nSILHOUETTE median %.1f  mean %.1f  max %.1f   (cast 25-45, ceiling 70)" % (np.median(sil),sil.mean(),sil.max()))
print("INTERIOR   median %.1f  max %.1f" % (np.median(inter),inter.max()))
print("CoV %.2f   (cast under 0.35)" % (sil.std()/sil.mean()))
print("loop seam 16->1  %.1f  vs median %.1f" % (sil[-1],np.median(sil)))
print("\n per-frame:")
for i in range(16):
    print("  %2d->%2d  %5.1f  %s" % (i+1,(i+1)%16+1,sil[i],"#"*int(sil[i]/1.5)))
