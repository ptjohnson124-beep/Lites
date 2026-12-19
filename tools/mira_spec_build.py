from PIL import Image
import numpy as np
A=np.asarray(Image.open("mira_spec_sheet.png").convert("RGB")).astype(np.float32)
S=A.shape[0]//4
def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    o=np.zeros(rgb.shape[:2]+(4,),np.float32); s=np.maximum(a,1e-3)[...,None]
    o[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/s,0,255); o[...,3]=a*255.0
    return o
CW,CH=460,460; TX,TY=230,380
canvas=np.zeros((16,CH,CW,4),np.float32); info=[]
for i in range(16):
    cy,cx=divmod(i,4)
    cell=A[cy*S:(cy+1)*S, cx*S:(cx+1)*S]
    rgba=key(cell); ink=rgba[...,3]>40
    mn=cell.min(axis=2); mx=cell.max(axis=2); sat=mx-mn
    # Her boots are WHITE and the green roots erupt at ground level right where
    # a lowest-ink anchor would look. Desaturated ink only: that leaves her
    # white coat, white boots and dark leggings, and the lowest of those is
    # the boot soles. The roots and the cyan panels are both saturated.
    body=ink&(sat<55)
    rr=np.nonzero(body.sum(axis=1)>5)[0]
    sole=rr.max()
    band=body[max(0,sole-18):sole+1]
    by,bx=np.nonzero(band)
    dx=int(round(TX-bx.mean())); dy=int(round(TY-sole))
    h,w,_=rgba.shape
    sx0,sy0=max(0,-dx),max(0,-dy); dx0,dy0=max(0,dx),max(0,dy)
    ww=min(w-sx0,CW-dx0); hh=min(h-sy0,CH-dy0)
    canvas[i,dy0:dy0+hh,dx0:dx0+ww]=rgba[sy0:sy0+hh,sx0:sx0+ww]
    info.append(sole)
np.save("miraspec_reg.npy",canvas)
print("raw sole y:",info,"  spread %d px"%(max(info)-min(info)))
al=canvas[...,3]/255.; rgb=canvas[...,:3]
def d(i,j):
    m=np.maximum(al[i],al[j])
    dc=np.abs(rgb[i]-rgb[j]).mean(axis=2)*np.minimum(al[i],al[j]); da=np.abs(al[i]-al[j])*255
    return float(((dc+da)*m).sum()/m.sum())
s=[d(i,i+1) for i in range(15)]
print("steps:",[round(x,1) for x in s]); print("MEAN %.1f max %.1f"%(np.mean(s),max(s)))
r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
root=((g>120)&(g>r+45)&(g>b+25)&(al>0.3))
rp=[int(root[i].sum()) for i in range(16)]
print("\nroot px:",rp); print("peak f%d at %.1fx mean"%(int(np.argmax(rp))+1,max(rp)/np.mean(rp)))
