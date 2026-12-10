# "Z" — the Engineer's Shadow

Already canon, and more deeply than the brief suggested.

```
BLESSED_DIRECTIVE_TEAM = [
 {slot:"\"Z\"", match:"Z",
  epithet:"the Engineer's Shadow — challenged Yaviel, built her own Pyrelite leg"},
 {slot:"Zalir",  ...}, {slot:"Felana", ...}, ...
]
```

> *"She wound a live Pyrelite core by hand **and walks on it**, so there is
> very little on anybody else's body she considers difficult. Real repair to
> an ally…"*

> *"She wound a live Pyrelite core by hand. Nobody else's hardware frightens
> her."*

And the stage where Kevanna retires her:

> `{ t: "breakGraft", to: Zq, match: "Pyrelite Leg",`
> `  label: "Kevanna takes “Z”'s Pyrelite core out through the knee in one motion" }`
> `{ t: "remove", to: Zq, label: "“Z” is on the floor, alive, out of the arc" }`

So four things are fixed before any art is made:

1. **Her Pyrelite is a LEG**, not a hand or a weapon. Pyrelite elsewhere in
   the file runs hot and vents — `activateVentPyreliteArm`, `dtypeSelf:"burn"`
   — so it is a thing that burns its own carrier.
2. **The core sits AT THE KNEE.** That is where it comes out of her.
3. **She built it herself, and she walks on it.** She is not a victim of her
   hardware; she is the person other people bring their hardware to.
4. **She is a repairer**, and she leads a named team of four.

She is also, per the brief, **tall for a kid** — so she wants to sit just
above Vergil at 151.0, the current tallest child, without reaching Justarr's
teen 158.4. Final number set at pack time from the measured body with
`bb_drawn.py`.

## What the concept art gives

Orange-copper hair in a high spiky ponytail, a dark face mask with a heavy
silver ZIPPER across it, big steel knuckled gauntlets, a tan-orange work
coat over black, striped wraps, heavy boots, a welding torch in hand. All of
it reads engineer rather than fighter, which is correct and must survive.

---

# The cast reference was rebuilt first

The old `CAST_STYLE_REFERENCE.png` was composited from the **packed
atlases**, whose cells are about 198 px tall — already downscaled five to
seven times from the art they came from. As a style anchor that is
self-defeating: it hands a generator a blurred copy of the thing it is being
asked to match, and linework and cel edges are the first things to go.

`tools/build_cast_reference.py` rebuilds it from the **original accepted
base PNGs**, which are ~1400 px of drawn figure each. Figures are set at
their measured drawn heights from `CAST_PROPORTIONS.md`, so the line-up
teaches relative scale as well as style, and the common scale is the largest
that **upscales nobody** — bound by Angi, the tallest character against the
smallest source.

```
px per drawn unit 4.83
Justarr 1427->764   John 1525->868   Mr. Stranger 1409->940   Angi 1488->1040
```

1632×1132, against the old 1222×636.

---

# TAKE 1 — what the prompt got wrong

**Orientation, answered with the file rather than a guess.** There is no
sprite flipping anywhere in the feed — the only `scaleX(-1)` is a CSS corner
decoration and every "facing" hit is prose. And the cast is staged dead-on:
ink centroid against bbox centre is −0.3 px for Maverick, −0.7 for Neven,
+0.2 for John, +2.1 and +2.6 for the Namesins and Justarr. **Straight at the
viewer is the house standard**, so the take's slight three-quarter turn is
the deviation, not the fix.

**The gear was described from memory of the concept, not from the concept.**
Zooming it shows:

| | what is actually there |
|---|---|
| mask | dark gaiter over nose, mouth AND neck; chunky zipper across the mouth; a LONG RECTANGULAR pull-tab hanging down with a loop at its end; **a row of small spikes down one side edge**, cheek to collar |
| gloves | **sharp spikes standing up off the knuckles**; a cuff of 4–5 OVERLAPPING PLATES flaring away from the wrist, with a single silver rivet |
| torso | a glossy olive-green corset top with grommets and lacing, suspender straps — not a camo tank |
| arms | one arm in the spiked plated glove, the other in pale bandage wrapping with metal fingertip caps |

