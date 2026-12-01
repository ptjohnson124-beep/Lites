# Cole Fairwind Vellusan — rebuild from square one

Starting over from the base sprite up. The sprite we had been animating showed
one prosthetic arm and one ordinary arm, which is about a fifth of him.

## What the tracker actually says he is

From his unit record in `BLACKBOX_MERC_OS`:

- **He lost his hands.** DIRECTIVE AND ACTION was earned for a line written
  across the Tomb of Ishmael "holding the stylus in his gums and his mouth,
  because there was nothing else left to hold it with". `tongueRing` is the
  Faith Resonance ring, "which no longer has to sit on a finger".
- **Five grafts**, flagged in code as body parts rather than gear, with the
  comment anticipating "no matter how many arms he ends up with":

  | graft | lite | note |
  |---|---|---|
  | THE DREAMER // GRASP | — | Dustwalker arm, oversized, "the only one of the three he chose" |
  | PYRELITE BURNING ARM | Pyrelite | "where the other one used to be. Vent it or it keeps climbing" |
  | KEVANNA'S LATTICE | Hungerlite | "His sister's lattice, in his right arm. She did the work herself." |
  | LEFT HAND REPULSER | — | "Vera's shoulder actuator, repurposed into his palm. Fires a force cone." |
  | SPINE OSSIA FLOOD | — | lumbar reservoir, a charge count rather than a health bar |

- **Halos.** READ THE STORY: "The halos sit around his nails and over his right
  eye for exactly this." PRAY — FAITH RESONANCE "forces the halo to actually
  manifest".
- **Kevanna is his sister**, and the arm she built is his RIGHT arm — which is
  exactly where the teal arm sits on the old sprite.
- He carries AXE OMEGA, LAST WORD (the revolver), PIERCE STUDY V.12 (a rapier),
  TRUE STORY (twin pistols) and EYE SCANNER, a floating eye drone.

## The contradiction, and how it is settled

His kit says PYRELITE with self-burn and "a jet of burning metal-heat". That is
fire. The sprite's arm burned teal, and every prompt so far banned warm colours
outright, which fought the record.

Settled by splitting it, since he has more than one arm:

- **RIGHT side is teal.** Kevanna's Hungerlite lattice arm, and the lined leg.
  Her work, careful and well made.
- **LEFT side is orange.** The Pyrelite burning arm, where the other one used
  to be, with the vent hardware and the repulser disc in the palm.
- **Halos are pale gold.** Ishmael's blessing, kept small so it never competes
  with the orange.

Orange is therefore no longer banned, but it is now **confined to one named
arm**, which makes it checkable: hue can be measured per side of the sprite.

## Decisions taken

- Three visible arms: Kevanna's lattice, the Pyrelite arm, and the GRASP.
- Halos at the nails and over the right eye: yes.
- Prosthetic leg: kept, teal-lined, on the right to match Kevanna's side.
- Tongue ring: not drawn on the base sprite.
- EYE SCANNER drone: not drawn on the base sprite.

## Order of work

1. Base sprite. ← current step
2. Idle, once the base is approved.
3. The six clips: attack, hit, block, taunt, spec, soul.

Nothing downstream is written until the base exists, because every clip prompt
anchors to it as the single source of truth.

---

## Revision 2 — corrections from reference

- **Kevanna's Lattice is RED, not teal.** Backed by the record: Hungerlite is
  `{s:["consumes"], w:["—"]}`, the hunger lite, and Kevanna is the character
  with *Bite — feed/heal*. Red is hunger. Pyrelite's status is literally
  *Scripture Burn — ignites*, so the two arms were never the same thing.
- Red and orange are adjacent hues, so they are separated by ROLE instead:
  Kevanna's arm is **matte lacquered red that does not glow at all**, a red
  object; the Pyrelite arm is the only **emissive** element on him. One arm is
  painted, the other is on fire.
- **The eyes glow violet.** The standout feature. Violet ties them to the Lab
  of Horrors screens and Axe Omega's spike, which suits READ THE STORY.
- **Teal retreats to his hair only.** The leg goes red to match Kevanna's arm,
  since she built both.
- **The repulser is in the RIGHT palm.** Note that the graft is named LEFT HAND
  REPULSER in the record; following the correction over the name.
