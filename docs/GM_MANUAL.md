# BLACKBOX MERC OS — GM Manual

**Parts 1 and 2 of 8.** Written from the tracker's own code, not from memory.
Where a number appears here it was read out of the file; where I am describing
intent rather than behaviour it is marked **[assumption]** so you can correct it.

- Part 1 — Running a session
- Part 2 — How damage resolves
- *(3 Resources · 4 Character systems · 5 States · 6 The AI · 7 Table & stream tools · 8 Reference — not yet written)*

---

# PART 1 — RUNNING A SESSION

## 1.1 The shape of an engagement

An engagement runs as alternating **rounds**. One side is "acting" at a time, and
the acting side flips every round.

```
Begin Engagement  →  [ round: acting side resolves actions ]  →  Next Round ▸
                            ↑                                        │
                            └────────── flips acting side ───────────┘
                                                                     ↓
                                                        VICTORY ▸  or  LOSS ▸
```

| button | id | what it does |
|---|---|---|
| ▶ Begin Engagement | `btnBeginEngagement` | opens the field; nothing resolves before this |
| Resolve ▸ | `btnResolve` | resolves the action currently set in the Resolve panel |
| Resolve Retaliation ▸ | `btnRetal` | resolves the defender's answer |
| NEMESIS PICKS ▸ | `btnNemPick` | lets the AI choose the hostile action |
| Next Round ▸ (flip) | `btnNext` | ends the round and **flips the acting side** |
| ◂ Back | `btnPrev` | steps back a round |
| VICTORY ▸ / LOSS ▸ | `btnVictory` / `btnLoss` | ends the engagement, with a full-screen sequence on this screen and the stream |
| Configure | `btnSetup` | action pools, sides, mode |
| Director Pick / Spar Pick ▸ | `btnPick` / `btnSparPick` | deploy units from the roster |
| Force System Break | `btnBreak` | forces the break state |

## 1.2 Resolving one action

The Resolve panel is three fields and a button:

1. **`#resActor`** — who is acting
2. **`#resAction`** — what they are doing
3. **`#resTarget`** — who it lands on
4. **Resolve ▸**

The action you pick in `#resAction` drives everything downstream: the damage
formula, the damage type, which sprite clip fires, and whether the target gets a
`ragdoll`. Picking the right action matters more than any other single choice at
the table.

Retaliation is the mirror: set **`#retActor`**, pick a retaliation type, and press
**Resolve Retaliation ▸**. There is also an inline retaliation path on the main
resolve row, which is why the code carries two separate variables —
`selectedInlineRetalType` and `selectedRetalType`.

## 1.3 Action economy

Each side has **its own** Battle and Retaliation pools, set in Configure.
Defaults from a fresh engagement:

```
battle  { max: 6, used: 0 }      special { max: 1, used: 0 }
retal   { max: 5, used: 0 }      save    { max: 1, used: 0 }
```

Stored per side as `teamBattleMax` / `enemyBattleMax` / `teamRetalMax` /
`enemyRetalMax`. `syncActionEconomyForActingSide()` is the single place that
points the live `battle`/`retal` pools at the acting side's real numbers, and it
runs every time the acting side changes.

Note the crossover: when the **team** is acting, `battle.max` is the team's
battle count but `retal.max` is the **enemy's** retaliation count — because the
enemy is the side doing the retaliating.

## 1.4 What Next Round actually does

`nextRound()` is not just a counter. In order, it:

1. Unwinds last round's traded harmonization bonus (see 1.5)
2. `round++`, **flips `acting`**, zeroes `battle.used` and `retal.used`, re-syncs the pools
3. Prunes the resonance-chain log to the current round
4. Expires Virt Walls
5. Clears Cole's confirm ring — *"a THIS TURN thing. It does not bank."*
6. Ticks every field effect down by one and **genuinely removes** expired ones
7. Resets per-unit round flags

So a round boundary is a real state transition, not a bookkeeping nudge. Several
things in the file are explicitly "this round only" and die here.

## 1.5 Harmonization

At the start of each round the acting side **auto-recovers MF**, if Auto is on.
The panel shows `AUTO ON` / `AUTO OFF` and two buttons:

- **Trade MF back → +1 Action** (`btnTradeHarmon`) — give up this round's MF
  recovery in exchange for one extra Battle action. Only available to the acting
  side, only if this round actually granted recovery, and only once.
