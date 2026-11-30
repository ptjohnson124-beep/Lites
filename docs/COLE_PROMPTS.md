# Cole Fairwind Vellusan — animation prompts (v5)

Six complete sheets. Each section below is ONE self-contained prompt that
produces the whole clip in a single image. Nothing to paste in front of it,
nothing to paste after it, no batches.

Attach `sprites/cole/cole_base.png` to every one. Generate one at a time, and
start a fresh chat for each so the previous clip's poses do not bleed in.

Every frame specifies stance, hips and torso, the metal arm, the flesh arm,
head, face, hair, flame, leg glow and any effect, separately.

| clip | frames | what it is |
|---|--:|---|
| ATTACK | 12 | a straight punch with the metal arm |
| HIT | 12 | taking a heavy hit and getting back up |
| BLOCK | 12 | throwing the metal arm across his face |
| TAUNT | 12 | startled by his own success, and embarrassed about it |
| SPEC | 12 | drawing a binding ring of teal light |
| SOUL | 16 | FINAL LINE, with his sister behind him |

## The resolution ceiling, and the one follow-up message

A twelve-frame row in one image is past what the generator can render at full
size. Asked for it, it reported its verified four-frame output as 2,172 x 724
and warned before drawing, exactly as these prompts instruct. Measured against
the real sheets it has delivered, that is if anything an undersell: those came
back 1,774 to 1,941 wide and 810 to 887 tall, with the figure 740 to 855 pixels.
Four frames at full size is comfortable. Twelve is not.

So each clip is generated as three strips of four, from the SAME single prompt.
Paste the prompt once. When it offers to split the sheet, send the follow-up
below. Then say "next" twice. Three images come back and I assemble them.

Do not let it assemble or upscale. Upscaling three strips to 9,000 x 950 adds
no detail and softens every edge. Registration, scale matching, de-fringing,
ordering, timing and the loop back to idle all happen in the pipeline.

### The follow-up message

```text
Three strips of four is right. Do that. But three corrections:

1. DO NOT assemble them into one sheet. DO NOT upscale anything. DO NOT pad to
   9,000 x 950. Deliver three separate images at the maximum native resolution
   you can actually render. I assemble, register and scale-match them myself
   afterwards, and upscaling first would only destroy detail I need.

2. FIGURE HEIGHT BEATS FRAME COUNT. Each figure must be at least 700 pixels
   tall. If four frames at that height needs a wider image than you quoted,
   make it wider. Never shrink him to fit the canvas.

3. SCALE LOCK ACROSS ALL THREE IMAGES. His head must be exactly the same size
   in all twelve frames, across all three strips. Do not zoom in for the impact
   frame. Keep his boots on the same baseline in every strip. Everything else
   from the brief stands: fully transparent background, nothing touching a cell
   edge, teal flame only, no weapons, no text.

Generate strip 1 now: frames 1 to 4. Then stop and wait. I will say "next" for
frames 5 to 8, and "next" again for frames 9 to 12.
```

Check strip 1 before going on: if the figure is under about 700 pixels tall,
push for a redraw then, not after all three are done. Scale drift between
strips is expected and I correct it automatically, so never re-roll for size
differences between images.

---

# ATTACK — 12 frames

*a straight punch with the metal arm*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 12 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 12 frames
  the finished image needs to be roughly 9,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 12 frames into a small canvas. If you cannot deliver 12
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 12 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
=== THE CLIP: A STRAIGHT PUNCH WITH THE METAL ARM ===

Cole is not a fighter and has never had to be. This is a frightened child
throwing everything he has into one honest punch, and being dragged around by
the weight of his own arm afterwards. It should read as brave, never as skilled.

THE FACE RULE, which overrides everything else: from frame 2 to frame 12 his
eyebrows stay pushed UP and pinched TOGETHER in the worried shape, in EVERY
frame, including the impact frame. He never looks angry. He never snarls. He
never bares his teeth. He never smirks. He never looks confident or determined.
He looks worried the entire way through, like he is not sure he should be doing
this and is doing it regardless. If the impact frame shows a fierce or
determined face, that frame is wrong.

FRAME 1 — IDLE
Stance: his exact idle pose from the attached sprite, weight even on both feet.
Hips and torso: square, relaxed, facing slightly towards the viewer.
Metal arm: hanging down at his side, hand open and relaxed.
Flesh arm: hanging at his other side, fingers loose.
Head: level, looking straight ahead.
Face: neutral and faintly worried, mouth closed.
Hair: ponytail hanging straight down behind him, fringe settled.
Flame: a low calm teal flame idling along the arm, tongues no taller than his
forearm, drifting gently upward.
Leg: shin glow line steady and even.

FRAME 2 — HE SEES IT
Stance: a short step forward onto his flesh-side foot, back heel just starting
to lift. Knees barely bent.
Hips and torso: beginning to turn very slightly away from the target.
Metal arm: still low, but the hand has begun to curl towards a fist.
Flesh arm: lifting slightly away from his body.
Head: comes up and forward, chin slightly raised.
Face: THE WORRIED LOOK ARRIVES. Eyebrows shoot up and pinch together, eyes go
wide, mouth opens a little in a small intake of breath.
Hair: fringe lifts a fraction, ponytail swings slightly behind the step.
Flame: brightens, tongues grow to about half again their idle height.
Leg: glow line brightens with the flame.

