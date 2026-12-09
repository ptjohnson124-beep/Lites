# Mr. Stranger

**The highest-value sprite in the file.** 14 stage-ally appearances, more
than any other character. lvl 120. "Mr. Stranger is OVERWHELMING whenever he
is fielded."

## The canon

```
role: "SPF — The Stranger. No Name On File, No Name Offered"
ENGINES["Mr. Stranger"] = IMPRINT NODE — CHOIR-CORE // CHOIR-CORE_v∅
  (the only Choir soul engine in the world — blade-born, storm-forged, drafted)
• Form: NO WAFER. The node IS THE BLADE the storms were swinging; it is
  seated in the Mechanical Frame and held at the throat by the Golden Brace.
  Coatings: Frame-lock (Mrs. Stranger), Canticle-Lock (brace).

state RITUAL_PRESSURE: 0..100   // brace holds semiRitualized; +7/round
passive SEMI_RITUALIZED(){ @pressure<70 ; can_be_spoken_to }
fault FULL_RITUALIZATION(){ @pressure>=100 ; brace.snap ; blade_state=redline ;
                            ally/foe_unfiltered }
passive RITUAL_BREAKER(){ vs(target.ritualized) dmg×1.45 }
```

The file describes him outright, which is rare and makes the sprite easy:

> **"A man with no name, in a black coat, carrying four wrapped blades across
> his back and one already drawn."**

And it says what he is:

> *"He spent years as a sword in their hands and learned the architecture
> while he was being swung."*

> `THE MECHANICAL FRAME — Mrs. Stranger's work` — *"She built it around him
> so the sword would have hands. It is the only body he has and it is not
> the one he was born in."*

> `GOLDEN BRACE — cervical, load-bearing` — *"Gold at the throat, holding
> the semi-ritualized."*

> *"Mrs. Stranger is the woman who took him off a Ritualized mid-storm when
> he was still a sword, ran when he told her to, and then built the
> mechanical frame he stands in — it wields his real body, which is the
> blade. She named them both; neither of them uses anything else."*

So the design reads cleanly: **the man is the machine's passenger, and the
blade is the man.**

## The third arm, and where it comes from


The literal string "three arms" appears **8 times**, every one attached to
him:

```
"Mr. Stranger has three arms. Fifth Storm?"
THE GRIP — three arms, four wrapped blades: which hand is empty.
"He has three arms and you have two, and he is reaching in with all of them."
"Mr. Stranger walks into it with three arms."
label: "Many Blades: Clean Cut. Mr. Stranger, three arms, takes the blade off it"
st: "Haven. The first storm he carried with three arms."
```

It was briefly ruled down to two, then reinstated with the right answer:
**the third arm is the Golden Brace.**

That follows from what the brace already is. It is cervical and
load-bearing — it clamps his collarbones and holds his head on — so it
structurally already has shoulders. An arm grown from it mounts at the back
of the neck, between the shoulder blades, and arcs up over the shoulder the
wrapped blades sit on. Three consequences, all of them wanted:

1. **It answers THE GRIP.** Two frame hands fight; the gold one reaches back
   and unwraps a blade. "Which hand is empty" has an answer.
2. **The restraint becomes a limb.** The brace is what holds him at
   semi-ritualized, and `brace.snap` is the fault condition for full
   ritualization — so the thing keeping him human is the thing he fights
   with, and going redline costs him the arm. That is a ritualized sprite
   for free.
3. **It fixes his value structure.** The figure is black coat, pale
   wrappings and steel. Gold is the only warm element and it sits high, near
   the head, where the eye lands. The third arm doubles as the accent that
   stops the coat reading as a flat blob at 90px.

The staging trick: **draw it as equipment and let it resolve as a limb.** At
rest it folds back among the wrapped blades, fingers open and empty,
alongside the hilts. First glance reads "part of the blade rig"; second
glance reads "that is a hand." A third arm introduced as a limb looks like a
drawing error. Introduced as hardware, it does not.

So it is built like surgical armature rather than a limb — narrow segmented
plates, four joints instead of two, thinner and a little longer than a human
arm.

Two other mounts were considered and rejected. From the **sternum**: the
parted chest is already carrying the sword-in-ribcage image, and two ideas
in the same 30 px of sprite is where things go to mush. From the **lower
back**: it reads as a tail, and it is far from the face so it buys nothing.

One loose end for the record: the Guise-Hound "eats Mr. Stranger's frame
arm" in 3-2 and Missing Logs notes `frame.arm = EATEN`, while the "three
arms" lines run through 6-2. Whether the arm is repaired between them, or
the count is meant to drop to two after the Hound, is unresolved in the file.