The first prompt said "steel gauntlets with ridged knuckles" and "striped
wrapping on one limb", which is a memory of a glance. Named structure beats
remembered impression every time, and this is the same failure as Mr.
Stranger's mask reference.

**The toolbox read as a plate stuck on her thigh.** A jumble of handles
sticking out of a flat panel is not what an engineer who built her own leg
would make. It needs to look *engineered*: a recessed compartment with a
real hinge and latch, cracked open, tools in a fitted rack.

**The legs.** The Pyrelite leg needs actual mechanical structure — socket,
knee hinge, shin struts, ankle, foot — rather than a vague greeble. And her
ordinary leg is bare: it wants **hanging chains and exhaust stubs**, which
also solves something the canon implies. Pyrelite vents (`dtypeSelf:"burn"`,
`activateVentPyreliteArm`), so the heat has to go somewhere — she plumbed it
ACROSS to the other leg and out. That is exactly the kind of thing the
person who wound a live core by hand would do.

---

# PROMPT v3 — "Z", base sprite

**New chat. Attach `sprites/z/ref/z_concept.png` as IMAGE A and the rebuilt
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

```
Draw a full-body game sprite of the orange-haired girl in IMAGE A, on a
plain white background.

IMAGE B shows four characters from the game she belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail.

IMAGE A is busy concept art with TWO views of her. The small seated figure
in it shows her gear most clearly — use that for the details below. Ignore
the machine and the background.

SHE IS A TEENAGE ENGINEER who built her own leg and is the person everyone
brings broken hardware to. Capable, unbothered, slightly impatient.

1. STAGING — STRAIGHT AT THE VIEWER, eye level, flat camera, exactly like
   every figure in IMAGE B. BOTH SHOULDERS SQUARE TO THE FRONT.
   ✗ Do NOT turn her body to a three-quarter angle. ✗ Do not angle her to
   one side. Full body, head to feet, nothing cropped.
   She is CHILD-SIZED — smaller and lankier than anyone in IMAGE B, with a
   slightly large head for her body.

2. WEIGHT — everything on her is heavy and must look it:
     - weight carried ON THE STEEL LEG, hip pushed out over it, the flesh
       leg relaxed and slightly bent. She trusts it completely.
     - the gloves are heavy: her arms hang slightly forward, shoulders
       pulled down under them
     - her coat is thick canvas, hanging in straight folds, dragged visibly
       LOWER on the side her tools are on
     - the ponytail falls and swings BACK behind her shoulder, never floats
     - every strap and pouch sags under its load
   ✗ Nothing floats or flares for drama.

3. THE MOUTHPIECE — copy this exactly from IMAGE A:
     - a dark gaiter covering her nose, mouth AND neck, pulled up high so
       it sits right under her eyes. She never takes it off.
     - a heavy ZIPPER straight across the mouth, chunky square silver teeth,
       closed
     - a LONG RECTANGULAR METAL PULL-TAB hanging down from it, with a small
       loop at its bottom end — long and flat, like a dog tag, NOT a ring
     - A ROW OF SHORT SHARP SPIKES down ONE SIDE EDGE of the mask, running
       from her cheek to her collar
   Above it her eyes are heavy-lidded, sharp and bored, looking straight
   out. A smear of grease on one cheekbone.

4. THE GLOVES — copy this exactly from IMAGE A:
     - dark grey-black gloves
     - SHARP TRIANGULAR SPIKES standing up off the KNUCKLES, three or four
       per hand
     - at each wrist a CUFF BUILT OF 4-5 OVERLAPPING PLATES that flare
       outward away from the arm, stacked like a fan, with a single silver
       RIVET on the largest plate
   ✗ Not smooth gauntlets. ✗ Not ridged tubes.

5. KEEP FROM IMAGE A: long orange-copper hair in a HIGH SPIKY PONYTAIL with
   thick separated strands; a glossy olive-green corset top with metal
   grommets and lacing; suspender straps over it; an open burnt-orange
   canvas work coat; pale bandage wrapping on the forearm that has no
   glove; a heavy laced boot on her ordinary foot.

6. THE PYRELITE LEG — the thing she is known for. ONE leg, replaced from
   mid-thigh down, built BY HER. Give it real mechanical structure:
     - a SOCKET CUP at the thigh where metal meets flesh, strapped on with
       two buckled bands
     - a visible KNEE HINGE — a proper pivot joint with a round housing on
       its outer face
     - inside that housing, the live PYRELITE CORE: a molten orange-white
       light behind a slotted grille. THE BRIGHTEST THING IN THE SPRITE.
     - a SHIN built from two parallel steel struts with cabling and hydraulic
       lines running between them, not a solid tube
     - narrow VENT SLOTS down the outer strut, glowing orange from inside,
       with a little heat shimmer
     - an ANKLE HINGE, then a heavy plated mechanical FOOT with a thick
       treaded sole, same height as her boot
     - it is HAND-MADE: mismatched metals, salvaged plates, one bolt that
       does not match the others, a weld line that is strong but ugly,
       scrapes along the shin where it has been knocked
   ✗ Not two mechanical legs. ✗ Not sleek or factory-made.

7. THE TOOL COMPARTMENT — in the OUTER THIGH of the steel leg, and it must
   look ENGINEERED, not stuck on:
     - a RECESSED panel set flush into the thigh plate, with a visible
       PIANO HINGE down one edge and a sprung LATCH on the other
     - the lid cracked open a hand's width, showing a FITTED RACK inside
       with two or three tool handles seated in shaped slots — a
       screwdriver, a small spanner, spare drill bits
     - the lid's edge worn bright from being opened a thousand times
   ✗ Not a flat plate bolted on the outside. ✗ Not a loose jumble of tools
   sticking out at angles.

8. HER ORDINARY LEG — it is not bare:
     - a thigh harness of buckled straps, with two or three lengths of
       CHAIN hanging from it down past the knee, swinging slightly
     - a pair of short EXHAUST STUBS running down the outside of that
       thigh, dull scorched metal, venting the Pyrelite's heat away from
       her body — she plumbed the heat across to the other side
     - a striped black-and-white stocking below the knee into the boot

9. THE HAND DRILL — a chunky, scuffed, well used hand drill hanging loosely
   in her free hand, down at her side, bit pointing at the floor, heavy
   enough to pull that arm straight. A welding torch clipped at her belt,
   unlit. A greasy rag through the belt.

10. COLOUR — the cast grade from IMAGE B: grimy, worn, desaturated. Coat a
    DULL burnt orange. Everything else dark grey and black. The ONLY vivid
    colour is the molten orange-white of the core and its vents. Her hair is
    a duller copper than IMAGE A.

11. RENDERING — clean cel shading like IMAGE B, hard-edged shadow shapes,
    light from upper left, PLUS a warm light thrown UPWARD onto her thigh,
    coat hem and the underside of her jaw from the core at her knee. Detail
    means STRUCTURE: zipper teeth, knuckle spikes, the plates of the cuff,
    the struts of the shin, the hinge of the compartment. NOT texture — no
    speckle, no grain, no soot smeared over everything.

12. Line weight varies: heavy on the outer silhouette, finer inside.
    Background plain flat WHITE, empty. No text, no signature, no watermark.

CHECK: facing STRAIGHT AT THE VIEWER with both shoulders square; child-sized
and lanky; weight on the steel leg with the hip out; gaiter up under her
eyes with a zipper, a LONG rectangular pull-tab, and SPIKES down one side;
gloves with SPIKED KNUCKLES and FLARED STACKED-PLATE CUFFS; olive corset top
with grommets; ONE mechanical leg with socket, knee hinge, glowing core,
twin-strut shin, ankle hinge and plated foot; a RECESSED hinged tool
compartment in that thigh, cracked open on a fitted rack; CHAINS and EXHAUST
STUBS on the other thigh; hand drill hanging in her free hand; plain white
background.
```
