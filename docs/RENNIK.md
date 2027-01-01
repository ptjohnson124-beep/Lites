# Rennik

Dahlia's younger half-brother. In the fetus of GIGA during the battle, traded
between mercs looking for his younger sister. His codex is `Giga R.A.B.B.T.`,
which is where the rabbit ears come from. He already appears in a stage cutting
toward Dahlia.

## Settled by the user

| | |
|---|---|
| Height (in game) | **155** — set at pack time |
| Legs | normal human structure, heavily armoured cyberware, visible pistons |
| Feet | rabbit's — long, four close-set toes, soft pads |
| Face | collar over the mouth; one lens a solid glint hiding that eye |
| Build | teenager, four and a half heads |
| Stance | low coiled jump-ready crouch, square to camera |

155 puts him between Z at 152.4 and Maverick at 161.1, and just above Dahlia
at 150.0 — a younger half-brother who has outgrown his older sister, which is
an ordinary thing for a teenager to have done and reads better than standing
level with Cole at 147.

## Design

From the portrait: dark brown skin, pale platinum hair cut to the chin with a
single dark strand across the top, bright green eyes, round thin-rimmed
glasses, long dark brown lop ears hanging past the shoulders, a dark navy-black
jacket zipped to just under the mouth, and a small flat tired grin.

The ears are prosthetic — the user's "dilate and move robotically" — but the
prompt keeps them soft and dark as drawn and puts the machinery only in a hinged
collar at the base. Making the ears themselves metal would lose the portrait.

Legs are **normal human legs** — hip, thigh, a forward-bending knee, a straight
shin — rebuilt as heavy cyberware. The one animal part is the **foot**: long,
roughly half again a human foot, four close-set toes, soft dark pads.

The machinery is the point and it should be busy: overlapping armour panels, a
domed knee cap, **visible polished piston rods** sliding into cylinder housings
alongside the shin and behind the thigh, hydraulic lines between the plates,
exposed pivot bolts and rotary collars at the knee and ankle, heat vents on the
shin. Matte dark armour with the piston rods left bright so they read as moving
parts.

## The weapon

Three of them, worn across the small of his back with the handles jutting past
his hips.

The reference is a power tool mated to a sword, and the prompt says so rather
than describing an impression, because describing an impression is what produced
Mr. Stranger's wrong mask and three wrong takes of Z's gear. Its parts:

- a **bright orange motor housing** at the guard position, a rounded block like
  a cordless saw's body with a circular boss and bolt heads — the one part that
  has to survive at sprite scale
- a small **chrome latch** standing on top of it
- a long **angular slab sheath**, flat-sided, panel lines, round bolt dots
- a **red safety seal strip** down the cutting edge with a pull tab, meant to be
  torn off before use

Two black sheaths and one pale grey, identical orange housings. No text or logos
— the reference's labels are illegible at sprite scale and would come back as
noise.

## Still to do

The idle, once the base is accepted. The user's list for it: ears dilating and
moving robotically, agile in-place hops, scratching his head, tapping a foot
impatiently, adjusting his glasses with a glint. That is a lot of separate
events for one loop and will need the Mika treatment — most of it colour-only or
small, with one or two real beats.

## The staining is done in the pipeline, not by the generator

The first prompt was refused. Rather than rewording it to get the same picture
past the refusal, the base is now generated **clean** — `rennik_base_prompt_clean.txt`
— and the staining is applied here, in the same per-pixel pass that already does
the keying, floor-stripping, bleed removal and registration for every other
sprite in this project.

That is the better engineering answer regardless. Applied here it is controlled:
exact placement on the glove backs, the wrists and the jacket front, exact
coverage, exact value, matte and dry, clipped to the figure's own alpha and
multiplied against the existing cel shading so it sits *in* the fabric rather
than on top of it. Asking a generator for it gives none of that control and
would differ frame to frame across an animation, which is the thing that would
actually have broken the idle later.

Planned as `tools/rennik_stain.py`:

- mask the glove/hand region by skin-vs-glove colour, the cuffs by their frayed
  edge, the jacket front by the zip line
- lay down irregular blotches at a few scales, biased to the knuckles, the wrist
  openings and down the chest
- multiply rather than composite, so existing shadows stay darker than lit areas
- clamp to a matte dark rust-brown, no specular, no bright red, no drips
- apply the SAME mask to every frame of every clip, so he does not shimmer

## Take 1 — the legs did not fit

`ref/take1_legs_wrong.webp`. The face, ears, jacket and weapons all landed; the
legs did not. They came back as long, slim, tapering *human* robot legs — hip,
forward knee, straight shin, flat human foot with five spread toes on the
ground — with no hock anywhere.

The cause was a gap in the prompt, not a misreading of it. The anatomy was
described but **no length was ever given**, so the generator sized the legs like
an adult's: hip to ground came out close to twice the torso. Describing a
rabbit's leg does not constrain how long it is drawn.

The fix is a number, the same lesson as Vergil's head count. In a three-head
chibi the head is the top third, the torso the middle third and the legs the
bottom third, so **hip to ground is exactly one head height**, and the three
segments of the hare leg fold into a Z inside that. The thigh is stated as two
thirds of the head's width so they cannot taper to poles, and the hock is placed
explicitly at mid-leg height at the back, because "reverse-jointed" on its own
got drawn as an ordinary knee.

Two other things drifted in the same take and are now pinned:

- the jacket collar came back open at the throat with the neck showing, when it
  should be zipped to just under his mouth
- the three blades floated unattached at chest height, so they are now on a
  named harness at waist height, level with the jacket hem, with visible straps

## Take 2 — stumpy