- **The spine is prosthetic** and shows as exposed vertebrae above the collar.
- **The Lab of Horrors docks to a wrist port**, per the death log: *"Lab of
  Horrors auto-docks to the wrist port — Mira's voice plays 'LIVE.' softly,
  three times"*. So his right wrist carries a docking port with contact pins.
- **Axe Omega** holstered on the hip.
- Design language: hard-surface sci-fi engineering, drawn in the cast's
  existing flat cel style. The rendering does not change; the hardware does.

### Final colour registers

| register | where | emissive? |
|---|---|---|
| matte red | right arm, right leg | no — paint, not light |
| orange | left arm only | yes — the only fire on him |
| violet | eyes, spine lights, axe spike, book seam | yes |
| pale gold | fingertip halos, right-eye halo | yes, small |
| teal | hair only | no |

---

## STEP 1 — THE BASE SPRITE PROMPT

Attach FOUR images, in this order:

1. `sprites/cole/cole_base.png` — his existing sprite. STYLE, FACE, HAIR and
   CLOTHING reference only. Its arms are what we are replacing, so the prompt
   tells the generator to ignore them.
2. The red and black mechanical arm reference — construction of Kevanna's
   Lattice.
3. The folding book with brass edges and glowing screens — the Lab of Horrors.
4. The black faceted war-axe — Axe Omega.