FRAME 3 — LOADING
Stance: weight transfers hard onto his back leg, the prosthetic one. Front foot
light on the ball. Back knee bent deeply.
Hips and torso: turning away from the target, so his metal shoulder draws back.
Metal arm: the fist is pulled back to his ribs, elbow tucked tight against his
side, fist closed hard and plated fingers locked.
Flesh arm: comes up open in front of his chest, palm facing the target, fingers
spread, as a guard and as a counterweight.
Head: tucked down slightly between his raised shoulders, still looking forward.
Face: eyebrows up and together, eyes narrowed with effort but not angry, mouth
pressed into a small tight line.
Hair: ponytail swings across to the side his hips turned towards.
Flame: streams backwards off the arm in the direction his shoulder is pulling,
tongues lengthening and thinning.
Leg: both glow lines bright, the knee line visibly bent.

FRAME 4 — DEEP COIL
Stance: the deepest crouch of the clip. Back knee bent far, front leg extended
and braced, both feet planted wide.
Hips and torso: fully rotated away from the target, almost showing his back
shoulder to it. This is the wind-up.
Metal arm: fist still at the ribs, elbow now behind the line of his back.
Flesh arm: still up and open across his chest.
Head: shoulders have come up near his ears so his neck has disappeared. Still
looking forward over his guard hand.
Face: eyebrows up and together, eyes wide, teeth not showing, mouth small.
Hair: ponytail fully swung out behind the rotation, trailing.
Flame: a long teal streamer blown straight back off the arm, the longest it has
been so far, with lightning filaments crackling along the plate seams.
Leg: glow lines at full brightness.

FRAME 5 — RELEASE
Stance: the back foot pivots hard on the ball, heel swinging up and out.
Hips and torso: snapping back around towards the target, leading the arm.
Metal arm: the fist has left his ribs, elbow beginning to extend, forearm still
angled back.
Flesh arm: starting to withdraw and drop from the guard position.
Head: carried along by the rotation, chin dropping slightly.
Face: eyebrows up and together, eyes wide, mouth opening.
Hair: ponytail whips from trailing behind to crossing his back.
Flame: a thick teal trail forming behind the travelling fist, bent into a
shallow arc by the rotation.
Leg: glow lines streak slightly with the pivot.

FRAME 6 — DRIVING THROUGH
Stance: back heel fully up, body weight shifting forward over the front foot.
Hips and torso: square to the target now, fully rotated through.
Metal arm: half extended, elbow at roughly a right angle, fist at chest height
and travelling.
Flesh arm: flung back and down behind him as a counterweight, fingers splayed.
Head: pushed forward with the drive.
Face: eyebrows up and together, eyes wide, mouth open with effort.
Hair: ponytail streaming straight back off the acceleration.
Flame: a dense straight teal trail running from the fist back along the arm and
past his shoulder, with bright filaments inside it.
Leg: glow lines bright.

FRAME 7 — IMPACT
Stance: back heel fully lifted, front foot flat and firmly planted, front knee
bent and absorbing. His whole body is behind the punch.
Hips and torso: square and fully committed, leaning in.
Metal arm: FULL EXTENSION, straight out at roughly his own shoulder height, but
NO LONGER THAN HIS OWN ARM. Fist closed tight.
Flesh arm: thrown back and down behind him, fingers wide.
Head: chin slightly up, pushed by the shock.
Face: eyes WIDE, eyebrows UP AND TOGETHER, mouth open in a shout of effort.
Still worried. Not fierce, not determined.
Hair: ponytail thrown forward past his shoulder by the sudden stop.
Flame: blown straight back along the arm into a long dense teal plume.
Leg: both glow lines flare to their brightest.
EFFECT: a hard teal-white star flash centred on the knuckles, with a short
radial burst of sharp teal shards and filaments around it. Nothing warm-coloured.

FRAME 8 — FOLLOW-THROUGH
Stance: front knee bent deeper, back leg trailing and straight, heel high.
Hips and torso: twisted slightly past square by the recoil.
Metal arm: still extended but the shoulder has been pushed UP and BACK by his
own punch, so the arm is angled a little higher and the elbow has softened.
Flesh arm: flung further out behind him, body over-rotated.
Head: tipped back a little, off balance.
Face: eyebrows up and together, eyes squeezed half shut, mouth open.
Hair: ponytail collapsing forward over his shoulder.
Flame: the plume breaking apart into separate teal streamers and filaments.
Leg: glow lines settling from the flare.

FRAME 9 — THE SNAP BACK
Stance: front foot skidding slightly, weight dropping back towards centre.
Hips and torso: untwisting, coming back to square.
Metal arm: the elbow folds hard and fast, the fist travelling BACK towards his
chest. This is the opposite direction to the punch.
Flesh arm: swinging in towards his body.
Head: dropping, chin towards his chest.
Face: eyebrows up and together, eyes wide, mouth open.
Hair: ponytail thrown forward, past the side of his head.
Flame: STREAKING FORWARDS off the fist, the opposite way to frames 6 and 7,
because the arm is now moving backwards. This reversal is important.
Leg: glow lines normal.

FRAME 10 — THE FLINCH
Stance: feet drawing back together, knees bent, body compact and small.
Hips and torso: half-turned away from the target, shrinking from it.
Metal arm: fist arrived and tucked hard against his chest, elbow pinned in.
Flesh arm: wrapped partly across his body, hand near the metal forearm.
Head: ducked down and turned away, looking back over his shoulder.
Face: eyebrows up and together, eyes very wide, mouth open. This is the most
frightened frame in the clip.
Hair: ponytail settling across his front.
Flame: guttering low and close to the arm, tongues short.
Leg: glow lines dimmer.

