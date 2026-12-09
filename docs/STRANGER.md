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

## Two things the file says that are NOT in this sprite

**1. Three arms.** The literal string "three arms" appears **8 times**, every
one attached to him:

```
"Mr. Stranger has three arms. Fifth Storm?"
THE GRIP — three arms, four wrapped blades: which hand is empty.
"He has three arms and you have two, and he is reaching in with all of them."
"Mr. Stranger walks into it with three arms."
label: "Many Blades: Clean Cut. Mr. Stranger, three arms, takes the blade off it"
st: "Haven. The first storm he carried with three arms."
```

Author's ruling: **two arms**, the two that came with the Mechanical Frame.
The sprite is built to that. Flagged here because **THE GRIP is a mechanic
built on the count** — three arms, five blades, *which hand is empty* — so
if the file is corrected to two, that puzzle needs a new answer.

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
   drawn sword held point-down at his side in his right hand, as in IMAGE A.
   Calm and contained. He is dangerous but he is NOT threatening anyone
   right now — this is a man you can still walk up to and talk to.

3. KEEP EXACTLY FROM IMAGE A:
     - the long black layered coat, open down the front, belted at the waist
     - FOUR cloth-wrapped blades slung across his back, hilts up over his
       left shoulder, pale grey wrappings trailing loose
     - ONE drawn sword in his right hand — long, thin, ornate cross guard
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

5. ADD — THE COAT PARTS AT THE CHEST. Open the coat and shirt over his
   sternum to show what he actually is underneath: a dark metal RIBCAGE of
   machined bars, and seated vertically in the middle of it, where a heart
   would be, THE HILT AND UPPER THIRD OF A SWORD — mounted into the frame,
   pointing up toward the brace. This is his real body. The man around it is
   the machine.
   Keep the opening narrow — a parted seam from collarbone to lower ribs,
   not a bare chest.

6. ADD — HIS HANDS ARE THE FRAME'S. Where each sleeve ends, the hand is
   dark machined metal with segmented fingers and a visible wrist joint.
   Both arms are the same. ✗ Do NOT give him a third arm. ✗ Do NOT make his
   face or head mechanical — his head and face are human.

7. COLOUR — the cast grade from IMAGE B. His coat is near-black but NOT a
   flat shape: cool grey-blue light on the shoulders and the upper folds,
   deep shadow in the lower half, the folds clearly readable. The blade
   wrappings are dirty off-white. The sword is cold steel. The gold brace is
   the single warm accent in the whole figure. His skin is pale.

8. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left. Detail means STRUCTURE: coat folds,
   the bars of the ribcage, the plates of the brace, the wrapping on the
   blades. It does NOT mean texture — no speckle, no grain, no mottling.

9. Line weight varies: heavy on the outer silhouette, finer inside.

10. Background plain flat WHITE, completely empty. No signature, no text,
    no logo, no watermark, no grid.

CHECK: straight-on flat camera; two arms only; gold cervical brace at the
throat; sword hilt seated in a metal ribcage through the parted coat; four
wrapped blades on his back and one drawn; the coat reads as folds not as a
black blob; plain white background.
```

---
