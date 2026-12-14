# Cole Fairwind Vellusan — animation prompts (v6)

Six clips, 16 frames each, delivered as **two images of eight** in a 2 x 4 grid.

Attach `sprites/cole/cole_base.png`, paste the whole prompt, and it draws
frames 1 to 8. Say **next** and it draws 9 to 16. Two messages per clip. Start
a fresh chat for each clip so the previous one's poses do not bleed in.

Every frame specifies stance, hips and torso, the metal arm, the flesh arm,
head, face, hair, flame behaviour and leg glow separately, plus any effect.
96 frames in all.

## Why 8 per image

The generator has a fixed budget of roughly 1.6 megapixels per image, and
frame size is that budget divided by frame count. Measured three ways:

| layout | frames | image | total | figure height |
|---|--:|---|--:|--:|
| 1 x 12 row | 12 | 2576 x 207 | 0.53 MP | 207 px |
| 4 x 4 grid | 16 | 1254 x 1254 | 1.57 MP | 286 px |
| 1 x 4 row | 4 | 2172 x 724 | 1.57 MP | 683 px |

Two things follow. A very wide row WASTES the budget: it will not render past
about 2,600 pixels across, so a twelve-wide strip collapsed to 207 pixels tall
and lost a third of the available pixels. And a grid spends the budget fully,
which is why 16 frames in a square beat 12 in a line.

Eight frames as a 2 x 4 grid should land near 430 to 480 pixels per figure.
That is well above his 344-pixel base sprite and twice what a 16-frame grid
gives, at two images per clip instead of four.

Scale drift between the two images is expected and corrected automatically.
Never re-roll over it. Do re-roll if a figure comes back under about 400 px.

| clip | frames | images | what it is |
|---|--:|--:|---|
| ATTACK | 16 | 2 | a straight punch with the metal arm |
| HIT | 16 | 2 | taking a heavy hit and getting back up |
| BLOCK | 16 | 2 | throwing the metal arm across his face |
| TAUNT | 16 | 2 | startled by his own success, and embarrassed about it |
| SPEC | 16 | 2 | drawing a binding ring of teal light |
| SOUL | 16 | 2 | FINAL LINE, with his sister behind him |

---

# ATTACK — 16 frames

*a straight punch with the metal arm*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: A STRAIGHT PUNCH WITH THE METAL ARM, 16 FRAMES ===

Cole is not a fighter and has never had to be. This is a frightened child
throwing everything he has into one honest punch and being dragged around by
the weight of his own arm afterwards. Brave, never skilled.

THE FACE RULE, which overrides everything else: from frame 2 to frame 16 his
eyebrows stay pushed UP and pinched TOGETHER in the worried shape, in EVERY
frame, including the impact. He never looks angry, never snarls, never bares
his teeth, never smirks, never looks confident or determined. He looks worried
the whole way through, like he is not sure he should be doing this and is doing
it regardless. A fierce or determined impact frame is a failed frame.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even on both feet.
Hips and torso: square, relaxed, turned slightly towards the viewer.
Metal arm: hanging at his side, hand open and relaxed.
Flesh arm: hanging at his other side, fingers loose.
Head: level, looking straight ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail hanging straight down, fringe settled.
Flame: low and calm, tongues no taller than his forearm, drifting upward.
Leg: shin glow steady and even.

FRAME 2 — HE SEES IT
Stance: a short step forward onto his flesh-side foot, back heel just lifting.
Hips and torso: beginning to turn very slightly away from the target.
Metal arm: still low, the hand beginning to curl towards a fist.
Flesh arm: lifting slightly away from his body.
Head: comes up and forward, chin slightly raised.
Face: THE WORRIED LOOK ARRIVES. Eyebrows shoot up and pinch together, eyes go
wide, mouth opens a little on an intake of breath.
Hair: fringe lifts a fraction, ponytail swings behind the step.
Flame: brightens, tongues grow about half again.
Leg: glow brightens with it.

FRAME 3 — LOADING
Stance: weight transferring onto the back leg, the prosthetic one. Front foot
going light on the ball. Back knee bending.
Hips and torso: turning away from the target, metal shoulder drawing back.
Metal arm: elbow folding, the fist drawing in towards his ribs.
Flesh arm: rising towards his chest, hand opening.
Head: tucking slightly between rising shoulders, still looking forward.
Face: eyebrows up and together, eyes narrowing with effort but not angry,
mouth closing to a small tight line.
Hair: ponytail swinging to the side his hips turned towards.
Flame: streaming backwards off the arm, tongues lengthening and thinning.
Leg: both glow lines bright, the knee line visibly bent.

FRAME 4 — DEEPER
Stance: back knee bent further, front leg straightening out, stance widening.
Hips and torso: rotated further away, more of his back showing to the target.
Metal arm: fist arrives tight against his ribs, elbow pinned to his side,
plated fingers locked closed.
Flesh arm: up and open in front of his chest, palm facing the target, fingers
spread, serving as both guard and counterweight.
Head: lower between his shoulders.
Face: eyebrows up and together, eyes wide, mouth small and tight.
Hair: ponytail fully swung across behind him.
Flame: a long teal streamer blown back off the arm, filaments crackling along
the plate seams.
Leg: glow lines bright.

FRAME 5 — DEEP COIL, HELD
Stance: the deepest crouch of the clip. Back knee deeply bent, front leg
extended and braced, both feet planted wide and still.
Hips and torso: fully rotated away. This is the wind-up and it is HELD.
Metal arm: fist at the ribs, elbow now behind the line of his back.
Flesh arm: still up and open across his chest.
Head: shoulders up near his ears, neck disappeared, looking forward over the
guard hand.
Face: eyebrows up and together, eyes wide, teeth not showing.
Hair: ponytail trailing out behind the rotation, settled rather than whipping.
Flame: the longest streamer so far, steady rather than thrashing.
Leg: glow lines at full brightness.
This frame should look still, like he is holding his breath.

FRAME 6 — RELEASE
Stance: the back foot pivots hard on the ball, heel swinging up and out.
Hips and torso: snapping back around towards the target, leading the arm.
Metal arm: the fist has left his ribs, elbow beginning to open, forearm still
angled back behind him.
Flesh arm: starting to withdraw and drop from the guard.
Head: carried round by the rotation, chin dropping slightly.
Face: eyebrows up and together, eyes wide, mouth opening.
Hair: ponytail whipping from behind him to across his back.
Flame: a thick teal trail forming behind the travelling fist, bent into a
shallow arc by the rotation.
Leg: glow lines streaking with the pivot.

FRAME 7 — DRIVING THROUGH
Stance: back heel fully up, weight moving forward over the front foot.
Hips and torso: square to the target, fully rotated through.
Metal arm: half extended, elbow at about a right angle, fist at chest height
and travelling fast.
Flesh arm: flung back and down behind him as a counterweight, fingers splayed.
Head: pushed forward with the drive.
Face: eyebrows up and together, eyes wide, mouth open with effort.
Hair: ponytail streaming straight back off the acceleration.
Flame: a dense straight teal trail from the fist back along the arm and past
his shoulder, bright filaments inside it.
Leg: glow lines bright.

