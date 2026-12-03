import io
P = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/BLACKBOX_MERC_OS_44.html"
H = open(P, encoding="utf-8", errors="replace").read()

i = H.index(" function icon(id,name,side){")
j = H.index("}else{", i)
old = H[i:j]

new = ''' /* ==== BLACKBOX HEAD CROP — delete to the END marker to restore the full figure ====
    The icon box is a 110px SQUARE. A six-head adult frame is 64x197, so
    fitting the whole figure scaled it to 32x100 -- a sliver in a square hole,
    while a chibi at 179x195 filled it. The clash card wants to say WHO is
    hitting whom, and at this size that is the head.

    The band is found from the art rather than assumed, because the cast runs
    from three-and-a-half heads to six and no single fraction suits both. The
    figure's ink box is measured, the top 38% of it taken as head-and-
    shoulders, and the horizontal extent read from the ink actually inside
    that band -- so a wide chibi crops to its head rather than to its arms.

    Reading pixels can throw on a tainted canvas; every failure falls back to
    the whole frame, which is what this did before. */
 const __hcCache = new Map();
 function headCrop(fr){
  const k = (fr.img && fr.img.src ? fr.img.src.length : 0) + ":" + fr.sx + ":" + fr.sy + ":" + fr.sw + ":" + fr.sh;
  if (__hcCache.has(k)) return __hcCache.get(k);
  let out = null;
  try {
   const o = document.createElement("canvas");
   o.width = fr.sw; o.height = fr.sh;
   const ox = o.getContext("2d", { willReadFrequently: true });
   ox.drawImage(fr.img, fr.sx, fr.sy, fr.sw, fr.sh, 0, 0, fr.sw, fr.sh);
   const d = ox.getImageData(0, 0, fr.sw, fr.sh).data;
   let y0 = -1, y1 = -1;
   for (let y = 0; y < fr.sh; y++) {
    let on = false;
    for (let x = 0; x < fr.sw; x++) if (d[(y * fr.sw + x) * 4 + 3] > 24) { on = true; break; }
    if (on) { if (y0 < 0) y0 = y; y1 = y; }
   }
   if (y0 >= 0 && y1 > y0) {
    const h = y1 - y0 + 1;
    const bandH = Math.max(8, Math.round(h * 0.38));
    const bandY1 = Math.min(fr.sh - 1, y0 + bandH);
    let x0 = fr.sw, x1 = -1;
    for (let y = y0; y <= bandY1; y++)
     for (let x = 0; x < fr.sw; x++)
      if (d[(y * fr.sw + x) * 4 + 3] > 24) { if (x < x0) x0 = x; if (x > x1) x1 = x; }
    if (x1 >= x0) {
     const padX = Math.round((x1 - x0 + 1) * 0.10), padY = Math.round(bandH * 0.08);
     const cx0 = Math.max(0, x0 - padX), cx1 = Math.min(fr.sw - 1, x1 + padX);
     const cy0 = Math.max(0, y0 - padY), cy1 = Math.min(fr.sh - 1, bandY1 + padY);
     out = { sx: fr.sx + cx0, sy: fr.sy + cy0, sw: cx1 - cx0 + 1, sh: cy1 - cy0 + 1 };
    }
   }
  } catch (e) { out = null; }
  __hcCache.set(k, out);
  return out;
 }
 /* ================= END BLACKBOX HEAD CROP ========================= */

 function icon(id,name,side){
  const u=unitOf(id,name);const c=colorOf(u||{id:id||name,side},side);
  const box=document.createElement("div");box.className="bcl-ico";box.style.setProperty("--c",c);
  let fr=null;try{fr=u&&window.spriteFeed&&window.spriteFeed.frameFor?window.spriteFeed.frameFor(u):null;}catch(e){}
  if(fr){
   const hc=headCrop(fr)||{sx:fr.sx,sy:fr.sy,sw:fr.sw,sh:fr.sh};
   const cv=document.createElement("canvas");
   // a head crop is small, so it may scale UP to fill the box; the icon css
   // already renders pixelated, and 2x is the point past which it mushes
   const z=Math.min(2,100/Math.max(hc.sw,hc.sh));
   cv.width=Math.max(1,Math.round(hc.sw*z));cv.height=Math.max(1,Math.round(hc.sh*z));
   const cx=cv.getContext("2d");cx.imageSmoothingEnabled=false;
   try{cx.drawImage(fr.img,hc.sx,hc.sy,hc.sw,hc.sh,0,0,cv.width,cv.height);}catch(e){}
   box.appendChild(cv);
  '''

assert old.count("function icon(id,name,side){") == 1
H = H[:i] + new + H[j:]
open(P, "w", encoding="utf-8").write(H)
print("patched icon() with head crop")
