# Five new characters — canon anchors and build order

Image mapping, confirmed:

| image | character | reference file |
|---|---|---|
| 1 | **Justarr** (two states) | `sprites/justarr/ref/justarr_both_states.jpg` |
| 2 | **Mr. Stranger** | `sprites/stranger/ref/stranger_concept.png` |
| 3 | **Z** | `sprites/z/ref/z_concept.jpg` |
| 4 | **Mika** | `sprites/mika/ref/mika_concept.jpg` |
| 5 | **Rennik** | `sprites/rennik/ref/rennik_concept.png` |

---

## 1. Justarr — *The Incredible Starbound Seeker of Absolute Justice*

**New to the file**: 0 mentions of "Justarr" or "Starbound". But she attaches
to canon that is already deep, and those anchors should be used rather than
invented around:

- **Cannibals are an established faction.** 185 mentions. `Desert Shade
  Cannibals` carry *"shuttle scrap"* and *"scavenged shuttle tech"*; there is
  a `Proper Cannibal` with a Mirror-Clone spec; Burham has a cannibal bite
  option.
- **The Shuttle already has cannibal ranks.** There is a boss described as
  *"Domineral Merger Idol, **the highest rank among the shuttle, an object of
  cannibal worship and prayer**"* — Cyberpsychosis, elite, 470 integ. And
  *"The Space Man — Fell From The Shuttle — Half-Eaten, Barely Alive"*, who
  *"fell from the same shuttle wreck this desert keeps producing."*
  **So "once a high cannibal at the Shuttle" is a position that exists.**
- **The WINGS virus is established** — `WINGS_VIRUS_CARRIERS = ["Vergil",
  "Felana", "Mira", "Angi", "Yaviel", "Burham"]`. **Justarr should be added to
  that list**, since her delusions of law and justice *are* the virus.

Her two states and the trick of her: the virus produces the delusion of
justice, and the delusion is what lets her eat. She believes choosing only
villains is her own restraint. It is the virus choosing for her.

**Two sprites**: her regular state and her transformed state.

## 2. Mr. Stranger — the highest-value sprite in the file

Measured across the tracker: **14 stage-ally appearances, more than any
other character.** lvl 120.

```
role: "SPF — The Stranger. No Name On File, No Name Offered"
ENGINES["Mr. Stranger"] = IMPRINT NODE — CHOIR-CORE // CHOIR-CORE_v∅
  (the only Choir soul engine in the world — blade-born, storm-forged)
• Form: NO WAFER. The node IS THE BLADE the storms were swinging; it is
  seated in the Mechanical Frame and held at the throat by the Golden Brace.
  Coatings: Frame-lock (Mrs. Stranger), Canticle-Lock (brace).

state RITUAL_PRESSURE: 0..100   // brace holds semiRitualized; +7/round
passive SEMI_RITUALIZED(){ @pressure<70 ; can_be_spoken_to }
fault FULL_RITUALIZATION(){ @pressure>=100 ; brace.snap ; blade_state=redline ;
                            ally/foe_unfiltered }
passive RITUAL_BREAKER(){ vs(target.ritualized) dmg×1.45 }
```

The concept art's bundle of blades is the right read: **the blades are the
engine.** Two elements the art does not yet show and the record demands —
the **Mechanical Frame** and the **Golden Brace at the throat**, which is
what holds him at semi-ritualized and can snap.

## 3. Z — Cole's team