FRAME 8 — ABOUT TO LAND
Stance: front foot planting flat, back leg trailing straight, heel high.
Hips and torso: square, leaning in hard.
Metal arm: almost fully extended, elbow nearly straight, fist at the furthest
point it will reach before contact.
Flesh arm: back and down behind him.
Head: forward, chin tucked slightly.
Face: eyebrows up and together, eyes squeezing, mouth wide open on a shout.
Hair: ponytail at full stretch behind him.
Flame: the trail at its longest and thinnest, stretched by the speed.
Leg: glow lines bright.
No flash yet. This frame is the instant before contact.

FRAME 9 — IMPACT
Stance: back heel fully lifted, front foot flat and firmly planted, front knee
bent and absorbing. His whole body is behind it.
Hips and torso: square and fully committed, leaning in.
Metal arm: FULL EXTENSION, straight out at about his own shoulder height, and
NO LONGER THAN HIS OWN ARM. Fist closed tight.
Flesh arm: thrown back and down behind him, fingers wide.
Head: chin slightly up, pushed by the shock.
Face: eyes WIDE, eyebrows UP AND TOGETHER, mouth open in a shout of effort.
Still worried. Not fierce, not determined.
Hair: ponytail thrown forward past his shoulder by the sudden stop.
Flame: blown straight back along the arm into a long dense teal plume.
Leg: both glow lines flare to their brightest.
EFFECT: a hard teal-white star flash centred on the knuckles with a short
radial burst of sharp teal shards and filaments. Nothing warm-coloured.

FRAME 10 — IMPACT HELD
Stance: identical to frame 9. Nothing moves.
Hips and torso: identical.
Metal arm: identical, still fully extended.
Flesh arm: identical.
Head: identical.
Face: identical, mouth still open.
Hair: ponytail beginning to fall from the forward throw, the only change.
Flame: the plume at its densest.
Leg: glow lines still flared.
EFFECT: the flash has EXPANDED and thinned into a wider, fainter ring of teal
shards travelling outward from the knuckles, with the white core smaller.
This frame holds the hit for a beat. Keep the body still and change only the
effect and the ponytail.

FRAME 11 — FOLLOW-THROUGH
Stance: front knee bent deeper, back leg trailing and straight, heel high.
Hips and torso: twisted slightly past square by the recoil.
Metal arm: still extended, but the shoulder has been pushed UP and BACK by his
own punch, so the arm angles higher and the elbow has softened.
Flesh arm: flung further out behind him, body over-rotated.
Head: tipped back a little, off balance.
Face: eyebrows up and together, eyes squeezed half shut, mouth open.
Hair: ponytail collapsing forward over his shoulder.
Flame: the plume breaking into separate teal streamers and filaments.
Leg: glow lines settling from the flare.
EFFECT: gone. Only a few last teal motes drifting off the knuckles.

FRAME 12 — THE SNAP BACK
Stance: front foot skidding slightly, weight dropping back towards centre.
Hips and torso: untwisting, coming back to square.
Metal arm: the elbow folds hard and fast, the fist travelling BACK towards his
chest. The opposite direction to the punch.
Flesh arm: swinging in towards his body.
Head: dropping, chin towards his chest.
Face: eyebrows up and together, eyes wide, mouth open.
Hair: ponytail thrown forward past the side of his head.
Flame: STREAKING FORWARDS off the fist, the opposite way to frames 7 to 9,
because the arm is now moving backwards. This reversal matters.
Leg: glow lines normal.

FRAME 13 — THE FLINCH
Stance: feet drawing back together, knees bent, body compact and small.
Hips and torso: half-turned away from the target, shrinking from it.
Metal arm: fist arrived and tucked hard against his chest, elbow pinned in.
Flesh arm: wrapped partly across his body, hand near the metal forearm.
Head: ducked down and turned away, looking back over his shoulder.
Face: eyebrows up and together, eyes very wide, mouth open. The most
frightened frame in the clip.
Hair: ponytail settling across his front.
Flame: guttering low and close to the arm, tongues short.
Leg: glow lines dimmer.

FRAME 14 — LOOKING AT IT
Stance: coming up out of the crouch, feet settling, knees straightening.
Hips and torso: turning back towards square.
Metal arm: lowering from his chest, hand uncurling from the fist.
Flesh arm: dropping towards his side.
Head: tilted DOWN, looking at his own metal hand.
Face: eyebrows up and together, eyes down and wide, mouth slightly open, as if
mildly alarmed by what the arm just did.
Hair: ponytail swinging back behind him.
Flame: climbing back towards idle height.
Leg: glow lines returning to steady.

FRAME 15 — LOWERING
Stance: nearly standing, a trace of bend left in the knees.
Hips and torso: square, shoulders dropping with an exhale.
Metal arm: most of the way down to his side, hand open.
Flesh arm: at his side.
Head: coming back up towards level, still angled slightly down.
Face: eyebrows still up and together, eyes forward, mouth closing.
Hair: ponytail nearly settled, a slow sway left in it.
Flame: nearly back to its idle height.
Leg: glow steady.

