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

---

# BASE ACCEPTED — first try

Everything the record demanded landed: the gold cervical brace reading as
load-bearing hardware rather than jewellery, the third arm coming off the
BACK of that brace and lying in among the wrapped blades with its hand open
and empty, the sword seated vertically in a machined ribcage through the
parted coat, and both ordinary hands dark metal against the gold. Saved as
`sprites/stranger/ref/ACCEPTED_base.png`.

# PROMPT 2 — the idle (16 frames, two 2×4 sheets)

**The design: the third arm is awake and he is not.**

Every other idle in this cast is built on the character moving. His is built
on the character refusing to. He is holding himself at semi-ritualized by
choice — `passive SEMI_RITUALIZED(){ @pressure<70 ; can_be_spoken_to }` —
and a man doing that does not fidget. So his body holds almost still, and
the motion is given to the limb that is not his: the gold arm off the brace,
moving on its own schedule, like something asleep on his shoulder that
occasionally isn't.

Then one event, which is the whole point of the clip: **the brace tightens.**
`RITUAL_PRESSURE +7/round`, and the collar takes it. The gold arm locks
rigid, the blade in his chest brightens, and his one visible eye closes
slowly and opens again. That blink is the only human thing in the loop, and
it is there to prove the record's line — *"He is still someone you can talk
to"* — is true.

This is John's structure (interior-led, nearly motionless) with Justarr's
single event (one frame that is the reason the clip exists).

## PROMPT 2A — frames 1 to 8

```
I am giving you a sprite of a man. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4, left to right, top row
first.

Same man, same design, same colours, same rendering, same size and the same
floor line in every frame. Plain white background. No text anywhere.

THIS IS A NEARLY MOTIONLESS IDLE. He is holding himself still on purpose and
it costs him something. Almost nothing about HIM moves. The movement in this
clip belongs to the GOLD ARM that comes off the back of his collar — that
arm is not really his, and it moves on its own, like something asleep on his
shoulder.

=== WHAT MUST NOT MOVE, IN ANY FRAME ===
  - his feet, his legs, his boots, his stance
  - the long black coat — no flapping, no swirling, no wind
  - his two DARK METAL hands
  - the drawn sword — it is planted point-down and it is perfectly still
  - his head position, his shoulders, his face
Copy these from frame to frame. If they move, the clip is wrong.

=== THE MOTION TABLE — follow it frame by frame ===

FR | BREATH | GOLD ARM          | GOLD FINGERS | BRACE       | CHEST BLADE | WRAPS       | EYE
 1 |   0    | low among hilts   | half open    | dull gold   | dim         | far left    | open
 2 |   1    | lifting a little  | opening      | dull gold   | dim         | left        | open
 3 |   1    | lifted            | wide open    | dull gold   | dim         | centre-left | open
 4 |   2    | highest           | wide open    | dull gold   | faint glow  | centre      | open
 5 |   2    | tilting to hilts  | closing      | first spark | faint glow  | centre-right| open
 6 |   1    | lowering          | half closed  | sparking    | faint glow  | right       | open
 7 |   1    | near the hilts    | closing      | one notch   | brightening | far right   | open
 8 |   0    | touching a hilt   | nearly shut  | two notches | bright      | far right   | open

BREATH is his chest only, and it is TINY — 0 is still and 2 is barely
visible. His shoulders must not rise. Nobody should be able to point at the
frame where he breathed.

GOLD ARM is the third arm off the back of the gold collar. Over the whole
8 frames its hand travels about ONE HAND'S WIDTH in total. It is a small,
slow, unhurried movement. It stays in among the wrapped blades the whole
time — it never swings out away from his body.

GOLD FINGERS are the long thin fingers of the gold hand, opening and
closing slowly, like something stretching in its sleep.

BRACE is the gold collar at his throat. It starts dull. From frame 5 small
sparks of light appear between its plates, and by frame 8 it has ratcheted
TWO VISIBLE NOTCHES tighter around his throat — the plates have slid over
each other and the gold is lit from inside the seams.

CHEST BLADE is the sword seated in the ribcage through his open coat. It
brightens as the brace tightens — a cold light climbing up the fuller of
the blade toward his throat.

WRAPS are the loose pale cloth tails hanging off the wrapped blades. They
drift slowly across, one single pass over these 8 frames, LAGGING about
three frames behind the gold arm. They never move in the same frame the arm
changes direction.

EYE is his one visible eye, the one his hair does not cover. Open in all
eight of these frames.
```

## PROMPT 2B — frames 9 to 16

