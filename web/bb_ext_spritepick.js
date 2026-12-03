/* ==== BEGIN BLACKBOX SPRITE PICK — injected block, delete to the END marker to revert ====

   WHY. The sprite feed is a single-subject panel. sync() follows whoever is
   acting and otherwise falls back to on[0] -- the FIRST fielded unit that has
   a sprite. That was invisible while most of the cast had no art, because
   fielded() filtered everyone else out. With thirteen characters keyed in
   there is now real competition for the one slot, and a player who deploys
   Neven sees Cole instead and reasonably concludes the sprite is missing.

   WHAT THIS ADDS. Arrows either side of the name, and the name itself as a
   click target, stepping through every fielded unit that HAS a sprite. A
   counter says where you are in that list.

   WHAT IT DOES NOT CHANGE. Auto-follow still wins: the moment a unit acts,
   sync() calls show() on the actor and the panel moves there. This only
   decides who is on screen while nothing is happening, which is exactly the
   case that was broken. Nothing here touches the feed's internals -- it drives
   the same window.spriteFeed.show() the console does.
*/
(function () {
 if (!window.spriteFeed || !window.spriteFeed.show) return;
 const sf = window.spriteFeed;
 const who = document.getElementById("dspWho");
 if (!who || document.getElementById("bbSprPickWrap")) return;

 const fieldedWithArt = () => {
  try {
   return (S.eng.units || [])
    .filter(u => u && !u.benched && sf.frameFor && sf.frameFor(u));
  } catch (e) { return []; }
 };

 const css = document.createElement("style");
 css.id = "bbSprPickCss";
 css.textContent = `
#bbSprPickWrap{display:flex;align-items:center;justify-content:center;gap:8px}
#bbSprPickWrap #dspWho{cursor:pointer;user-select:none}
#bbSprPickWrap #dspWho:hover{text-decoration:underline}
.bb-spr-arrow{cursor:pointer;user-select:none;opacity:.55;font-size:15px;line-height:1;
  padding:1px 6px;border-radius:6px;border:1px solid rgba(255,255,255,.18)}
.bb-spr-arrow:hover{opacity:1;background:rgba(255,255,255,.1)}
.bb-spr-count{font-size:10px;letter-spacing:.14em;opacity:.5;min-width:34px;text-align:center}`;
 document.head.appendChild(css);

 const wrap = document.createElement("div");
 wrap.id = "bbSprPickWrap";
 who.parentNode.insertBefore(wrap, who);
 const prev = document.createElement("span"); prev.className = "bb-spr-arrow"; prev.textContent = "‹";
 const next = document.createElement("span"); next.className = "bb-spr-arrow"; next.textContent = "›";
 const count = document.createElement("span"); count.className = "bb-spr-count";
 wrap.appendChild(prev); wrap.appendChild(who); wrap.appendChild(next); wrap.appendChild(count);

 // The feed's own `subject` is a snapshot taken when the API object was
 // built, so it reads null forever and cannot be used to locate the panel.
 // The header shows the cast LABEL ("Cole"), not the unit name ("Cole
 // Fairwind Vellusan"), so that cannot be matched against the roster either.
 // The picker therefore keeps its own pointer and only re-seats it when the
 // fielded list actually changes underneath it.
 let at = 0, lastKey = "";
 const keyOf = (l) => l.map(u => u.id).join("|");

 const step = (d) => {
  const list = fieldedWithArt();
  if (!list.length) return;
  const k = keyOf(list);
  if (k !== lastKey) { lastKey = k; at = Math.min(at, list.length - 1); }
  at = (at + d + list.length) % list.length;
  try { sf.show(list[at].name); } catch (e) {}
  paint();
 };

 const paint = () => {
  const list = fieldedWithArt();
  count.textContent = list.length > 1 ? "" + list.length : "";
  const show = list.length > 1;
  prev.style.display = show ? "" : "none";
  next.style.display = show ? "" : "none";
 };

 prev.onclick = (e) => { e.stopPropagation(); step(-1); };
 next.onclick = (e) => { e.stopPropagation(); step(+1); };
 who.onclick = (e) => { e.stopPropagation(); step(+1); };

 // keep the counter honest as units are deployed, benched or killed
 try {
  new MutationObserver(paint).observe(who, { childList: true, characterData: true, subtree: true });
 } catch (e) {}
 setInterval(paint, 1200);
 paint();

 window.__bbSpritePick = { step, list: fieldedWithArt };
})();
/* ================= END BLACKBOX SPRITE PICK ========================= */