FRAME 16 — SETTLING
Stance: almost his exact idle stance, weight nearly even.
Hips and torso: square and settled.
Metal arm: down at his side, hand open.
Flesh arm: at his side.
Head: level.
Face: eyebrows coming down towards neutral but still faintly worried, mouth
closed.
Hair: ponytail settled, the faintest sway remaining.
Flame: low and calm, matching frame 1.
Leg: glow steady.
```

---

# HIT — 16 frames

*taking a heavy hit and getting back up*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: TAKING A HEAVY HIT, 16 FRAMES ===

A child taking a real, heavy hit. The front half is him being wrecked by it.
The back half is what matters: he gets most of the way to the floor, and then
HIS HEAD COMES UP FIRST, before anything else moves, and he gets back up. He
does not go down and he does not stay down. Hurt and frightened throughout,
never defiant and never angry.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even.
Hips and torso: square, relaxed.
Metal arm: hanging at his side, hand open.
Flesh arm: hanging at his side.
Head: level, looking ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail straight down, fringe settled.
Flame: low and calm.
Leg: glow steady.

FRAME 2 — IMPACT
Stance: both feet still planted, heels just starting to lift.
Hips and torso: his whole body JACKKNIFES, folding sharply forward over the
point of impact on his near-side ribs.
Metal arm: thrown outward and back, loose, dragged by the fold.
Flesh arm: thrown out on the other side, fingers splayed, also loose.
Head: snaps down and forward, chin driven towards his chest.
Face: eyes squeezed shut, eyebrows up and together, mouth wide open in a gasp.
Hair: fringe flies up off his forehead, ponytail snaps upward behind him.
Flame: knocked flat and scattered outward from the arm.
Leg: glow flickers.
EFFECT: a short hard white impact flash on his ribs with a few sharp radial
shards, kept small and tight to the contact point.

FRAME 3 — DEEPEST FOLD
Stance: feet beginning to slide, knees buckling inward.
Hips and torso: bent nearly double, chest collapsed over his stomach.
Metal arm: hanging straight down, completely limp, hand open.
Flesh arm: clutching his ribs where it landed, fingers dug in.
Head: fully down, face towards the ground.
Face: eyes shut hard, eyebrows up and together, mouth open in a gasp, teeth
not showing.
Hair: ponytail fallen forward over his shoulder, fringe hanging.
Flame: low, thin and guttering.
Leg: glow dim.

FRAME 4 — DRIVEN BACK
Stance: both feet sliding backwards, soles scuffing, legs trailing.
Hips and torso: still folded, travelling backwards as one mass.
Metal arm: trailing loosely in front of him, swung by the travel.
Flesh arm: still at his ribs.
Head: still down, hair hiding his face.
Face: barely visible, eyes shut.
Hair: ponytail and fringe streaming forward.
Flame: dragged into thin streamers trailing in front of him.
Leg: glow dim.

FRAME 5 — STILL SLIDING
Stance: feet further back, one foot starting to turn outward for a brace.
Hips and torso: beginning to tilt as the lower body slows first.
Metal arm: swinging through at its loosest.
Flesh arm: coming off his ribs, starting to reach down and back.
Head: still low, beginning to lift a fraction.
Face: eyes shut, eyebrows up and together, mouth open.
Hair: streaming forward.
Flame: thin streamers.
Leg: glow dim.

FRAME 6 — THE CATCH
Stance: the back foot CATCHES and plants hard while his upper body is still
travelling, so he is stretched along a diagonal. Back leg braced and straight,
front leg bent.
Hips and torso: trailing behind the braced leg, still folded forward.
Metal arm: swinging through, loose.
Flesh arm: reaching down towards the ground.
Head: low but stabilising.
Face: eyes opening to slits, eyebrows up and together, mouth open.
Hair: ponytail whipping forward.
Flame: thin and trailing.
Leg: the braced prosthetic leg's glow lines flare with the load.

FRAME 7 — DOWN
Stance: down on one knee, the other foot flat and forward, body low and small.
Hips and torso: curled, chest near his forward knee.
Metal arm: hanging straight down beside him, knuckles near the ground, hand
open and limp.
Flesh arm: flat on the ground, palm down, taking his weight.
Head: fully down, looking at the ground.
Face: hidden behind his fringe, eyes shut.
Hair: ponytail pooled forward over his shoulder.
Flame: almost out. The smallest it gets in this clip.
Leg: glow dim and low.

FRAME 8 — DOWN, HELD
Stance: identical to frame 7. Nothing moves at all.
Hips and torso: identical.
Metal arm: identical.
Flesh arm: identical.
Head: identical, still fully down.
Face: still hidden, eyes shut.
Hair: a single strand of the ponytail settling is the only movement anywhere.
Flame: almost out, a bare shimmer on the plate seams.
Leg: dim.
This is the frame where he looks like he might stay there. Hold it completely
still so the next frame lands.

FRAME 9 — THE TURN
Stance: IDENTICAL to frames 7 and 8. Nothing below the neck moves.
Hips and torso: unchanged.
Metal arm: unchanged, still hanging.
Flesh arm: unchanged, still flat on the ground.
Head: COMES UP. This is the only thing that changes in the entire frame. Chin
lifts, face turns forward and up.
Face: eyes OPEN and wide, looking straight ahead at whatever hit him. Eyebrows
still up and together. Mouth closed into a small set line. Frightened, but
looking at it.
Hair: fringe falls back off his eyes as the head rises.
Flame: still almost out.
Leg: still dim.
This frame is the hinge of the whole clip. Keep the body completely still.

FRAME 10 — THE SURGE
Stance: still kneeling, weight shifting onto the ground hand.
Hips and torso: beginning to uncurl, chest opening.
Metal arm: lifting slightly, hand closing towards a fist.
Flesh arm: pressing hard into the ground, arm straightening.
Head: up, looking forward.
Face: eyebrows up and together, eyes wide, jaw set, mouth closed.
Hair: ponytail starting to lift.
Flame: SURGES. From almost nothing to brighter than idle in one frame, with
lightning filaments cracking along the plate seams.
Leg: glow lines flare back up.

FRAME 11 — PUSHING
Stance: the kneeling knee lifting off the ground, the ground hand bearing most
of his weight.
Hips and torso: uncurling further, shoulders coming up.
Metal arm: swinging forward and up.
Flesh arm: arm locked straight, pushing.
Head: up, looking forward.
Face: eyebrows up and together, eyes wide, mouth open with effort.
Hair: ponytail lifting.
Flame: bright, tongues climbing.
Leg: glow bright.

FRAME 12 — UP OFF THE GROUND
Stance: both feet under him now, deep crouch, the ground hand just leaving the
floor.
Hips and torso: most of the way uncurled.
Metal arm: hanging forward, fist loosely closed.
Flesh arm: hand off the ground, lifting.
Head: up, looking forward.
Face: eyebrows up and together, eyes wide, mouth closed tight.
Hair: ponytail swinging.
Flame: bright, tongues at full height.
Leg: glow bright.

FRAME 13 — UNSTEADY
Stance: standing but not settled, feet uneven, one knee still bent more than
the other, a visible wobble.
Hips and torso: not yet square, one shoulder noticeably lower.
Metal arm: hanging but swaying.
Flesh arm: held out a little from his body for balance, fingers spread.
Head: up, slightly tilted.
Face: eyebrows up and together, eyes wide, mouth open, breathing hard.
Hair: ponytail swinging.
Flame: bright and unsettled, flickering.
Leg: glow bright.

FRAME 14 — STRAIGHTENING
Stance: feet settling level, knees straightening, weight evening out.
Hips and torso: coming square, chest pushing out on a breath.
Metal arm: settling at his side, hand opening.
Flesh arm: dropping to his side.
Head: level.
Face: eyebrows up and together, eyes open, mouth open, still breathing hard.
Hair: ponytail falling back into place.
Flame: coming down towards idle.
Leg: glow settling.

FRAME 15 — THE BREATH
Stance: standing, weight even, a slight sag still in his shoulders.
Hips and torso: square, chest falling on a long exhale.
Metal arm: at his side, hand open.
Flesh arm: at his side.
Head: level, chin dipping a fraction with the breath.
Face: eyes closing briefly on the exhale, eyebrows up and together, mouth open
then closing.
Hair: settled, a last sway in the ponytail.
Flame: nearly idle.
Leg: glow steady.

FRAME 16 — SETTLING
Stance: almost his exact idle stance, weight even.
Hips and torso: square and settled.
Metal arm: at his side, hand open.
Flesh arm: at his side.
Head: level, eyes open and forward.
Face: neutral and faintly worried, mouth closed.
Hair: settled.
Flame: low and calm, matching frame 1.
Leg: glow steady.
```

---

# BLOCK — 16 frames

*throwing the metal arm across his face*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: BLOCKING WITH THE METAL ARM, 16 FRAMES ===

He has no guard training whatsoever. His block is to throw the metal arm across
his own face, turn away, shut his eyes and let the arm eat it. It works because
the arm is armoured, not because he knows what he is doing. Frightened
throughout, eyes shut through the middle, never a confident fighting guard.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even.
Hips and torso: square, relaxed.
Metal arm: hanging at his side, hand open.
Flesh arm: hanging at his side.
Head: level, looking ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail straight down.
Flame: low and calm.
Leg: glow steady.

FRAME 2 — FLINCH
Stance: a half-step back, weight going onto the back foot, knees bending.
Hips and torso: beginning to turn away from the incoming side.
Metal arm: starting to lift, hand closing.
Flesh arm: coming up towards his chest.
Head: snapping away from the incoming side, chin tucking.
Face: eyes wide, eyebrows shooting up and together, mouth opening.
Hair: fringe and ponytail swinging with the turn.
Flame: brightening sharply.
Leg: glow brightening.