```
Now draw frames 9 to 16 — the second half of the same 8-frame-per-sheet idle
loop, as a single image: 2 rows of 4, left to right, top row first.

Same man, same design, same colours, same rendering, same size and the same
floor line as the sheet before. Plain white background. No text anywhere.

THIS HALF CONTAINS THE ONLY EVENT IN THE CLIP. The collar finishes tightening
and holds, and he takes it without moving. Then it releases and everything
goes back to where it started.

=== WHAT MUST NOT MOVE, IN ANY FRAME ===
  his feet, legs, boots, stance, the black coat, his two DARK METAL hands,
  the drawn sword, his head, his shoulders. Exactly as before.

=== THE MOTION TABLE — follow it frame by frame ===

FR | BREATH | GOLD ARM         | GOLD FINGERS | BRACE          | CHEST BLADE | WRAPS       | EYE
 9 |   0    | STOPS DEAD, rigid | locked shut | CLAMPS, flares | brightest   | settling    | narrowing
10 |   0    | rigid, no change  | locked shut | held, brightest| brightest   | still       | half closed
11 |   0    | rigid, no change  | locked shut | held, bright   | bright      | still       | CLOSED
12 |   1    | first small tremor| unlocking   | easing, fading | fading      | drifting left| opening
13 |   1    | releasing, rising | opening     | one notch back | dim         | left        | half open
14 |   2    | rising            | half open   | dull gold      | dim         | centre-left | open
15 |   1    | settling back     | half open   | dull gold      | dim         | left        | open
16 |   0    | back where it was | half open   | dull gold      | dim         | far left    | open

THE CLAMP, frames 9 to 11, is the thing this animation exists for:
  - the gold collar snaps one last notch tight and a band of white-gold
    light runs all the way round it
  - the GOLD ARM stops instantly, mid-movement, and goes completely rigid.
    It is identical in frames 9, 10 and 11 — do not move it at all.
  - the light in the chest blade reaches the top of the blade
  - HE DOES NOT FLINCH. His head does not turn. His shoulders do not rise.
    The only thing he does is close his one visible eye, slowly, over frames
    9, 10 and 11, and open it again over 12 and 13. He is enduring it and
    choosing not to move. That is the entire performance.

FRAME 16 MUST MATCH FRAME 1 so the loop closes: gold arm low among the
hilts with its fingers half open, collar dull, chest blade dim, wraps far
left, eye open, chest at rest.
```


---

# THE IDLE, BUILT

**The cleanest sheet pair in the project**, and that is the prompt's doing.
It led with an explicit DO-NOT-MOVE list — feet, legs, boots, coat, both
metal hands, the drawn sword, head, shoulders — instead of asking for
restraint in adjectives, and the generator held every item on it:

| | measured | |
|---|---|---|
| figure height | 480–485 | **1.0%** — every other character needed a scale normalisation pass |
| foot line | 483–486 | 3 px |
| foot-band x | 215.0–217.4 | 2.5 px |
| figure width | 186–208 | 11% — the gold arm and the cloth tails, which is the whole animation |

So registration was the simple case: foot band, bottom-centre, like Maverick
and John. **Nothing normalised, nothing amplified**, on both counts
deliberately. The 1% height drift is under 1 px at the size he is drawn, and
resampling all sixteen frames to chase it would cost more in softness than
it buys — the opposite calculus to Justarr, whose generator put in a real 5%
step that read as a bounce. And no imposed breath, for John's reason: being
nearly motionless IS the performance.

```
SILHOUETTE median 23.3  max 32.2  CoV 0.15
INTERIOR   median 22.7  max 29.7
```

CoV **0.15** is the most even clip in the project — Justarr's regular idle,
the previous nearest thing to a motionless clip, ran 0.64. Interior motion
almost exactly equals silhouette motion, which is what an interior-led clip
should look like on paper.

## Timing — the slowest clip in the file

220 ms base, past John's 210. Flat for seven frames, then one event:

| frames | ms | |
|---|--:|---|
| 1–7 | 220 | nothing happens, and that is the point |
| 8 | 200 | a slight quickening — the only tell |
| **9** | **110** | **THE CLAMP.** Fastest frame in the clip by a factor of two |
| **10–11** | **400 each** | **HELD.** 800 ms against a 220 ms base |
| 12–13 | 260 / 240 | the release, easing out |
| 14–16 | 220 | back to base; frame 16 hands off to frame 1 |

Snap-then-hold: 110 ms in, 800 ms sitting in it. A clamp that eased in would
read as him *choosing* it, and the whole point of the brace is that the
pressure is not his choice — only whether he moves.

## The legibility gap closed

The base sprite's one real failure was that the sword in his ribcage — the
image carrying *"the node IS the blade"* — was dark steel on a dark coat and
vanished at 90 px. The idle fixes it, measured on the exported clip at
actual play size:

```
chest mean @90px:  78 79 79 85 86 88 88 96 | 116 121 111 97 98 94 95 95
                   \________ the climb ___/   \_ the clamp _/
```

A 55% rise peaking exactly on the clamp, and the chest max goes 178 → 254.
At 90 px it reads as a bright vertical streak appearing down his front.
Written for drama; it turned out to be the fix.

Edge density also fell to **17.79** from the base sprite's 24.65 — he was
the densest art in the cast and the idle sheets came back cleaner.

## Keyed in

Packed: cell 91×198, 4×4 grid, 16 unique cells, atlas 0.15 MB (0.20 MB as
base64). Tracker 38.68 MB, unchanged to two decimals. **21 cast entries, 94
clips.** All 92 script blocks pass `node --check`; the clip audits at 0.0267
by image content.

Height set from the measured body with `bb_drawn.py`, never from the ratio:
`unit` 112.6 → **87.8**, drawn **194.8** — level with Neven's 194.2, above
Ralkis at 190.6, below Angi at 215.5. His head sits at the top of his own
art box, with the gold arm not exceeding it, so unlike Maverick's first pass
the number is an honest person-height and needed no correction.

---

# THE TWO RITUALIZED FORMS

Concept art supplied: `ref/semi_concept.png` (single wing, opened brace) and
`ref/full_concept.jpg` (the Ascendant, with a scale figure beside it).

## The code already had the state machine

```js
"Mr. Stranger":{ tick:(e,u)=>{
  if(u.semiRitualized){
   strangerPressure(u,7,e);  setPmf(u,(u.pmf??90)-2,"strangerBrace");
   if((u.ritualPressure||0)>=70&&!u.ritualized)
    addLog("system","... the brace is still engaged. There is a point where
                     standing down stops being an option.");
  } else if((u.ritualPressure||0)>0&&!u.ritualized){
   u.ritualPressure=Math.max(0,u.ritualPressure-2);   // off the brace it bleeds down. Slowly.
  } } }
```

