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

## Revision 4 — proportions

The first full generation got the DESIGN right and the BUILD wrong. Three
arms correct and correctly assigned, red wires in the flesh arm and the leg,
repulser disc, wrist dock, violet eyes, gold halos, spine lights, axe, book,
and orange confined to the left arm. What it missed was that he is a child.

Scaled against the cast it stood with Neven and Ralkis, not with Cole and
Kevanna. Which exposed something bigger: the cast spans two incompatible
proportion systems. Kevanna is about 3.5 head-heights, old Cole 4, Neven 6.5.

Decided: **realistic child at five head-heights**. The same drawing system as
Neven and Ralkis, with a genuine ten-year-old inside it — shorter legs, larger
head, softer face — rather than a chibi. That follows the direction the cast
has been moving and still reads as a child beside the party.

So the redraw works from three references rather than starting over, since the
design no longer needs inventing:

| image | job |
|---|---|
| 1. `sprites/neven/neven_base.png` | rendering style, and an adult scale yardstick |
| 2. `sprites/cole/ref/cole_design_v1.png` | the design, which is correct |
| 3. `sprites/cole/ref/cole_official_art.png` | his face |

The part references are retired: the design image already carries the axe, the
book and all three arms correctly.

## Revision 5 — Dahlia as the proportion target, and the nail halos

Comparing every child sprite in the project at matched height settled it.
`assets/dahlia_apose.png` is a child at about five head-heights, full body,
neutral pose, realistic anatomy, clean flat cel rendering. It is the exact
build chosen for Cole, already working in this cast, so it replaces Neven as
image 1. A direct template beats "be shorter than this adult".

Kevanna is deliberately NOT used. She is a different proportion system at
roughly 3.5 head-heights with much heavier stylisation, and pairing her with
Dahlia would hand the generator two contradictory child templates.

Measured, at matched height:

| sprite | aspect | build |
|---|--:|---|
| Kevanna | 0.962 | chibi child, ~3.5 heads |
| Dahlia reference | 0.566 | child, ~4.5 heads |
| **Dahlia apose** | **0.520** | **child, ~5 heads — the target** |
| Cole, first generation | 0.596 | reads 5.5 to 6, too old |
| Neven | 0.335 | adult, ~6.5 heads |

The fingertip halos change from rings to GLOWING PALE GOLD FINGERNAILS. Rings
around the fingers read as jewellery, which is what made them look wrong. The
record only says "the halos sit around his nails", so lit nails satisfy it
without the ring shape.

## Reference images

Kept in `sprites/cole/ref/`:

| file | role |
|---|---|
| `proportion_target_dahlia.png` | image 1 — build and rendering |
| `cole_design_v1.png` | image 2 — the design, which is correct |
| `cole_official_art.png` | image 3 — his face |
| `dreamer_grasp.png` | superseded by the design image |
| `lab_of_horrors.jpg` | superseded |
| `axe_omega.jpg` | superseded |

---

## STEP 1 — THE BASE SPRITE PROMPT

Attach three images in this order: Dahlia's A-pose, the design image, the
official art.