FRAME 3 — ARM COMING UP
Stance: feet widening, knees bending further, weight dropping.
Hips and torso: turning side-on to the incoming hit.
Metal arm: swinging up fast, forearm at about chest height and rising, elbow
leading.
Flesh arm: reaching across towards the metal forearm.
Head: ducking, turning further away.
Face: eyes wide, eyebrows up and together, mouth open.
Hair: ponytail swinging hard.
Flame: climbing, tongues rising off the moving arm.
Leg: glow bright.

FRAME 4 — ARM UP
Stance: feet set wide, knees bent, weight low and back.
Hips and torso: side-on to the hit.
Metal arm: swung UP and across in front of his face, forearm horizontal at eye
height, plated outer side facing outward.
Flesh arm: his bare hand grabs his own metal forearm near the wrist, bracing it.
Head: tucked down behind the forearm.
Face: visible above the arm, eyes wide, eyebrows up and together, mouth open.
Hair: fringe pushed across his face by the movement.
Flame: climbing, tongues rising off the raised forearm.
Leg: glow bright.

FRAME 5 — GUARD SET
Stance: fully braced, feet planted wide, back leg straight and locked, front
knee bent, body low.
Hips and torso: turned side-on, shoulder towards the hit.
Metal arm: locked horizontal across his face, elbow tight.
Flesh arm: bracing hard, knuckles tight on the forearm.
Head: fully tucked behind the forearm, only the top of his hair and his
eyebrows showing above it.
Face: EYES SHUT HARD. Eyebrows up and together. Mouth pressed into a line.
Hair: ponytail swung behind him, fringe flattened.
Flame: bright, filaments crawling along the forearm seams.
Leg: glow at full brightness.

FRAME 6 — IMPACT
Stance: unchanged bracing, but every joint compressing.
Hips and torso: absorbing, chest dropping.
Metal arm: still locked across his face, taking it.
Flesh arm: braced, visibly straining.
Head: tucked, pushed back a little.
Face: eyes shut tight, eyebrows up and together, teeth clenched but not bared.
Hair: fringe and ponytail blown back and up by the force.
Flame: BLOWS OUT BRIGHT, flaring outward from the forearm in all directions.
Leg: glow flares.
EFFECT: a hard teal-white flash centred where the hit meets the forearm, with
a short radial burst of sharp teal shards and filaments. Nothing warm-coloured.

FRAME 7 — DRIVEN BACK
Stance: BOTH FEET SKIDDING backwards, soles scuffing, legs trailing, but the
guard has not broken.
Hips and torso: pushed back, still side-on.
Metal arm: still up and locked.
Flesh arm: still bracing.
Head: still tucked behind the arm.
Face: eyes shut, eyebrows up and together.
Hair: streaming back.
Flame: trailing backwards in long teal streamers.
Leg: glow lines streaking with the skid.
EFFECT: the flash expanded into a wider, fainter ring of teal shards travelling
outward, the white core almost gone.

FRAME 8 — HEAVIEST PUSH
Stance: the deepest brace of the clip. Knees bent far, back foot dug in hard,
front leg extended, body almost crouching under the arm.
Hips and torso: compressed to their lowest.
Metal arm: still up, VISIBLY SHAKING, with a slight blur or doubling on its
outer edge to show the vibration.
Flesh arm: straining, arm trembling.
Head: as low as it goes, fully behind the forearm.
Face: eyes shut hard, eyebrows up and together, mouth open with effort.
Hair: pressed flat.
Flame: TWO SHORT JETS vent out from behind the forearm, one above and one
below, like pressure escaping. Teal and sharp-edged.
Leg: glow at maximum.

FRAME 9 — HELD
Stance: completely still, fully braced, the exact low position of frame 8 with
every trace of motion gone. No skid, no shake.
Hips and torso: locked.
Metal arm: up, steady, no blur.
Flesh arm: locked on the forearm.
Head: tucked.
Face: eyes shut, eyebrows up and together, mouth closed.
Hair: settled flat.
Flame: at its brightest and most stable, burning steadily off the whole arm.
Leg: glow steady and bright.
A held beat. It should look like a photograph next to the frames around it.

FRAME 10 — STILL HELD
Stance: identical to frame 9.
Hips and torso: identical.
Metal arm: identical.
Flesh arm: identical.
Head: identical.
Face: identical.
Hair: the fringe beginning to fall back is the only change in the frame.
Flame: beginning to come down from its peak.
Leg: glow beginning to settle.

FRAME 11 — PEEKING
Stance: knees beginning to straighten, weight coming back up.
Hips and torso: starting to turn back towards square.
Metal arm: lowering a few inches, elbow loosening.
Flesh arm: still on the forearm but relaxing.
Head: lifting slightly from behind the arm.
Face: ONE EYE OPENS, the other still shut. Eyebrows up and together. Mouth
slightly open.
Hair: fringe falling back.
Flame: settling.
Leg: glow coming down.

FRAME 12 — GUARD BREAKING
Stance: standing up out of the brace, feet still wide.
Hips and torso: turning back to face forward.
Metal arm: coming down to chest height, forearm now diagonal.
Flesh arm: releasing the forearm, hand coming away.
Head: up, looking forward OVER THE TOP of the lowering arm.
Face: both eyes open and wide, eyebrows up and together, mouth open.
Hair: ponytail swinging back.
Flame: settling to moderate.
Leg: glow settling.

FRAME 13 — ARM DOWN
Stance: feet drawing back towards normal, knees nearly straight.
Hips and torso: square.
Metal arm: dropping towards his side, hand uncurling.
Flesh arm: dropping to his side.
Head: level, looking forward.
Face: eyebrows up and together, eyes open, mouth open.
Hair: settling.
Flame: nearly back to idle.
Leg: glow nearly steady.

FRAME 14 — THE EXHALE
Stance: standing, weight evening out.
Hips and torso: square, shoulders DROPPING hard on a long breath out.
Metal arm: at his side, hand open.
Flesh arm: at his side.
Head: level, chin dipping with the breath.
Face: eyes closing briefly, eyebrows up and together, mouth open then closing.
Hair: settled, a last sway.
Flame: idle height.
Leg: glow steady.

FRAME 15 — CHECKING
Stance: weight even, feet settled.
Hips and torso: square.
Metal arm: at his side, hand open.
Flesh arm: at his side.
Head: level, turned a fraction towards where the hit came from.
Face: eyes open and forward, eyebrows up and together, mouth closed. Still
watching it.
Hair: settled.
Flame: low and calm.
Leg: glow steady.

