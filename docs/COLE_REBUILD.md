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

## Revision 3 — the arms, corrected

Two corrections that changed the whole arm layout.

**The red reference arm is THE DREAMER // GRASP, not Kevanna's work.** It is
the sleek, expensive, well-engineered one. That fits the record better than
the previous guess: the Grasp is "the only one of the three he chose", and he
would choose the good one.

**Kevanna's Lattice is officially THE WRITER'S HANDSHAKE, and it is not a
prosthetic.** It is his own flesh arm with her lattice wires run through it,
gleaming red. Which reframes the graft note — *"His sister's lattice, in his
right arm. She did the work herself"* — she did not build him an arm, she
worked on the one he still had. It is the only part of him that is still his.

Knock-on calls taken rather than asked:

- The Grasp's reference is a full adult-proportioned arm. On a ten-year-old
  that is inherently oversized, which satisfies "oversized enough to close
  around whatever piece of his other kit needs it most" without turning it
  into a cartoon claw. So it is the reference design at adult scale, mounted
  on his back, visibly not fitting him.
- The right leg changes from red lacquer to the same fine RED LATTICE WIRES,
  since Kevanna's signature is now wires rather than paint.

### Final colour registers

| register | where | emissive? |
|---|---|---|
| thin red gleaming wires | right arm (flesh), right leg | yes, fine lines only |
| matte red lacquer | the Dreamer // Grasp | no — paint, not light |
| orange | left arm only | yes — the only fire on him |
| violet | eyes, spine lights, axe spike, book seam | yes |
| pale gold | fingertip halos, right-eye halo | yes, small |
| teal | hair only | no |

Red appears twice on purpose and the two are not alike: fine lines of red
light threaded through a human arm, versus a solid red painted machine.

## Reference images

Kept in `sprites/cole/ref/`:

| file | role |
|---|---|
| `cole_official_art.png` | official bust art — face, hair, skin, scars, clothing |
| `dreamer_grasp.png` | the red and black arm — THE DREAMER // GRASP |
| `lab_of_horrors.jpg` | the folding book device |
| `axe_omega.jpg` | the war-axe |

---

## STEP 1 — THE BASE SPRITE PROMPT

Attach all four reference images above, in that order.

