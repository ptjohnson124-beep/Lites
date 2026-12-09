# Temper Husk

## What the canon gives us

There is **no Temper Husk in the tracker.** The husks that exist are glitch,
choir, wings, cantor, fear, demon, artillery and crew. This one is new and
the concept art defines it.

What the file does establish, and what this has to be consistent with:

**A husk is a burned-out Ritualized remnant.** Catalogued `cat:"Angel"`.

> **Cantor Husk** — *"burned-out Ritualized remnant. Whatever Cantor this
> used to be, the person's long gone. The output isn't."*
>
> **Glitch Husk** — *"corrupted WINGS-signal remnant. Barely holding a shape.
> The signal keeps trying to finish a sentence it started decades ago."*
> `virtualized: true`
>
> **Render Shard** — *"off anything virtualized or husked — a piece of a
> thing that was drawn rather than born."*

**"Temper"** appears twice, neither as a creature: the Reformist Smith's
`TEMPER` ability (*"doesn't just fix what broke, it makes it better than it
was"* — restores real exo plate) and the `ANCESTOR_TEMPERED` engine
refinement.

## What the art shows

`sprites/temper_husk/ref/temper_husk_concept.jpg`

A huge pale feathered angel-thing, hunched with its wings wrapped around
itself. Built out of dead consumer hardware:

- a **CRT monitor** worn at the chest, screen reading **GAME OVER**
- a second monitor-head up top, between two heavy black curved horns
- a blue **camera** and a white round **lens-eye** flanking it
- a red **game controller** gripped in clawed hands
- a **screwdriver**
- a retro **games console** and scattered **cartridges**
- **cables** everywhere, looping loose
- bird **talons**, and a long pink tongue or viscera trailing from the mass

**GAME OVER is the whole character in two words** — the husk rule says the
person is gone and the output isn't, and this one is still displaying.

Thematically it sits between two existing designs: **Evie's ritualized
form** (a CRT where her head should be) and **Angi** (a weapon built out of
gaming hardware). That is a reason to keep it, not a problem.

## Measured against the cast

| | husk art | cast | |
|---|--:|---|---|
| median luminance | **135** | 37–81 | far too light |
| dark share | **15.7%** | 34–94% | far too light |
| saturation | 29.6% | 11–29% | at the ceiling |
| contrast | 55.3 | 20–66 | fine |
| colours @800 | 3269 | 150–647 | palette lock handles it |
| edge density @90 | **18.81** | under 22 | **already fine** |

The detail level is not the problem, which is unusual and worth noting — the
density and busyness of this piece survive the shrink. **Brightness is the
only real deviation**, and it is the same correction Angi needed.

## Build order

1. base sprite ← current
2. idle — two 2×4 sheets, via `tools/angi_idle_build.py`'s pattern
3. keyed into the tracker, and a bestiary entry written for it

## Open question, not blocking

Nothing in the file connects "Temper" to this design. It may want a record
of its own once the sprite exists, saying what tempered thing burned out to
leave it.

---

# PROMPT 1 — Temper Husk, base sprite

**New chat. Attach `temper_husk_concept.jpg` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B. Nothing else.**

Built on the pattern that landed Angi after ten tries: short prompt, the
design shown rather than described, the cast attached as the style anchor.

```
Draw a full-body game sprite of the creature in IMAGE A, on a plain white
background.

IMAGE B shows four characters from the game it belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail. It has to look like it
belongs in that line-up.

Keep IMAGE A's design exactly. Only the staging and the colour change.

RULES:

1. STAGING — straight on, eye level, flat camera, exactly like IMAGE B. No
   low angle, no perspective. Full body, head to feet, nothing cropped.

2. POSE — standing on its bird talons, hunched forward, wings half-wrapped
   around itself the way they are in IMAGE A. Heavy and settled, taking its
   own weight. Not flying, not rearing up.

3. MAKE IT MUCH DARKER. This is the big change. IMAGE A is a pale, bright,
   rainbow-coloured piece and the game it is going into is grim and worn.
     - the feathers go from white to a dirty grey-brown, lit on top and
       deeply shadowed underneath
     - roughly two thirds of the creature sits in shadow
     - the bright cables lose most of their colour — dull them to muddy
       blues and ochres
     - the only things that stay vivid are THE GLOWING CRT SCREEN and one or
       two small hardware indicator lights
   Everything else is muted and filthy.

4. THE SCREEN IS THE FACE. The CRT at its chest is the brightest thing in
   the image by a wide margin — a sickly green glow reading GAME OVER. It
   should be the first thing anyone's eye lands on.

5. KEEP THE HARDWARE, exactly as in IMAGE A: the chest CRT, the monitor-head
   above it, the blue camera, the round white lens-eye, the red controller
   in its claws, the console, the scattered cartridges, the loose cable
   loops, the screwdriver. Scuffed, dusty, dead.

6. KEEP the two heavy black curved horns and the long pink tongue trailing
   from the mass.

7. RENDERING — clean cel shading. Large flat areas with hard-edged shadow
   shapes, light from the upper left. Detail means STRUCTURE: feather edges,
   panel lines, cable runs, the grille of the monitor. It does NOT mean
   texture — no speckle, no grain, no mottling over every surface.

8. Line weight varies: heavy on the outer silhouette, finer inside.

9. Background plain flat WHITE, completely empty. No signature, no text
   anywhere except GAME OVER on the screen itself.

CHECK: straight-on camera; standing on talons; mostly dark and muted; the
CRT is clearly the brightest thing; all the hardware from IMAGE A is
present; clean surfaces not textured; plain white background.
```

---

# IT IS ANGI'S HARDWARE RUNNING PAT'S WHEEL

New canon: the husk comes from **Angi and Pat, out of their frequency.**
That explains the whole design, and it decides what the screen says.

**Pat** — `"Formerly Nameless — Voltlite, Skates, Hundreds Of Junk Knives,
One Lucky One"`, Mortal (Verge-affected), `ico:"bolt"`:

> **WHEEL OF LUCK** — *"Metaphysical, not mechanical — a real spin, a real
> range of outcomes from a genuine jackpot straight down to snake eyes that
> hurt her instead. She doesn't control the wheel. She just rides whatever it
> lands on."*
>
> **THE LUCKY KNIFE** — *"Not one of the hundreds — the one she keeps
> separate. It's never once actually failed her, for reasons she won't fully
> explain."*
>
> *"Her Soul Engine is metaphysical rather than mechanical — a real Wheel of
> Luck, spun rather than calculated. A genuine thrill-seeker, the kind who
> does incredibly reckless stunts because the alternative is standing still."*

So: **Angi gives it the hardware, Pat gives it the gamble.** The screen is
not flashing random words — it is a gambling machine that already lost. That
is where RISK and FEELING LUCKY come from, and it sets the whole vocabulary:
`GAME OVER`, `RISK`, `FEELING LUCKY?`, `SNAKE EYES`, `JACKPOT`,
`INSERT COIN`, `CONTINUE?`, `NO CREDITS`.

`GAME OVER` and `NO CREDITS` are the husk rule — the person is gone, the
output isn't. `JACKPOT` and `SNAKE EYES` are Pat's wheel, verbatim.

## Base sprite accepted, first try

`sprites/temper_husk/ref/ACCEPTED_husk_base.png`

| | concept | accepted | cast |
|---|--:|--:|---|
| saturation | 29.6% | **18.3%** | 11–29 ✓ |
| median luminance | 135.0 | **59.0** | 37–81 ✓ |
| dark share | 15.7% | **59.2%** | 34–94 ✓ |
| edge density @90 | 18.81 | **18.07** | under 22 ✓ |

Every cast metric passes. The brightness correction was the only thing it
needed and one pass did it.

---

# PROMPT 2 — the idle (16 frames, two 2×4 sheets)

**Run 1: new chat, attach `ACCEPTED_husk_base.png`. Run 2: same chat.**

Unlike Angi, this one should be **loud**. She is a person holding herself
still; this is a creature, and it breathes, ruffles and twitches. Angi's
idles run a silhouette median around 34; this should sit higher, nearer 45,
and the ceiling is 70.

The screen is the second animation running inside the first.

## PROMPT 2A — frames 1 to 8

```
I am giving you a sprite of a creature. Draw an 8-frame idle animation of
this exact creature, as a single image: 2 rows of 4, left to right, top row
first.

Same creature, same design, same colours, same rendering, same size and the
same floor line in every frame. Plain white background.

This is a big, heavy, living animal, and it never stops moving. It breathes
hard, its feathers ruffle, its head twitches, its tongue swings. Animate it
generously — this should feel alive, not posed.

=== THE MOTION TABLE — follow it frame by frame ===

FR | BREATH | HEAD        | WINGS      | TONGUE      | SCREEN         | CLAWS
 1 |   0    | lowest      | settled    | far left    | GAME OVER      | still
 2 |   1    | low         | settling   | left        | GAME OVER      | twitch
 3 |   2    | rising      | starting up| centre-left | RISK           | grip
 4 |   3    | up          | rising     | centre      | RISK           | grip
 5 |   4    | highest     | rising     | centre-right| FEELING LUCKY? | twitch
 6 |   4    | up, tilt R  | at the top | right       | FEELING LUCKY? | still
 7 |   3    | dropping    | lagging up | far right   | SNAKE EYES     | twitch
 8 |   2    | low         | falling    | right       | SNAKE EYES     | grip

BREATH is how far its whole chest and body swell, 0 emptied out and 4 full.
Its shoulders rise, its chest widens and the feathers across its front lift
and separate as it fills. This is a big visible breath, not a subtle one.

HEAD is the horned monitor-head on top. It rises and falls with the breath
but a beat behind it, and it tilts and twitches like a bird's.

WINGS lag about three frames behind the breath — they are heavy. When the
body rises, the wings stay low for a beat and then follow, and the long
feathers at their edges trail and settle after the wing itself stops.

TONGUE is the long pink tongue hanging from the mass. It swings slowly
across, one full pass over these 8 frames, like a heavy rope — it lags, it
overshoots at the ends, and it never moves in the same frame the body does.

SCREEN is the CRT at its chest. Change the text exactly as listed, held for
two frames each so it can be read. The text is bright sickly green on a dark
screen, with scanlines and a flicker.

CLAWS are the hands on the red controller. "grip" means the fingers close
tighter, "twitch" means one or two fingers jump, "still" means no change.

=== WEIGHT ===

Everything heavy lags and overshoots:
  - the wings lag the body, and the feather tips lag the wings
  - the tongue swings like a weighted rope and overshoots at each end
  - the loose cables sway, and sag more deeply when the body drops
  - the camera and the console hanging off it swing slightly, always late
  - the cartridges lying ON THE GROUND never move at all

Nothing floats. Nothing snaps instantly into position.

=== WHAT MUST NOT CHANGE ===

Its stance on both talons, its position on the floor line, the hardware and
where it all sits, its size and the camera distance. It does not step, turn,
walk or lift off.

=== FRAME 1 AND FRAME 8 ===

Frame 8 runs into a second sheet continuing this animation, which loops back
to frame 1. Frame 1 is the bottom of the breath.

Output: one image, 2 rows of 4, same scale and floor line throughout, plain
white background.
```

## PROMPT 2B — frames 9 to 16

**Same chat, straight after 2A.**

```
Now frames 9 to 16 of the same animation, same format, 2 rows of 4.

FRAME 9 IS A REDRAW OF FRAME 8 from the sheet you just made — same breath,
same wing position, same tongue position. Copy it, then carry on.

FR | BREATH | HEAD        | WINGS       | TONGUE      | SCREEN      | CLAWS
 9 |   2    | low         | falling     | right       | INSERT COIN | grip
10 |   1    | low, tilt L | falling     | centre-right| INSERT COIN | twitch
11 |   0    | lowest      | settling    | centre      | JACKPOT     | still
12 |   0    | lowest      | settled     | centre-left | JACKPOT     | twitch
13 |   1    | rising      | still low   | left        | CONTINUE?   | grip
14 |   2    | rising      | starting up | far left    | CONTINUE?   | grip
15 |   1    | dropping    | lagging     | left        | NO CREDITS  | twitch
16 |   0    | lowest      | settling    | far left    | NO CREDITS  | still

Same rules. Wings lag three frames behind the breath. The tongue completes
its swing back and overshoots at the far left. The screen text changes every
two frames as listed.

ON FRAME 11 ONLY, the screen also shows a small spinning wheel beside the
word, mid-spin.

=== THE LOOP ===

Frame 16 runs straight back into frame 1. In both, the breath is at its
bottom, the head is lowest and the tongue is at the far left. They must look
like neighbouring frames, not a cut.

=== WHAT MUST NOT CHANGE ===

Stance, floor line, hardware, size, camera — identical to the first sheet.

Output: one image, 2 rows of 4, same scale and floor line as the first
sheet, plain white background.
```

---

## The idle, built

```
python3.13 tools/husk_idle_build.py
python3.13 tools/husk_idle_export.py
```

### A third registration method

| character | stance | anchor |
|---|---|---|
| Maverick | stands | boot centroid |
| Angi | floats | ground shadow |
| **Temper Husk** | stands on talons, no shadow drawn | **talon band, bottom-centre** |

Its feet never move — 435–442 px across all sixteen frames — so the talons
are a reliable anchor.

### The breath was drawn, then amplified

Unlike Angi's float, the breath was genuinely there: figure height climbed
426 → 438 across sheet 1 and width 354 → 417 as the wings and chest feathers
spread with it. But it was under-delivered and mismatched at the loop —
**frame 16 came back the shortest frame (416 px) while frame 1 sits
mid-breath (427)**, though both were specified as the bottom of the breath.

So the intended curve is imposed and amplified, scaling each frame
vertically about its own talons, which is what a chest filling actually does
to an outline:

| | drawn | after |
|---|--:|--:|
| height range | 416–438 | **416–458** |
| as % of figure | 5.1% | **9.7%** |

### Result

| | value |
|---|--:|
| silhouette median | 25.9 |
| max | 40.8 |
| CoV | 0.24 |
| sheet join | **19.0** |
| loop join | **40.8** |
| interior median | 32.3 |
| colours after lock | 83 |
| edge density @90 | **15.37** — the cleanest sprite in the project |
| | 16 frames × 150 ms = 2.4 s |

150 ms rather than Angi's 200/220 because this is a live animal, not a person
holding still. Each screen word is held two frames, so every word gets 300 ms
— enough to read at a glance.

**Interior motion (32.3) exceeds silhouette (25.9)**, which is right for this
one: the screen cycling through Pat's wheel is the point, and interior motion
costs nothing against the acceptance metric.

### The loop join is the weak spot, and it is not the breath

40.8, the largest step in the clip. Amplifying the breath did not move it,
because the mismatch is in the **wings**: frame 16 is 399 px wide against
frame 1's 354, so the feathers are still spread when they should have
settled. Vertical scaling cannot fix a horizontal mismatch.

Under the 70 ceiling and comparable to Angi's ritualized idle at 45.8, so it
was not worth another generation — but if the loop ever reads as a hitch,
the fix is a redrawn frame 16 with the wings closed, not a post-process.