FRAME 16 — SETTLING
Stance: almost his exact idle stance.
Hips and torso: square and settled.
Metal arm: at his side, hand open.
Flesh arm: at his side.
Head: level, facing forward again.
Face: neutral and faintly worried, mouth closed.
Hair: settled.
Flame: low and calm, matching frame 1.
Leg: glow steady.
```

---

# TAUNT — 16 frames

*startled by his own success, and embarrassed about it*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: STARTLED BY HIS OWN SUCCESS, 16 FRAMES ===

CRITICAL: this is NOT a gloat and NOT a swagger. Do not give him a confident
pose, a smirk, a finger point, crossed arms, hands on hips, a raised weapon or
a wink. Every one of those is wrong for this character.

He just did something that worked. He is astonished it worked, he checks
whether anybody saw, he is genuinely delighted, and then he is embarrassed
about being delighted and apologises for it. Endearing, not cool.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even.
Hips and torso: square, relaxed.
Metal arm: hanging at his side, hand open.
Flesh arm: hanging at his side.
Head: level, looking ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail straight down.
Flame: low and calm.
Leg: glow steady.

FRAME 2 — SOMETHING HAPPENED
Stance: unchanged, feet still.
Hips and torso: still.
Metal arm: hanging, unchanged.
Flesh arm: at his side, fingers twitching slightly open.
Head: lifts a little, chin rising.
Face: both eyebrows go UP, startled rather than worried. Eyes widening. Mouth
opens a small amount.
Hair: a slight lift in the fringe.
Flame: a small bright pulse travels up the arm.
Leg: glow steady.

FRAME 3 — FULL SURPRISE
Stance: weight shifting onto his heels, leaning back from it slightly.
Hips and torso: squared, chest up.
Metal arm: hanging, but the hand has opened wide, fingers spread.
Flesh arm: lifted away from his body, hand open.
Head: up and back a touch.
Face: EYES VERY WIDE with big bright highlights, both eyebrows high, mouth
open in a clear round 'oh'. Pure astonishment, no joy yet.
Hair: fringe lifted.
Flame: bright pulse peaking.
Leg: glow bright.

FRAME 4 — SURPRISE HELD
Stance: identical to frame 3.
Hips and torso: identical.
Metal arm: identical.
Flesh arm: identical.
Head: identical.
Face: identical, still astonished.
Hair: the fringe beginning to fall is the only change.
Flame: the pulse fading back down the arm.
Leg: glow settling.

FRAME 5 — LOOKING AT THE ARM
Stance: weight even again, a slight turn of the body.
Hips and torso: turned a little towards his metal side.
Metal arm: lifted in front of him to chest height, held out so he can see it,
hand open with the plated fingers spread.
Flesh arm: dropped back towards his side.
Head: TILTED DOWN, looking at his own metal hand.
Face: eyes down and wide, eyebrows high and slightly pinched, mouth still a
little open. The arm did it without asking him.
Hair: fringe falling forward over his eyes as he looks down.
Flame: brightening around the raised hand.
Leg: glow steady.

FRAME 6 — TESTING IT
Stance: unchanged from frame 5.
Hips and torso: unchanged.
Metal arm: still held up in front of him, hand now CLOSED into a fist, the
plated fingers curled in.
Flesh arm: at his side.
Head: still tilted down, still watching the hand.
Face: eyes down, eyebrows high, mouth closed into a small curious line.
Hair: unchanged.
Flame: PULSES brightly as the fist closes, filaments cracking along the plate
seams and a small flare at the knuckles.
Leg: glow pulses with it.

FRAME 7 — CHECKING, ONE WAY
Stance: a small twist, weight onto one foot.
Hips and torso: twisting towards the side he is looking.
Metal arm: dropping quickly back down to his side, fist still closed.
Flesh arm: swinging slightly with the twist.
Head: SNAPS UP AND AROUND to look sharply over one shoulder.
Face: eyes wide and cut hard to the side, eyebrows up, mouth a small tight
line. He is checking whether anybody saw that.
Hair: ponytail swings hard to the opposite side of the turn.
Flame: trailing with the movement.
Leg: glow steady.

FRAME 8 — CHECKING, THE OTHER WAY
Stance: the twist reverses, weight onto the other foot.
Hips and torso: twisted the opposite way from frame 7.
Metal arm: at his side, fist still closed.
Flesh arm: swinging the other way.
Head: SNAPS the other way, looking over the other shoulder.
Face: eyes cut hard to the opposite side, eyebrows up, mouth tight. The same
check, the other direction.
Hair: ponytail whips across to the opposite side.
Flame: trailing the other way.
Leg: glow steady.

FRAME 9 — NOBODY SAW
Stance: settling back to even, feet still.
Hips and torso: squaring up, and his raised shoulders DROP.
Metal arm: hanging relaxed, fist loosening.
Flesh arm: hanging relaxed.
Head: coming back to centre, level.
Face: eyes forward and still wide, eyebrows coming down from high, mouth
closed. The tension of checking has gone out of him.
Hair: ponytail settling from the double swing.
Flame: settling.
Leg: glow steady.

FRAME 10 — THE GRIN STARTS
Stance: even, relaxed, a small lift onto the balls of his feet.
Hips and torso: square, chest lifting slightly.
Metal arm: relaxed at his side, hand open.
Flesh arm: at his side.
Head: level, chin dipping a fraction.
Face: a SMALL ONE-SIDED SMILE begins at one corner of his mouth. Eyes
narrowing slightly with it. Eyebrows still raised. He is clearly trying to
stop it and failing.
Hair: settled.
Flame: a gentle flicker, slightly taller. Still teal.
Leg: glow steady.

FRAME 11 — FULL GRIN
Stance: up on his toes, body light.
Hips and torso: square, shoulders up a little with pleasure.
Metal arm: at his side, hand open and relaxed.
Flesh arm: at his side.
Head: level, slightly tilted.
Face: a FULL OPEN GRIN, eyes crinkled nearly shut with it, cheeks raised,
blush marks more visible. Genuinely, helplessly delighted and visibly failing
to hide it. This is the happiest frame in any of his clips.
Hair: a slight bounce in the fringe.
Flame: brightest of the clip, tongues dancing.
Leg: glow bright.

FRAME 12 — GRIN HELD
Stance: identical to frame 11, still up on his toes.
Hips and torso: identical.
Metal arm: identical.
Flesh arm: identical.
Head: identical.
Face: identical. Hold the grin for a full beat.
Hair: the fringe settling from the bounce is the only change.
Flame: still bright, tongues moving.
Leg: glow bright.

FRAME 13 — CAUGHT HIMSELF
Stance: back down off his toes, weight settling, a small shrink.
Hips and torso: shoulders starting to come up defensively.
Metal arm: at his side.
Flesh arm: starting to lift from his side.
Head: tilting, chin tucking slightly.
Face: the grin PULLS IN to a closed, sheepish, lopsided smile. Eyes going wide
again. Eyebrows climbing back into the worried shape.
Hair: fringe falling.
Flame: coming down from the peak.
Leg: glow settling.

FRAME 14 — SORRY
Stance: weight even, body slightly shrunk.
Hips and torso: shoulders up, apologetic.
Metal arm: at his side.
Flesh arm: COMES UP, palm out towards the viewer at chest height, fingers
spread, in a small apologetic 'sorry' gesture.
Head: tilted, chin tucked.
Face: closed sheepish smile, eyebrows up and together in the worried shape,
eyes soft and a little wide.
Hair: settled.
Flame: low.
Leg: glow steady.

FRAME 15 — THE HALF SHRUG
Stance: weight on one foot, the other relaxed, body slightly angled.
Hips and torso: ONE SHOULDER RAISED in a half shrug, the other dropped.
Metal arm: hanging on the dropped side.
Flesh arm: still out, palm now turned UP rather than out, in a 'what can you
do' gesture.
Head: tilted towards the raised shoulder.
Face: a small closed apologetic smile, eyebrows up and together, eyes soft.
Pleased and sorry at the same time.
Hair: ponytail hanging with the tilt.
Flame: low and calm.
Leg: glow steady.

FRAME 16 — SETTLING
Stance: almost his exact idle stance, weight evening out.
Hips and torso: shoulders levelling, square.
Metal arm: at his side, hand open.
Flesh arm: lowering back to his side.
Head: coming back to level.
Face: the smile fading to neutral and faintly worried, mouth closing.
Hair: settled.
Flame: low and calm, matching frame 1.
Leg: glow steady.
```

