/* ==== BEGIN BLACKBOX MOOD BOARD — injected block, delete to the END marker to revert ====

   WHY. PASS 40 already copies "/play <link>" for the server's music bot, but it
   only fires on three reactive cues -- a wind-up, a phase change, a win -- and
   there is no way to reach a mood on purpose. Swapping music mid-fight meant
   leaving the tracker, finding the playlist and pasting it by hand, which is
   exactly the pause this is meant to remove.

   WHAT THIS IS. Eight buttons, one per playlist. One click copies
   "<prefix><link>" to the clipboard, ready to paste into Discord. The prefix is
   shared with PASS 40 (window.__bb40.prefix), so setting it in either place
   sets it in both.

   IT SUGGESTS, IT DOES NOT ACT. The panel reads the engagement and highlights
   the mood that fits -- nothing is copied or played without a click. An
   automatic swap would fire during someone's turn and talk over the table.

   A file:// page cannot post to Discord, so the clipboard is the handoff. */
(function () {
 "use strict";
 if (window.__bbMood || window.__BB_STREAM) return;
 const T = (fn, d) => { try { return fn(); } catch (e) { return d; } };
 const G = (n) => T(() => (new Function("return typeof " + n + '!=="undefined"?' + n + ":null"))(), null);
 const eng = () => T(() => G("S").eng, null);

 const MOODS = [
  ["chill",     "Chill",      "nothing is happening"],
  ["prebattle", "Prebattle",  "deployed, not yet swinging"],
  ["battle",    "Battle",     "an ordinary fight"],
  ["encounter", "Encounter",  "a boss or elite is fielded"],
  ["badfight",  "Bad Fight",  "the party is losing"],
  ["ominous",   "Ominous",    "a storm or outbreak is up"],
  ["dramatic",  "Dramatic",   "a phase turn or a big moment"],
  ["sad",       "Sad",        "somebody is gone"],
 ];

 let S0 = {}; try { S0 = JSON.parse(localStorage.getItem("bbMood") || "{}") || {}; } catch (e) {}
 const C = window.__bbMood = Object.assign({ links: {}, open: true, suggest: true }, S0);
 const keep = () => T(() => localStorage.setItem("bbMood", JSON.stringify(C)));
 const prefix = () => T(() => (window.__bb40 && window.__bb40.prefix) || "/play ", "/play ");

 /* Which mood the board points at. Ordered worst-news-first, because a party
    that is losing while a storm is up wants the losing track, not the weather. */
 /* Ordered worst-news-first, because a party that is losing while a storm is
    up wants the losing track, not the weather.

    Two orderings were wrong on the first pass. PREBATTLE has to outrank
    ENCOUNTER, or the moment a boss is on the field you never hear the
    deployment track at all. And "elite" is not a boss -- it is set on ordinary
    hostiles all over the roster, so testing it made nearly every fight read as
    an encounter. Only u.boss and the named heavies count. */
 function suggest() {
  const e = eng();
  if (!e || !e.engagementActive) return "chill";
  const us = e.units || [];
  const mine = us.filter(u => u.side === "team" && !u.benched);
  if (mine.some(u => u.dead)) return "sad";
  if (mine.some(u => u.down)) return "badfight";
  if (T(() => !!(e.bmChoirStorm || e.outbreak || e.obActive), false)) return "ominous";
  const swung = (e.round || 1) > 1 || T(() => e.pools.battle.used > 0, false);
  if (!swung) return "prebattle";
  const boss = us.some(u => u.side === "enemy" && !u.benched &&
    (u.boss || /GIGA|WARNING|M\.C\.P\.|COLOSSAL|THANATOSIS/i.test(u.name || "")));
  return boss ? "encounter" : "battle";
 }

 const css = document.createElement("style");
 css.id = "bbMoodCss";
 css.textContent = `
#bbMood{position:fixed;left:14px;bottom:14px;z-index:9700;width:212px;
 background:linear-gradient(180deg,rgba(10,13,20,.96),rgba(10,13,20,.9));
 border:1px solid rgba(127,227,255,.3);border-radius:12px;padding:9px 10px;
 font:12px/1.35 ui-sans-serif,system-ui,sans-serif;color:#e8edf5;
 box-shadow:0 10px 34px rgba(0,0,0,.6)}
#bbMood.min{width:auto;padding:6px 10px}
#bbMood .mh{display:flex;align-items:center;gap:8px;justify-content:space-between;margin-bottom:7px}
#bbMood .mt{font-size:10px;letter-spacing:.17em;color:#7fe3ff;font-weight:700}
#bbMood .mx{cursor:pointer;opacity:.6;padding:0 4px}
#bbMood .mx:hover{opacity:1}
#bbMood .grid{display:grid;grid-template-columns:1fr 1fr;gap:5px}
#bbMood button.mb{all:unset;cursor:pointer;text-align:center;padding:6px 4px;border-radius:7px;
 border:1px solid rgba(255,255,255,.13);font-size:11px;background:rgba(255,255,255,.04)}
#bbMood button.mb:hover{background:rgba(127,227,255,.14)}
#bbMood button.mb.sug{border-color:#7fe3ff;background:rgba(127,227,255,.17);font-weight:700}
#bbMood button.mb.none{opacity:.35}
#bbMood button.mb.ok{background:#2e7d52;border-color:#4fd38a}
#bbMood .mf{margin-top:7px;font-size:10px;color:#8da0b8;display:flex;justify-content:space-between;gap:6px}
#bbMood .mf span{cursor:pointer}
#bbMood .mf span:hover{color:#e8edf5}
#bbMoodEdit{position:fixed;inset:0;z-index:9750;background:rgba(4,6,10,.82);
 display:flex;align-items:center;justify-content:center;padding:20px}
#bbMoodEdit .box{background:#0d121b;border:1px solid rgba(127,227,255,.3);border-radius:12px;
 padding:16px;width:min(560px,94vw);max-height:84vh;overflow:auto;
 font:13px/1.5 ui-sans-serif,system-ui,sans-serif;color:#e8edf5}
#bbMoodEdit h3{margin:0 0 4px;font-size:13px;letter-spacing:.16em;color:#7fe3ff}
#bbMoodEdit p{margin:0 0 12px;color:#8da0b8;font-size:12px}
#bbMoodEdit label{display:block;margin:0 0 9px}
#bbMoodEdit .lb{font-size:11px;color:#9ab;margin-bottom:2px}
#bbMoodEdit input{width:100%;background:#131a26;border:1px solid #243041;border-radius:7px;
 padding:7px 9px;color:#e8edf5;font:12px ui-monospace,monospace}
#bbMoodEdit .row{display:flex;gap:8px;justify-content:flex-end;margin-top:12px}
#bbMoodEdit button{all:unset;cursor:pointer;padding:7px 14px;border-radius:8px;
 border:1px solid rgba(255,255,255,.18);font-size:12px}
#bbMoodEdit button.go{background:#1d6fa5;border-color:#3aa0dd}`;
 document.head.appendChild(css);

 const el = document.createElement("div");
 el.id = "bbMood";
 document.body.appendChild(el);

 let flash = null;
 function copy(key) {
  const url = (C.links[key] || "").trim();
  if (!url) { edit(); return; }
  const text = prefix() + url;
  const done = () => { flash = key; paint(); setTimeout(() => { flash = null; paint(); }, 900); };
  T(() => navigator.clipboard.writeText(text).then(done, fallback), fallback);
  function fallback() {
   const ta = document.createElement("textarea");
   ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
   document.body.appendChild(ta); ta.select();
   T(() => document.execCommand("copy"));
   ta.remove(); done();
  }
 }

 function paint() {
  const sug = C.suggest ? suggest() : null;
  if (!C.open) {
   el.className = "min";
   el.innerHTML = '<div class="mt" id="bbMoodOpen" style="cursor:pointer">♫ MUSIC</div>';
   el.querySelector("#bbMoodOpen").onclick = () => { C.open = true; keep(); paint(); };
   return;
  }
  el.className = "";
  el.innerHTML =
   '<div class="mh"><span class="mt">♫ MUSIC</span>' +
   '<span><span class="mx" id="bbMoodEditBtn" title="set playlist links">✎</span>' +
   '<span class="mx" id="bbMoodMin" title="minimise">–</span></span></div>' +
   '<div class="grid">' +
   MOODS.map(([k, label]) =>
     '<button class="mb' + (k === sug ? " sug" : "") + (C.links[k] ? "" : " none") +
     (k === flash ? " ok" : "") + '" data-m="' + k + '">' +
     (k === flash ? "copied" : label) + '</button>').join("") +
   '</div>' +
   '<div class="mf"><span id="bbMoodSug">' + (C.suggest ? "suggesting" : "suggest off") +
   '</span><span id="bbMoodHide">hide</span></div>';
  el.querySelectorAll("button.mb").forEach(b => b.onclick = () => copy(b.dataset.m));
  el.querySelector("#bbMoodEditBtn").onclick = edit;
  el.querySelector("#bbMoodMin").onclick = () => { C.open = false; keep(); paint(); };
  el.querySelector("#bbMoodHide").onclick = () => { el.style.display = "none"; };
  el.querySelector("#bbMoodSug").onclick = () => { C.suggest = !C.suggest; keep(); paint(); };
 }

 function edit() {
  const w = document.createElement("div");
  w.id = "bbMoodEdit";
  w.innerHTML = '<div class="box"><h3>PLAYLIST LINKS</h3>' +
   '<p>Paste a Spotify playlist link for each mood. Clicking a mood copies "' +
   prefix().trim() + ' &lt;link&gt;" so you can paste it straight into Discord. ' +
   'Leave any blank and that button stays dimmed.</p>' +
   MOODS.map(([k, label, when]) =>
     '<label><div class="lb">' + label + ' — <em>' + when + '</em></div>' +
     '<input data-k="' + k + '" value="' + (C.links[k] || "").replace(/"/g, "&quot;") +
     '" placeholder="https://open.spotify.com/playlist/..."></label>').join("") +
   '<div class="row"><button id="bbMoodCancel">Cancel</button>' +
   '<button class="go" id="bbMoodSave">Save</button></div></div>';
  document.body.appendChild(w);
  w.querySelector("#bbMoodCancel").onclick = () => w.remove();
  w.querySelector("#bbMoodSave").onclick = () => {
   w.querySelectorAll("input[data-k]").forEach(i => { C.links[i.dataset.k] = i.value.trim(); });
   keep(); w.remove(); paint();
  };
  w.onclick = (e) => { if (e.target === w) w.remove(); };
 }

 paint();
 setInterval(paint, 1500);
 window.__bbMoodShow = () => { el.style.display = ""; paint(); };
})();
/* ================= END BLACKBOX MOOD BOARD ========================= */