- **Turn Auto Off/On** (`btnToggleHarmon`) — with Auto off there is no automatic
  recovery at all and you harmonize by hand.

The traded action is **borrowed, not given**: `nextRound()` subtracts it back off
`battle.max` before anything else happens. You cannot bank it.

## 1.6 Difficulty

`BLACKBOX DANGER LEVEL` sets the hostile pressure, and **defaults to `hard`**.

| level | dmg | escalation | cap | hunt | extra acts |
|---|---|---|---|---|---|
| standard | ×1.0 | — | — | — | 0 |
| **hard** (default) | ×1.4 | 0.05 | 0.4 | 2 | 1 |
| brutal | ×1.8 | 0.08 | 0.6 | 3 | 2 |

Set it from the console with `__bbSetDanger("brutal")`; it persists to
localStorage. **`acts` compounds where `dmg` is linear** — an extra hostile action
every round is worth far more over a long fight than the headline damage
multiplier, so brutal is a steeper jump than ×1.8 suggests.

---

# PART 2 — HOW DAMAGE RESOLVES

One swing passes through roughly a dozen stages. This is the whole chain in
order, with the real formulas.

```
  action picked → base damage → did it land? → did it crit? → how cleanly?
       → attacker modifiers → resistance → pre-damage multipliers
       → where it lands (pool / shield / grafts / layers) → death guards
```

## 2.1 Did it land?

```js
netVs(hc, dc, attacker, defender)
  ld = (level(attacker) − level(defender)) × 5
  lo = max(0,   2 + min(0, ld))
  hi = min(100, 97 + max(0, ld))
  return clamp(hc − max(0, dc − 10) + ld, lo, hi)
```

Three things worth knowing:

- **Defence has a 10-point deadzone.** `max(0, dc − 10)` means the first 10
  points of a defender's DC do nothing at all.
- **A level gap uncaps the band.** Normally hit chance is clamped to 2–97, but
  `ld` widens both ends. A big enough level advantage can push a hit past 97%,
  and a big enough disadvantage can push it below 2%. This is deliberate — the
  comment says so.
- The roll itself is flat: `rollLanded(net)` is `Math.random()*100 < net`.

## 2.2 Did it crit?

The recurring pattern across the file is:

```js
const crit = hit && rollLanded(Math.max(5, net − 70));
```

So crit chance is **your hit chance minus 70, floored at 5%**. A 95% hit carries
a 25% crit; an 80% hit carries 10%; anything at or below 75% sits on the 5%
floor. Weapon `critBonus` and Sandevistan `critChanceBonus` add into this, and
the GM "upper hand" mode adds 25 for the team.

Crits now also fire the **taunt** sprite clip, not just a kill.

## 2.3 How cleanly did it land?

```js
landScale(net) = 0.65 + 0.35 × (net / 100)
```

A barely-landed hit does **65%** of its damage; a certain one does 100%. Scraping
a hit in is worth noticeably less than landing it comfortably.

## 2.4 Attacker-side modifiers

**MF band** — `mfBand(u)` reads the attacker's MF and returns both a hit modifier
and a damage modifier:

| MF | band | hit | damage |
|---|---|---|---|
| ≥ 90 | HEIGHTENED | **+12** | **+15%** |
| ≥ 40 | STABLE | 0 | 0 |
| ≥ 15 | LOWERING | −14 | −15% |
| < 15 | CRITICAL LOW | **−28** | **−30%** |

That is a 40-point hit swing and a 45-point damage swing from end to end. MF is
not a side resource; it is one of the largest numbers in the combat math.

**Level** — damage is scaled by `1 + levelPowerScore(u) × 0.02`, where
`levelPowerScore` is level × a variant multiplier (X / EX / UEX).

## 2.5 Resistance

```js
mitigate(dmg, res) = max(1, round(dmg × 100 / (100 + res)))
```

Diminishing returns: 100 resistance halves damage, 200 thirds it. It always
floors at 1, so nothing is ever fully immune by this path.

`totalResistance(u)` is the base:

```js
round(def × 3.2 + levelResistance + gearBonus.def × 4 + partyPassive.def × 3.2)
```

then multiplied by status:

| status | multiplier |
|---|---|
| Guarding | **×1.25** |
| Polarized | ×0.85 |
| Exposed | ×0.75 |
| Fractured | ×max(0.4, 1 − 0.15 × stacks) |
| Crumbled | **×0.5** |