New to the file. An engineer, **tall for a kid**, and she carries a
**pyrelite** (79 mentions — Cole's weapon type).

## 4. Mika — already canon, and deliberately understated

93 mentions. `soulEngineType: "realitybreaking"`, role **"Shuttle Manager"**,
8 stage-ally appearances — second only to Mr. Stranger.

A developer note in her record is explicit that this is a disguise:

> *"Her real power is deliberately hidden, and it stays hidden HERE too... What
> she actually is can be read off the Axiomlite, the reality-breaking engine,
> 640 HP on a civilian."*

**Her sprite should look like a shuttle manager and nothing more.** The art
— hoodie, phone, a little drone — is correct precisely because it is
underwhelming. Do not make her look powerful.

## 5. Rennik — Dahlia's half-brother

He has **one real mention**, and it is a good one:

> `blurb: "A corridor of Fractals packed so tight it is a single rendering —
> a screen. Dahlia on a stage. The real Burham in a chair at the side.
> **Rennik cutting toward them.**"`

So he is already in a stage, cutting toward Dahlia. (A second apparent hit
for "RABBT" was inside base64 image data — a false positive. The codex is
genuinely new.)

What he is: a hardened, traumatised kid. He was **in the fetus of GIGA**
during the battle, in **Dr. GIGA's** attempt to merge the two codex — which
she achieved but never finished. He has been traded between mercenary
companies in search of his younger sister, who he was promised back. His
codex is the **Giga R.A.B.B.T.**

**Dr. GIGA is established**: she has her own spec list, a comms director, an
`Audited` status (*"has read this target's full spec sheet aloud — minus
hit/dodge, clinical and total"*), and a field warning banner: *"A signature
matching Dr. GIGA is on the field. Cuff telemetry is compromised."*

**R.A.B.B.T. is why the art has rabbit ears.** That is the codex showing.

## Build order

1. **Justarr** — two base sprites (regular, transformed), then idles
2. **Mr. Stranger** — base, then idle
3. **Z**
4. **Mika**
5. **Rennik**

Plus the **Cole + Mira paired idle**, which packs as a role on one of them —
precedent is `namesin/together_idle`, keyed as Mrs Namesin's `hearing`.

## Records that should be written when these land

- add **Justarr** to `WINGS_VIRUS_CARRIERS`
- unit records for Justarr, Z and Rennik (none exist)
- Rennik's `Giga R.A.B.B.T.` codex, and the two-codex merge, which appear
  nowhere in the file yet

---

# JUSTARR — PROMPT 1A: regular state

**New chat. Attach `justarr_both_states.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

Measured on the concept: transformed is median luminance **159** with only
**15% dark**, the brightest art handled so far; the regular state is 83 and
27.5%. Both need grading down, the transformed much further.

```
Draw a full-body game sprite, on a plain white background, of the character
on the RIGHT of IMAGE A — the girl in the school uniform.

IGNORE THE LEFT FIGURE completely. That is the same person transformed, and
it is a separate image.

IMAGE B shows four characters from the game she belongs to. Match their
STAGING, COLOUR GRADE, LINEWORK and level of detail.

WHO SHE IS

A schoolgirl. That is the whole point of this sprite — she should look
completely ordinary, and slightly tired. Nothing about her should look
powerful or dangerous.

RULES:

1. KEEP HER DESIGN FROM IMAGE A — short dark hair with a magenta streak
   through the fringe and one stray strand standing up, violet-pink eyes, a
   navy school blazer worn open, white shirt, dark red bow tie, navy pleated
   skirt, black knee socks, brown loafers.

2. A SMALL TEAL STAR PIN at her collar. It is the only bright thing on her.

3. SCRAPED KNEES. Both of them, scabbed and recent, and a graze on one shin.
   She has been in a fight and did not change out of her uniform afterwards.
   Draw these clearly — they are the one hint that this is not an ordinary
   schoolgirl.

4. ONE THING IS WRONG, AND IT IS SUBTLE. In her eyes, tiny points of teal
   light sit in the pupils, like small stars very far away. Easy to miss.
   Nothing else about her is strange.

5. POSE. Standing, straight on, eye level, weight on one hip, one hand resting
   on that hip, the other hanging loose. A small closed-mouth smile — pleasant
   and a bit blank, the expression of someone being polite.
   Do NOT draw a T-pose. Do NOT draw a heroic or action pose.

6. COLOUR. Dark and muted like IMAGE B. The blazer and skirt are a deep,
   desaturated navy, nearly black in shadow. The shirt is a dull off-white,
   not bright. The ONLY vivid things are the teal star pin, the magenta
   streak in her hair, and the teal points in her eyes.

7. RENDERING. Clean cel shading, hard-edged shadow shapes, light from the
   upper left. Detail means STRUCTURE — blazer seams and lapels, the pleats
   of the skirt, the ribbing of her socks, the stitching on her shoes. Not
   texture: no speckle, no grain.

8. Taller than wide. Plain flat WHITE background, completely empty. No text,
   no second figure, no arrows.

CHECK: ONE figure only, the school uniform one; no magical-girl elements
anywhere; scraped knees clearly drawn; tiny teal stars in the pupils; the
uniform deep and desaturated, not bright; plain white background.
```

# JUSTARR — PROMPT 1B: transformed state

**Same chat, straight after 1A.**

The key idea: **a starfield is dark with light in it.** Her hair is literally
a galaxy, and the concept draws it as bright pastel. Making it genuinely
dark both lands the cast grade and makes it read more like what it is
supposed to be — a dark figure with things burning on it, which is the house
rule exactly.

```
Now her TRANSFORMED state — the figure on the LEFT of the first image.

Same character, same height, same camera distance and the same floor line as
the sprite you just drew, so the two can be laid over each other.

RULES:

1. KEEP THE DESIGN FROM THE LEFT FIGURE — enormous twin tails, a white and
   magenta armoured jacket with a high collar worn off the shoulders, a dark
   crop top with a teal star across the chest, bare midriff, white shorts
   with a magenta star buckle, armoured plating on both thighs and shins,
   armoured gauntlets, and ROLLERBLADES with magenta wheels. A long ribbon
   trails from her back.

2. THE STARFIELD IS DARK. This is the biggest change from the reference.
   Her twin tails and her ribbon are made of actual night sky — a deep
   near-black indigo, with small bright magenta and teal stars scattered
   through it and a faint band of dust. NOT pastel pink and mint. A starfield
   is dark with light in it, and that is what makes the lights read.

3. COLOUR. Dark and muted like the other characters in this game. The armour
   is an off-white that is grey in shadow, not glowing white. The dark parts
   of her kit are near-black. The ONLY vivid things are the stars in her hair,
   the teal star on her chest, the magenta trim and the wheels.
   Roughly two thirds of her should sit in shadow.

4. IT IS SLIGHTLY TOO CLEAN. Her armour is unmarked and spotless while every
   other character in this game is scuffed and worn — keep it that way, it is
   deliberate. But her KNEES are still scraped, the same grazes as her other
   sprite, showing through gaps in the plating. The costume is perfect and
   the girl inside it is not.

5. HER FACE. Confident, chin slightly raised, a bright closed-mouth smile.
   Her eyes are the same violet-pink, but now the teal stars in her pupils
   are large and clearly visible. She believes she is the hero of this.

6. POSE. Standing on the rollerblades, straight on, eye level, one hand on
   her hip and the other raised with the fingers spread near her shoulder —
   a presenting gesture, like someone who has announced herself.
   Do NOT draw a T-pose. Do NOT draw her skating or in motion.

7. RENDERING. Clean cel shading, hard-edged shadows, light from the upper
   left. Structural detail — armour panel lines, the join of each plate, the
   wheel trucks, the weave of the ribbon. Not texture, no speckle.

8. Same size in frame as the previous sprite. Taller than wide. Plain flat
   WHITE background, completely empty. No text, no second figure, no arrows,
   no sparkle effects filling the background.

CHECK: her twin tails are DARK night sky with bright stars in them, not
pastel; the armour is off-white and grey-shadowed, not glowing; two thirds of
her in shadow; the knees still scraped under the plating; large teal stars in
her pupils; same height and camera as the school-uniform sprite; plain white
background.
```

## Why the knees are in both

They are the join between the two sprites and the tell for what she is. The
costume is immaculate and the girl wearing it is scraped up — the delusion
is tidy, the person underneath is not. It also gives the two sprites a
shared detail to register against.

---

# JUSTARR — BOTH BASES ACCEPTED

| | sat | med lum | dark | edge@90 | aspect |
|---|--:|--:|--:|--:|--:|
| regular | 23.8% | 38.3 | 69.8% | **9.59** | 0.31 |
| transformed | 34.8% | 51.7 | 60.0% | 20.98 | 0.66 |

The dark-starfield call carried the transformed state from median luminance
**159 → 51.7** and from 15% dark to **60%**. Her 34.8% saturation runs over
the cast's 29% ceiling, which is accepted: the magenta is her signature and
she is 60% dark, so the house rule — a dark figure with things burning on it
— is holding. Regular is the cleanest-reading sprite in the project at 9.59.

---

# JUSTARR — PROMPT 2: regular idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_regular.png`. Run 2: same chat.**

She is a schoolgirl standing still. The clip should be almost boring — and
then there is one frame that is not.

**The wrong frame:** she blinks normally through the clip, but on frame 11
her eyes close and **the teal stars stay visible through the closed lids.**
One frame, no comment, never repeated. That is the virus, and it is the only
reason this idle exists rather than being a still image.

## PROMPT 2A — frames 1 to 8

```
I am giving you a character sprite. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4, left to right, top row
first.

Same character, same design, same colours, same rendering, same size and the
same floor line in every frame. Plain white background.

She is a schoolgirl standing still, a little tired, waiting for something.
She barely moves.

=== THE MOTION TABLE ===

FR | BREATH | ANTENNA STRAND | EYES        | SKIRT & BLAZER
 1 |   0    | lowest         | open        | settled
 2 |   0    | lowest         | open        | settled
 3 |   1    | starting up    | open        | settling
 4 |   2    | rising         | HALF-CLOSED | lifting slightly
 5 |   2    | up             | CLOSED      | lifted
 6 |   2    | up, tipping    | HALF-CLOSED | lifted
 7 |   1    | falling        | open        | falling
 8 |   0    | low            | open        | settling

BREATH is how far her shoulders and chest rise, 0 emptied and 2 filled. Very
small — a few pixels. Her feet, legs, head and hands do not move.

ANTENNA STRAND is the single stray hair standing up from her head. It bobs
with the breath but about three frames BEHIND it, and tips over slightly at
the top of its arc before falling.

EYES: a single slow blink across frames 4 to 6. The teal stars in her pupils
stay the same size throughout.

SKIRT & BLAZER lag behind the breath — the pleats and the blazer hem settle
a beat after her shoulders move.

=== WHAT MUST NOT CHANGE ===

Her stance, feet, legs, the hand on her hip, the hanging hand, her head
angle, her small closed-mouth smile, the scraped knees, the star pin, her
size and the camera distance. She does not step, turn, sway or shift weight.

=== FRAMES 1 AND 8 ===

Frame 8 runs into a second sheet continuing this, which loops back to frame
1. Frame 1 is the bottom of her breath and a calm frame.

Output: one image, 2 rows of 4, same scale and floor line throughout, plain
white background.
```

## PROMPT 2B — frames 9 to 16

**Same chat, straight after 2A.**

```
Now frames 9 to 16, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made. Copy it, then
carry on.

FR | BREATH | ANTENNA STRAND | EYES              | SKIRT & BLAZER
 9 |   0    | low            | open              | settling
10 |   0    | lowest         | HALF-CLOSED       | settled
11 |   1    | lowest         | **CLOSED — SEE BELOW** | settled
12 |   1    | starting up    | HALF-CLOSED       | settling
13 |   2    | rising         | open              | lifting
14 |   2    | up             | open              | lifted
15 |   1    | falling        | open              | falling
16 |   0    | low            | open              | settling

=== FRAME 11 IS THE IMPORTANT ONE ===

Her eyes are CLOSED in frame 11 — and the two small teal stars are STILL
VISIBLE, shining through her closed eyelids as if the lids were not there.

Draw them at the same size and position they occupy when her eyes are open.
Everything else about frame 11 is completely ordinary.

This happens once. It does not happen in any other frame, and nothing else
in the animation reacts to it.

=== THE LOOP ===

Frame 16 runs back into frame 1. Both are the bottom of her breath with her
eyes open and the antenna strand low. They must look like neighbours.

=== WHAT MUST NOT CHANGE ===

Stance, feet, legs, hands, head angle, smile, scraped knees, star pin, size,
camera — identical to the first sheet.

Output: one image, 2 rows of 4, plain white background.
```

---

# JUSTARR — PROMPT 3: transformed idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_transformed.png`. Run 2: same chat.**

The opposite of her regular idle. The twin tails are enormous and made of
night sky, so they carry the silhouette, and the stars inside them carry the
interior. Heavy lag on the tails — they are the biggest, slowest things on
her.

## PROMPT 3A — frames 1 to 8

```
I am giving you a character sprite. Draw an 8-frame idle animation of this
exact character, as a single image: 2 rows of 4, left to right, top row
first.

Same character, same design, same colours, same rendering, same size and the
same floor line in every frame. Plain white background.

She is standing on rollerblades, posing, pleased with herself. Her hair is
made of night sky and it drifts.

=== THE MOTION TABLE ===

FR | BREATH | TWIN TAILS   | RIBBON      | STARS       | CHEST STAR | BLADES
 1 |   0    | lowest       | low left    | 3 bright    | dim        | settled
 2 |   1    | still lowest | drifting    | 5 bright    | brightening| settled
 3 |   2    | starting up  | mid         | 2 bright    | bright     | tiny roll
 4 |   2    | rising       | rising      | 6 bright    | bright     | settled
 5 |   1    | still rising | high right  | 3 bright    | dimming    | settled
 6 |   0    | at the top   | falling     | 4 bright    | dim        | tiny roll
 7 |   0    | lagging up   | mid         | 2 bright    | dim        | settled
 8 |   1    | starting down| low left    | 5 bright    | brightening| settled

BREATH is small — shoulders and chest only, 0 to 2.

TWIN TAILS are the main motion. They are heavy and enormous, and they lag
about three frames behind her body. When she rises they hang for a beat
before following, and their tips keep travelling after the rest has stopped.
They sway as one mass, never flapping.

RIBBON floats behind her on its own slower rhythm, one full pass across
these 8 frames, curling as it goes.

STARS are the bright points inside the night-sky of her hair and ribbon.
A DIFFERENT few of them brighten each frame, as listed. Never the same ones
twice. The rest stay faint. The starfield itself does not move — only which
stars are lit.

CHEST STAR is the teal star on her top. It brightens and dims as listed, on
its own rhythm, out of step with everything else.

BLADES: "tiny roll" means the wheels shift a few pixels and she corrects her
balance. Her feet stay in the same place.

=== WHAT MUST NOT CHANGE ===

Her pose, the raised hand, the hand on her hip, her head angle, her smile,
the armour plating and all its panel lines, the scraped knees showing through
the gaps, her size and the camera distance. She does not skate, step or turn.

=== FRAMES 1 AND 8 ===

Frame 8 runs into a second sheet, which loops back to frame 1. Frame 1 is
calm, with the tails at their lowest.

Output: one image, 2 rows of 4, same scale and floor line throughout, plain
white background.
```

## PROMPT 3B — frames 9 to 16

**Same chat, straight after 3A.**

```
Now frames 9 to 16, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made — same breath,
same tail position, same ribbon. Copy it, then carry on.

FR | BREATH | TWIN TAILS    | RIBBON      | STARS      | CHEST STAR | BLADES
 9 |   1    | starting down | low left    | 5 bright   | brightening| settled
10 |   2    | falling       | drifting    | 2 bright   | bright     | tiny roll
11 |   2    | falling       | mid         | 6 bright   | bright     | settled
12 |   1    | nearly down   | rising      | 3 bright   | dimming    | settled
13 |   0    | lagging down  | high right  | 4 bright   | dim        | tiny roll
14 |   0    | lowest        | falling     | 2 bright   | dim        | settled
15 |   1    | lowest        | mid         | 5 bright   | brightening| settled
16 |   0    | lowest        | low left    | 3 bright   | dim        | settled

Same rules. The tails still lag three frames behind the body. A different few
stars light each frame. The chest star keeps its own rhythm.

=== THE LOOP ===

Frame 16 runs back into frame 1. In both, the breath is at its bottom, the
tails are at their lowest and the ribbon is low on the left. They must look
like neighbouring frames.

=== WHAT MUST NOT CHANGE ===

Pose, hands, head angle, smile, armour, panel lines, scraped knees, size,
camera — identical to the first sheet.

Output: one image, 2 rows of 4, plain white background.
```

---

# JUSTARR — PROMPT 4: the transformation (one-shot, 16 frames)

**Run 1: new chat, attach BOTH `ACCEPTED_regular.png` and
`ACCEPTED_transformed.png`. Run 2: same chat.**

Frame 1 is exactly the regular sprite; frame 16 is exactly the transformed
one, so the clip can hand off to either idle.

**Frame 13 is the point of the whole thing.** For one frame the
transformation is not heroic — her head drops, her mouth opens too wide, and
the stars in her eyes go out, leaving them black. Then she catches herself
and the smile comes back.

That is the virus. Everything else in this clip is the delusion: tidy,
triumphant, exactly like a magical girl should look. One frame is the truth,
and it is gone before anyone is sure they saw it. Her record is a girl whose
sense of justice is a symptom and who believes her restraint is a choice —
this is that, in a single frame.

## PROMPT 4A — frames 1 to 8

```
I am giving you two sprites of the same character. IMAGE A is her normal
state. IMAGE B is what she transforms into.

Draw the first half of a transformation from A into B: 8 frames as a single
image, 2 rows of 4, left to right, top row first.

FRAME 1 IS EXACTLY IMAGE A. Copy it.

Same camera, same scale, same floor line, same plain white background in
every frame. She stays standing in the same spot throughout — this is a
transformation, not a move.

=== THE BEATS ===

FRAME 1  Exactly IMAGE A. The schoolgirl, hand on hip, nothing happening.
FRAME 2  She goes still and straightens. The stray antenna hair SNAPS
         upright. Her eyes widen.
FRAME 3  The teal stars in her pupils flare and grow until they fill both
         irises. The star pin at her collar lights.
FRAME 4  Light runs out from the pin along the seams of her blazer, tracing
         every seam and lapel like a circuit.
FRAME 5  The uniform comes apart along those seams — the blazer and skirt
         breaking into small star-shaped fragments that lift away from her.
         Underneath, the dark bodysuit of IMAGE B is already there.
FRAME 6  The fragments scatter and fade. Her hair ERUPTS: night sky pours
         out of it, dark indigo full of stars, flooding upward and outward.
FRAME 7  The twin tails shoot out to half their length, whipping, trailing
         stars. Her feet leave the ground by an inch.
FRAME 8  The tails reach full length and begin to fall under their own
         weight. She is mid-air, body bare of armour except the bodysuit.

=== RULES ===

She does not step, turn or lunge. She stays in the same place in frame.

The starfield in her hair is DARK — near-black indigo with bright magenta
and teal stars in it — never pastel.

The light builds every frame from 2 to 8.

Output: one image, 2 rows of 4, plain white background.
```

## PROMPT 4B — frames 9 to 16

**Same chat, straight after 4A.**

```
Now frames 9 to 16 — the second half, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made. Copy it, then
carry on. FRAME 16 MUST BE EXACTLY IMAGE B.

=== THE BEATS ===

FRAME  9  Redraw of frame 8. Mid-air, tails at full length and falling,
          no armour yet.
FRAME 10  Armour plates fly in from off-frame and LOCK ON: the white and
          magenta shoulder pieces and the high collar first.
FRAME 11  The gauntlets snap closed over both forearms. The crop top and the
          white shorts form, and the magenta star buckle locks at her waist.
FRAME 12  Thigh and shin plating clamps on. Her knees are still scraped and
          the grazes show through the gaps in the armour.
FRAME 13  **THE WRONG FRAME.** Her feet touch down. For this one frame she
          is NOT heroic: her head drops forward, her mouth opens too wide,
          and the stars in her eyes GO OUT — both eyes flat black. Her
          raised hand is half-curled, like something about to take hold.
          Everything else is already the finished costume.
FRAME 14  She catches herself. Head coming back up, mouth closing, the teal
          stars relighting in her eyes.
FRAME 15  The rollerblades assemble around her feet, the last piece. Chin
          lifting, the smile returning.
FRAME 16  Settled. Exactly IMAGE B — pose, hand on hip, raised hand, smile,
          tails, ribbon. The animation ends here and holds.

=== RULES ===

FRAME 13 IS A SINGLE FRAME. It is not built up to and it is not referred to
again. Frames 12 and 14 are both completely normal. Someone watching at speed
should not be sure they saw it.

Her knees stay scraped in every frame from 12 onward.

Same position, same scale, same floor line, plain white background.

Frame 16 must match IMAGE B exactly, because the animation ends there.

Output: one image, 2 rows of 4, plain white background.
```

---

## Justarr's two idles, built

```
python3.13 tools/justarr_idle_build.py  reg | trans
python3.13 tools/justarr_idle_export.py reg | trans
```

| | regular | transformed |
|---|--:|--:|
| silhouette median | 22.7 | 53.6 |
| max | 57.2 | 68.5 |
| CoV | 0.55 | **0.22** |
| sheet join | 57.2 | 39.2 |
| loop join | 46.7 | 57.3 |
| interior median | 25.4 | 26.5 |
| colours after lock | 58 | 92 |
| edge density @90 | 18.48 | 19.69 |
| timing | 16 × 200 ms = 3.20 s | 16 × 170 ms = 2.72 s |

The transformed idle needed nothing: its body height was stable at 0.7% and
its width travels **9.4%** as the twin tails swing, which is the clip.

### The regular idle took three fixes, and two of them were mine

It first measured a silhouette **max of 170.8 with CoV 1.21** — unusable.

**1. The anchor was wrong.** Her body leans relative to her feet frame to
frame: frame 1 spans x 223–372 and frame 3 spans 194–345, a **28 px lean on
a 150 px figure**. Anchoring on the foot band threw the body around. Tested
three anchors:

| anchor | max | CoV |
|---|--:|--:|
| foot band | 170.8 | 1.21 |
| **figure centroid** | **78.7** | 0.95 |
| bbox centre | 78.7 | 0.83 |

**2. There was a scale step, not a breath.** Heights ran 504, 505 then
dropped to ~482 for the rest of sheet 1, and 505, 504, 505 then ~481 for
sheet 2 — a 5% jump at frames 3 and 12. The requested breath was not drawn
at all. Normalising and imposing the curve took it to 73.1.

**3. My normalisation was wrong too.** I scaled height only, which kept the
original width and left her the wrong aspect. The generator had drawn her at
two different *overall* scales, so it needs a **uniform** resize first, then
the breath as a vertical stretch on top. That took max **73.1 → 57.2**,
under the ceiling.

**4. Then the breath came out again.** The imposed 14 px breath made her
*bounce*: anchored at the feet, a taller frame lifts her head up the frame.
She is a schoolgirl standing still, so the added breath was wrong in the
first place. Removing it:

| | with breath | without |
|---|--:|--:|
| crown travel | 15 px | **2 px** |
| height range | 3.1% | **0.4%** |
| silhouette median | 22.7 | **17.4** |

The uniform scale normalisation still runs — that removes the generator's
real 5% scale step. Only the invented breath is gone, and her body now holds
level while the clip is carried entirely by her eyes.

CoV 0.64 remains well above the usual 0.35 and is left alone: this is a
nearly motionless idle whose only real event is frame 11, so the steps are
inherently uneven.

### Timing: the eye shine holds

The clip runs at a flat 200 ms **except across the blink at frames 10–12**,
where the stars stay lit through her closed lids:

```
frames 1-9, 13-16   200 ms
frame 10            260 ms   easing in
frame 11            460 ms   THE SHINE
frame 12            260 ms   easing out
                    3580 ms total
```

At a flat 200 ms the one event in the animation went past before it could
register. **Her first blink, at frames 4–6, deliberately stays at normal
speed** — the contrast between an ordinary blink and a slow one is what makes
the second read as wrong rather than as a stylistic flourish.

### Lesson worth keeping

**Check the anchor against the art before trusting the number.** Three
registration strategies now exist across this project — boot band, ground
shadow, content bbox — and a fourth, the figure centroid, was needed here
because she leans. The step metric cannot tell "the character moved" from
"I registered it badly", and on this clip it read 170 for the second one.

---

# JUSTARR — KEYED IN

Three clips, packed and cast. Her transformation needed no custom wiring:
the sprite feed's own tables already describe it.

```js
const HOLD_LAST = new Set(["down","death","ragdoll","ritualized","hearing"]);
const AFTER = { death:"dead", ritualized:"crowned", cyberpsychosis:"unchained" };
```

So `ritualized` plays once and freezes, and `crowned` takes over as the
loop. That maps exactly onto what she is:

| role | clip | what it is |
|---|---|---|
| `idle` | `justarr_idle` | the schoolgirl, standing still |
| `ritualized` | `justarr_ritualized` | the transformation, one shot |
| `crowned` | `justarr_transformed_idle` | the Starbound state, looping |

Packed: cell 141x198, 7x7 grid, 48 unique cells, 0 deduped, atlas 0.54 MB
(0.72 MB as base64). Tracker 38.47 MB, unchanged to two decimals. 20 cast
entries, 93 clips keyed. All 91 script blocks pass `node --check`.
`bb_audit_keys.py` matches all three by image content at 0.021–0.023,
inside the correct-match band of 0.008–0.03.

## The transformation sheet fought back

Three of the four corrections in `justarr_transform_build.py` are about the
sheet rather than the animation, and the first is new to this project.

**Cross-cell bleed.** The figures are drawn past their cell boundaries, so
neighbouring frames leak into each other — 1756 px of frame 8's left tail
sits inside frame 7's cell, and frame 6's antenna crosses up into frame 2.
Measured raw, that put frame 2's "feet" 18 px below frame 1's and made frame
7 exactly one cell wide. Two rules clean it: drop any component touching a
cell border that is not the figure, and drop any component lying entirely
below the figure's lowest row. Her own shatter shards float free *inside*
the cell, so both rules leave them alone.

**Nothing on the body holds still.** The foot band tracks the cyan thruster
flames once they light at frame 9; the centroid swings as the twintails
bloom, which takes her width from 166 to 358 px — a 67% change. Her face is
the only constant, and it is found by skin colour.

**Except on one frame.** At frame 13 her eyes black out and her mouth opens,
which breaks her face into pieces too small to find. Her bare legs are
detectable in all 16 frames and track the face to within 8 px, so frame 13's
face is recovered as frame 14's face displaced by the difference between the
two frames' leg centroids — giving 180.1 against a true value near 179.

A first pass appeared to work by accident: with a loose cut-off the detector
silently picked her **midriff** on that frame, which happens to sit on her
midline about 1 px from the right answer. Tightening the cut-off made the
failure visible so it could be handled on purpose.

## Timing carries the story

One shot, 2950 ms, three accelerations and two holds:

| frames | ms | |
|---|--:|---|
| 1–2 | 260 / 180 | standing in uniform, then registering it |
| 3–4 | 140 / 160 | the star lights, the wireframe climbs |
| 5–8 | 90–110 | the uniform SHATTERS, the hair blooms — fastest run in the clip |
| 9–12 | 120–130 | thrusters light, the regalia assembles |
| **13** | **420** | **THE SURGE** — eyes blacked out, mouth open |
| 14–16 | 160 / 150 / 600 | she comes back and settles |

Frame 13 holds three times longer than anything around it because it is the
one frame that says the delusion is driving, not her.

## Her idle, after the notes

Two fixes, both requested:

1. **Less bouncy, held level.** The imposed breath came out (`AMP` 14 → 0).
   Anchored at the feet, a taller frame lifts her head up the frame, which
   reads as bouncing — wrong for a schoolgirl standing still. Crown travel
   15 px → 2 px, height range 3.1% → 0.4%. The uniform scale normalisation
   stays; it removes the generator's real 5% scale step.
2. **Slower on the eye shine.** Frames 10–12 stretched to 260 / 460 / 260
   against 200 ms elsewhere. Her *first* blink (frames 4–6) deliberately
   stays at normal speed: the contrast is what makes the second read as
   wrong rather than as a stylistic choice.

Then: *"its still kinda clipping to the top of the frame."* Nothing was
actually cut — row 0 held no ink in any frame — but she sat 6 px from the
top edge of a 487 px frame, a 1.2% gap where the rest of the cast runs
2.5–7%, the tightest in the project. The export crop is now asymmetric,
34 px above and 10 px elsewhere, putting her at **6.6%**, level with
Maverick's 6.9%.
