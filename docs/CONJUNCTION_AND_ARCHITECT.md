# PASS 67 — The Conjunction, full · Cole vs Architect Charity

Two boss fights, both built on units that already exist. Nothing is spawned:
each module finds its unit by name and engages, or no-ops if it isn't there.

## THE CONJUNCTION, FULL

The escalation of PASS 66's `fuse()`. That pass makes Vergil and Yaviel one
body on the team's side. This one takes it away from them.

**Start it:** GM prompt `conjfull`, or `__bb67Api.full()`. Requires a body
already carrying `__conj`, so run the fusion first.

| | |
|---|---|
| stats | ATK ×2.6 · DEF ×2.0 · EVA +25 · HP ×2.4 · PMF and MF cap 300 |
| side | flips hostile — it fights everyone |
| grafts | VELVET LINE 320 · VERDANT LINE 320 · SHORT WING 240 · PROMETHEUS HEART 400 |

**It cannot be killed.** HP floors at 1 every round and on every resolve.
Damage will not end this fight, which is the point of it.

**Phases**, by remaining HP:

- **≥75% BOTH HANDS** — every blow landed on it is answered in the same
  motion against a second body at 60%.
- **≥45% THE WINGS OPEN** — round end, every unit on the field including the
  enemy side takes 7% of max. Floored at 1 HP so it pressures without being
  an unanswerable wipe; downing people stays the GM's call.
- **≥20% STILL GROWING** — +6% a round while THE SHORT WING is intact. Break
  the wing or the fight does not move.
- **<20% NEITHER OF THEM** — anyone who damages it loses 6 PMF. It is hard
  to keep looking at.

**The way out:** break both LINES. `SAY THEIR NAMES` then appears on every
team body (0 MF). Using it calls PASS 66's own `unfuse()`, so Neven coming
back through the door and a party member saying both names are the same out.

**The clock:** 10 rounds. If it is still standing, the Conjunction **sets** —
ATK ×1.5 and HP ×1.5 again, and they do not come apart. Warnings fire from
3 rounds out.

## COLE vs ARCHITECT CHARITY

Arms itself whenever a unit matching `PATIENT ARCHITECT.*Charity` is on the
field. GM prompt `archcharity` forces it.

**The body still protects.** Every point of damage Cole deals that body
costs him PMF, scaled to how much he did. It takes his hits the way she
takes hits for people, because it is using her reflex.

**So he shouldn't be the one hitting her.** `DIRECT, DON'T SHOOT` (10 MF)
is the answer: every ally Cole names that round hits the Architect for +60%
and none of it comes back on him. He is a director; the fight is built so
directing is the correct play and shooting is the expensive one.

**Phases:**

- **≥70% STAY BEHIND ME** — ally damage is cut 35%; the body steps into it.
  Cole's own hits land in full, and cost him.
- **≥40% THE PLASMA CHEST** — the dead Pyrelite engine lights. Every other
  round, the whole team takes 9% of max.
- **<40% "DAHLIA."** — once. It says Charity's down-quote in her voice and
  gets it right. Team −10 PMF, Cole −18, and THE MASK drops to 70%.

**Two endings, and the party chooses which:**

- **THE MASK first** — the Architect has nothing left to speak through. The
  body drops and keeps breathing. Charity lives, mute. Cole +15 PMF.
- **THE BODY first** — it steps out of her like a coat. She does not come
  back, and Cole's PMF **ceiling** drops 20 for good.

The mask is 260 HP and defended; the body is the easy target. That is the
whole fight.

## Console

```js
__bb67Api.full()    // escalate the fusion
__bb67Api.names()   // end it
__bb67Api.set()     // force the clock-out ending
__bb67Api.arch()    // arm Architect Charity
__bb67Api.mask()    // break the mask
__bb67Api.state()   // both fights' state
__bb67            // every number above, live
```

GM prompts: `conjfull` · `conjset` · `saynames` · `archcharity`.

## Verified

112/112 script blocks parse. GM console and `#stream` both boot with 0
console and 0 page errors. Driven end to end against a synthetic
engagement: all four Conjunction phases trip at their thresholds, HP set to
−500 returns at 59 and stays standing, both lines broken unlocks the spec,
and it hands Vergil back to the team side. Architect Charity arms, phases,
fires DAHLIA once, and both endings resolve — mask-first leaves the body
down but alive, body-first leaves it dead with Cole's ceiling at 80.
