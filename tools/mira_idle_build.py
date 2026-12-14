from PIL import Image
import numpy as np
A=np.asarray(Image.open("mira_idle_sheet.png").convert("RGB")).astype(np.float32)
H,W,_=A.shape
xc=[0,316,630,944,W]; yc=[0,311,625,937,H]
def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    o=np.zeros(rgb.shape[:2]+(4,),np.float32); s=np.maximum(a,1e-3)[...,None]
    o[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/s,0,255); o[...,3]=a*255.0
    return o
CW,CH=430,430; TX,TY=215,370
canvas=np.zeros((16,CH,CW,4),np.float32); info=[]
for i in range(16):
    cy,cx=divmod(i,4)
    cell=A[yc[cy]:yc[cy+1], xc[cx]:xc[cx+1]]
    rgba=key(cell); ink=rgba[...,3]>40
    r,g,b=cell[:,:,0],cell[:,:,1],cell[:,:,2]
    mn=cell.min(axis=2); mx=cell.max(axis=2)
    # Her boots are WHITE, so the usual dark-ink anchor finds nothing. Anchor
    # on the lowest solid ink instead -- the HUD panels float and would drag a
    # whole-frame anchor, so panels (bright cyan, semi-transparent) are cut out.
    panel=(b>150)&(b>r+45)&(mx-mn>45)
    body=ink & ~panel
    rr=np.nonzero(body.sum(axis=1)>4)[0]
    sole=rr.max()
    band=body[max(0,sole-22):sole+1]
    by,bx=np.nonzero(band)
    dx=int(round(TX-bx.mean())); dy=int(round(TY-sole))
    h,w,_=rgba.shape
    sx0,sy0=max(0,-dx),max(0,-dy); dx0,dy0=max(0,dx),max(0,dy)
    ww=min(w-sx0,CW-dx0); hh=min(h-sy0,CH-dy0)
    canvas[i,dy0:dy0+hh,dx0:dx0+ww]=rgba[sy0:sy0+hh,sx0:sx0+ww]
    info.append((sole,bx.mean()))
np.save("mira_reg.npy",canvas)
print("raw sole y:",[int(s) for s,_ in info])
al=canvas[...,3]/255.; rgb=canvas[...,:3]; A2=al>40/255
for i in range(16):
    y,x=np.nonzero(A2[i])
    print("  f%-2d top=%3d bot=%3d h=%3d xc=%6.1f"%(i+1,y.min(),y.max(),y.max()-y.min(),x.mean()))
def d(i,j):
    m=np.maximum(al[i],al[j])
    dc=np.abs(rgb[i]-rgb[j]).mean(axis=2)*np.minimum(al[i],al[j]); da=np.abs(al[i]-al[j])*255
    return float(((dc+da)*m).sum()/m.sum())
s=[d(i,(i+1)%16) for i in range(16)]
print("\nsteps:",[round(x,1) for x in s])
print("MEAN %.1f  max %.1f  SEAM %.1f  median interior %.1f  ratio %.2f"%(
    np.mean(s),max(s),s[-1],np.median(s[:15]),s[-1]/np.median(s[:15])))