and at 100, `u.semiRitualized=false; triggerRitualization(u,"Ascendant")`.

So: **normal → semiRitualized → Ascendant.** Three states, and the sprite
feed has exactly two one-shot→loop chains spare:

| role | clip | state |
|---|---|---|
| `idle` | `stranger_idle` ✅ | normal, brace locked, nothing happening |
| `ritualized` | semi transformation | he engages the brace |
| `crowned` | semi idle | `semiRitualized` — +7 pressure and −2 PMF every round |
| `cyberpsychosis` | full transformation | pressure 100, `brace.snap` |
| `unchained` | full idle | **Ascendant**, `ally/foe_unfiltered` |

`AFTER = { ritualized:"crowned", cyberpsychosis:"unchained" }` wires both
chains with no new code, the same way Angi's and Kevanna's already work.

## Scale, measured off the scale sheet

The Ascendant is **1.48× his standing height**, aspect **0.45** — a tall
almond, not a wide mandorla. At his drawn 194.8 that lands near **290**,
the largest thing in the file (M.C.P. is 228), which is correct for a
fault-state no one survives being near. The cell comes out narrower than
Justarr's, so `commonFigure()`'s minimum is not threatened and the rest of
the cast does not shrink.

## The design decisions underneath

**The third arm becomes the wing.** The brief is *"bits of his frame
scattering and forging the single wing"* — and the gold arm is absent from
the semi concept. So the Mechanical Frame comes apart and reassembles as the
wing's armature. That is where the arm goes, it is why the wing has metal in
its joints, and it means the Guise taking the arm early has a cost that
shows up here.

**The brace opens in stages.** Locked collar (normal) → unlocked into a
crescent, hanging open (semi) → snapped, halves flung wide (full). It is the
single clearest read of how far gone he is, and it matches `brace.snap`
being the fault condition rather than a gradual thing.

**The chest blade comes out.** Seated in the ribcage and barely visible at
normal; in semi it has grown out through the coat as an ornate cross down
his front; in full it is the spine of the whole structure.

**His face is the last thing to go.** The record's line is that
semi-ritualized is the state where he `can_be_spoken_to`. So the semi form
keeps his face, calm and cold. The Ascendant does not — `ally/foe_unfiltered`
means there is no one left to talk to, and the art should say so by giving
him nothing to read.

---

# PROMPT 3 — the SEMI form, base sprite

**New chat. Attach `sprites/stranger/ref/ACCEPTED_base.png` as IMAGE A and
`sprites/stranger/ref/semi_concept.png` as IMAGE B. Nothing else.**

IMAGE A carries the house style, so the cast reference is not needed here —
his own accepted sprite is a stronger style anchor than the line-up.

```
I am giving you two pictures of the same character.

IMAGE A is how he already exists in the game. That is the art style, the
colour grade, the linework, the level of detail and the staging you must
match exactly.

IMAGE B is a drawing of a TRANSFORMED STATE he goes into. Take the design
from IMAGE B and draw it in IMAGE A's style, as a full-body sprite on a
plain white background.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE A.
   Full body, head to feet, nothing cropped.

2. POSE — standing, upright, weight even, shoulders level. Still holding the
   long thin sword point-down at his side, the same way as IMAGE A. He is
   calm. This is a man who has chosen to do this to himself.

3. KEEP EXACTLY FROM IMAGE A:
     - the long black layered coat and the belt knots
     - the FOUR cloth-wrapped blades across his back, on the same side as
       IMAGE A, with the pale ragged wrappings
     - white-silver hair falling over one eye
     - the dark metal hands, the dark trousers, the pointed black boots
     - the drawn sword

4. ADD — ONE WING, AND ONLY ONE. A single enormous bat-like wing rising
   from his back on the OPPOSITE side to the wrapped blades. Black membrane
   stretched over a dark armature, with smooth PALE ROUNDED VOIDS punched
   clean through the membrane, exactly like IMAGE B. It is not feathered.
   It reaches well above his head and its lower points hang to his knees.
   ✗ Do NOT give him a second wing. The asymmetry is the whole point.

5. THE WING IS MADE OUT OF HIM. At its joints and along its leading edge,
   set pale metal and gold segments that plainly match the mechanical parts
   of IMAGE A — plates, pins and collar sections, reforged into a wing. It
   should look assembled from a body, not grown.

6. THE GOLD ARM FROM IMAGE A IS GONE. There is no third arm. Its metal went
   into the wing. Do not draw it, and do not draw a stump.

7. THE GOLD COLLAR HAS OPENED. The brace at his throat is no longer a closed
   ring — it has unlocked into a heavy gold CRESCENT, hanging open at the
   front of his neck with its ends curving up, exactly as in IMAGE B. It is
   still gold and still the brightest warm thing on him.

8. THE CHEST BLADE HAS COME OUT. In IMAGE A a sword sits inside his ribcage
   under the coat. Here it has grown out through the front of his clothes
   into a long ornate silver cross running down his chest, like IMAGE B.

9. COLOUR — the exact grade of IMAGE A. Near-black coat with cool grey-blue
   light on the upper folds and deep shadow below. The wing is black with a
   cold blue sheen on its upper surface. The gold crescent and the silver
   chest cross are the only bright things. His skin is pale.

10. RENDERING — clean cel shading like IMAGE A. Hard-edged shadow shapes,
    light from the upper left. Detail means STRUCTURE — wing ribs, coat
    folds, the plates of the crescent. NOT texture: no speckle, no grain.

11. Background plain flat WHITE, completely empty. No text, no signature,
    no watermark, no grid.

CHECK: straight-on flat camera; ONE wing only, on the opposite side to the
blades; metal plates visible in the wing's joints; NO gold third arm; the
gold collar open as a crescent; a silver cross down his chest; four wrapped
blades still on his back; sword still in hand; plain white background.
```