**2. PSALM-BREAKER is not his.** It belongs to PSALMATRON:
`PSALM-BREAKER MkIII (RIGHT ARM) — GIGA/Kevanna composite build`, the
crimson briar-coil arm. It was wrongly attached to him here by chaining off
"Severed Canticle", which he only touches through Canticle-Lock. **He has no
crimson arm.**

## Height

**Around Neven — 194.2 drawn**, per the author. That is the adult band's
upper end, second only to Ralkis among people. Set at pack time with a
`unit` override measured by `tools/bb_drawn.py`, never from the ratio.

---

# PROMPT 1 — Mr. Stranger, base sprite

**New chat. Attach `sprites/stranger/ref/stranger_concept.png` as IMAGE A
and `sprites/CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

```
Draw a full-body game sprite of the man in IMAGE A, on a plain white
background.

IMAGE B shows four characters from the game he belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail. He has to look like he
belongs in that line-up.

IMAGE A is a grey sketch. Keep its design exactly — coat, blades, hair,
build. Give it the colour and finish of IMAGE B, and add the three things
listed in rules 4, 5 and 6. Change nothing else.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B. No
   low angle, no perspective. Full body, head to feet, nothing cropped.

2. POSE — standing still, weight even on both feet, shoulders level. The
   drawn sword held point-down at his side, as in IMAGE A.
   Calm and contained. He is dangerous but he is NOT threatening anyone
   right now — this is a man you can still walk up to and talk to.

3. KEEP EXACTLY FROM IMAGE A:
     - the long black layered coat, open down the front, belted at the waist
     - FOUR cloth-wrapped blades slung across his back, hilts up over one
       shoulder on the SAME SIDE as in IMAGE A, pale grey wrappings
       trailing loose
     - ONE drawn sword, held point-down in the hand on the other side,
       the same way round as IMAGE A — long, thin, ornate cross guard
     - white-silver hair, falling over his right eye
     - dark trousers, pointed black boots
     - tall, lean, adult build

4. ADD — THE GOLDEN BRACE AT HIS THROAT. A heavy gold CERVICAL BRACE: a
   load-bearing collar that wraps his throat and clamps down onto his
   collarbones, built of segmented plates with visible bolts and a hinge at
   each side. It is orthopaedic hardware holding his head onto his body.
   ✗ Do NOT draw a necklace, a chain, a torc or a decorative collar.
   It is the brightest warm colour anywhere on him and it sits right under
   his jaw, so it reads instantly.

5. ADD — A THIRD ARM, AND IT IS PART OF THE BRACE. It mounts on the BACK of
   the brace, between his shoulder blades, and arcs up and over the same
   shoulder the wrapped blades sit on in IMAGE A. It is obviously the same
   object as the brace, continued — same gold, same segmented plates.
     - built like SURGICAL ARMATURE, not like a limb: narrow jointed gold
       plates, FOUR joints along its length instead of two, thinner than a
       human arm and a little longer
     - it ends in a narrow gold hand with long thin fingers
     - AT REST it folds back in among the wrapped blades, lying alongside
       the hilts, fingers open and empty
   Draw it so it reads as part of the blade rig at a glance and only
   resolves as an arm on a second look.
   ✗ Do NOT draw a flesh arm, a coat sleeve, or a bulky armoured arm.
   ✗ Do NOT have it holding, swinging or reaching for anything.
   ✗ Do NOT mount it on his chest, his hip or his lower back.

6. ADD — THE COAT PARTS AT THE CHEST. Open the coat and shirt over his
   sternum to show what he actually is underneath: a dark metal RIBCAGE of
   machined bars, and seated vertically in the middle of it, where a heart
   would be, THE HILT AND UPPER THIRD OF A SWORD — mounted into the frame,
   pointing up toward the brace. This is his real body. The man around it is
   the machine.
   Keep the opening narrow — a parted seam from collarbone to lower ribs,
   not a bare chest.

7. HIS TWO ORDINARY HANDS ARE THE FRAME'S. Where each sleeve ends, the hand
   is dark machined metal with segmented fingers and a visible wrist joint.
   Both match each other, and both are plainly a different material from the
   gold arm. ✗ Do NOT make his face or head mechanical — his head and face
   are human.