```text
Draw a single full-body character sprite of a boy called Cole: one standing
front-facing pose on a fully transparent background. This is a character
reference of one figure, not an animation and not a scene.

=== THE ATTACHED IMAGES, AND WHAT EACH ONE IS FOR ===
Read this first. Each attachment has a DIFFERENT job. Do not confuse them.

ATTACHED IMAGE 1 — official artwork of Cole, head and shoulders. THIS IS HIM.
Match it exactly for his FACE, his EYE SHAPE, his SKIN TONE, his TEAL HAIR and
how it falls, the small SCAR marks on his cheek and the bridge of his nose,
and his BLACK HIGH-COLLARED TACTICAL CLOTHING with its straps and buckles.
Reproduce that face faithfully. Two differences only, both deliberate:
  - In that picture his eyes are ordinary amber-brown. In THIS drawing they
    GLOW VIOLET. Everything else about the eyes stays the same.
  - That picture is a bust. Draw the FULL BODY.
Do NOT reproduce the watermark text in the corner.

ATTACHED IMAGE 2 — a red and black mechanical arm. This is "THE DREAMER //
GRASP", his third arm. Copy its construction and colour closely: layered
glossy RED lacquered plates over an exposed BLACK CARBON-FIBRE frame, slim
BRONZE accent struts, a sharply pointed shoulder cowl, a long tapered forearm
plate, and slim articulated BLACK mechanical fingers. Redraw it in the flat
cel sprite style, and make it scuffed and worn rather than showroom clean.

ATTACHED IMAGE 3 — a dark folding book device with brass edges and violet
screens. This is "THE LAB OF HORRORS". Here it is CLOSED and slung at his belt.

ATTACHED IMAGE 4 — a black faceted war-axe with a violet-edged spike. This is
"AXE OMEGA". Here it is holstered on his hip.

The written description below overrides all four wherever they disagree.

=== RENDERING STYLE ===
Clean anime sprite art: crisp vector-weight ink outlines, FLAT CEL SHADING
with one soft shadow tone per colour, bright saturated accents, crisp
white-grey rim highlights along hard edges. A polished modern mobile-game
character sprite, in the style of ATTACHED IMAGE 1.

IMPORTANT: the RENDERING stays simple, flat and graphic. It is the HARDWARE
DESIGN that is advanced: hard-surface sci-fi engineering drawn in a clean flat
cel style. Do not render realistically, do not paint it, no gradients, no
glossy 3D reflections.

BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
airbrushed rendering, photorealism, 3D render look, sketch lines, brush texture.

=== DESIGN LANGUAGE: FUTURISTIC, AND GRITTY ===
The technology on him is advanced hard-surface engineering: crisp panel lines,
layered armour plates with visible shutlines, exposed articulated joints,
black carbon-fibre weave under the plating, slim cable runs, machined bolt
rows, small inset indicator lights.

All of it has been through hell and field-repaired: scuffed plate edges,
scorch marks, chipped paint showing bare metal, one or two plates that plainly
do not match, grime in the recesses. Expensive hardware, badly used. Never
clean, never showroom, never pristine.

=== PROPORTIONS ===
He is a CHILD, roughly ten years old, with genuine CHILD BODY PROPORTIONS:
head large relative to the body at about a quarter of his total height, short
arms, short legs, a small narrow torso, narrow shoulders, small feet. No adult
jaw, no adult musculature. Do not age him up.

=== HEAD AND FACE — FROM IMAGE 1 ===
- Face, skin tone and the scar marks: copy IMAGE 1.
- Hair: bright TEAL exactly as IMAGE 1 — the layered fringe, the way it falls
  across his forehead, the long teal length behind. THE HAIR IS THE ONLY TEAL
  THING ON HIM.
- HIS EYES GLOW VIOLET. This is the most striking thing about him and the
  first thing anyone notices. Keep the eye shape from IMAGE 1, but the irises
  are now luminous VIOLET-PURPLE with a near-white core and a soft violet
  bloom spilling onto the skin beneath them. Lit from within, not reflective.
- Expression: WORRIED. Eyebrows raised and slightly pinched together, mouth
  closed in a small flat line, eyes a little too wide. Not scowling, not
  smiling, not blank, not brave. A child bracing for something.

=== HALOS ===
- A thin PALE GOLD glowing ring floats around each FINGERTIP of his flesh hand.
- One slightly larger PALE GOLD ring hovers in front of his RIGHT EYE, on the
  viewer's left, encircling the violet glow like a monocle of light.
- Pale gold and white-gold only, small and delicate. They frame the violet
  eyes; they never compete with them.

=== PROSTHETIC SPINE ===
A segmented mechanical spine runs up his back. Where it clears his jacket
collar at the back of his neck, three or four dark armoured VERTEBRAE SEGMENTS
are exposed — machined metal with small inset VIOLET indicator lights between
them.

=== CLOTHING ===
As IMAGE 1: black tactical gear, nearly monochrome, flat black shapes with a
slightly lighter black for top planes and crisp white-grey rim highlights.
A high-collared black zip-front jacket a little too big for him, a chest
harness and waist belt with SQUARE WHITE-EDGED METAL BUCKLES, smaller buckles
and keeper loops down the straps and across his thighs, loose black cargo
trousers with large flat pockets, heavy black lace-up boots with thick soles.
The buckles are his most recognisable surface detail. Use plenty.

=== HIS THREE ARMS. THIS IS THE POINT OF THE DESIGN. ===
Three arms from three different sources, NONE of them matching. One is flesh,
one is beautiful, one is a horror. That mismatch is the single most important
visual idea in the character.

ARM 1 — HIS RIGHT ARM, on the VIEWER'S LEFT. "THE WRITER'S HANDSHAKE."
- THIS IS HIS OWN REAL ARM. Flesh and blood, the same brown skin as his face,
  in a black sleeve. It is NOT a prosthetic and NOT armoured.
- Running through it, just under the skin, is a fine network of LATTICE WIRES
  that GLEAM RED: slim glowing red filament lines tracing up the back of his
  hand, along his fingers, over his wrist and up the inside of his forearm,
  like circuitry set beneath the skin. A faint soft red bloom on the skin
  around each line.
- His sister built this into the arm he already had. It is delicate, precise
  work, and it is the only part of him that is still his own.
- A thin RED gleam only. No armour plates, no flame, no fire, no large glowing
  mass. Fine lines of red light in a human arm.
- Set into the PALM of this hand: a small circular REPULSER DISC with a pale
  blue-white lens.
- On the WRIST, outer side: a rectangular DOCKING PORT with exposed brass
  contact pins, built for the Lab of Horrors to clip onto.

ARM 2 — HIS LEFT ARM, on the VIEWER'S RIGHT. "THE PYRELITE BURNING ARM."
- A CRUDE, heavy prosthetic. Thick blackened scorched metal plates, blunt and
  industrial, plainly welded on rather than fitted. Where the Grasp is
  elegant, this is brutal. It replaced the arm he lost.
- IT IS THE ONLY THING ON HIM THAT BURNS. Glowing ORANGE heat seams run
  between the plates like cooling metal, brightest at the shoulder, and a row
  of VENT SLOTS along the forearm leaks orange heat.
- An ORANGE FLAME burns off it: orange, amber and red-gold with a white-hot
  core. Hot, rough and unpleasant. It should look like it hurts him.
- A child's arm length, with a blunt, slightly oversized mechanical hand.

ARM 3 — "THE DREAMER // GRASP", his third arm. Built like IMAGE 2.
- A beautifully engineered prosthetic: glossy DEEP RED lacquered armour plates
  layered over an exposed BLACK CARBON-FIBRE frame, slim BRONZE accent struts
  showing through the gaps, a sharply pointed shoulder cowl, a long tapered
  forearm plate, and slim articulated BLACK mechanical fingers.
- IT IS MOUNTED ON HIS UPPER BACK at the right shoulder blade, rising above
  his shoulder line so it reads clearly in silhouette, then coming down beside
  his right side with its hand hanging open near his hip.
- IT IS AN ADULT-SIZED ARM ON A CHILD'S BODY. Noticeably longer, thicker and
  heavier than either of his own arms, with a hand large enough to close right
  around a piece of his gear. It does not fit him and that is the point.
- The red on it is LACQUERED PAINT, not light. It does NOT glow and has NO
  flame. A red object, not a lit one.
- Scuffed, chipped and scorched from use, never showroom clean.

THE THREE ARMS MUST READ AS THREE DIFFERENT THINGS: one a human arm threaded
with fine red light, one a scorched machine on fire, one a big beautiful red
machine that does not belong to him.

=== LEG ===
His RIGHT leg, on the viewer's left, is a prosthetic from mid-thigh down:
black faceted plates over a black carbon frame, a visible articulated knee, a
plated shin and a heavy plated foot — with the SAME fine RED LATTICE WIRES as
his right arm running down the shin and across the knee, because his sister
built this too. Thin red gleaming lines only, no red paint, no flame. His left
leg is an ordinary leg in a black trouser and boot.

=== AXE OMEGA, holstered on his right hip ===
As IMAGE 4. A compact matte black war-axe held head-up: sharply faceted, a
wide swept-back bearded blade on one side, a long thin spike out the other
with a VIOLET glint along its top bevel, crisp silver highlights on every
edge, a small red triangle mark on the haft.

=== THE LAB OF HORRORS, slung at his lower back or hip ===
As IMAGE 3, CLOSED. A thick armoured folding book: a dark slab the size of a
large hardback with heavy BRASS-GOLD edge banding, corner brackets and a
chunky hinge spine. Thin VIOLET light leaks from the seam where it shuts. A
short strap holds it to his belt.

=== COLOUR DISCIPLINE — A HARD RULE ===
Five registers that NEVER swap, blend or spread:
- THIN RED GLEAMING WIRES, in flesh and under plating: his right arm and his
  right leg ONLY. Fine lines of light, never a mass, never paint.
- MATTE RED LACQUER, unlit: the Dreamer // Grasp ONLY. Paint, never light.
- EMISSIVE ORANGE: his left arm ONLY. The only fire on him.
- VIOLET: his eyes, the spine indicator lights, the axe spike, the light
  leaking from the book.
- PALE GOLD: the fingertip halos and the eye halo ONLY.
TEAL appears ONLY in his hair. His right arm is never armoured and never on
fire. His left arm is never red. The Grasp never glows.

=== POSE ===
Standing at rest, facing the viewer, turned very slightly to one side, weight
even on both feet. His right flesh arm and his left burning arm hang relaxed
at his sides, hands open. The GRASP hangs behind and beside him, its big hand
open near his hip. The axe stays holstered, the book stays closed and slung.
Calm, still, a little braced. No weapons drawn, no action pose.

=== OUTPUT ===
- ONE figure, full body, head to boots, nothing cut off or cropped.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, no scenery, no border, no frame.
- Render as LARGE and as detailed as you can: a tall portrait image, ideally
  around 1,000 x 1,600 pixels, the figure filling nearly the full height. One
  figure, so spend the whole resolution budget on it.
- No text, labels, captions, numbers, watermark or signature anywhere.
```

### What I check when it comes back

- Hue per region: no orange on the right side, no red on the left arm, teal
  confined to the hair, the Grasp unlit.
- Three arms that read as three different kinds of object.
- Transparent background, soft antialiased edges, figure over 1,200px.
- Child proportions: head about a quarter of total height.

The Writer's Handshake is now the likeliest thing to come back wrong, because
"flesh arm with fine red wires under the skin" is easy to over-read into
another full prosthetic. If it arrives armoured, that is the re-roll.
