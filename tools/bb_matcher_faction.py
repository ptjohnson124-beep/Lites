P = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/BLACKBOX_MERC_OS_46.html"
H = open(P, encoding="utf-8", errors="replace").read()
a = H.index(" const forUnit = u => {")
b = H.index("const unitById", a)
old = H[a:b]
new = ''' const forUnit = u => {
  if (!u) return null;
  const n = (u.name || "").toLowerCase();
  /* ==== BLACKBOX NAME MATCH + FACTION FALLBACK ====
     The original test was a bare substring, so a key matched any name that
     merely CONTAINED its letters: "mira" also claimed Amirah Volkesh and
     Mirash Kelvar. Exact wins over a whole-word hit, and within a tier the
     longest key wins so a specific entry outranks a general one.

     FACTION FALLBACK. Units already carry a structured faction in u.g (plus
     u.sub and u.cat), with 1095 named units tagged across 77 factions. A cast
     entry whose key starts with "g:" is generic art for a whole faction
     rather than one character, so a single sprite covers everyone in it and
     no name-shaped guessing is needed.

     ORDER MATTERS: every named character is tried FIRST, so a hero standing
     in a faction that has generic art still gets their own sprite. Only a
     unit no name claims falls through to its faction, then its subtype, then
     its category. */
  const byLen = cast.slice().sort((a, b) => b.match.length - a.match.length);
  const word = (c) => {
   const i = n.indexOf(c.match); if (i < 0) return false;
   const b = i === 0 ? "" : n[i - 1], a = n[i + c.match.length] || "";
   return !/[a-z0-9]/.test(b) && !/[a-z0-9]/.test(a);
  };
  const named = byLen.filter(c => c.match.slice(0, 2) !== "g:");
  const hit = (n && (named.find(c => n === c.match) || named.find(word))) || null;
  if (hit) return hit;
  for (const tag of [u.g, u.sub, u.cat]) {
   if (!tag) continue;
   const k = "g:" + String(tag).toLowerCase();
   const f = cast.find(c => c.match === k);
   if (f) return f;
  }
  return null;
  /* ===================================================================== */
 };
 '''
H = H[:a] + new + H[b:]
open(P, "w", encoding="utf-8").write(H)
print("matcher patched with faction fallback")