`ref/take2_stumpy.webp`. The length fix worked and then overshot: at three heads
with legs of one head height he came back a toddler. The user's read was "he's
like a teenager, he should look bigger, he's stumpy", and that is correct.

Three heads was never right for him. Measured off the packed atlases, the cast
runs:

| | heads |
|---|---|
| Cole | 2.96 |
| Prime | 3.23 |
| Z | 3.72 |
| Guise | 4.72 |
| Maverick | 4.97 |
| the adults | 6.3–6.8 |

(The method finds the neck as the narrowest row in the upper body, so it fails
on anyone without a neck — Mira, Mika, Vergil and the Wings Husk all read ~1.9
and are excluded rather than believed.)

Three heads put him at Cole's build, a small child. A teenager belongs between
Z and Maverick, so he is now **four and a half heads, head at 22% of height,
head : torso : legs of 1 : 1.5 : 2**, with hip to ground at **two head
heights**. That also gives the hare leg's three segments room to read as a Z
instead of being crammed into one head, which should fix the natural look at
the same time as the age.

Still not fixed after two takes: **the hock**. Both takes drew a human leg —
thigh, forward knee, straight shin, flat foot — with plating on it. The prompt
now states outright that if the leg runs straight down from knee to ground it
is wrong, and describes the shank slanting back above the hock and the foot
slanting forward below it.

### In-game height: 155, settled

A pack-time number rather than a property of the artwork — `unit` in the
manifest is set by hand after packing, so it holds whatever the sheet comes
back at. 147 was chosen while he was framed as a child and left him level with
Cole. At 155 he sits between Z at 152.4 and Maverick at 161.1, and a little
above Dahlia at 150.0.

To apply once he is packed: `unit = median idle body px * 89.75 / 155`, written
to both `web/rennik_atlas.json` and `web/rennik_atlas.js` from the same parsed
object, since those two have desynced before when patched separately.

## Take 3 — and where I had it wrong

`ref/take3_legs_wrong.webp` — except the legs were not wrong, I was. Three
takes running I pushed a hare's hind leg with a backward hock, and three takes
running the user said it looked strange. It does: a hare hind leg under a
humanoid torso reads as a drawing mistake rather than as a design. The user's
call is normal human legs with a rabbit's **foot**, which keeps the codex
visible in the one place it can be read at sprite scale without the silhouette
going wrong.

I also had the machinery backwards. My prompt refused "exposed springs,
pistons, coils, shock absorbers or hydraulics" and asked for a smooth fitted
shell — the opposite of what was wanted. Pistons are now required and specified:
polished rods in cylinder housings, at least one per segment, left bright so
they read as moving parts against matte armour.

What take 3 did get right and is now locked: the four-and-a-half-head teenage
build, the collar zipped high with the grin above it, and the three blades on a
visible belt harness at waist height.

## Take 4 — the legs landed

`ref/take4_legs_right.webp`. Normal human structure, heavy overlapping plating,
visible piston rods in cylinder housings with yellow accent panels, hydraulic
lines, exposed pivot hardware, heat vents on the shin, and long four-toed
rabbit feet. This is the leg design; it is locked.

Two changes requested on top of it.

**Trousers.** The old wording — "the plating starts at the hip, right under the
jacket hem, no fabric between" — produced a bare stretch of thigh that reads as
briefs. He now wears fitted dark trousers with a visible waistband, the belt
harness buckled over them, ending in a hemmed cuff partway down the thigh with
the plating beginning below it: clothing deliberately tailored over prosthetics
rather than clothing that ran out.

**Stance.** No longer standing. A low coiled crouch, the instant before a jump:
knees deeply bent, head at about three quarters of standing height, weight
forward onto the toes of both long feet with the backs lifted, torso pitched
slightly forward, arms loose at knee height, head up and level. Still square to
camera, both feet on the same ground plane.

The piston detail pays for itself here — the rods are specified as **compressed
into their housings** under the load, which is what a loaded actuator actually
does and sells the crouch as coiled rather than merely low.

### A calibration note for pack time

A crouched base measures short. `bb_drawn.py` takes the median figure height,
so pinning `unit` off a crouch would scale him up and he would look oversized
the moment he straightened. Calibrate off the **head** instead: the prompt sets
the head at 22% of standing height, so standing height = head px / 0.22, and
`unit = (head px / 0.22) * 89.75 / 155`.

## Take 5 — the base, pending four fixes

`ref/take5_good_base.webp`. The crouch, the legs, the harness and the build all
landed. Four things asked for on top:

**The collar now covers his mouth.** It rises past the chin to about mid-nose,
so only nose, eyes and hair show. That removes the grin from the drawing, so
the expression note changed with it — it reads entirely from the eyes now:
lids slightly lowered, flat and a little amused. The grin is still him, it is
just behind the collar, which is a better fit for him anyway.

**One lens is a glint.** A hard flat white diagonal flash filling the lens on
the viewer's left, opaque, hiding that eye completely while the other shows
sharply. Specified as the flat anime glasses-flash with clean edges, not a soft
blur, because a gradient at sprite scale reads as a smudge.

**Trousers detailed and purpose-built.** The previous version only said
"fitted" and came back as plain black. They now carry articulated panelling and
darted seams over the hip and thigh, a flapped cargo pocket, thigh adjustment
straps with buckles, topstitching, and — the part that makes them *his* —
a reinforced cuff with press studs or a clamp ring that seals onto the top of
the armour plating, so the fabric and the machine join deliberately instead of
the fabric just stopping.

**Blades scaled down.** They were spanning nearly his full height. Now pinned
at one and a half head heights each, handle end to tip, reaching only a little
past his hips: short swords, closer to a machete than a katana. A number
rather than "smaller", for the same reason every other size in this file is a
number.