FRAME 11 — LOOKING AT IT
Stance: coming up out of the crouch, feet settling, knees straightening.
Hips and torso: turning back to square.
Metal arm: lowering from his chest, hand uncurling from the fist.
Flesh arm: dropping to his side.
Head: tilted DOWN, looking at his own metal hand.
Face: eyebrows up and together, eyes down and wide, mouth slightly open, as if
mildly alarmed by what the arm just did.
Hair: ponytail swinging back behind him.
Flame: climbing back towards its idle height.
Leg: glow lines returning to steady.

FRAME 12 — SETTLING
Stance: almost his idle stance, weight nearly even, a trace of the crouch left.
Hips and torso: square and settling.
Metal arm: nearly back down at his side, hand open.
Flesh arm: at his side.
Head: coming back up to level.
Face: eyebrows coming down towards neutral but still faintly worried, mouth
closed.
Hair: ponytail nearly settled, a slight sway left in it.
Flame: back to a low calm idle, matching frame 1.
Leg: glow line steady.
```

---

# HIT — 12 frames

*taking a heavy hit and getting back up*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 12 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 12 frames
  the finished image needs to be roughly 9,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 12 frames into a small canvas. If you cannot deliver 12
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 12 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
=== THE CLIP: TAKING A HIT ===

A child taking a real, heavy hit. The front half is him being wrecked by it.
The back half is the important part: he gets most of the way to the floor, and
then HIS HEAD COMES UP FIRST, before anything else moves, and he gets back up.
He does not go down and he does not stay down.

Throughout: he is hurt and frightened, never defiant and never angry.

FRAME 1 — IDLE
His exact idle pose from the attached sprite. Weight even, metal arm hanging
with the hand open, flesh arm at his side, head level, face neutral and faintly
worried. Low calm teal flame on the arm. Shin glow steady. Ponytail hanging
straight down.

FRAME 2 — IMPACT
Stance: both feet still planted, heels starting to lift.
Hips and torso: his whole body JACKKNIFES, folding sharply forward over the
point of impact on his near side ribs.
Metal arm: thrown outward and back, loose, dragged by the fold.
Flesh arm: thrown outward on the other side, fingers splayed, also loose.
Head: snaps down and forward, chin driven towards his chest.
Face: eyes squeezed shut, eyebrows up and together, mouth wide open in a gasp.
Hair: fringe flies up off his forehead, ponytail snaps upward behind him.
Flame: the flame is knocked flat and scattered outward from the arm.
Leg: glow lines flicker.
EFFECT: a short hard white impact flash on his ribs with a few sharp radial
shards, kept small and tight to the contact point.

FRAME 3 — DEEPEST FOLD
Stance: feet beginning to slide, knees buckling inward.
Hips and torso: bent nearly double, chest collapsed over his stomach.
Metal arm: hanging straight down, completely limp, hand open.
Flesh arm: clutching his ribs where the hit landed, fingers dug in.
Head: fully down, face towards the ground.
Face: eyes shut hard, eyebrows up and together, mouth open in a gasp, teeth not
showing.
Hair: ponytail fallen forward over his shoulder, fringe hanging.
Flame: low, thin and guttering.
Leg: glow dim.

FRAME 4 — DRIVEN BACK
Stance: both feet sliding backwards, soles scuffing, legs trailing.
Hips and torso: still folded, now travelling backwards as a whole.
Metal arm: trailing loosely in front of him, swung by the travel.
Flesh arm: still at his ribs.
Head: still down, hair hiding his face.
Face: barely visible, eyes shut.
Hair: ponytail and fringe streaming forward.
Flame: dragged into thin streamers trailing in front of him.
Leg: glow dim.

FRAME 5 — THE CATCH
Stance: the back foot CATCHES and plants hard while his upper body is still
travelling, so he is stretched out along a diagonal. Back leg braced and
straight, front leg bent.
Hips and torso: trailing behind the braced leg, still folded forward.
Metal arm: swinging through, loose.
Flesh arm: coming off his ribs, reaching down towards the ground.
Head: still low but beginning to stabilise.
Face: eyes opening to slits, eyebrows up and together, mouth open.
Hair: ponytail whipping forward.
Flame: thin and trailing.
Leg: the braced prosthetic leg's glow lines flare with the load.

FRAME 6 — DOWN
Stance: down on one knee, the other foot flat and forward, body low and small.
Hips and torso: curled, chest near his forward knee.
Metal arm: hanging straight down beside him, knuckles near the ground, hand
open and limp.
Flesh arm: flat on the ground, palm down, taking his weight.
Head: fully down, looking at the ground.
Face: hidden behind his fringe, eyes shut.
Hair: ponytail pooled forward over his shoulder.
Flame: almost out. The smallest flame in the clip.
Leg: glow lines dim and low.
This is the frame where he looks like he might stay there.

FRAME 7 — THE TURN
Stance: IDENTICAL to frame 6. Nothing below the neck moves.
Metal arm: unchanged, still hanging.
Flesh arm: unchanged, still flat on the ground.
Head: COMES UP. This is the only thing that changes. Chin lifts, face turns
forward and up.
Face: eyes OPEN and wide, looking straight ahead at whatever hit him. Eyebrows
still up and together. Mouth closed into a small set line. Frightened, but
looking.
Hair: fringe falls back off his eyes as the head rises.
Flame: still almost out.
Leg: still dim.
This frame is the hinge of the whole clip. Keep the body completely still.

FRAME 8 — THE SURGE
Stance: still kneeling, but weight shifting onto the ground hand.
Hips and torso: beginning to uncurl, chest opening.
Metal arm: lifting slightly, hand closing towards a fist.
Flesh arm: pressing hard into the ground, arm straightening.
Head: up, looking forward.
Face: eyebrows up and together, eyes wide, jaw set, mouth closed.
Hair: ponytail starting to lift.
Flame: SURGES. It climbs fast from almost nothing to brighter than its idle,
with lightning filaments cracking along the plate seams.
Leg: glow lines flare back up.

FRAME 9 — RISING
Stance: the kneeling knee comes off the ground, both feet now under him, body
still low in a deep crouch.
Hips and torso: uncurling further.
Metal arm: swinging forward and up, fist loosely closed.
Flesh arm: pushing off the ground, hand just leaving it.
Head: up, looking forward.
Face: eyebrows up and together, eyes wide, mouth closed tight.
Hair: ponytail lifting behind him.
Flame: bright, tongues at full height.
Leg: glow bright.

FRAME 10 — UNSTEADY
Stance: standing but not settled, feet uneven, one knee still bent more than
the other, a visible wobble.
Hips and torso: not yet square, one shoulder noticeably lower than the other.
Metal arm: hanging but swaying.
Flesh arm: out a little from his body for balance, fingers spread.
Head: up, slightly tilted.
Face: eyebrows up and together, eyes wide, mouth open, breathing hard.
Hair: ponytail swinging.
Flame: bright, unsettled, flickering.
Leg: glow bright.

FRAME 11 — STRAIGHTENING
Stance: feet settling level, knees straightening, weight evening out.
Hips and torso: coming square, chest pushing out with a breath.
Metal arm: settling at his side, hand opening.
Flesh arm: dropping to his side.
Head: level.
Face: eyebrows up and together, eyes open, mouth open, still breathing hard.
Hair: ponytail falling back into place.
Flame: coming down towards idle.
Leg: glow settling.

FRAME 12 — SETTLING
Almost his idle pose. Weight nearly even, a trace of the crouch left, shoulders
dropping. Metal arm nearly down, hand open. Head level. Eyebrows coming towards
neutral but still faintly worried, mouth closing. Ponytail nearly settled. Low
calm teal flame, matching frame 1. Shin glow steady.
```