**Damage type decides how much of that resistance applies** — this is the single
most exploitable thing in the system:

| type | resistance used |
|---|---|
| `special` | **0 — ignores resistance entirely** |
| `wings` | base × 0.2 |
| `corruption` | base × 0.35 |
| `pierce` | base × 0.6 |
| `mental` | soul × 3 + levelResistance *(not DEF at all)* |
| `frequency` | max(0, PMF − 40) × 0.6 + levelResistance *(not DEF at all)* |
| everything else | **full base** |

So against a high-DEF target, `pierce` lands 40% more than `slash`, `corruption`
nearly three times as much, and `special` ignores armour completely. And
`mental`/`frequency` bypass DEF entirely — they are checked against SOUL and PMF
instead, which means a heavily armoured but low-soul target is wide open to
mental damage.

**Devout damage** is its own rule: `mitigateDevout` guarantees **40% of the raw
hit as true damage**, ignoring resistance, with only the remainder mitigated
normally. The comment is explicit that this is what "cannot be ignored" was meant
to mean mechanically.

## 2.6 Pre-damage multipliers

Inside `applyDamageToTargetCore`, before the number lands:

| source | effect |
|---|---|
| **Tether** — Mira fielded with the target | **×0.85**, always on, no PMF threshold |
| **Full Take** — filed pattern | **+35%**, consumed on use |
| **Last Stand** — *attacker* in their final HP layer | **+30%** |
| Soul Engine `metaphysical` | ×1.10 |
| Soul Engine `realitybreaking` | ×1.08 |
| Soul Engine `hellish` | attacker heals 15% of damage dealt |
| Soul Engine `antiphysical` | strips 3 exo from the target |
| Soul Engine `corrupted` | attacker gains +2 PMF |
| Good Friends | ×1.18 |

Note that Last Stand reads the **attacker's** layer, not the target's. A
character on their last legs hits appreciably harder.

## 2.7 Where the damage actually lands

`damage(u, v)` branches three ways, and they behave completely differently:

**Downed ally** — `team` + `down` + not `dead` + damage > 0 → **FATAL**. They die
outright. No cuff, no second chance. (Suppressed in spar mode.)

**Hostiles don't have HP.** They draw from a shared **integrity pool**:

```js
pctLoss = max(0.5, (v / armoredIntegCap(u)) × 100)
pool   -= pctLoss
PMF    -= pctLoss × 0.9
tech   -= pctLoss × 0.4
```

Every hit on a hostile also drains their PMF and tech. The minimum bite is 0.5%,
so chip damage is never zero. This is why a hostile's displayed number moves
differently from the damage you dealt — 25 damage reads as roughly 9 pool points.

**Allies** absorb in a fixed order:

```
exo shield  →  grafts (drainThroughGrafts)  →  HP layers (applyDamageToLayers)
```

An android or artificial unit logs when its grafted chassis soaks damage before
core integrity.

## 2.8 The guards that stop a death

After the hit resolves, `applyDamageToTarget` checks whether a standing body just
became a downed one — and several things can take that back:

- **A.X.E. reassembles** unless the hit qualifies as great force
- **LIVE DIRECTIVE** — holds at 1 HP, once, for the round it was declared
- **DIRECTIVE — NOBODY ALONE** — holds at 1 HP, once per side per round

All three clear the "defeated" flag, so nothing downstream — log, stream,
nemesis, or sprite feed — ever treats them as a corpse.

## 2.9 The final layer

`inFinalLayer(u)` is **team-only** — shared-integrity hostiles don't run
individual layers. Two things happen there:

- The attacker gets **Last Stand**, +30% outgoing damage
- `finalLayerActionCheck` costs them **every third action**: *"the body gives out
  for a beat on the final layer — this action is lost"*

---

## Notes and open questions

- **[assumption]** The 10-point DC deadzone in `netVs` reads as deliberate design
  rather than an off-by-ten, but nothing in the comments says so. Worth confirming.
- `mortalisHitMod` is called in `netVs`, and the comment says it "existed but
  nothing ever called it" — Mortalis units were meant to read sanctified
  machines slightly better. It is wired now; whether the values are tuned is
  another matter.
- `poolCeiling`'s level multiplier is capped at ×1.5, with a comment noting the
  M.C.P. was deploying at 9,660 integrity off a 4,200 card. Whether that cap is
  the fix or a stopgap is a design call, not a code one.
