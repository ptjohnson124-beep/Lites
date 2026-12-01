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

## STEP 1 — THE BASE SPRITE PROMPT

No reference image attached. This is the one that creates him.

```text
Draw a single full-body character sprite of a boy called Cole, as one standing
front-facing pose on a fully transparent background. This is a reference sheet
of one figure, not an animation and not a scene.

=== RENDERING STYLE ===
Clean anime chibi-style sprite art: crisp vector-weight ink outlines, FLAT CEL
SHADING with one soft shadow tone per colour, bright saturated accents, and
crisp white-grey rim highlights along hard edges. Think a polished modern
mobile-game character sprite.

BANNED: pixel art, voxel art, 8-bit, 16-bit, any low-resolution retro game
look, painterly rendering, airbrush gradients, photorealism, sketch lines,
visible brush texture.

=== PROPORTIONS ===
He is a CHILD, roughly ten years old. Chibi ART STYLE but genuine CHILD BODY
PROPORTIONS, which are two different things:
- Head LARGE relative to the body, about one quarter of his total height.
- Short arms, short legs, a small narrow torso, small feet.
- Narrow shoulders, no adult jaw, no adult musculature.
Do not age him up. Do not stylise him into a toddler either; he is a lean,
wiry ten-year-old who has been through a great deal.

=== HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large and round, amber-brown irises with a bright highlight, visible
  upper lashes, thin dark eyebrows sitting HIGH on the forehead.
- Expression: WORRIED. Eyebrows raised and slightly pinched together, mouth
  closed in a small neutral line, eyes steady and a little too wide. He is
  not scowling, not smiling, not blank, and not brave. He looks like a child
  bracing for something.
- Hair: bright TEAL, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind
  his left ear and hanging past his shoulder blades.
- A small soft blush mark high on each cheek. Small dark earrings.

=== CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, the collar
  standing up at the back of his neck, sleeves cut short or rolled where the
  grafted arms emerge.
- A chest harness and a waist belt, both with SQUARE WHITE-EDGED METAL BUCKLES,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Use plenty.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HE HAS THREE GRAFTED ARMS. THIS IS THE POINT OF THE DESIGN. ===
They are from three different sources and NONE of them match each other. They
should look scavenged, mismatched and obviously not built as a set. This
mismatch is the single most important visual idea in the whole character.

ARM 1 — HIS RIGHT ARM, on the VIEWER'S LEFT. "Kevanna's Lattice."
- A finely made prosthetic arm with a visible woven LATTICE structure: an open
  framework of slim interlocking struts over an inner armature, like something
  built with great care by somebody who loved him.
- Dark gunmetal structure with BRIGHT TEAL light glowing from inside the
  lattice gaps, and thin teal filaments running along the struts.
- A TEAL FLAME burns off this arm: bright teal, aquamarine and cyan-green, the
  same family as his hair, with a near-white core. It reads as COLD energy,
  not fire. Sharp-edged tongues and thin crackling filaments, like a plasma
  arc or a gas flame. Never soft or smoky.
- Normal child arm length and a normal-sized hand.

ARM 2 — HIS LEFT ARM, on the VIEWER'S RIGHT. "The Pyrelite Burning Arm."
- A CRUDER, heavier prosthetic than the right one. Thick blackened scorched
  metal plates, blunt and industrial, clearly not made with care. It was
  welded on where his original arm used to be.
- It runs HOT. Glowing ORANGE heat seams run between the plates like cooling
  metal, brightest near the shoulder, and a row of VENT SLOTS along the
  forearm leaks orange heat.
- An ORANGE FLAME burns off this arm: orange, amber and red-gold with a
  white-hot core. This one IS fire and should look like it: hot, rough and
  unpleasant, unlike the clean teal of the other arm.
- Set into the PALM of this hand is a circular REPULSER DISC with a pale
  blue-white glow at its centre.
- Normal child arm length, hand slightly larger and blunter than the right.

ARM 3 — "THE DREAMER // GRASP", a third arm.
- An OVERSIZED Dustwalker arm graft mounted on his UPPER BACK at the right
  shoulder blade, rising just above his shoulder line so it is clearly visible
  in silhouette, then coming down beside his right side with its hand hanging
  open near his hip.
- It is much BIGGER than his other two arms. The hand alone is about the size
  of his head: a heavy, blunt, four-fingered gripping claw built to crush and
  to hold things.
- Dark scavenged metal in a DIFFERENT, duller, browner tone from the other two
  arms, with mismatched plates, visible rivets and old scoring.
- IT DOES NOT GLOW. It has no light, no flame and no coloured energy anywhere
  on it. It is the dead, heavy, unlit element of the design and that contrast
  matters.

THE THREE ARMS MUST READ AS THREE DIFFERENT OBJECTS: one teal and finely
woven, one orange and crudely welded, one huge and dark and unlit.

=== LEG ===
His RIGHT leg, on the viewer's left, is a prosthetic from mid-thigh down:
black faceted plates over the thigh, a visible articulated knee, a plated shin
and a heavy plated foot, with a continuous BRIGHT TEAL glow line running down
the front of the shin and a second shorter one at the knee. It matches the
teal of his right arm, because the same person built both. His left leg is an
ordinary leg in a black trouser and boot.

=== HALOS ===
- A small, thin, PALE GOLD glowing ring floats around each FINGERTIP of his
  hands. Small and delicate.
- One slightly larger PALE GOLD ring sits over his RIGHT EYE, on the viewer's
  left, floating just in front of his face like a monocle of light.
- These are PALE GOLD and WHITE-GOLD only. Keep them SMALL and subtle so they
  never compete with the orange flame. They must not be teal and must not be
  orange.

=== COLOUR DISCIPLINE, A HARD RULE ===
Three light sources, three colours, and they NEVER swap, blend or spread:
- TEAL: his right arm and his right leg ONLY.
- ORANGE: his left arm ONLY.
- PALE GOLD: the fingertip halos and the eye halo ONLY.
His right arm must NEVER be orange. His left arm must NEVER be teal. If the
two arms burn the same colour as each other, the drawing has failed.

=== POSE ===
Standing at rest, facing the viewer and turned very slightly to one side,
weight even on both feet, both of his main arms hanging relaxed at his sides
with the hands open. The GRASP hangs behind and beside him, its big hand open
near his hip. Calm, still, a little braced. No weapons drawn, no action pose.

=== OUTPUT ===
- ONE figure, full body, head to boots, nothing cut off.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, no scenery, no border or frame.
- Render as LARGE and as detailed as you possibly can. A tall portrait image,
  ideally around 1,000 x 1,600 pixels, with the figure filling almost the full
  height. This is a single figure, so spend the entire resolution budget on it.
- No text, no labels, no captions, no numbers, no watermark, no signature
  anywhere in the image.
```

### What I will check when it comes back

- Hue measured per side: teal must be confined to his right arm and right leg,
  orange to his left arm, with no overlap. This is the one thing the previous
  prompts could not express, and it is now measurable.
- Three distinct arms present, the GRASP unlit.
- Transparent background, soft antialiased edges.
- Figure height. A single figure should clear 1,200 pixels easily, since the
  whole resolution budget goes to one pose.
- Child proportions: head about a quarter of total height.

If the GRASP reads as confusing at sprite scale, that is the one element worth
a re-roll, since it is the newest idea and the hardest to place. Everything
else I can work with or correct downstream.