---

# BLOCK — 12 frames

*throwing the metal arm across his face*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 12 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 12 frames
  the finished image needs to be roughly 9,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 12 frames into a small canvas. If you cannot deliver 12
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 12 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
=== THE CLIP: BLOCKING WITH THE METAL ARM ===

He has no guard training whatsoever. His block is to throw the metal arm across
his own face, turn away from the hit, shut his eyes, and let the arm eat it.
It works because the arm is armoured, not because he knows what he is doing.

Throughout: frightened. Eyes shut for the middle of the clip. Never a confident
fighting guard.

FRAME 1 — IDLE
His exact idle pose from the attached sprite. Weight even, metal arm hanging,
hand open, head level, faintly worried. Low calm teal flame. Shin glow steady.

FRAME 2 — FLINCH
Stance: a half-step back, weight going onto the back foot, knees bending.
Hips and torso: turning away from the incoming side.
Metal arm: starting to lift, hand closing.
Flesh arm: coming up towards his chest.
Head: snapping away from the incoming side, chin tucking.
Face: eyes wide, eyebrows shooting up and together, mouth opening.
Hair: fringe and ponytail swinging with the turn.
Flame: brightening sharply.
Leg: glow brightening.

FRAME 3 — ARM UP
Stance: feet set wide, knees bent, weight low and back.
Hips and torso: side-on to the incoming hit.
Metal arm: swung UP FAST and across in front of his face, forearm held
horizontal at eye height, the plated outer side facing outwards.
Flesh arm: his bare hand grabs his own metal forearm near the wrist, bracing it.
Head: tucked down behind the forearm.
Face: visible above or beside the arm, eyes wide, eyebrows up and together,
mouth open.
Hair: fringe pushed across his face by the movement.
Flame: climbing, tongues rising off the raised forearm.
Leg: glow bright.

FRAME 4 — GUARD SET
Stance: fully braced, feet planted wide, back leg straight and locked, front
knee bent, body low.
Hips and torso: turned side-on, shoulder towards the hit.
Metal arm: locked horizontal across his face, elbow tight.
Flesh arm: both hands now on the one arm, bracing hard, knuckles tight.
Head: fully tucked behind the forearm, only the top of his hair and his
eyebrows showing above it.
Face: EYES SHUT HARD. Eyebrows up and together. Mouth pressed into a line.
Hair: ponytail swung behind him, fringe flattened.
Flame: climbing to bright, filaments crawling along the forearm seams.
Leg: glow lines at full brightness.

FRAME 5 — IMPACT
Stance: unchanged bracing, but every joint compressing.
Hips and torso: absorbing, chest dropping.
Metal arm: still locked across his face, taking it.
Flesh arm: braced, visibly straining.
Head: tucked, pushed back a little.
Face: eyes shut tight, eyebrows up and together, teeth clenched but not bared.
Hair: fringe and ponytail blown back and up by the force.
Flame: BLOWS OUT BRIGHT, flaring outward from the forearm in all directions.
Leg: glow flares.
EFFECT: a hard teal-white flash centred where the hit meets the forearm, with a
short radial burst of sharp teal shards and filaments. Nothing warm-coloured.

