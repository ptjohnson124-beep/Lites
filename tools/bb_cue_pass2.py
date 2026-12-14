P = "/tmp/claude-0/-home-user-Lites/c367c56d-bfa6-58c3-872e-3677de67f2b0/scratchpad/BLACKBOX_MERC_OS_46.html"
H = open(P, encoding="utf-8", errors="replace").read()

# ---- 1. damage wrapper: remember WHO took damage this exchange -------------
old1 = """ const _damage = damage;
 damage = function(u, v){
  const mine = v > 0 && forUnit(u) && !u.dead;
  const hp = mine ? u.hp : 0;
  const r = _damage.apply(this, arguments);"""
new1 = """ const _damage = damage;
 /* ==== BLACKBOX CUE PASS 2 — who took damage this exchange ====
    wrapExchange needs to know whether the retaliation LANDED, not merely
    whether it was declared. A retaliation lands when it puts damage on
    someone other than the retaliator, so the ids are collected here and
    read back after the exchange returns. */
 let hurt = new Set();
 damage = function(u, v){
  const mine = v > 0 && forUnit(u) && !u.dead;
  const hp = mine ? u.hp : 0;
  const r = _damage.apply(this, arguments);
  try { if (v > 0 && u) hurt.add(u.id != null ? u.id : u); } catch (e) {}"""
assert H.count(old1) == 1, "damage wrapper not matched"
H = H.replace(old1, new1)

# ---- 2. taunt on a kill OR a crit ------------------------------------------
old2 = """  if (mine) play(attacker, defeated ? "taunt" : "attack",
                 defeated ? "upper hand" : "striking");
  return defeated;"""
new2 = """  /* The taunt was a finisher only. A crit is the other moment worth
     gloating over, and fxCrit() is called immediately before every
     applyDamageToTarget, so FX.crit still describes THIS blow here. */
  const crit = (() => { try { return !!(window.FX && window.FX.crit); } catch (e) { return false; } })();
  if (mine) play(attacker, (defeated || crit) ? "taunt" : "attack",
                 defeated ? "upper hand" : crit ? "critical" : "striking");
  return defeated;"""
assert H.count(old2) == 1, "taunt line not matched"
H = H.replace(old2, new2)

# ---- 3. counter fires when the strike-based retaliation LANDS --------------
old3 = """   const r0 = retaliator(varName, elId);
   claimed = false;
   const r = fn.apply(this, arguments);"""
new3 = """   const r0 = retaliator(varName, elId);
   claimed = false;
   hurt = new Set();
   const r = fn.apply(this, arguments);"""
assert H.count(old3) == 1, "wrapExchange head not matched"
H = H.replace(old3, new3)

old4 = """   if (r0 && !claimed) {
    if (COUNTERING.has(r0.type)) play(r0.unit, "counter", "countered");
    else if (EVASIVE.has(r0.type)) play(r0.unit, "dodge", "evaded");
   }"""
new4 = """   /* A counter is a STRIKE back, so it earns its clip by landing, not by
      being declared -- and it should play even when the retaliator ate the
      original blow, which the old !claimed guard prevented. It landed if
      damage reached anyone who is not the retaliator.
      A dodge is the opposite: it is only a dodge if nothing got through,
      so that one keeps the guard. */
   if (r0) {
    const rid = r0.unit && r0.unit.id != null ? r0.unit.id : r0.unit;
    const landed = (() => { try { return [...hurt].some(x => x !== rid); } catch (e) { return false; } })();
    if (COUNTERING.has(r0.type)) { if (landed) play(r0.unit, "counter", "countered"); }
    else if (EVASIVE.has(r0.type) && !claimed) play(r0.unit, "dodge", "evaded");
   }"""
assert H.count(old4) == 1, "counter/dodge block not matched"
H = H.replace(old4, new4)

open(P, "w", encoding="utf-8").write(H)
print("patched: hurt-set, taunt-on-crit, counter-on-land")
