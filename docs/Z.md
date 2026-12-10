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

# TAKE 2 — I kept describing the art instead of reading it

Three rounds of my descriptions drifting from the source. The fix is to stop
describing and start attaching: `ref/z_detail_sheet.png` crops the five
things that keep coming back wrong, tight, at 520 px each, and goes in as a
third image. **A reference is a constraint; text is a request.**

What the concept actually shows, against what I wrote:

| | I said | it is |
|---|---|---|
| mask spike | "a row of short triangular spikes down one side" | **a single large silver CORKSCREW AUGER**, a helical ribbon wound on a shaft, projecting from the side of the mask and tapering to a needle point |
| the leg | "dark steel, twin-strut shin" | **glossy BRIGHT YELLOW-GOLD**, smooth rounded plated segments, grading to **ORANGE-RED** near the foot over a honeycomb mesh |
| the vent | "narrow slots glowing orange" | **a round port venting orange-brown SMOKE**, plus a chrome **exhaust pipe** on ribbed flexible conduit |
| chains | "on the other thigh" | **draped over the YELLOW leg itself** |
| the jacket | "open work coat" | worn **OFF BOTH SHOULDERS**, hanging low, shoulders bare, with an **oversized chunky silver zipper** as trim along its edges |
| the drill | "chunky hand drill" | came back a grey box — it needs to read as an actual power drill: pistol grip, motor housing, chuck, spiral bit |

---

# PROMPT v4 — "Z", base sprite

**New chat. Attach THREE images: `sprites/z/ref/z_concept.png` as IMAGE A,
the rebuilt `sprites/CAST_STYLE_REFERENCE.png` as IMAGE B, and
`sprites/z/ref/z_detail_sheet.png` as IMAGE C.**