FRAME 6 — DRIVEN BACK
Stance: BOTH FEET SKIDDING backwards, soles scuffing, legs trailing, but his
guard has not broken.
Hips and torso: pushed back, still side-on.
Metal arm: still up and locked.
Flesh arm: still bracing.
Head: still tucked behind the arm.
Face: eyes shut, eyebrows up and together.
Hair: streaming back.
Flame: trailing backwards in long teal streamers.
Leg: glow lines streaking with the skid.

FRAME 7 — HEAVIEST PUSH
Stance: the deepest brace of the clip. Knees bent far, back foot dug in hard,
front leg extended, body almost crouching under the arm.
Hips and torso: compressed to their lowest.
Metal arm: still up, VISIBLY SHAKING, with a slight blur or doubling on its
outer edge to show the vibration.
Flesh arm: straining, arm trembling.
Head: as low as it goes, fully behind the forearm.
Face: eyes shut hard, eyebrows up and together, mouth open in effort.
Hair: pressed flat.
Flame: TWO SHORT JETS vent out from behind the forearm, one above and one
below, like pressure escaping. Teal, sharp-edged.
Leg: glow at maximum.

FRAME 8 — HELD
Stance: completely still, fully braced, the exact low position of frame 7 but
with every trace of motion gone. No skid, no shake.
Hips and torso: locked.
Metal arm: up, steady, no blur.
Flesh arm: locked on the forearm.
Head: tucked.
Face: eyes shut, eyebrows up and together, mouth closed.
Hair: settled flat.
Flame: at its brightest and most stable, burning steadily off the whole arm.
Leg: glow steady and bright.
This frame is a held beat. It should look like a photograph by comparison.

FRAME 9 — PEEKING
Stance: knees beginning to straighten, weight coming back up.
Hips and torso: starting to turn back towards square.
Metal arm: lowering a few inches, elbow loosening.
Flesh arm: still on the forearm but relaxing.
Head: lifting slightly from behind the arm.
Face: ONE EYE OPENS, the other still shut. Eyebrows up and together. Mouth
slightly open.
Hair: fringe falling back.
Flame: beginning to settle.
Leg: glow coming down.

FRAME 10 — GUARD BREAKING
Stance: standing up out of the brace, feet still wide.
Hips and torso: turning back to face forward.
Metal arm: coming down to chest height, forearm now diagonal.
Flesh arm: releasing the forearm, hand coming away.
Head: up, looking forward OVER THE TOP of the lowering arm.
Face: both eyes open and wide, eyebrows up and together, mouth open.
Hair: ponytail swinging back.
Flame: settling to moderate.
Leg: glow settling.

FRAME 11 — ARM DOWN
Stance: feet drawing back in towards normal, knees nearly straight.
Hips and torso: square.
Metal arm: dropping to his side, hand uncurling.
Flesh arm: at his side.
Head: level, looking forward.
Face: eyebrows up and together, eyes open, mouth closing, shoulders dropping
with an exhale.
Hair: settling.
Flame: nearly back to idle.
Leg: glow nearly steady.