---

# PROMPT 4 — the ASCENDANT, base sprite

**Run this only once PROMPT 3 is accepted. New chat. Attach the accepted
SEMI sprite as IMAGE A and `sprites/stranger/ref/full_concept.jpg` as
IMAGE B.**

```
I am giving you two pictures of the same character.

IMAGE A is his current form in the game — the art style, colour grade,
linework and detail level you must match exactly.

IMAGE B is a drawing of what he becomes when he loses control completely.
There are two figures in IMAGE B: a small one on the left for scale, and the
LARGE ONE ON THE RIGHT. Draw the LARGE ONE on the right, in IMAGE A's style,
as a full-body sprite on a plain white background.

THIS IS A MONSTER NOW. In IMAGE A he is a man who chose this. Here the
choice is gone — there is nothing left in there to talk to, and it attacks
anything standing.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE A.
   The whole shape, top to bottom, nothing cropped.

2. SCALE AND SHAPE — the whole thing is about ONE AND A HALF TIMES the
   height of the man in IMAGE A, and roughly half as wide as it is tall. It
   is a tall vertical ALMOND, pointed at the top and trailing into long
   ragged points at the bottom, like IMAGE B.

3. THE WING HAS CLOSED AROUND HIM. The single wing from IMAGE A has grown
   enormous and wrapped forward into a shroud that encloses his whole body —
   black membrane with big smooth PALE VOIDS punched through it, the same
   material as IMAGE A's wing, now vast.

4. HE IS SMALL AND HIGH UP. His head and shoulders sit at the TOP CENTRE of
   the shape, no bigger than in IMAGE A. Same white-silver hair. Everything
   below his shoulders is swallowed by the structure. He should look like a
   small thing being worn by a large one.

5. HIS FACE IS EMPTY. No expression. His eyes are blank and pale with no
   pupils, or lost in shadow. ✗ Do NOT give him an angry face, a shout, or
   a snarl. He is not feeling anything. That is what is frightening.

6. THE SPINE. Down the centre of the shape, from his throat to the bottom
   point, runs a long ornate column built out of BLADES — cross guards,
   pale metal segments and sword shapes stacked end to end, like IMAGE B.
   This is the silver chest cross from IMAGE A, grown into the whole body.

7. THE COLLAR IS BROKEN. The gold crescent from IMAGE A has snapped. Its two
   halves are flung wide at the top of the structure like a pair of horns,
   still gold, no longer holding anything shut.

8. COLOUR — the grade of IMAGE A. Black and blue-black membrane, graded to a
   cold steel blue at the bottom points. The voids through the membrane are
   near-white. Pale metal down the spine, gold only at the broken collar.
   ✗ No fire, no red, no lightning, no glow effects.

9. RENDERING — clean cel shading like IMAGE A. Hard-edged shadow shapes,
   large flat areas. Detail means STRUCTURE — membrane ribs, the segments
   of the spine, the edges of the voids. NOT texture.

10. Background plain flat WHITE, completely empty. No text, no signature,
    no watermark, no grid.

CHECK: straight-on flat camera; one tall almond about 1.5x a man's height
and half as wide as tall; pale voids punched through black membrane; his
small head at the top centre with a blank face; a spine of stacked blades
down the middle; the gold collar broken into two horns; plain white
background.
```

---

# BOTH FORMS ACCEPTED — first try each

`ACCEPTED_semi.png` and `ACCEPTED_full.png`. The semi came back with the
wing's gold armature reading clearly as reforged frame parts, the crescent
open at the throat, the silver cross down his front and no third arm. The
Ascendant came back with the crescent snapped into two gold horns, the
spine of stacked blades, and voids drifting through black membrane.

Every clip below must END on its accepted sprite frame-for-frame, because
`AFTER` hands the one-shot straight to the loop and any mismatch pops.

# PROMPT 5 — SEMI TRANSFORMATION  (role: `ritualized`)

**New chat. Attach `ACCEPTED_base.png` as IMAGE A and `ACCEPTED_semi.png` as
IMAGE B.** Frame 1 must equal IMAGE A and frame 16 must equal IMAGE B.

## 5A — frames 1 to 8

```
I am giving you two sprites of the same man. IMAGE A is how he starts.
IMAGE B is what he becomes.

Draw frames 1 to 8 of a 16-frame transformation, as a single image: 2 rows
of 4, left to right, top row first.

Same art style, colour grade, linework and detail as IMAGE A. Same size and
the SAME FLOOR LINE in every frame — his feet start on that line and he
kneels DOWN from it. Plain white background, no text.

THE STORY OF THESE 8 FRAMES: the collar he wears to hold himself together
comes unlocked, he goes down on one knee, and his mechanical body blows
apart.

FRAME 1 MUST BE IDENTICAL TO IMAGE A.

=== THE MOTION TABLE ===

FR | POSE                        | COLLAR            | LIGHT                  | FRAME PIECES          | FACE
 1 | standing, exactly IMAGE A   | closed gold ring  | none                   | intact                | calm
 2 | standing, shoulders tighten | seams lit         | thin light at the seams| intact                | jaw set
 3 | half a step back, buckling  | ring CRACKS open  | spilling from collar   | intact                | eyes wide
 4 | knee giving, hand to throat | splitting apart   | collar and chest both  | first plates lift off | teeth bared
 5 | DROPS TO ONE KNEE, head low | open crescent     | pouring from every seam| plates tearing free   | hidden
 6 | kneeling, fist on the floor | open crescent     | lit from inside       | arm and shoulder plates airborne | hidden
 7 | kneeling, head thrown BACK  | open crescent     | the burst starts       | a cloud of fragments blowing outward | SCREAMING
 8 | kneeling, back arched       | open crescent     | DETONATION, white floods the frame | fragments at their widest spread | lost in the light

POSE: he is still a man and his coat is still a coat. He goes down on ONE
knee, the other foot planted. Do not move him sideways and do not change
the floor line.

COLLAR: the gold ring at his throat unlocks and opens into a crescent over
frames 3 to 5, and stays an open crescent after that.

LIGHT: cold white, from inside him, escaping through the seams of his
clothes and the opening in his chest. It grows every frame. By frame 8 it
is the brightest thing in the image by a wide margin.

FRAME PIECES: the dark metal plates of his mechanical body and the GOLD ARM
that sits over his shoulder in IMAGE A. They tear off and fly outward. By
frame 8 there should be dozens of them in the air around him.

FACE: frames 7 and 8 are the only time this character ever loses control of
his face. He is screaming. Make it ugly.
```