---

# SPEC — 16 frames

*drawing a binding ring of teal light*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: DRAWING A BINDING RING, 16 FRAMES ===

Cole's real weapon is not the arm. It is that he tells things what to do and
they listen. Here he draws a slim stylus and draws a RING of teal light in the
air, then sends it away to settle over a target.

THE RING IS ONE UNBROKEN CIRCLE OF TEAL LIGHT AND NOTHING ELSE. A plain
glowing hoop, drawn with a single stroke. NO writing on it, NO symbols, NO
runes, NO glyphs, NO letters, NO numbers, NO pattern, NO segments, NO tick
marks, NO inner rings. Just a circle: a bright near-white core with a soft
teal bloom. If anything on or inside that ring could be read as a character,
the image is wrong. Do not be creative with the ring.

THE STYLUS is a slim, short, matte dark pen, barely longer than his hand, with
a single bright teal point at its tip. A writing tool, not a wand and not a
weapon. He holds it in his FLESH hand.

THE METAL ARM IS NOT INVOLVED. It hangs at his side for the entire clip and
its teal flame stays LOW and calm throughout. Never raise it, never flare it.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even.
Hips and torso: square, relaxed.
Metal arm: hanging at his side, hand open.
Flesh arm: hanging at his side.
Head: level, looking ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail straight down.
Flame: low and calm.
Leg: glow steady.

FRAME 2 — SQUARING UP
Stance: back foot plants firmly, feet set shoulder width, knees soft.
Hips and torso: squaring up deliberately, chest opening, shoulders back.
Metal arm: hanging still at his side.
Flesh arm: at his side, hand beginning to lift.
Head: CHIN LIFTS. For the first time he is not shrinking.
Face: eyes forward and steady, eyebrows LEVEL rather than worried, mouth
closed. The most composed he ever looks.
Hair: settled.
Flame: low and calm.
Leg: glow steady.

FRAME 3 — REACHING
Stance: unchanged, planted.
Hips and torso: square.
Metal arm: hanging still.
Flesh arm: his bare hand crossing to his chest, fingers opening.
Head: level, eyes forward, not looking at his hand.
Face: steady, eyebrows level, mouth closed.
Hair: settled.
Flame: low.
Leg: glow steady.

FRAME 4 — DRAWING THE STYLUS
Stance: unchanged.
Hips and torso: square.
Metal arm: hanging still.
Flesh arm: fingers closed around the stylus at an inner pocket, beginning to
draw it out.
Head: level, eyes forward.
Face: steady, eyebrows level, mouth closed, faintly determined.
Hair: settled.
Flame: low.
Leg: glow steady.

FRAME 5 — STYLUS UP
Stance: unchanged.
Hips and torso: square, a slight lean forward.
Metal arm: hanging still.
Flesh arm: raised, elbow bent, the stylus held up at about shoulder height,
pinched between his fingers like a pen.
Head: level, looking forward past the stylus.
Face: steady, eyes forward, mouth closed.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the stylus tip LIGHTS to a single small bright teal point with a tight
soft bloom. Nothing else glows yet.

FRAME 6 — THE FIRST ARC
Stance: unchanged, planted.
Hips and torso: leaning slightly into the motion.
Metal arm: hanging still.
Flesh arm: the hand sweeping, the stylus tip travelling.
Head: level, watching the line he is drawing.
Face: eyes following the tip, eyebrows level, mouth slightly open in
concentration.
Hair: a slight sway.
Flame: low.
Leg: glow steady.
EFFECT: roughly a QUARTER of a circle now hangs in the air in front of him, a
clean glowing teal arc trailing the moving tip, brightest at the tip.

FRAME 7 — HALFWAY
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: the hand continuing round the arc.
Head: level, still watching.
Face: concentrating, eyebrows level, mouth slightly open.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the arc is now HALF a circle, still clean and even, the tip at the
furthest point of the stroke.

FRAME 8 — THREE QUARTERS
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: the tip coming back towards where the stroke began.
Head: level, watching.
Face: concentrating, eyebrows level, mouth slightly open.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: about THREE QUARTERS of a full circle, with a visible gap left where
the stroke will close.

FRAME 9 — THE CIRCLE CLOSES
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: the stylus arrives back at the start of the stroke, hand steady.
Head: level.
Face: eyes on the ring, eyebrows level, mouth closed.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: ONE CLEAN UNBROKEN RING of teal light hangs in the air in front of
him. Bright near-white core, soft teal bloom, no gap, perfectly even thickness
all the way round. Nothing written on it.

FRAME 10 — THE TAP
Stance: unchanged.
Hips and torso: a small forward push.
Metal arm: hanging still.
Flesh arm: the stylus tip pushed into the CENTRE of the ring.
Head: level, eyes on the centre.
Face: eyes narrowing slightly, eyebrows level, mouth set.
Hair: lifting slightly in the light.
Flame: low, picking up a teal reflection from the ring.
Leg: glow steady.
EFFECT: the WHOLE RING FLASHES bright, thickening briefly and blooming
outward, with a small bright burst where the stylus touched the centre.

FRAME 11 — SENT
Stance: a step forward onto the front foot.
Hips and torso: leaning in behind the push.
Metal arm: hanging still, swinging slightly with the step.
Flesh arm: the stylus hand TURNS OVER and pushes palm-forward towards the
ring, arm extending, the stylus still pinched between two fingers.
Head: level, looking past the ring.
Face: eyes wide and forward, eyebrows level, mouth opening slightly.
Hair: lifting behind the step.
Flame: low.
Leg: glow steady.
EFFECT: the ring begins to TRAVEL away from him, still a clean circle, now
slightly smaller and slightly further off.

FRAME 12 — TRAVELLING
Stance: front foot planted, weight forward, back heel lifting.
Hips and torso: leaning forward, following it.
Metal arm: hanging.
Flesh arm: still extended, palm out.
Head: level, watching it go.
Face: eyes forward and wide, eyebrows beginning to climb back towards worried,
mouth slightly open.
Hair: settling.
Flame: low.
Leg: glow steady.
EFFECT: the ring noticeably smaller and further away, still a clean unbroken
circle, slightly dimmer.

FRAME 13 — FURTHER
Stance: weight beginning to ease back, back heel lowering.
Hips and torso: straightening a little.
Metal arm: hanging.
Flesh arm: still out, beginning to lower.
Head: level.
Face: eyes forward, eyebrows back in the worried shape, mouth closing.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the ring smaller again and clearly fainter, still perfectly circular.

FRAME 14 — FADING
Stance: weight back towards centre, feet settling.
Hips and torso: square.
Metal arm: hanging.
Flesh arm: lowering.
Head: level.
Face: eyes forward, eyebrows worried, mouth closed. The composure is already
draining out of him.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the ring small, faint and nearly gone. It FADES OUT COMPLETELY well
before it reaches the edge of the cell. It must never touch or leave the cell.