FRAME 12 — SETTLING
Almost his idle pose. Weight nearly even, shoulders down, metal arm nearly at
his side with the hand open, head level, eyebrows coming towards neutral but
still faintly worried, mouth closed. Ponytail nearly settled. Low calm teal
flame matching frame 1. Shin glow steady.
```

---

# TAUNT — 12 frames

*startled by his own success, and embarrassed about it*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 12 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 12 frames
  the finished image needs to be roughly 9,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 12 frames into a small canvas. If you cannot deliver 12
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 12 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
=== THE CLIP: STARTLED BY HIS OWN SUCCESS ===

CRITICAL: this is NOT a gloat and NOT a swagger. Do not give him a confident
pose, a smirk, a finger point, crossed arms, hands on hips, a raised weapon, or
a wink. Every one of those is wrong for this character.

The entire point of this clip is that he just did something that worked, he is
astonished it worked, he checks whether anybody saw, he is genuinely delighted,
and then he is embarrassed about being delighted and apologises for it. It
should be endearing, not cool.

FRAME 1 — IDLE
His exact idle pose from the attached sprite. Weight even, metal arm hanging
with the hand open, flesh arm at his side, head level, face neutral and faintly
worried. Low calm teal flame. Shin glow steady. Ponytail hanging straight down.

FRAME 2 — SOMETHING HAPPENED
Stance: unchanged, weight even, feet still.
Hips and torso: still.
Metal arm: hanging, unchanged.
Flesh arm: at his side, fingers twitching slightly open.
Head: lifts a little, chin rising.
Face: both eyebrows go UP, not worried this time but startled. Eyes widening.
Mouth opens a small amount.
Hair: a slight lift in the fringe.
Flame: a small bright pulse travels up the arm.
Leg: glow steady.

FRAME 3 — FULL SURPRISE
Stance: weight shifting slightly onto his heels, as if leaning back from it.
Hips and torso: squared, chest up.
Metal arm: hanging but the hand has opened wide, fingers spread.
Flesh arm: lifted away from his body, hand open.
Head: up and back a touch.
Face: EYES VERY WIDE with big bright highlights, both eyebrows high, mouth open
in a clear round 'oh'. Pure astonishment. Not joy yet.
Hair: fringe lifted.
Flame: bright pulse peaking.
Leg: glow bright.

FRAME 4 — LOOKING AT THE ARM
Stance: weight even again, feet still, a slight turn of the body.
Hips and torso: turned a little towards his metal side.
Metal arm: lifted in front of him to about chest height, held out so he can see
it, hand open with the plated fingers spread.
Flesh arm: dropped back towards his side.
Head: TILTED DOWN, looking at his own metal hand.
Face: eyes down and wide, eyebrows high and slightly pinched, mouth still open
a little. He looks like the arm did it without asking him.
Hair: fringe falling forward over his eyes slightly as he looks down.
Flame: brightening around the raised hand.
Leg: glow steady.

FRAME 5 — TESTING IT
Stance: unchanged from frame 4.
Hips and torso: unchanged.
Metal arm: still held up in front of him, but the hand has now CLOSED into a
fist, the plated fingers curled in.
Flesh arm: at his side.
Head: still tilted down, still watching the hand.
Face: eyes down, eyebrows high, mouth now closed into a small curious line.
Hair: unchanged from frame 4.
Flame: PULSES brightly as the fist closes, with lightning filaments cracking
along the plate seams and a small flare at the knuckles.
Leg: glow pulses with it.

FRAME 6 — CHECKING, ONE WAY
Stance: a small twist, weight onto one foot.
Hips and torso: twisting towards the side he is looking.
Metal arm: dropping quickly back down to his side, hand still fisted.
Flesh arm: swinging slightly with the twist.
Head: SNAPS UP AND AROUND to look sharply over one shoulder.
Face: eyes wide and cut hard to the side, eyebrows up, mouth a small tight line.
He is checking whether anybody saw that.
Hair: ponytail swings hard to the opposite side of the turn.
Flame: trailing with the movement.
Leg: glow steady.

FRAME 7 — CHECKING, THE OTHER WAY
Stance: the twist reverses, weight onto the other foot.
Hips and torso: twisted the opposite way from frame 6.
Metal arm: at his side, fist still closed.
Flesh arm: swinging the other way.
Head: SNAPS the other way, looking over the other shoulder.
Face: eyes cut hard to the opposite side, eyebrows up, mouth tight. Same check,
other direction.
Hair: ponytail whips across to the opposite side.
Flame: trailing the other way.
Leg: glow steady.

FRAME 8 — NOBODY SAW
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

FRAME 9 — THE GRIN STARTS
Stance: even, relaxed, a small lift onto the balls of his feet.
Hips and torso: square, chest lifting slightly.
Metal arm: relaxed at his side, hand open.
Flesh arm: at his side.
Head: level, chin dipping a fraction.
Face: a SMALL ONE-SIDED SMILE begins at one corner of his mouth. Eyes narrowing
slightly with it. Eyebrows still raised. He is clearly trying to stop it.
Hair: settled.
Flame: a gentle warm-shaped but still TEAL flicker, slightly taller.
Leg: glow steady.

FRAME 10 — FULL GRIN
Stance: up slightly on his toes, body light.
Hips and torso: square, shoulders up a little with pleasure.
Metal arm: at his side, hand open and relaxed.
Flesh arm: at his side.
Head: level, slightly tilted.
Face: a FULL OPEN GRIN, eyes crinkled nearly shut with it, cheeks raised, blush
marks more visible. Genuinely, helplessly delighted, and visibly trying to hide
it and failing. This is the happiest frame in any of his clips.
Hair: a slight bounce in the fringe.
Flame: brightest of the clip, tongues dancing.
Leg: glow bright.

FRAME 11 — CAUGHT HIMSELF
Stance: back down off his toes, weight settling, a small shrink.
Hips and torso: shoulders starting to come up defensively.
Metal arm: at his side.
Flesh arm: COMES UP, palm out towards the viewer at about chest height, fingers
spread, in a small apologetic 'sorry' gesture.
Head: tilting, chin tucking slightly.
Face: the grin PULLS IN to a closed, sheepish, lopsided smile. Eyes going wide
again. Eyebrows climbing back up into the worried shape.
Hair: fringe falling.
Flame: coming down from the peak.
Leg: glow settling.

FRAME 12 — THE HALF SHRUG
Stance: weight on one foot, the other relaxed, body slightly angled.
Hips and torso: ONE SHOULDER RAISED in a half shrug, the other dropped.
Metal arm: hanging on the dropped side.
Flesh arm: still out, palm up now rather than out, in a 'what can you do'
gesture.
Head: tilted towards the raised shoulder.
Face: a small closed apologetic smile, eyebrows up and together in the worried
shape, eyes soft. Pleased and sorry at the same time.
Hair: ponytail hanging with the tilt.
Flame: low and calm, close to idle.
Leg: glow steady.
```

---

# SPEC — 12 frames

*drawing a binding ring of teal light*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 12 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 12 frames
  the finished image needs to be roughly 9,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 12 frames into a small canvas. If you cannot deliver 12
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 12 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
=== THE CLIP: DRAWING A BINDING RING ===

Cole's real weapon is not the arm. It is that he tells things what to do and
they listen. Here he draws a slim stylus and draws a RING of teal light in the
air, then sends it away to settle over a target.