## 5B — frames 9 to 16

```
Now frames 9 to 16 — the second half of the same transformation. 2 rows of
4, left to right, top row first. Same style, same size, same floor line,
plain white background, no text.

THE STORY: the explosion stops in mid-air, every piece of him swings around
behind his back, and they lock together into a wing. Then he stands up.

FRAME 16 MUST BE IDENTICAL TO IMAGE B.

=== THE MOTION TABLE ===

FR | POSE                       | LIGHT              | FRAME PIECES                  | WING                        | FACE
 9 | kneeling, back arched      | blinding, at peak  | STOP DEAD, hanging in the air | none                        | lost in light
10 | kneeling, head lowering    | draining back in   | all swinging toward his back  | first bare spars             | still
11 | kneeling, hand to the floor| gathering behind him| locking together             | armature taking shape        | still
12 | beginning to rise          | behind him only    | the last pieces snap in       | armature complete, bare      | eyes opening
13 | half risen                 | steady             | gone — all of them used       | black membrane floods between the spars | calm returning
14 | nearly upright             | dimming            | —                             | unfurling, pale voids opening through it | calm
15 | standing, wing rising      | gone               | —                             | near full spread            | calm
16 | standing, exactly IMAGE B  | none               | —                             | exactly as IMAGE B          | exactly as IMAGE B

THE WING IS BUILT OUT OF THE PIECES. Its armature must visibly be the same
gold and pale metal that blew off him — plates, pins and collar sections
locked end to end. The black membrane fills in between them afterwards.
Nothing is left over and nothing new appears.

By frame 16 the gold arm is gone for good, the collar is an open crescent,
the silver cross is on his chest and the wing is at IMAGE B's exact spread.
```

# PROMPT 6 — SEMI IDLE  (role: `crowned`)

**New chat. Attach `ACCEPTED_semi.png`.** Sixteen frames, two sheets.

This is NOT his normal idle. The normal one is a man holding still and
nothing happening. This one is a man BURNING — the state costs him +7
pressure and −2 PMF every round, and the clip should look expensive.

## 6A — frames 1 to 8

```
I am giving you a sprite of a winged man. Draw an 8-frame idle animation of
this exact character, as a single image: 2 rows of 4, left to right, top
row first.

Same design, same colours, same rendering, same size, same floor line in
every frame. Plain white background, no text.

He is holding a state that is costing him. His body stays almost still, but
unlike a calm man he is not steady — there is a fine tremor in him. The big
movement belongs to the WING.

=== WHAT MUST NOT MOVE ===
his feet, legs, boots, stance, the coat below the waist, the drawn sword,
the wrapped blades on his back, his head position.

=== THE MOTION TABLE ===

FR | BODY            | WING                  | CRESCENT      | CHEST CROSS | WRAPS       | EYE
 1 | still           | lowest, folded in     | dull gold     | dim         | far left    | open
 2 | still           | lifting               | dull gold     | dim         | left        | open
 3 | fine tremor     | lifting               | first spark   | faint       | left-centre | open
 4 | tremor          | half spread           | sparking      | brightening | centre      | open
 5 | still           | spreading             | glowing       | bright      | centre-right| open
 6 | still           | near full spread      | bright        | bright      | right       | open
 7 | still           | FULL SPREAD           | PULSE — brightest | brightest | right     | narrowing
 8 | shoulders drop  | full, holding         | bright        | bright      | far right   | half closed

WING: one single slow beat across these 8 frames. It is big and heavy — the
membrane between the spars LAGS about two frames behind the armature, so
when the wing opens the membrane is still catching up.

CRESCENT is the open gold collar at his throat. It builds to a hard PULSE on
frame 7 — light running through the metal. The CHEST CROSS answers it,
brightest on the same frame.

TREMOR is small and only in his upper body and the hand holding the sword.
Not a shake. The sword tip must not move.
```

## 6B — frames 9 to 16

```
Now frames 9 to 16 of the same loop. Same rules, same floor line, plain
white, no text.

The wing comes back down and everything cools. FRAME 16 MUST MATCH FRAME 1
so the loop closes.

FR | BODY         | WING                  | CRESCENT  | CHEST CROSS | WRAPS       | EYE
 9 | still        | beginning to fold     | fading    | fading      | far right   | half closed
10 | still        | folding               | dull gold | dim         | right       | opening
11 | still        | folding               | dull gold | dim         | centre-right| open
12 | fine tremor  | half folded           | dull gold | dim         | centre      | open
13 | tremor       | folding further       | dull gold | dim         | centre-left | open
14 | still        | nearly folded          | dull gold | dim         | left        | open
15 | still        | almost home            | dull gold | dim         | left        | open
16 | still, as f1 | lowest, exactly as f1 | dull gold | dim         | far left    | open

The membrane still lags two frames behind the armature on the way down, so
it is the last thing to settle.
```