FRAME 15 — GONE
Stance: almost his idle stance, weight nearly even.
Hips and torso: square, shoulders dropping.
Metal arm: hanging at his side, hand open.
Flesh arm: lowering to his side, the stylus going back towards his chest.
Head: level.
Face: neutral and faintly worried, eyebrows up and slightly together, mouth
closed.
Hair: settled.
Flame: low and calm.
Leg: glow steady.
The air in front of him is completely empty. No ring, no motes, no light.

FRAME 16 — SETTLING
Stance: his exact idle stance, weight even.
Hips and torso: square and settled.
Metal arm: at his side, hand open.
Flesh arm: at his side, stylus put away and not visible.
Head: level.
Face: neutral and faintly worried, mouth closed.
Hair: settled.
Flame: low and calm, matching frame 1.
Leg: glow steady.
```

---

# SOUL — 16 frames

*FINAL LINE, with his sister behind him*

```text
You are drawing a complete animation for a character called Cole. The attached
image is his finished base sprite. It is the ONLY source of truth for his
design. Study it before drawing anything.

=== WHO HE IS ===
Cole is a CHILD, roughly ten years old, who fights alongside adults. His
proportions are a child's: a large head relative to his body, short arms, short
legs, a small narrow torso, small hands and feet. He is roughly four of his own
head-heights tall. Do not age him up, do not lengthen his limbs, do not give
him an adult's shoulders or an adult's jaw.

He is frightened almost all of the time and does the job anyway. That is the
single most important thing about how he is drawn. His default expression is
worried, not brave, not blank, not cool.

=== HIS HEAD AND FACE ===
- Skin: warm medium-dark brown, flat cel shading with one soft shadow tone.
- Eyes: large, round, amber-brown irises with a bright highlight. Visible
  upper lashes. Thin dark eyebrows that sit high on the forehead.
- Hair: bright teal, almost aquamarine. A short spiky layered fringe falling
  over his forehead with a few stray strands across one eye, pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs past his shoulder blades. The ponytail is loose and moves
  with him; it is never stiff.
- A small soft blush mark high on each cheek. Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome: flat black shapes, a slightly lighter
black for the top planes, and crisp white-grey rim highlights along hard edges.
- A high-collared black zip-front jacket, slightly too big for him, collar
  standing up at the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles,
  plus smaller square buckles and keeper loops down the straps and across his
  thighs. These buckles are his most recognisable surface detail. Keep them all.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
On the VIEWER'S LEFT when he faces forward. Get this right.
- A HEAVY ARMOURED mechanical arm in black gunmetal, built from large smooth
  faceted plates, not from small parts.
- A big round ball joint at the shoulder, visible as a sphere set into the
  jacket's shoulder.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, like his clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, or anything built from pistons. It
  is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame: bright teal, aquamarine and
  cyan-green, the same family as his hair, with a near-white core at its
  brightest.
- It reads as cold energy, not fire. An electrical plasma arc or a gas flame,
  not a campfire: sharp-edged tongues and thin crackling filaments, never soft
  smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams beneath it.
- BANNED FLAME COLOURS, EVERY FRAME, NO EXCEPTIONS: orange, red, yellow, gold,
  amber, white-hot orange, embers, spark-showers. A warm-coloured flame in any
  frame means the whole image is wrong and must be redrawn.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm: brown skin, a
  black sleeve to the wrist, a bare hand, small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin and a heavy plated foot.
  A continuous bright teal glow line runs down the front of the shin, with a
  second shorter one at the knee. These stay lit in every frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and forearm on the attached sprite. The prosthetic is
never longer than that, in any pose, in any frame. If he cannot reach, he STEPS
CLOSER. It never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this animation
BOTH ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== LAYOUT: A 2 x 4 GRID, EIGHT FRAMES ===
- ONE image containing EXACTLY EIGHT frames, arranged as a GRID: FOUR CELLS
  ACROSS and TWO ROWS DOWN.
- READING ORDER is left to right along the TOP row first, then left to right
  along the BOTTOM row. Top-left is the earliest frame, bottom-right the latest.
- All eight cells are exactly the same width and the same height.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard, no
  colour fill, no gradient, no ground shadow, no glow pooled behind him, no
  vignette, and no lines drawn between the cells.

=== RESOLUTION ===
Each figure must be AT LEAST 420 PIXELS TALL, which means the finished image
needs to be roughly 2,000 x 1,200 pixels. Render at the maximum resolution you
can. Do NOT shrink the character to fit eight frames into a small canvas. If
you cannot deliver eight frames at that size, SAY SO BEFORE YOU DRAW ANYTHING
and tell me the largest you can manage.

=== CONSISTENCY RULES ===
- HIS SIZE IS LOCKED. His head is exactly the same size in all eight frames,
  and in the second image too. Never zoom in for dramatic frames, never zoom
  out for wide poses. If a pose needs more room, make every cell wider and keep
  him the same size.
- HIS FEET sit on one shared baseline within each row, except where a beat
  explicitly lifts or drops them. The baseline is at the same height in both
  rows and in both images.
- NOTHING TOUCHES A CELL EDGE. If a pose or effect would reach one, widen every
  cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit or any low-resolution retro game style. That is banned.

Draw the FIRST image now: frames 1 to 8. Then stop. I will say "next" and you
will draw the SECOND image, frames 9 to 16, in exactly the same grid format, at
exactly the same character size, on the same baseline.

=== THE CLIP: FINAL LINE ===

This is his biggest move and the only time he is not afraid. For four frames in
the middle he stops being a frightened child entirely, and then he is one again,
hard, and it visibly costs him.

THE LINE IS ONE STRAIGHT HORIZONTAL STROKE OF TEAL LIGHT AND NOTHING ELSE. A
single clean bar of light behind him, perfectly straight and perfectly level,
like a ruled underline drawn across the air. Bright near-white core, soft teal
bloom above and below it. It has NO writing on it, NO symbols, NO runes, NO
glyphs, NO letters, NO numbers, NO texture, NO segments, NO tick marks. One
line. If anything on it could be read as a character, the sheet is wrong. Do not
be creative with the line.

THE SISTER is a girl's silhouette, slightly taller than Cole, drawn ONLY in soft
translucent teal-white light. She has NO face, NO features, NO eyes, NO mouth,
NO clothing detail, NO hair detail. She is a soft-edged shape with long hair
suggested only as an outline, and one hand. You can see the line through her.
She is NEVER solid and NEVER fully opaque. Draw her simply. She is a presence,
not a character design.

THE METAL ARM IS NOT INVOLVED. It hangs at his side for the whole clip and its
flame stays LOW, and sinks to almost nothing in the middle. The light in this
clip comes from the line, not from him.

FRAME 1 — IDLE
His exact idle pose from the attached sprite. Weight even, metal arm hanging
with the hand open, flesh arm at his side, head level, faintly worried. Low calm
teal flame. Shin glow steady.

FRAME 2 — GATHERING
Stance: feet settling level, weight even, knees soft and still.
Hips and torso: square, shoulders dropping, chest falling with a long exhale.
Metal arm: hanging loose and heavy at his side.
Flesh arm: hanging loose.
Head: DROPS. Chin to his chest, face down.
Face: hidden behind his fringe, eyes shut.
Hair: fringe falls forward over his face, ponytail hangs straight.
Flame: dropping lower than idle.
Leg: glow dimming.