```text
Draw a single full-body character sprite of a boy called Cole: one standing
front-facing pose on a fully transparent background. This is a character
reference of one figure, not an animation and not a scene.

=== THE ATTACHED IMAGES, AND WHAT EACH ONE IS FOR ===
Read this before anything else. Each attachment has a DIFFERENT job and you
must not confuse them.

ATTACHED IMAGE 1 — Cole's existing sprite. This is a STYLE AND FACE reference
ONLY. Copy from it: the art style, the line weight, the flat cel shading, the
child body proportions, his face, his eye shape, his teal hair and ponytail,
his skin tone, his black tactical clothing and all its square white-edged
buckles.
DO NOT COPY HIS ARMS FROM IT. The arms in that image are being REPLACED
entirely and are wrong. Ignore them completely. Also ignore the revolver he is
holding, the teal flame on his arm, and the colour of his leg. His eyes in that
image do not glow; in this new drawing they must.

ATTACHED IMAGE 2 — a red and black mechanical arm. This is the CONSTRUCTION
reference for his right arm, "Kevanna's Lattice": the layered red lacquered
plates, the black carbon frame beneath them, the bronze accents, the slim
articulated black fingers. Copy its build and its colour, but redraw it in the
flat cel sprite style of IMAGE 1, scaled to a child's arm, and make it scuffed
and worn rather than showroom clean.

ATTACHED IMAGE 3 — a dark folding book device with brass edges and glowing
screens. This is "THE LAB OF HORRORS". In this drawing it is CLOSED and slung
at his belt.

ATTACHED IMAGE 4 — a black faceted war-axe. This is "AXE OMEGA". In this
drawing it is holstered on his hip.

The written description below overrides all four images wherever they disagree.

=== RENDERING STYLE — DO NOT DEVIATE ===
Match ATTACHED IMAGE 1 exactly. Clean anime chibi-style sprite art: crisp vector-weight ink outlines, FLAT CEL
SHADING with one soft shadow tone per colour, bright saturated accents, crisp
white-grey rim highlights along hard edges. A polished modern mobile-game
character sprite.

IMPORTANT: the RENDERING stays simple, flat and graphic. It is the HARDWARE
DESIGN that is advanced: hard-surface sci-fi engineering, drawn in a clean
flat cel style. Do not render it realistically, do not paint it, do not add
gradients or glossy reflections.

BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
airbrushed rendering, photorealism, 3D render look, sketch lines, brush
texture.

=== DESIGN LANGUAGE: FUTURISTIC, AND GRITTY ===
The technology on him is advanced hard-surface engineering: crisp panel lines,
layered armour plates with visible shutlines, exposed articulated joints,
black carbon-fibre weave under the plating, slim cable runs, machined bolt
rows, small inset indicator lights.

But all of it has been through hell and field-repaired: scuffed plate edges,
scorch marks, chipped paint showing bare metal underneath, one or two plates
that clearly do not match the rest, a little grime in the recesses. Expensive
hardware, badly used. Never clean, never showroom, never pristine.

=== PROPORTIONS ===
He is a CHILD, roughly ten years old. Chibi ART STYLE with genuine CHILD BODY
PROPORTIONS — two separate things:
- Head LARGE relative to the body, about a quarter of his total height.
- Short arms, short legs, small narrow torso, small feet, narrow shoulders.
- No adult jaw, no adult musculature.
Do not age him up and do not make him a toddler. A lean, wiry ten-year-old who
has been through a great deal.

=== HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading, one soft shadow tone.
- HIS EYES GLOW. This is the most striking thing about him and the first thing
  anyone notices. Both eyes glow a bright VIOLET-PURPLE: luminous irises with
  a near-white core and a soft violet bloom spilling onto the skin beneath
  them. They read as lit from within, not reflective.
- Large round eye shape, visible upper lashes, thin dark eyebrows sitting HIGH.
- Expression: WORRIED. Eyebrows raised and slightly pinched together, mouth
  closed in a small neutral line, eyes a little too wide. Not scowling, not
  smiling, not blank, not brave. A child bracing for something.
- Hair: bright TEAL, almost aquamarine. Short spiky layered fringe over his
  forehead with stray strands across one eye, pale teal highlight streaks near
  the crown, and a LONG low ponytail gathered behind his left ear hanging past
  his shoulder blades. THE HAIR IS THE ONLY TEAL THING ON HIM.
- Small soft blush mark high on each cheek. Small dark earrings.

=== HALOS ===
- A thin PALE GOLD glowing ring floats around each FINGERTIP.
- One slightly larger PALE GOLD ring hovers just in front of his RIGHT EYE, on
  the viewer's left, encircling the violet glow like a monocle of light.
- Pale gold and white-gold only. Small and delicate. They frame the violet
  eyes, they never compete with them.

=== PROSTHETIC SPINE ===
A segmented mechanical spine runs up his back. Where it clears his jacket
collar at the back of his neck, three or four dark armoured VERTEBRAE SEGMENTS
are exposed, machined metal with small inset VIOLET indicator lights between
them. Visible above the collar and at the gap where the jacket opens.

=== CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for top planes, crisp white-grey rim highlights on hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck, sleeves cut short or rolled where the
  grafted arms emerge.
- A chest harness and waist belt with SQUARE WHITE-EDGED METAL BUCKLES, plus
  smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Use plenty.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HE HAS THREE GRAFTED ARMS. THIS IS THE POINT OF THE DESIGN. ===
Three different sources, NONE matching. Scavenged, mismatched, obviously not
built as a set. This mismatch is the single most important visual idea here.

ARM 1 — HIS RIGHT ARM, on the VIEWER'S LEFT. "Kevanna's Lattice."
- Built like ATTACHED IMAGE 2. A beautifully engineered prosthetic: glossy
  DEEP RED lacquered armour plates
  layered over an exposed BLACK CARBON-FIBRE lattice frame, with slim
  BRONZE-GOLD accent struts showing through the gaps. Sharp angular plating
  over the shoulder and a long tapered forearm plate. Slim articulated BLACK
  mechanical fingers.
- IT DOES NOT GLOW AND IT HAS NO FLAME. The red is PAINT, not light. This arm
  is a red object, not a lit one. No red energy, no red aura, no red fire.
- Built with obvious care by someone who loved him, and now scuffed and
  chipped from use.
- Set into the PALM: a circular REPULSER DISC with a pale blue-white lens.
- On the WRIST, outer side: a rectangular DOCKING PORT with exposed brass
  contact pins, clearly made for something to clip onto.
- Normal child arm length, normal-sized hand.

ARM 2 — HIS LEFT ARM, on the VIEWER'S RIGHT. "The Pyrelite Burning Arm."
- Much CRUDER and heavier. Thick blackened scorched metal plates, blunt and
  industrial, obviously welded on rather than fitted. Where Kevanna's arm is
  precise, this one is brutal.
- IT IS THE ONLY THING ON HIM THAT BURNS. Glowing ORANGE heat seams run
  between the plates like cooling metal, brightest at the shoulder, and a row
  of VENT SLOTS along the forearm leaks orange heat.
- An ORANGE FLAME burns off it: orange, amber and red-gold with a white-hot
  core. Hot, rough and unpleasant. It should look like it hurts him.
- Normal child arm length, hand slightly larger and blunter than the right.

ARM 3 — "THE DREAMER // GRASP", a third arm.
- An OVERSIZED salvaged arm mounted on his UPPER BACK at the right shoulder
  blade, rising just above his shoulder line so it reads clearly in
  silhouette, then coming down beside his right side, its hand hanging open
  near his hip.
- MUCH bigger than the other two. The hand alone is about the size of his
  head: a heavy blunt four-fingered gripping claw built to crush and to hold.
- Dark scavenged metal in a DULLER, BROWNER tone than the other two arms.
  Mismatched plates, visible rivets, old scoring, agricultural rather than
  elegant.
- IT DOES NOT GLOW. No light, no flame, no coloured energy anywhere on it. It
  is the dead, heavy, unlit element and that contrast matters.

THE THREE ARMS MUST READ AS THREE DIFFERENT OBJECTS: one red and finely
engineered, one scorched and burning orange, one huge and dark and unlit.

=== LEG ===
His RIGHT leg, on the viewer's left, is a prosthetic from mid-thigh down, built
by the same person who built his red arm and MATCHING IT: deep red lacquered
plates over a black carbon-fibre frame with bronze-gold accents, a visible
articulated knee, and a heavy plated foot. It does not glow. His left leg is
an ordinary leg in a black trouser and boot.

=== AXE OMEGA, on his right hip ===
As ATTACHED IMAGE 4. A compact matte black war-axe holstered head-up on his
hip: sharply faceted,
with a wide swept-back bearded blade on one side and a long thin spike out the
other carrying a VIOLET glint along its top bevel, crisp silver highlights on
every edge, and a small red triangle mark on the haft.

=== THE LAB OF HORRORS, slung at his lower back or hip ===
As ATTACHED IMAGE 3. A thick armoured FOLDING BOOK, closed: a dark slab the
size of a large
hardback with heavy BRASS-GOLD edge banding, corner brackets and a chunky
hinge spine. Thin VIOLET light leaks from the seam where it closes. A short
strap holds it to his belt. It is built to clip onto the docking port on his
right wrist.

=== COLOUR DISCIPLINE — A HARD RULE ===
Four registers, and they NEVER swap, blend or spread:
- MATTE RED, no glow: his right arm and his right leg ONLY. Paint, not light.
- EMISSIVE ORANGE: his left arm ONLY. The only fire on him.
- VIOLET: his eyes, the spine's indicator lights, the axe spike, the light
  leaking from the book.
- PALE GOLD: the fingertip halos and the eye halo ONLY.
TEAL appears ONLY in his hair. His right arm must never burn or glow. His left
arm must never be red-lacquered or teal. If both arms look like the same kind
of object, the drawing has failed.

=== POSE ===
Standing at rest, facing the viewer, turned very slightly to one side, weight
even on both feet, both main arms hanging relaxed at his sides with the hands
open. The GRASP hangs behind and beside him, big hand open near his hip. The
axe stays holstered and the book stays closed and slung. Calm, still, a little
braced. No weapons drawn, no action pose.

=== OUTPUT ===
- ONE figure, full body, head to boots, nothing cut off or cropped.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, no scenery, no border, no frame.
- Render as LARGE and as detailed as you possibly can: a tall portrait image,
  ideally around 1,000 x 1,600 pixels, the figure filling nearly the full
  height. This is a single figure, so spend the whole resolution budget on it.
- No text, labels, captions, numbers, watermark or signature anywhere.
```

### What I check when it comes back

- Hue per region: no red on the left arm, no orange on the right arm, teal
  confined to the hair. Measurable, unlike the old blanket ban on warm colours.
- Three distinct arms, the GRASP unlit.
- Transparent background, soft antialiased edges, figure over 1,200px.
- Child proportions: head about a quarter of total height.

The GRASP and the spine are the two newest ideas and the likeliest to come
back unreadable. If one element needs a re-roll, expect it to be those.