# PROMPT 7 — FULL TRANSFORMATION  (role: `cyberpsychosis`)

**New chat. Attach `ACCEPTED_semi.png` as IMAGE A and `ACCEPTED_full.png` as
IMAGE B.** Frame 1 equals IMAGE A, frame 16 equals IMAGE B.

## 7A — frames 1 to 8

```
I am giving you two sprites. IMAGE A is a winged man. IMAGE B is the thing
he turns into when the collar holding him back finally breaks.

Draw frames 1 to 8 of a 16-frame transformation: 2 rows of 4, left to
right, top row first. Same style, colour grade and linework as IMAGE A.
Plain white background, no text. Keep the floor line of IMAGE A for the
frames where he is still standing on it.

THE STORY: the gold collar snaps, he comes off the ground, and his own wing
closes around him.

FRAME 1 MUST BE IDENTICAL TO IMAGE A.

FR | POSE                           | COLLAR                      | WING                   | FACE
 1 | standing, exactly IMAGE A      | crescent, light in the gap  | folded as IMAGE A      | calm
 2 | a shudder runs through him     | crescent whitening          | tensing                | jaw set
 3 | head snaps BACK                | THE CRESCENT SNAPS in two   | flares open            | mouth open
 4 | arms flung wide                | halves tumbling outward     | full spread            | screaming
 5 | rigid, heels leaving the floor | halves arcing upward        | spasming               | screaming
 6 | feet off the ground            | halves rising past his head | sweeping FORWARD       | losing shape
 7 | floating, arms still wide      | halves nearing the top      | wrapping around him    | lost
 8 | enclosed to the waist          | halves settling as HORNS    | shroud closing over him| hidden

The two halves of the broken gold collar end up as the pair of horns at the
top of IMAGE B. Track them frame by frame so the viewer sees where they go.

He leaves the ground at frame 5 and does not touch it again.
```

## 7B — frames 9 to 16

```
Now frames 9 to 16. Same rules, plain white, no text.

THE STORY: the shroud seals, the four wrapped blades off his back are drawn
into the middle and stack into a spine, and the holes open through the
membrane.

FRAME 16 MUST BE IDENTICAL TO IMAGE B.

FR | SHAPE                             | BLADES                           | SPINE        | FACE
 9 | enclosed to the chest             | tearing free of his back         | —            | hidden
10 | only head and shoulders left out  | drawn into the centre line       | —            | head bowed
11 | the almond closes                 | stacking end to end              | lower half   | still
12 | almond settling                   | the last one locks in            | most of it   | still
13 | almond holding                    | gone, all used                   | complete     | still
14 | first pale voids open in the membrane | —                            | complete     | still
15 | voids spreading, bottom points trailing out | —                      | complete     | still
16 | exactly IMAGE B                   | —                                | exactly IMAGE B | exactly IMAGE B

THE SPINE IS MADE OF HIS BLADES. The ornate column down the middle of
IMAGE B is the four wrapped blades plus the one he was holding, unwrapped
and stacked. Nothing new appears.

His face from frame 10 is EMPTY. Not angry, not in pain. Nobody is home.
```

# PROMPT 8 — FULL IDLE  (role: `unchained`)

**New chat. Attach `ACCEPTED_full.png`.**

```
I am giving you a sprite of a large winged shape with a small man at the
top of it. Draw an 8-frame idle animation of this exact thing, as a single
image: 2 rows of 4, left to right, top row first.

Same design, colours, rendering and size in every frame. Plain white
background, no text.

THIS THING IS ENORMOUS AND IT IS BREATHING. Everything moves slowly and at
a huge scale — except the man, who does not move at all.

=== WHAT MUST NOT MOVE, IN ANY FRAME ===
  the man's head, his hair, his face, his shoulders, the two gold horns.
  Copy them exactly from frame to frame. He is dead weight inside it.

FR | SHELL             | VOIDS                       | SPINE                 | BOTTOM POINTS
 1 | narrowest         | small, round                | still                 | hanging straight
 2 | widening          | opening                     | faint shift           | beginning to drift
 3 | widening          | stretching lengthways       | segments turning      | drifting
 4 | widest            | widest, edges thinning      | turning               | swept out
 5 | widest, holding   | holding                     | turning               | swept out, curling
 6 | starting to close | closing, edges thickening   | slowing               | falling back
 7 | closing           | shrinking                   | nearly still          | settling
 8 | nearly narrowest  | small again                 | still                 | almost straight

SHELL is the whole black almond. It swells and contracts like something
breathing — about one tenth of its own width, which at this size is a lot
of movement.

VOIDS are the pale holes through the membrane. They are liquid, like holes
in oil. They stretch and close as the shell breathes, and they NEVER keep
the same outline two frames running.

SPINE is the column of blades down the middle. Its segments rotate slowly
around the centre line, like the rings of an instrument. They never leave
the line.

BOTTOM POINTS are the long ragged tails. They lag three frames behind the
shell — heavy and wet.
```

## 8B — frames 9 to 16