THE RING IS ONE UNBROKEN CIRCLE OF TEAL LIGHT AND NOTHING ELSE. It is a plain
glowing hoop, like a ring drawn with a single stroke. It has NO writing on it,
NO symbols, NO runes, NO glyphs, NO letters, NO numbers, NO pattern, NO
segments, NO tick marks. Just a circle with a bright near-white core and a soft
teal bloom. If anything on or inside that ring could be read as a character, the
sheet is wrong. Do not be creative with the ring.

THE STYLUS is a slim, short, matte dark pen, barely longer than his hand, with a
single bright teal point at its tip. It is a writing tool, not a wand and not a
weapon. He holds it in his FLESH hand.

THE METAL ARM IS NOT INVOLVED. It hangs at his side for the entire clip and its
teal flame stays LOW and calm throughout. Do not raise it, do not flare it.

FRAME 1 — IDLE
His exact idle pose from the attached sprite. Weight even, metal arm hanging
with the hand open, flesh arm at his side, head level, faintly worried. Low calm
teal flame. Shin glow steady.

FRAME 2 — SQUARING UP
Stance: back foot plants firmly, feet set shoulder width, knees soft.
Hips and torso: squaring up deliberately, chest opening, shoulders back.
Metal arm: hanging still at his side.
Flesh arm: at his side, hand beginning to lift.
Head: CHIN LIFTS. For the first time he is not shrinking.
Face: eyes forward and steady, eyebrows level rather than worried, mouth closed.
This is the most composed he ever looks.
Hair: settled.
Flame: low and calm.
Leg: glow steady.

FRAME 3 — DRAWING THE STYLUS
Stance: unchanged, planted.
Hips and torso: square.
Metal arm: hanging still.
Flesh arm: his bare hand goes across to his chest, fingers closing around
something at an inner pocket.
Head: level, eyes forward, not looking at his hand.
Face: steady, eyebrows level, mouth closed, slightly determined.
Hair: settled.
Flame: low.
Leg: glow steady.

FRAME 4 — STYLUS UP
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
soft bloom around it. Nothing else glows yet.

FRAME 5 — THE FIRST ARC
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
EFFECT: roughly the first HALF of a circle now hangs in the air in front of
him, a clean glowing teal arc trailing behind the moving stylus tip, brightest
at the tip and fading very slightly at the start of the stroke.

FRAME 6 — THREE QUARTERS
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: the hand continuing round, the tip coming back towards where the
stroke began.
Head: level, still watching.
Face: concentrating, eyebrows level, mouth slightly open.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the arc is now about three quarters of a full circle, with a visible
gap left where the stroke will close.

FRAME 7 — THE CIRCLE CLOSES
Stance: unchanged.
Hips and torso: unchanged.
Metal arm: hanging still.
Flesh arm: the stylus arrives back at the start of the stroke, hand steady.
Head: level.
Face: eyes on the ring, eyebrows level, mouth closed.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: ONE CLEAN UNBROKEN RING of teal light now hangs in the air in front of
him, bright near-white core, soft teal bloom, no gap, perfectly even thickness
all the way round. Nothing written on it.

FRAME 8 — THE TAP
Stance: unchanged.
Hips and torso: a small forward push.
Metal arm: hanging still.
Flesh arm: the stylus tip pushed into the CENTRE of the ring.
Head: level, eyes on the centre.
Face: eyes narrowing slightly, eyebrows level, mouth set.
Hair: lifting slightly in the light.
Flame: low, but picking up a teal reflection from the ring.
Leg: glow steady.
EFFECT: the WHOLE RING FLASHES bright, thickening briefly and blooming outward,
with a small bright burst at the point where the stylus touched the centre.

FRAME 9 — SENT
Stance: a step forward onto the front foot.
Hips and torso: leaning in behind the push.
Metal arm: hanging still, swinging slightly with the step.
Flesh arm: the stylus hand TURNS OVER and pushes palm-forward towards the ring,
arm extending, the stylus still pinched between two of his fingers.
Head: level, looking past the ring.
Face: eyes wide and forward, eyebrows level, mouth open slightly.
Hair: lifting behind the step.
Flame: low.
Leg: glow steady.
EFFECT: the ring begins to TRAVEL away from him, still a clean circle, now
slightly smaller and slightly further off.

FRAME 10 — TRAVELLING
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
EFFECT: the ring is noticeably smaller and further away, still a clean unbroken
circle, slightly dimmer.

FRAME 11 — FADING
Stance: weight easing back towards centre, back heel coming down.
Hips and torso: straightening.
Metal arm: hanging.
Flesh arm: still out but beginning to lower.
Head: level.
Face: eyes forward, eyebrows back in the worried shape, mouth closing. The
composure is already draining out of him.
Hair: settled.
Flame: low.
Leg: glow steady.
EFFECT: the ring is small, faint and nearly gone, and it FADES OUT COMPLETELY
well before it reaches the edge of the cell. It must not touch or leave the cell.

FRAME 12 — SETTLING
Stance: almost his idle stance, weight nearly even.
Hips and torso: square, shoulders dropping.
Metal arm: hanging at his side, hand open.
Flesh arm: lowering to his side, the stylus going back towards his chest.
Head: level.
Face: back to neutral and faintly worried, eyebrows up and slightly together,
mouth closed.
Hair: settled.
Flame: low and calm, matching frame 1.
Leg: glow steady.
No ring, no light effect. The air in front of him is empty.
```

---

# SOUL — 16 frames

*FINAL LINE, with his sister behind him*

```text
You are drawing a complete animation sheet for a character called Cole. The
attached image is his finished base sprite. It is the ONLY source of truth for
his design. Study it before drawing anything.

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
- Hair: bright teal, almost aquamarine. Short spiky layered fringe falling over
  his forehead with a few stray strands across one eye, a few pale teal
  highlight streaks near the crown, and a LONG low ponytail gathered behind his
  left ear that hangs down past his shoulder blades. The ponytail is loose and
  moves with him; it is not stiff.