8. COLOUR — the cast grade from IMAGE B. His coat is near-black but NOT a
   flat shape: cool grey-blue light on the shoulders and the upper folds,
   deep shadow in the lower half, the folds clearly readable. The blade
   wrappings are dirty off-white. The sword is cold steel. The gold brace is
   the single warm accent in the whole figure. His skin is pale.

9. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left. Detail means STRUCTURE: coat folds,
   the bars of the ribcage, the plates of the brace, the wrapping on the
   blades. It does NOT mean texture — no speckle, no grain, no mottling.

10. Line weight varies: heavy on the outer silhouette, finer inside.

11. Background plain flat WHITE, completely empty. No signature, no text,
    no logo, no watermark, no grid.

CHECK: straight-on flat camera; gold cervical brace at the throat; a THIRD
gold arm off the back of that brace, folded in among the wrapped blades with
an empty open hand; two dark metal frame hands; sword hilt seated in a metal
ribcage through the parted coat; four wrapped blades on his back and one
drawn; the coat reads as folds not as a black blob; plain white background.
```

---


---

# KEYED IN — THE BRACE ARM, AND THE STORM TAKING IT

Three surgical edits plus one new PASS block. The tracker boots clean in
Chromium with **0 console errors and 0 page errors**, 92 script blocks all
passing `node --check`.

## 1. The third arm is now a graft

Added to his record directly after the brace it grows out of:

```js
{n:"THE BRACE ARM — third arm, off the collar",cat:"tool",damageType:"devout",
 hp:90,hpMax:90,bonus:8,
 st:"The brace grew a hand. It mounts between his shoulder blades, comes up over
     the wrapped blades, and it is the arm that draws them — the other two are
     the frame's and they are busy. Take it off and the collar carries its load
     one mount short, and carries it worse."}
```

The GOLDEN BRACE entry gained one line: *"The third arm is part of it."*

## 2. Stage 3-2 now aims at the collar, not at him

The checkpoint was already GM-settable — it just maimed a generic left arm.
Rewritten to use the engine's existing `breakGraft` effect, so no new effect
type was needed:

```js
SC("arm", "The Guise takes the third arm", { type: "round", n: 2 },
 [{ t: "breakGraft", to: "Mr. Stranger", match: "BRACE ARM",
    label: "The Guise does not go for him. It goes for the collar, and takes
            the arm off it. The storm has watched him work for years and this
            is the first time it has had him in reach." },
  { t: "damage", to: "Mr. Stranger", pct: 15, label: "the brace arm" },
  { t: "status", to: "Mr. Stranger", name: "Brace Arm — Taken", rounds: 99 }],
 { q: "Did the first bite land on Mr. Stranger? It is not aiming at him — it is
      aiming at the collar.", btn: { ok: "YES · TAKE THE ARM", skip: "NO" } })
```

## 3. THE GRIP counts the arms he actually has

The beat's tell was hard-coded to "Three arms." It now reads the live state,
so after the loss it opens *"Two arms, where there were three. The collar is
still smoking."*

## 4. PASS 51 — the consequence

Losing a 90-exo, +8 graft is a real loss the engine already handles. But the
storm is not doing this for the damage. The brace is the only thing holding
him at semi-ritualized, and taking a mount off it makes it hold worse:

**RITUAL PRESSURE climbs 60% faster for the rest of the run.**

Measured end to end in the browser:

```
ARM INTACT : engine +10 -> 10, after watcher 10   no surcharge
ARM GONE   : engine +10 -> 20, after surcharge 26
STABLE     : 26                                   no runaway
TO 100     : engine put him at 96 -> surcharge carried him to 100,
             strangerLost fired, the brace did not hold
```

That last line is the point of the mechanic: the storm maims him to move him
toward `FULL_RITUALIZATION`, and it now actually gets there.

**Why this watches the counter instead of wrapping `strangerPressure()`.**
All five callers use the bare name, and the declaration sits in a script with
twelve IIFEs opening before it — so whether a `window`-level wrapper would
ever be reached depends on a scoping question that is expensive to answer and
easy to get wrong. The block instead watches `u.ritualPressure` and charges
the surcharge on any rise it did not cause itself, advancing its mark past
its own contribution so it can never double-charge. Verified: no runaway.

The loss is permanent across deploys, like the FIFTH STORM blade, remembered
in `localStorage` and re-applied when he next takes the field.

**GM console:**

| | |
|---|---|
| `__bbTakeArm()` | a Guise takes the third arm, here, now |
| `__bbRestoreArm()` | put it back and forget it happened |
| `__bbArmGone()` | true if it is gone |

So any Guise in any stage can take it, not only the Hound at 3-2.