FRAME 3 — STILLNESS
Stance: identical to frame 2, completely motionless.
Hips and torso: motionless.
Metal arm: hanging, dead still.
Flesh arm: hanging, dead still.
Head: still down.
Face: hidden, eyes shut.
Hair: completely still, no sway at all.
Flame: SINKS TO ALMOST NOTHING. Only a thin teal shimmer along the plate seams
remains. This is the lowest the flame gets in any of his clips.
Leg: glow very dim.
This frame should feel like the whole image has stopped.

FRAME 4 — THE POINT
Stance: unchanged, still.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: hanging still.
Head: still down.
Face: hidden.
Hair: still.
Flame: almost out.
Leg: dim.
EFFECT: a SINGLE SMALL POINT of bright teal light appears in the empty air
beside his head, at about shoulder height. Nothing else. One point.

FRAME 5 — THE LINE DRAWS
Stance: unchanged, still.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: hanging still.
Head: still down.
Face: hidden.
Hair: the very first lift begins at the ends of his fringe.
Flame: almost out.
Leg: dim.
EFFECT: the point has DRAWN OUT SIDEWAYS into one thin straight horizontal line
of teal light behind him at shoulder height, currently only about as wide as his
shoulders. Thin, clean, level, unbroken.

FRAME 6 — EXTENDING
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: hanging still.
Head: still down.
Face: hidden.
Hair: fringe and ponytail beginning to lift from the light.
Flame: almost out.
Leg: dim.
EFFECT: the line EXTENDS past both his shoulders, still perfectly straight and
level, and grows brighter and slightly thicker. Its ends taper to points.

FRAME 7 — BURNING
Stance: unchanged, still, but his clothing has begun to lift.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: hanging still.
Head: STILL DOWN. He has not looked up yet. This matters.
Face: hidden behind his fringe.
Hair: fringe and ponytail LIFTING, floating upward and outward from the light
behind him. The jacket hem and the loose straps lift too.
Flame: almost out.
Leg: dim.
EFFECT: the line is now clearly WIDER THAN HE IS and burning bright, a hard
near-white core with a strong teal bloom. Still one line, still level, still
perfectly straight.

FRAME 8 — HE LOOKS UP
Stance: unchanged, feet planted.
Hips and torso: chest opening, shoulders coming back.
Metal arm: hanging.
Flesh arm: hanging.
Head: COMES UP. Chin lifts, face forward, hair falling back off it.
Face: HIS EYES ARE SOLID LIGHT. Flat teal-white, no pupils, no irises, no
highlights, just two glowing shapes where his eyes were. His mouth is opening.
His eyebrows are LEVEL, not worried. For the first time he looks like he is
in charge of something.
Hair: fully lifted and floating.
Flame: almost out.
Leg: dim.

FRAME 9 — SHE ARRIVES
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging.
Flesh arm: hanging.
Head: up, looking forward.
Face: eyes solid light, mouth open, eyebrows level.
Hair: floating.
Flame: almost out.
Leg: dim.
EFFECT: the line continues to burn. THE SISTER FADES IN behind him, translucent
teal-white, standing slightly taller than him, with ONE HAND RESTING ON HIS
SHOULDER. You can see the line straight through her. She has no face.

FRAME 10 — THE DECLARATION
Stance: feet planted wide and braced, knees locked straight.
Hips and torso: chest thrown open, arched slightly back.
Metal arm: THROWN OUT AND DOWN away from his body, hand open, fingers spread.
Flesh arm: thrown out and down on the other side, mirroring it, hand open.
Head: tipped back, mouth WIDE OPEN in a full shout.
Face: eyes still solid light, mouth wide, eyebrows level. He is shouting
something and you cannot hear it.
Hair: blown fully back and up.
Flame: almost out, overwhelmed by the line.
Leg: dim.
EFFECT: the line FLARES towards near-white along its whole length, thickening.
Her hand is still on his shoulder.

FRAME 11 — PEAK
Stance: identical to frame 10.
Hips and torso: identical.
Metal arm: out and down, unchanged.
Flesh arm: out and down, unchanged.
Head: tipped back, mouth wide.
Face: not readable. He is backlit.
Hair: blown back.
Flame: invisible against the light.
Leg: invisible against the light.
EFFECT: FULL WHITE-OUT of the line. It is so bright that COLE IS A DARK
SILHOUETTE against it, his detail reduced to a flat dark shape with a hard
teal-white rim light along his edges, arms out. The sister is a BRIGHTER shape
behind him, still translucent. This is the peak frame of the clip.

FRAME 12 — THE LINE SNAPS
Stance: still braced, arms still out, beginning to drop.
Hips and torso: beginning to collapse forward.
Metal arm: dropping from the thrown-out position.
Flesh arm: dropping.
Head: coming forward off the tip back.
Face: becoming readable again, eyes STILL solid light but dimming, mouth
closing.
Hair: beginning to fall.
Flame: beginning to return, very faint.
Leg: glow returning faintly.
EFFECT: the line BREAKS IN THE MIDDLE and its two halves travel apart
horizontally, away from each other, thinning and fading as they go. Both halves
FADE OUT COMPLETELY well before they reach the edges of the cell.

FRAME 13 — SHE GOES
Stance: collapsing, knees unlocking and buckling, shoulders falling.
Hips and torso: folding forward.
Metal arm: hanging loose.
Flesh arm: hanging loose.
Head: dropping forward.
Face: HIS EYES ARE NORMAL AGAIN, amber-brown with their highlights back, and
immediately wide and frightened. Eyebrows snap back up and together. Mouth open.
Hair: falling.
Flame: faint but returning.
Leg: glow faint.
EFFECT: the sister has FADED almost completely. For this ONE FRAME ONLY, her
HAND is still faintly visible resting on his shoulder, and nothing else of her.
No line.

FRAME 14 — THE COST
Stance: COLLAPSED into a deep stoop, knees bent, feet apart and unsteady.
Hips and torso: bent forward, chest heaving.
Metal arm: braced with its hand flat on his own knee, propping him up.
Flesh arm: braced the same way on his other knee.
Head: hanging down, hair over his face.
Face: barely visible, eyes shut, mouth open, gasping.
Hair: hanging straight down past his face.
Flame: low and unsteady, flickering.
Leg: glow low.
Nothing of her is left. No line, no light effect at all.

FRAME 15 — STANDING UP
Stance: straightening slowly, one leg taking weight first, still unsteady.
Hips and torso: uncurling, chest still heaving.
Metal arm: ONE HAND COMES OFF HIS KNEE and hangs.
Flesh arm: still braced on the other knee.
Head: lifting, hair falling back.
Face: eyes open and wide, eyebrows up and together in the worried shape, mouth
open, still breathing hard.
Hair: falling back into place.
Flame: coming up towards idle.
Leg: glow returning.

FRAME 16 — SETTLING
Almost his idle pose. Weight nearly even, shoulders dropping, both arms coming
down to his sides, metal hand opening, head coming up to level. Eyebrows still
faintly worried, mouth closing. Ponytail nearly settled. Low calm teal flame
matching frame 1. Shin glow steady. Nothing else in the frame.
```