```
Now frames 9 to 16 of the same loop. Same rules. FRAME 16 MUST MATCH FRAME
1 so the loop closes.

FR | SHELL             | VOIDS                     | SPINE            | BOTTOM POINTS
 9 | narrowest         | smallest                  | still            | straight
10 | a sharp small flinch WIDER | snapping open    | one hard turn    | kicked outward
11 | settling back     | settling                  | still            | swinging back
12 | narrow            | small, drifting           | still            | swinging
13 | widening slightly | opening slowly            | faint turn       | drifting
14 | widening          | stretching                | turning          | drifting out
15 | narrowing again   | closing                   | slowing          | falling back
16 | narrowest, as f1  | exactly as frame 1        | still            | exactly as frame 1

FRAME 10 IS THE ONLY EVENT IN THE LOOP: the whole shape flinches, once,
hard and small — like something turning over in its sleep. The man at the
top still does not move. That is the point.
```

---

# SEMI TRANSFORMATION, BUILT

Two things in this clip were new to the pipeline.

## The key had to change

Every previous clip was keyed by distance from white, which is exact as long
as nothing in the art IS white. This one detonates. Frames 7–10 are white
light on white paper, and a white-key reads that light as background and
returns it at partial alpha — composited on black, the brightest part of
frame 8 came back grey and soft.

So the background is found by **flood fill** instead: near-white pixels
**connected to the cell border** are background, near-white pixels enclosed
by the figure are light. That alone gives hard aliased edges, so the two are
combined — the flood interior, eroded two pixels, is forced to full opacity
and keeps its raw colour, while the white-key supplies the soft boundary
everywhere else. Full-strength light, antialiased silhouette.

## Horizontal is deliberately NOT corrected

Four anchors were measured across the clip:

| anchor | drift |
|---|--:|
| dark-mass centroid | 50 px |
| dark bbox centre | 52 px |
| white-hair blob | 65 px |
| the sword | 89 px |

None is stable, and that is the finding: **none of the drift is error.** He
staggers back, shifts his weight, kneels and reaches. Correcting any of it
would cancel the performance. The cells are a regular grid and the generator
composed him inside them, so cell-aligned placement is its own staging,
kept.

**Vertically it is the opposite** — the ground must not move, and there the
drift IS error. Sheet 1's kneeling frames rest their coat hem at row 459;
sheet 2's sit 28 px higher, while both sheets' *standing* frames agree to
within 4 px. Sheet 2's kneel was simply drawn smaller. Each frame is seated
on its own floor, measured from the large dark masses only (components over
1500 px below luminance 140) so the measurement ignores both the debris,
which is small, and the glow, which is bright. At frame 8 the blast leaves
almost no dark pixels at all, which is why a stricter boot-only threshold
had to be abandoned.

```
SILHOUETTE median 90.7  max 108.3
INTERIOR   median 34.1  max 50.5
```

High, and correctly so: the metric is counting a cloud of debris, which is
the content. The under-70 guide is for loops — Justarr's transformation ran
to 103 on the same measure.

## Timing: a bomb, shaped like one

| frames | ms | |
|---|--:|---|
| 1 | 280 | a beat of nothing, so the fall has something to fall from |
| 2–4 | 220 / 160 / 130 | the collar cracks and his knee goes, accelerating |
| 5–7 | 110 / 100 / 90 | down on one knee, light climbing out of him |
| **8** | **70** | **THE DETONATION** — the shortest frame in the project. A blast you can read is not a blast. |
| **9** | **320** | **THE PEAK**, held 4.6× as long as the frame that caused it |
| 10–12 | 150 | the pieces stop, turn, swing back toward his spine |
| 13–15 | 160 / 180 / 220 | the wing locks together and he stands, decelerating |
| 16 | 600 | the new shape, holding, ready to hand to `crowned` |

Snap-then-hold again — the same shape as his idle's collar clamp, two orders
of magnitude apart. The same man, the same mechanism.

Measured at play size, mean luminance over the figure goes **106 → 184** at
the blast, a 73% jump, so it flashes at 90 px and not just full size.
Palette raised to 160 colours: the blast needs a long white-to-grey ramp and
the gold armature needs its own, and at 128 the two fight.

---

# FULL TRANSFORMATION, BUILT — and it is eight frames

Two files were supplied and they are **byte-identical** — same SHA-256, same
length, zero differing pixels. So only one sheet exists.

That turned out not to matter, because **the sheet completes the whole arc
on its own.** It opens on the semi form and frame 8 is the Ascendant:

```
1  the semi form standing, crescent intact
2  the crescent whitens, head starting back
3  THE SNAP — the crescent breaks into two horns, mouth open
4  arms flung wide, horns tumbling clear, the wing opening
5  off the ground, the wing sweeping forward
6  wrapping, the shroud coming round him
7  nearly closed, the almond taking shape
8  the ASCENDANT
```

A second sheet of "frames 9–16" would have to continue past the final
shape. So this is an 8-frame clip by design, not by compromise. `bb_atlas`
expresses per-frame durations as repeats against a fixed fps, so a clip of
any length packs without special handling.

## Anchor

The white-hair head blob is unusable here: the pale voids punched through
the wing membrane match it on both brightness and saturation, so head
tracking jumped **180 px** between frames. The ink bottom is stable to
**7 px** across all eight (435–442), because the wing's lower points come
down to roughly where his boots were. That is the anchor. Horizontal is left
cell-aligned, as on the semi transformation — the 22 px of drift is the wing
growing asymmetrically and then closing symmetrically, which is content.

The hybrid flood-fill key is reused: frames 2 and 3 put bright gold-white
light at his throat, and a plain white-key would hand it back at partial
alpha.

## Timing — it slows down, on purpose

| frame | ms | |
|---|--:|---|
| 1 | 380 | standing in it |
| 2 | 220 | the crescent whitens |
| **3** | **110** | **THE SNAP** — fastest frame in the clip |
| 4 | 160 | arms fling wide |
| 5–7 | 240 / 260 / 300 | the shroud closes, **decelerating** |
| 8 | 800 | the Ascendant, holding |