```
I am giving you three images.

IMAGE A is concept art of a girl. It is her full design.
IMAGE B is the game she belongs to — match its STAGING, COLOUR GRADE,
LINEWORK and level of detail.
IMAGE C is a set of CLOSE-UP CROPS from IMAGE A, labelled. These five
details keep being drawn wrong. COPY THEM FROM IMAGE C EXACTLY.

Draw her as a full-body game sprite on a plain white background.

She is a teenage ENGINEER who built her own leg. Capable, unbothered,
slightly impatient.

1. STAGING — STRAIGHT AT THE VIEWER, eye level, flat camera, BOTH SHOULDERS
   SQUARE TO THE FRONT, like every figure in IMAGE B. Full body, head to
   feet, nothing cropped. ✗ No three-quarter turn. ✗ No angling to one side.
   She is CHILD-SIZED — smaller and lankier than anyone in IMAGE B.

2. THE MASK SPIKES — see IMAGE C, top left. TWO LARGE SILVER CORKSCREWS,
   ONE ON EACH SIDE of her mask, a matched symmetrical pair. Each is a
   helical ribbon of metal wound around a shaft, like a giant auger or
   drill flight, tapering to a sharp needle point, angled forward and
   slightly down past her jaw, each about as long as her forearm. The one
   on her left side sits partly behind the strands of hair falling there.
   ✗ NOT a row of small triangular studs. ✗ NOT straight spikes. ✗ NOT just
   one — there are TWO, and they are SPIRALS, and they are the first thing
   you notice about her face.

3. THE MASK ITSELF — a black gaiter over nose, mouth AND neck, pulled right
   up under her eyes. A chunky silver ZIPPER straight across the mouth,
   closed. Hanging from it, a LONG FLAT RECTANGULAR pull-tab with a small
   figure-eight loop at its end. Her eyes above are heavy-lidded, bored,
   looking straight out.

4. THE LEG — see IMAGE C, middle left and middle right. This is the thing
   she is known for and it is NOT dark steel:
     - it is GLOSSY BRIGHT YELLOW-GOLD, like painted industrial machinery,
       built of SMOOTH ROUNDED PLATED SEGMENTS, not a frame of struts
     - toward the ankle and foot the yellow GRADES INTO DEEP ORANGE-RED,
       as if the metal gets hotter the further down it goes, and in that
       red section a HONEYCOMB / SCALE MESH shows through
     - at the top of the thigh, a ROUND VENT PORT with a white-hot centre,
       with ORANGE-BROWN SMOKE actually puffing out of it in rounded
       cartoon billows
     - a BUCKLED STRAP around the thigh
     - LOOPS OF SILVER CHAIN draped over the leg itself, hanging and
       swinging
     - a CHROME EXHAUST PIPE, like a motorcycle muffler, joined to the leg
       by a RIBBED FLEXIBLE CONDUIT
   ✗ Not grey. ✗ Not a strut cage. ✗ Not sleek sci-fi. It is heavy, glossy,
   painted, hand-built machinery.

5. HER OTHER LEG — a BLACK AND WHITE HORIZONTALLY STRIPED stocking, and a
   heavy black boot with SILVER SPIKES across the toe and thick laces.

6. THE JACKET — see IMAGE C, bottom. A burnt-orange canvas jacket worn
   OFF BOTH SHOULDERS, pushed right down so her SHOULDERS AND UPPER ARMS
   ARE BARE, the body of it hanging low and heavy behind and around her
   elbows. Along its edges runs an OVERSIZED CHUNKY SILVER ZIPPER as trim,
   with teeth big enough to count.
   ✗ Not worn properly on the shoulders. ✗ Not a closed coat.

7. THE GLOVES — see IMAGE C, top right. Black gloves with SHARP TRIANGULAR
   SPIKES standing up off the KNUCKLES, and at each wrist a CUFF OF FOUR OR
   FIVE OVERLAPPING PLATES flaring outward like a fan, with one silver
   rivet. Her other forearm is wrapped in pale BANDAGE with small metal
   caps on the fingertips.

8. THE DRILL — it must look like a REAL POWER DRILL: a pistol GRIP in her
   fist, a chunky MOTOR HOUSING above it, a metal CHUCK at the front, and a
   long SPIRAL TWIST BIT pointing down at the floor. Scuffed and well used,
   heavy enough to pull that arm straight.
   ✗ Not a grey box. ✗ Not a sci-fi gadget. A drill.

9. ALSO KEEP: long orange-copper hair in a HIGH SPIKY PONYTAIL with thick
   separated strands; a glossy olive-green corset top with metal grommets
   and lacing; suspender straps over it.

10. WEIGHT — she carries her weight ON THE YELLOW LEG, hip pushed out over
    it, the striped leg relaxed. The jacket hangs heavy and low. The
    ponytail falls and swings BACK, never floats. Chains hang straight
    down. Every strap sags.

11. COLOUR — the cast grade from IMAGE B: grimy and worn. The YELLOW LEG
    and its orange-red foot are the brightest, most saturated thing in the
    image by a wide margin. The jacket is a duller burnt orange. Everything
    else is black, dark grey and olive.

12. RENDERING — clean cel shading like IMAGE B, hard-edged shadow shapes,
    light from upper left, plus a warm bounce thrown up from the leg onto
    her coat and jaw. Detail means STRUCTURE: the flights of the corkscrew,
    the zipper teeth, the knuckle spikes, the plates of the leg, the links
    of the chain, the twist of the drill bit. NOT texture — no speckle, no
    grain, no soot.

13. Line weight varies: heavy on the outer silhouette, finer inside.
    Background plain flat WHITE, empty. No text, no signature, no watermark.

CHECK against IMAGE C: TWO big SILVER CORKSCREWS, one off each side of her
mask;
GLOSSY YELLOW leg grading to ORANGE-RED at the foot with chains over it,
a smoking round vent and a chrome exhaust pipe; jacket OFF BOTH SHOULDERS
with giant zip trim and bare shoulders; gloves with spiked knuckles and
flared plate cuffs; a REAL DRILL with grip, chuck and twist bit; striped
stocking and spike-toed boot on the other leg; facing STRAIGHT AT THE
VIEWER; plain white background.
```


---

# TAKE 3 — one corkscrew, not two

Everything else landed: the yellow leg with its smoke vent, chain, chrome
exhaust and orange-red honeycomb foot; the jacket off both shoulders with
giant zip trim; spiked knuckles and flared plate cuffs; a real drill with
grip, chuck and twist bit; striped stocking and spike-toed boot; dead-on
staging.

**There are TWO corkscrews, one on each side of the mask** — the right-hand
one is partly hidden behind her hair in the concept, which is why it was
described as a single spike. Rule 2 above is corrected.

Because the rest of the take is right, this is a **repaint, not a
regeneration** — the record's own lesson. Repaint instruction, same chat:

```
Keep this image exactly as it is. Change one thing only.

She has a silver corkscrew auger projecting from the LEFT side of her mask
(our left). There should be a MATCHING SECOND ONE on the RIGHT side of her
mask, mirrored.

Add it: the same helical ribbon of metal wound around a shaft, the same
length and thickness, tapering to the same sharp needle point, angled
forward and slightly down past her jaw on that side — a symmetrical pair.
It sits partly behind the strands of hair falling on that side, so the hair
crosses in front of part of it.

Do not change her pose, her face, her eyes, the mask, the zipper, the
pull-tab, the jacket, the gloves, the drill, either leg, the chains, the
exhaust, the colours or the background. ONLY add the second corkscrew.
```