```text
Redraw the character shown in ATTACHED IMAGE 2, using the body proportions and
the rendering style of ATTACHED IMAGE 1, and the face of ATTACHED IMAGE 3.
One standing full-body sprite on a fully transparent background.

=== WHAT EACH ATTACHMENT IS FOR ===
Read this first. The three images have three different jobs and you must not
mix them up.

ATTACHED IMAGE 1 — a red-haired girl in a white hoodie, standing with her
arms out. This is a DIFFERENT CHARACTER. Do not draw this person, and do not
copy her hair, her face, her hoodie or her colours. She is here for TWO
things only, and they are the whole reason this redraw exists:
  (a) BODY PROPORTIONS. She is a CHILD, about five head-heights tall, with
      realistic anatomy: real limb length, real joints, a head larger in
      proportion than an adult's, a short neck and narrow shoulders. COLE IS
      BUILT EXACTLY LIKE THIS. Copy her build precisely.
  (b) RENDERING STYLE. Copy her flat cel shading, her clean even ink
      linework, her restrained palette and her overall finish exactly.

ATTACHED IMAGE 2 — a boy with three arms. THIS IS COLE, and his DESIGN IS
CORRECT. Copy every design element from him faithfully: all three arms and
which side each is on, the colours, the glowing violet eyes, the gold halo
rings, the red wires, the axe, the book, the clothing, the boots, the leg.
The ONLY thing wrong with that image is his proportions and its rendering.
Keep the design, change the build.

ATTACHED IMAGE 3 — official artwork of Cole, head and shoulders. Use this for
his FACE: the exact face shape, the eye shape, the skin tone, the small scar
marks on his cheek and nose, and how his teal hair falls. His eyes in that
picture are ordinary brown; in the new drawing they GLOW VIOLET as in IMAGE 2.
Do not reproduce the watermark.

=== PROPORTIONS — THE WHOLE POINT OF THIS REDRAW ===
Cole is a CHILD of about TEN YEARS OLD.

Draw him at FIVE HEAD-HEIGHTS total. Measure it: his head, stacked five times,
equals his full standing height from the top of his hair to the soles of his
boots.

The child in IMAGE 1 is already drawn at exactly the build Cole needs. Put
them side by side in your head: same head size relative to the body, same leg
length relative to the torso, same shoulder width, same limb thickness.
Specifically:
- Shorter legs relative to his torso than an adult has.
- A head noticeably larger in proportion than an adult's.
- Narrow shoulders, a short neck, a small chest, slim limbs.
- A soft, round, young face. No adult jawline, no cheekbones, no adult
  musculature.

He must NOT be stubby, squashed, super-deformed or chibi. His arms and legs
have real joints, real length and real structure, exactly like IMAGE 1's. He
is a small realistic ten-year-old, not a doll.

IMAGE 1 IS THE MEASURING STICK. If your drawing of Cole does not have the same
head-to-body ratio as the girl in IMAGE 1, it is wrong.

The figure in IMAGE 2 is too tall and too old. Shorten the legs, enlarge the
head, soften the face, and narrow the frame until he plainly reads as a child.

=== RENDERING ===
Match IMAGE 1. Clean even ink outlines of consistent weight, FLAT CEL SHADING
with one soft shadow tone per colour, a restrained palette, crisp highlights
only on hard edges.

Keep it FLATTER and SIMPLER than IMAGE 2, which is over-rendered. Fewer
gradients, less noise, less texture detail, cleaner shapes. The hardware is
still complex in DESIGN, but it is DRAWN simply and graphically.

BANNED: pixel art, voxel art, 8-bit, 16-bit, retro game looks, painterly or
airbrushed rendering, photorealism, 3D render look, heavy gradients, sketch
lines, visible brush texture.

=== CARRY THESE OVER FROM IMAGE 2 EXACTLY ===

HIS THREE ARMS, each on the correct side:
- HIS RIGHT ARM, on the VIEWER'S LEFT: his own FLESH arm, brown skin, with
  fine glowing RED LATTICE WIRES under the skin running up the hand, wrist and
  forearm. A small circular REPULSER DISC in the palm with a pale blue-white
  lens. A brass-pinned DOCKING PORT on the outside of the wrist. Not armoured,
  not burning.
- HIS LEFT ARM, on the VIEWER'S RIGHT: a crude scorched dark metal prosthetic
  with glowing ORANGE heat seams between the plates, vent slots along the
  forearm, and ORANGE FLAME burning off it. This is the ONLY fire on him.
- A THIRD ARM mounted on his UPPER BACK at the right shoulder blade, rising
  above his shoulder line and hanging down his right side: glossy DEEP RED
  lacquered plates over a black carbon frame with bronze accents and slim
  black articulated fingers. It is matte painted red and DOES NOT GLOW. It is
  an adult-sized arm, so against a five-head child it looks clearly too big
  for him. That is intentional.

EVERYTHING ELSE FROM IMAGE 2:
- Glowing VIOLET eyes, each ringed by a thin PALE GOLD halo.
- His FINGERNAILS on the flesh hand GLOW PALE GOLD, like small lit
  nails. Do NOT draw gold rings around his fingers or knuckles. In IMAGE 2
  these read as jewellery, which is wrong. They are glowing nails, nothing
  more.
- Small VIOLET indicator lights on the exposed mechanical vertebrae at the
  back of his neck, above the collar.
- His RIGHT leg a dark prosthetic from mid-thigh down with the same fine RED
  LATTICE WIRES down the shin and knee. Left leg ordinary, in a boot.
- Black tactical gear: high-collared jacket, chest harness and waist belt with
  SQUARE WHITE-EDGED METAL BUCKLES, thigh straps, cargo pockets, heavy boots.
- AXE OMEGA holstered on his hip: matte black, faceted, a bearded blade one
  side and a spike with a VIOLET edge the other.
- THE LAB OF HORRORS slung at his hip: a closed armoured book, dark with heavy
  BRASS-GOLD edge banding and VIOLET light leaking from the seam.
- Bright TEAL hair, the only teal on him.

=== COLOUR DISCIPLINE — A HARD RULE ===
- Thin gleaming RED WIRES: right arm and right leg only. Fine lines, never a
  mass, never paint.
- Matte RED LACQUER, unlit: the back-mounted third arm only.
- ORANGE fire: the left arm only.
- VIOLET: eyes, spine lights, axe spike, the book's seam.
- PALE GOLD: the eye halos and the glowing fingernails only.
- TEAL: his hair only.
Never swap these. His right arm is never armoured or burning, his left arm is
never red, the third arm never glows.

=== EXPRESSION AND POSE ===
Worried. Eyebrows raised and slightly pinched, mouth closed in a small flat
line, eyes a little too wide. Not scowling, not smiling, not brave. A child
bracing for something.

Standing at rest, facing the viewer, turned very slightly to one side, weight
even on both feet, his flesh arm and his burning arm hanging at his sides with
the hands open, the third arm hanging behind and beside him. Axe holstered,
book closed. No weapons drawn, no action pose.

=== OUTPUT ===
- ONE figure, full body, head to boots, nothing cropped.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no checkerboard, no colour
  fill, no gradient, no ground shadow, no glow behind him, no scenery, no
  border, no frame.
- As LARGE and detailed as you can: a tall portrait image, ideally around
  1,000 x 1,600 pixels, the figure filling nearly the full height.
- No text, labels, captions, numbers, watermark or signature anywhere.
```

### What I check when it comes back

- **Head-height count against Dahlia.** Five. This is the only thing that
  failed last time and the only thing that matters this round.
- Hue per region: orange on the left arm only, red wires on the right side
  only, the third arm unlit, teal confined to the hair.
- Three arms on the correct sides.
- No gold rings on the fingers; lit nails instead.
- Transparent background, soft antialiased edges, figure over 1,200px.