A transformation that accelerated into its finish would read as *him doing
it*. This one is being done to him, so after the snap it gets slower and
heavier the closer it comes to shut — inevitable rather than quick. That is
the opposite shape to his semi transformation, which detonates and rebuilds.

```
SILHOUETTE median 85.5  max 107.2   INTERIOR median 38.6
```

High, as with every transformation here: the wing goes from folded to
enclosing the whole figure.

---

# SEMI IDLE, BUILT  (role: `crowned`)

**The cleanest sheets in the project, and the motion table verified itself.**

```
foot line      491-492   = 1 px
boot-band x    171-177   = 6 px
figure height  482-492   = 10 px  (2.0%)
figure WIDTH   229-317   = 88 px  (34%)   <- the wing, which is the animation
gold pixels    11 -> 89                   <- the crescent, peaking on frame 7
```

That last row is the check. The prompt asked for the collar to build to a
hard PULSE on frame 7; the gold area peaks on frame 7 at 89 px against a
resting 11–30. The wing opens across 1–7 and folds back across 8–16, exactly
as written. Nothing had to be inferred from looking at it.

Registration corrected one pixel vertically and six horizontally. Nothing
normalised, nothing amplified — the 2% height variation is the tremor the
prompt asked for and is left alone.

## Timing

210 ms base, quicker than his normal idle's 220, because `semiRitualized` is
an active state in a way standing still is not. But frame 7 holds **320 ms**
and frame 8 **260**, so the one moment the collar flares is also the one
moment the clip stops. Same snap-and-hold grammar as his other clips, scaled
down to an idle.

```
SILHOUETTE median 32.4  max 47.0  CoV 0.27
INTERIOR   median 24.9
  sheet join 8->9 45.5      loop join 16->1 31.6
edge density @90px 15.49
```

Median mid-band, max well under the 70 ceiling, and **the loop join at 31.6
is below the clip's own median** — the tightest closure of any loop here.

## He is now four clips of five

| role | clip | |
|---|---|---|
| `idle` | normal, brace locked | ✅ |
| `ritualized` | semi transformation | ✅ |
| `crowned` | semi idle | ✅ |
| `cyberpsychosis` | full transformation | ✅ |
| `unchained` | Ascendant idle | ⬜ prompt 8 |

Packing waits for the fifth, so the atlas cell is sized once and the height
measured once rather than four times.

---

# ASCENDANT IDLE, BUILT — and all five keyed in

**The instruction that mattered held.** The prompt's whole weight was on a
negative: the shell breathes, and the man at the top does not move in any
frame, including through the flinch. Measured on the white-hair blob:

```
head blob x   181.5-184.9  = 3.5 px
head blob y    77.9- 79.1  = 1.2 px
```

Across sixteen frames, on a 530 px figure. Cropping all sixteen heads side
by side shows one face, one set of closed eyes, one fall of hair, sixteen
times. Anchoring was done **on the head** rather than the ink box precisely
to guarantee this — the horn tips are the topmost ink and they shift a few
pixels, so seating on the ink top would have passed that jitter to the one
thing that must not move.

```
shell WIDTH   201-362  = 80% swing   <- the breath
shell height  525-536  = 2.0%        <- it breathes sideways, like a lung
SILHOUETTE median 53.9  max 123.1
  sheet join 8->9 22.9      loop join 16->1 17.7
```

The width swing is far past the "about one tenth of its own width" asked
for, and it is better for it: at this scale a tenth would be invisible, and
80% reads as something enormous drawing breath. Silhouette median and max
are both out of the usual band as a direct result, and that is the metric
measuring content — **the loop joins, which are what actually matter for a
loop, are 22.9 and 17.7, the lowest in the project.**

4030 ms, the longest clip here. Frame 10 — the flinch — runs **90 ms against
a 260 ms median**. It moves like a continent and then, once, it twitches.

## Packed

cell 160×198, 9×8 grid, 72 unique cells, atlas 0.75 MB (0.99 MB as base64).
Tracker 39.48 MB. **21 cast entries, 98 clips.** All 92 script blocks pass
`node --check`; all five clips audit at 0.021–0.026 by image content.

`unit` 102.5 → **79.3**, putting his idle at **194.7**, level with Neven, the
same figure he was keyed at before the other four clips joined him.

## OPEN: the Ascendant does not tower, and it should

```
ACCEPTED_semi   drawn 698 x 1424
ACCEPTED_full   drawn 577 x 1428
```

The two pieces of art are **the same height**. The supplied scale sheet put
the Ascendant at **1.48×** his standing height, but the generator read "one
and a half times the height of the man in IMAGE A" as *fill the frame*
rather than *be bigger than him*. Packed, the forms come out:

| clip | drawn |
|---|--:|
| idle / crowned | 194.7 |
| ritualized | 182.8 |
| cyberpsychosis | 175.4 |
| **unchained** | **211.7** |

So the Ascendant is 1.09× his standing height instead of 1.48×, which lands
it beside Angi at 215.5 rather than above everything.

Three ways out, none free:

1. **Accept it.** It is still the tallest of his forms. Costs nothing.
2. **Scale `unchained` up ~1.36× at pack time.** `bb_atlas` takes a per-clip
   `scale`. But the transformation into it would then end at the wrong size
   and pop at the `cyberpsychosis → unchained` handoff, and his cell is
   already the widest in the cast at 160 px — widening it to ~218 risks
   `commonFigure()`'s minimum shrinking *everyone*.
3. **Regenerate the Ascendant art larger relative to him.** Cleanest result,
   costs a generation, and the transformation sheet would need redoing too
   so its last frame still matches.
