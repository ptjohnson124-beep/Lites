"""Maverick idle — two 2x4 sheets at full resolution, cut/registered/measured.

Take 2's single 4x4 closed the joins but cost 2.4x the figure area and the
eyes with it. Take 3 went back to two sheets and closed the joins by
construction instead: the heels read 0 on frames 1, 8, 9 and 16, so both
sides of both joins are the bottom of the same bounce, and sheet 2's first
frame was specified as a redraw of sheet 1's last.

Take 6 is take 5's bodies with the face repainted (human eye shape, dark
sclera, green iris, pupil dot; small flat mouth) and sheet 2 lightened out
of shadow.

Usage: maverick_idle_build.py [take_tag]      (default: t6)
"""
from PIL import Image
import numpy as np

import sys
TAG = sys.argv[1] if len(sys.argv) > 1 else "t6"
SHEETS=[f"sprites/maverick/ref/{TAG}_sheet_1.png", f"sprites/maverick/ref/{TAG}_sheet_2.png"]
OUT="/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/mav"

def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    out=np.zeros(rgb.shape[:2]+(4,),np.float32)
    safe=np.maximum(a,1e-3)[...,None]
    out[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/safe,0,255)
    out[...,3]=a*255.0
    return out

cells=[]
for si,p in enumerate(SHEETS):
    A=np.asarray(Image.open(p).convert("RGB")).astype(np.float32)
    H,W,_=A.shape; cw,ch=W//4,H//2
    for r in range(2):
        for c in range(4):
            cells.append(dict(sheet=si,row=r,rgba=key(A[r*ch:(r+1)*ch, c*cw:(c+1)*cw])))

def figure(rgba):
    ink=rgba[...,3]>40
    nz=np.nonzero(ink.sum(axis=1)>3)[0]
    return ink,int(nz.min()),int(nz.max())

for c in cells:
    c["ink"],c["top"],c["sole"]=figure(c["rgba"]); c["h"]=c["sole"]-c["top"]+1
grp={}
for c in cells: grp.setdefault((c["sheet"],c["row"]),[]).append(c["h"])
tgt=float(np.mean([c["h"] for c in cells]))
scale={k:tgt/float(np.mean(v)) for k,v in grp.items()}
print("take %s  |  target %.1f px" % (TAG, tgt))
for k in sorted(scale): print("  sheet %d row %d  mean %6.1f  x%.4f" % (k[0],k[1],np.mean(grp[k]),scale[k]))
for c in cells:
    s=scale[(c["sheet"],c["row"])]
    if abs(s-1)>1e-4:
        h,w,_=c["rgba"].shape
        im=Image.fromarray(c["rgba"].astype(np.uint8),"RGBA").resize(
            (max(1,int(round(w*s))),max(1,int(round(h*s)))),Image.LANCZOS)
        c["rgba"]=np.asarray(im).astype(np.float32)
    c["ink"],c["top"],c["sole"]=figure(c["rgba"]); c["h"]=c["sole"]-c["top"]+1
hs=np.array([c["h"] for c in cells],float)
print("after correction: spread %.2f%%" % ((hs.max()-hs.min())/hs.mean()*100))

CW,CH=700,640; TX,TY=350,600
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
np.save(f"{OUT}/reg_{TAG}.npy",canvas)

def step(a,b):
    aa,ab=a[...,3]/255.,b[...,3]/255.
    mx=np.maximum(aa,ab); mn=np.minimum(aa,ab); den=mx.sum()
    return ((np.abs(aa-ab)*255*mx).sum()/den,
            (np.abs(a[...,:3]-b[...,:3]).mean(axis=2)*mn*mx).sum()/den)
sil,inter=zip(*[step(canvas[i],canvas[(i+1)%16]) for i in range(16)])
sil=np.array(sil); inter=np.array(inter)
print("\nSILHOUETTE median %.1f  mean %.1f  max %.1f  min %.1f   (cast 25-45, ceiling 70)" % (np.median(sil),sil.mean(),sil.max(),sil.min()))
print("INTERIOR   median %.1f  max %.1f" % (np.median(inter),inter.max()))
print("CoV %.2f   (cast under 0.35)  |  max/median ratio %.2f  (take 2 was 1.53)" % (sil.std()/sil.mean(), sil.max()/np.median(sil)))
print("\n  THE TWO JOINS:")
print("    8 -> 9  (sheet join)  %.1f   [take 1: 39.9]" % sil[7])
print("   16 -> 1  (loop join)   %.1f   [take 1: 59.2]" % sil[15])
print("\n per-frame:")
for i in range(16):
    tag=" <- sheet join" if i==7 else (" <- loop join" if i==15 else "")
    print("  %2d->%2d  %5.1f  %s%s" % (i+1,(i+1)%16+1,sil[i],"#"*int(sil[i]/1.5),tag))