- A small soft blush mark high on each cheek.
- Small dark earrings.

=== HIS CLOTHING ===
Black tactical gear, nearly monochrome, built from flat black shapes with a
slightly lighter black for the top planes and crisp white-grey rim highlights
along the hard edges.
- A high-collared black zip-front jacket, slightly too big for him, with the
  collar standing up around the back of his neck.
- A chest harness and a waist belt, both with square white-edged metal buckles.
  Several more small square buckles and keeper loops down the straps and across
  his thighs. These buckles are his most recognisable surface detail. Keep them.
- Loose black cargo trousers with large flat pockets.
- Heavy black lace-up boots with thick soles.

=== HIS RIGHT ARM: THE PROSTHETIC ===
This is on the VIEWER'S LEFT when he faces forward. Get it right.
- It is a HEAVY ARMOURED mechanical arm in black gunmetal, built from large
  smooth faceted plates, not from small parts.
- A big round ball joint at the shoulder, clearly visible as a sphere set into
  the shoulder of the jacket.
- A thick upper arm plate, an exposed dark articulated elbow, a thick forearm
  with a long plate down the outer side, and a blocky segmented mechanical hand
  with clearly separated finger plates.
- Crisp white-grey rim highlights along every plate edge, exactly like his
  clothing.
- BANNED SHAPES: thin, skeletal, wiry, cable-like, hose-like, a rod, a tube, a
  gun barrel, a cluster of small cylinders, anything that looks like a robot
  arm made of pistons. It is a solid, chunky, armoured limb.

=== THE FLAME ===
- The prosthetic arm burns with TEAL flame. Bright teal, aquamarine and
  cyan-green, the same colour family as his hair, with a near-white core where
  it is brightest.
- It reads as cold energy, not as fire. Think of an electrical plasma arc or a
  gas flame rather than a campfire: sharp-edged tongues and thin crackling
  filaments rather than soft smoky billows.
- Jagged teal lightning filaments crawl along the arm's plate seams underneath
  the flame.
- BANNED COLOURS FOR THE FLAME, IN EVERY FRAME, WITHOUT EXCEPTION: orange,
  red, yellow, gold, amber, white-hot orange, ember, spark-shower. If any
  frame contains a warm-coloured flame the whole sheet is wrong and must be
  redrawn from scratch.

=== HIS OTHER LIMBS ===
- His LEFT arm, on the viewer's right, is a normal flesh arm. Brown skin, a
  black sleeve to the wrist, a bare hand. Small fingers.
- His RIGHT leg is a prosthetic from mid-thigh down: black faceted plates over
  the thigh, a visible articulated knee, a plated shin, and a heavy plated
  foot. A continuous bright teal glow line runs down the front of the shin and
  a second shorter one sits at the knee. These glow lines stay lit in every
  frame.

=== ARM LENGTH IS A HARD RULE ===
Measure his upper arm and his forearm on the attached sprite. The prosthetic is
never longer than that in any pose in any frame. If he cannot reach something,
he STEPS CLOSER. The arm never stretches, telescopes, extends or detaches.

=== HIS WEAPONS ARE PUT AWAY ===
He owns a long silver revolver and a matte black war-axe. In this sheet BOTH
ARE STOWED and NEITHER IS DRAWN. His metal hand is empty and closes into a
fist. Do not add any weapon.

=== SHEET FORMAT ===
- ONE single image. ONE horizontal row. 16 frames, left to right, in equal
  cells. Do not stack them vertically. Do not lay them out in a grid. Do not
  split them across several images.
- FULLY TRANSPARENT BACKGROUND. No white, no grey, no drawn-in checkerboard,
  no colour fill, no gradient, no ground shadow, no glow pooled behind him,
  no vignette.
- RESOLUTION. Each figure must be at least 700 pixels tall, so with 16 frames
  the finished image needs to be roughly 12,000 pixels wide and 950 pixels tall.
  Render at the maximum resolution available to you. Do NOT shrink the
  character to fit 16 frames into a small canvas. If you cannot deliver 16
  frames at that size in one image, SAY SO BEFORE YOU DRAW ANYTHING and tell
  me the largest you can manage, rather than delivering a small sheet.
- HIS SIZE IS LOCKED. His head is exactly the same size in all 16 frames. Do
  not zoom in for dramatic frames, do not zoom out for wide poses. If a pose
  needs more room, make every cell wider and keep him the same size.
- HIS FEET sit on one single horizontal line across the whole row, except in
  the frames where a beat explicitly lifts or drops them.
- NOTHING TOUCHES A CELL EDGE. If a pose or an effect would reach the edge,
  widen every cell and keep him the same size. Never crop. Never shrink him.
- NO frame numbers, NO labels, NO borders, NO cell outlines, NO captions, and
  NO readable letters, words or numbers anywhere in the image.
- RENDERING: clean vector-weight ink outlines with flat cel shading, exactly
  matching the attached sprite. It must NEVER read as pixel art, voxel art,
  8-bit, 16-bit, or any low-resolution retro game style. That is banned.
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
