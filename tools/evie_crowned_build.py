from PIL import Image
import numpy as np
A=np.asarray(Image.open("evie_crown_sheet.png").convert("RGB")).astype(np.float32)
S=A.shape[0]//4
def key(rgb):
    mn=rgb.min(axis=2); mx=rgb.max(axis=2)
    a=np.maximum(np.clip((251.0-mn)/8.0,0,1), np.clip((mx-mn-4.0)/6.0,0,1))
    o=np.zeros(rgb.shape[:2]+(4,),np.float32); s=np.maximum(a,1e-3)[...,None]
    o[...,:3]=np.clip((rgb-255.0*(1.0-a[...,None]))/s,0,255); o[...,3]=a*255.0
    return o
CW,CH=430,430; TX,TY=215,380
canvas=np.zeros((16,CH,CW,4),np.float32); info=[]
for i in range(16):
    cy,cx=divmod(i,4)
    cell=A[cy*S:(cy+1)*S, cx*S:(cx+1)*S]
    rgba=key(cell); ink=rgba[...,3]>40
    mn=cell.min(axis=2); mx=cell.max(axis=2)
    # Her shoes and trousers are both near-black; the lowest such ink is the
    # shoe soles. The reaction icons are saturated green/pink and float high,
    # so they can't reach this band, but exclude them anyway.
    dark=(mx<95)&((mx-mn)<50)&ink
    rr=np.nonzero(dark.sum(axis=1)>4)[0]
    sole=rr.max()
    band=dark[max(0,sole-20):sole+1]
    by,bx=np.nonzero(band)
    dx=int(round(TX-bx.mean())); dy=int(round(TY-sole))
    h,w,_=rgba.shape
    sx0,sy0=max(0,-dx),max(0,-dy); dx0,dy0=max(0,dx),max(0,dy)
    ww=min(w-sx0,CW-dx0); hh=min(h-sy0,CH-dy0)
    canvas[i,dy0:dy0+hh,dx0:dx0+ww]=rgba[sy0:sy0+hh,sx0:sx0+ww]
    info.append(sole)
np.save("eviecrown_reg.npy",canvas)
print("raw sole y:",info,"  spread %d"%(max(info)-min(info)))
al=canvas[...,3]/255.; rgb=canvas[...,:3]
def d(i,j):
    m=np.maximum(al[i],al[j])
    dc=np.abs(rgb[i]-rgb[j]).mean(axis=2)*np.minimum(al[i],al[j]); da=np.abs(al[i]-al[j])*255
    return float(((dc+da)*m).sum()/m.sum())
s=[d(i,(i+1)%16) for i in range(16)]
print("steps:",[round(x,1) for x in s])
print("MEAN %.1f  SEAM %.1f  median interior %.1f  ratio %.2f"%(
    np.mean(s),s[-1],np.median(s[:15]),s[-1]/np.median(s[:15])))
r,g,b=rgb[...,0],rgb[...,1],rgb[...,2]
icon=(((g>110)&(g>r+40)&(g>b+30))|((r>150)&(r>g+50)&(b>g)))&(al>0.4)
ip=[int(icon[i].sum()) for i in range(16)]
print("\nreaction-icon px:",ip)
print("peak f%d at %.1fx mean"%(int(np.argmax(ip))+1,max(ip)/max(np.mean(ip),1)))
