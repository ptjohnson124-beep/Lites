# Mika — Shuttle Manager

93 mentions. **8 stage-ally appearances, second only to Mr. Stranger.**

```
unit({ name:"Mika", soulEngineType:"realitybreaking", role:"Shuttle Manager"
  /* Her real power is deliberately hidden, and it stays hidden HERE too —
     role prints on the unit card, so a parenthetical saying "something is
     being kept from you" was doing the exact opposite of what it described.
     What she actually is can be read off the Axiomlite, the reality-breaking
     engine, 640 HP on a civilian... */ })
```

> *"Mika's real power stays hidden (the number shown is what she lets people
> see)"*

The unit card even prints `(true power hidden)` beside her name, and the
comment above is the author catching themselves hinting and stopping.

**That rule governs the sprite.** Her art has one job and it is a negative
one: give nothing away. No aura, no glow, no ominous staging, nothing that
whispers "there is more here." She is a logistics worker with a phone and a
work drone, and that is the whole read. The concept art is correct precisely
because it is underwhelming — a bored kid in an oversized coat.

This makes her the only character in the cast whose sprite succeeds by being
the least dramatic thing on the field.

## What the concept gives

Chin-length pale green hair with a long swept fringe; a dark headset band
over one ear and round the back of the skull; violet eyes with heavy lower
lashes, bored; **a barcode tattooed on her cheek with a serial beneath it**;
a big oversized grey technical anorak with a tall funnel collar, GREEN
piping along every seam, a green cross-hatch mark on one sleeve and a zip
chest pocket; dark leggings; a slim phone in one hand, the other in the
pocket; and a floating spherical **work drone** with a single dark camera
lens, a yellow sensor ring, projecting a pale blue holographic cone with a
little emoticon in it.

## Height

A young adult who holds an administrative post. Targeting around **166**,
just under Mrs Namesin's 167.8 at the bottom of the adult band — set at pack
time from the measured body with `bb_drawn.py`.

---

# PROMPT — Mika, base sprite

**New chat. Attach `sprites/mika/ref/mika_concept.png` as IMAGE A and
`sprites/CAST_STYLE_REFERENCE.png` as IMAGE B.**

```
Draw a full-body game sprite of the green-haired girl in IMAGE A, on a
plain white background.

IMAGE B shows four characters from the game she belongs to. Match them in
STAGING, COLOUR GRADE, LINEWORK and level of detail.

THE MOST IMPORTANT THING ABOUT THIS CHARACTER: she must look ORDINARY.
She is a shuttle manager — an office worker who runs freight schedules. She
is the least dramatic person in this game and the picture has to say so.
✗ NO aura, NO glow around her, NO energy, NO power effects.
✗ NOTHING ominous, NOTHING mysterious, NO dramatic shadow on her face.
✗ She is not posed heroically and she is not posed threateningly.
If she looks impressive, the drawing is wrong.

RULES:

1. STAGING — STRAIGHT AT THE VIEWER, eye level, flat camera, BOTH SHOULDERS
   SQUARE TO THE FRONT, like every figure in IMAGE B. Full body, head to
   feet, nothing cropped. ✗ No three-quarter turn.

2. POSE — slouched and unbothered. Weight on one leg with the hip dropped,
   the other knee slightly bent. Shoulders a little rounded. She is looking
   DOWN at the phone in her hand, not at the viewer. She is at work and she
   is bored.

3. KEEP EXACTLY FROM IMAGE A:
     - chin-length PALE GREEN hair with a long fringe swept across one eye
     - a dark HEADSET BAND over one ear and round the back of her head,
       with a pale strap detail on it
     - violet eyes with heavy lower lashes, half-lidded
     - A BARCODE TATTOOED ON HER CHEEK with a row of small serial digits
       printed under it
     - a big OVERSIZED GREY TECHNICAL ANORAK: a tall funnel collar standing
       up around her neck, sleeves too long for her, the hem down past her
       hips, a zipped chest pocket, and a kangaroo pocket at the front
     - BRIGHT GREEN PIPING running along every seam and hem of that coat,
       plus a green cross-hatch marking on one sleeve
     - dark grey-navy leggings and plain dark shoes

4. THE PHONE — a slim dark phone held up in one hand, screen toward her.
   Her other hand is shoved in the kangaroo pocket.

5. THE DRONE — a small floating sphere beside her head, about the size of a
   grapefruit: a two-tone white-and-dark-grey shell, ONE large dark camera
   lens on the front, a small YELLOW sensor ring on its side. It projects a
   narrow PALE BLUE holographic cone downward, and inside the cone is a
   simple cartoon EMOTICON FACE — the kind of thing a work assistant shows.
   It is cute office equipment, not a weapon and not a familiar.
   The blue of that hologram is the only cool light in the image.

6. COLOUR — the cast grade from IMAGE B: worn and desaturated. The coat is
   a flat mid-GREY. Her hair is a soft pale green, not neon. The GREEN
   PIPING and the BLUE HOLOGRAM are the only saturated colours, and both
   are small. Everything else is grey, navy and skin.

7. RENDERING — clean cel shading like IMAGE B, hard-edged shadow shapes,
   light from the upper left. The coat is heavy technical fabric: it hangs
   in big soft folds with real weight, the sleeves bunch at her wrists, the
   hem sits heavy. Detail means STRUCTURE: the seams and piping of the
   coat, the zip of the chest pocket, the bars of the barcode, the panel
   lines of the drone. NOT texture — no speckle, no grain.

8. Line weight varies: heavy on the outer silhouette, finer inside.
   Background plain flat WHITE, completely empty. No text anywhere except
   the serial digits under the barcode. No signature, no watermark.

CHECK: facing STRAIGHT AT THE VIEWER, shoulders square; slouched, weight on
one hip, looking DOWN at her phone; pale green chin-length hair with a long
fringe; dark headset band; BARCODE on her cheek; oversized grey anorak with
a tall funnel collar and GREEN PIPING on every seam; one hand in the
kangaroo pocket; a small floating drone with one camera lens and a pale blue
holographic emoticon; NO glow, NO aura, NO drama; plain white background.
```

---

# BASE ACCEPTED

`ref/ACCEPTED_base.png`. Slouched, looking down at the phone, one hand in
the kangaroo pocket, barcode and serial on her cheek, oversized grey anorak
with green piping on every seam, headset band, and the drone projecting a
blue holographic emoticon. No glow, no aura, nothing dramatic. She reads as
a bored logistics worker, which is the brief.

Her ink centroid sits +4.0% of width off the bbox centre, inside the cast's
existing spread (Kevanna +6.9%, Mr. Stranger +7.1%), so she stages correctly
despite the downward look.

# PROMPT — Mika's idle (16 frames, two 2×4 sheets)

**The machine is busy and she is not.** The drone carries all the visible
motion — bobbing, tracking, cycling its little emoticon — while Mika does
almost nothing: two thumb-scrolls and a slow blink. Same structural trick as
Mr. Stranger's gold arm, and it keeps her sprite from ever looking like it
is trying.

**Then two tells, and both are deniable.** A sharp glint off her headset
band on frame 9, and on frames 10–11 a grin so small you could miss it.
Her record is that her real power *stays hidden here too* — so the idle gets
to hint exactly once, at a size that most people will never catch.

**The eyes must not change during the grin.** A mouth that moves while the
eyes stay flat is unsettling; a mouth and eyes that move together is just a
smile, and a smile would give the game away. **And the drone never reacts** —
it keeps bobbing with its silly face through both tells. That obliviousness
is what makes the moment land.

At 90 px the glint is the part that reads. The grin is the reward for
looking closely, and that is the correct distribution for her.

## MIKA-A — frames 1 to 8

```
I am giving you a sprite of a green-haired girl with a small floating drone.
Draw an 8-frame idle animation of this exact character, as a single image:
2 rows of 4, left to right, top row first.

Same design, same colours, same rendering, same size and the SAME FLOOR
LINE in every frame. Plain white background, no text except the serial
digits under the barcode on her cheek.

=== WHAT MUST NOT MOVE, IN ANY FRAME ===
  her feet, her legs, her stance, her hips, her shoulders, her head
  position and angle, the coat, the phone, and the hand in her pocket.
  Copy all of it frame to frame. She is standing at work, bored, barely
  moving. The DRONE does the moving.

=== THE MOTION TABLE ===

FR | HER                      | FACE              | DRONE            | HOLOGRAM
 1 | thumb resting on phone   | neutral, looking down | at its LOWEST | emoticon A
 2 | THUMB SCROLLS once       | neutral           | rising           | emoticon A
 3 | still                    | neutral           | rising           | emoticon A
 4 | still                    | slow blink CLOSING| at its HIGHEST   | changes to emoticon B
 5 | still                    | eyes CLOSED       | highest, drifting a little sideways | emoticon B
 6 | still                    | eyes opening      | falling          | emoticon B
 7 | THUMB SCROLLS once       | neutral           | falling          | emoticon B
 8 | still                    | neutral           | at its LOWEST    | changes to emoticon C

DRONE is the small sphere beside her head. It HOVERS — it rises and falls
in a slow smooth bob over these 8 frames, about half its own height, and
drifts a little sideways at the top. Its single camera lens stays pointed
the same way. The blue holographic cone under it moves with it.

HOLOGRAM is the little cartoon face inside that blue cone. Use three
different simple emoticons across the loop and change between them on the
frames listed. They are just a work assistant's idle faces.

HER FACE stays NEUTRAL and bored the whole way through these eight frames.
The only thing it does is one slow blink on frames 4-6.
```

## MIKA-B — frames 9 to 16

```
Now frames 9 to 16 of the same loop. Same rules, same floor line, plain
white background.

THIS HALF CONTAINS TWO VERY SMALL EVENTS. Both must be easy to miss.

FRAME 16 MUST MATCH FRAME 1 so the loop closes.

FR | HER                | FACE                                   | HEADSET BAND        | DRONE   | HOLOGRAM
 9 | still              | neutral                                | A SHARP GLINT runs across it | lowest | emoticon C
10 | still              | ONE CORNER OF HER MOUTH LIFTS slightly | fading              | rising  | emoticon C
11 | still              | that tiny lift is still there          | dull again          | rising  | emoticon C
12 | still              | gone — neutral again                   | dull                | highest | changes to emoticon A
13 | THUMB SCROLLS once | neutral                                | dull                | highest, drifting | emoticon A
14 | still              | neutral                                | dull                | falling | emoticon A
15 | still              | neutral                                | dull                | falling | emoticon A
16 | still, exactly as f1 | neutral, exactly as f1               | dull                | at its LOWEST, as f1 | emoticon A, as f1

THE GLINT, frame 9: a short bright highlight slides across the dark headset
band on the side of her head — a single hard specular streak, there and
gone. Nothing else on frame 9 changes.

THE GRIN, frames 10 and 11: the corner of her mouth lifts A FEW PIXELS.
That is all.
  ✗ HER EYES DO NOT CHANGE. Same half-lidded bored eyes, same lashes, same
    eyebrows, exactly as every other frame. Do NOT let her eyes smile.
  ✗ She does not look up. She does not look at the viewer. She does not
    turn her head. She is still looking down at the phone.
  ✗ It is not a smirk, not a grin, not an expression. It is the smallest
    possible change to one corner of her mouth, and by frame 12 it is gone.
  Someone watching casually should not notice it happened.

THE DRONE DOES NOT REACT TO EITHER OF THESE. It keeps bobbing on its
schedule and keeps showing its silly little face through both frames, as if
nothing occurred. That is the point.
```

---

# THE IDLE, BUILT — and the generator drew a floor

Every cell came with a grey horizontal ground line under the figure. Left
in, it keys as part of her and seats the sprite on a visible shelf. **It
took four attempts to remove, and each failure said something about it:**

1. **Clear rows by ink width.** Removed the strongest rows, left antialiased
   remnants above and below.
2. **Measure the boots' span from a band above the bottom, clear outside
   it.** Measured the wrong thing — the line sits *below* the boots, so the
   "bottom of the ink" was the line itself, not her.
3. **Drop it as a disconnected component.** It is not disconnected: the line
   runs edge to edge *through* her boots, making it one component with the
   entire figure.
4. **Vertical support.** ✅ Her soles have boot above them; a drawn floor has
   nothing above it but white. Within the bottom band, any horizontal run
   longer than 25 px with no ink six rows above it is floor. Pixels outside
   the boots' span go outright, which takes the line's wings and the drop
   shadow with them.

Worth keeping in the pipeline — any future sheet that arrives with a drawn
floor can reuse `strip_floor` as written.

## Measured

```
SILHOUETTE median 24.1  max 29.7  CoV 0.15
INTERIOR   median 18.8
  sheet join 8->9 20.9      loop join 16->1 24.7
edge density @90px 14.76
```

CoV 0.15 ties the most even clip in the project. Nothing in this animation
lurches, which is correct for her.

## The tells

**The glint landed on frame 9** — a bright specular streak across the
headset band, with the band dull on 8, 10, 11 and 12 either side. Confirmed
by cropping the frames side by side.

**The grin cannot be confirmed from a still** and that is the design working
as intended — it is a few pixels at one corner of her mouth, under hair, on
a head tilted down. It is for people who look twice.

Timing: 110 ms on the glint, the shortest frame in the clip, because a
specular flash that lingers stops reading as a flash. **520 ms across the
two grin frames**, deliberately *not* rushed — "you could miss it" is a
property of its SIZE, not its duration, and making it both tiny and brief
would mean nobody ever saw it at all.

---

# REDO (`docs/mika_EDIT_1.txt`)

User: drone, not laptop; hair a little longer; detailed barcode; a lanyard
identifying her as a Vellusan Shuttle manager; Cole's blaster; very detailed,
head cybernetics mainly. An edit of `ref/ACCEPTED_base.png`.

From the tracker: DREAMER-ISSUE BLASTER (Cole's gift); CHIRP, single yellow eye;
cervical Axiom lattice cracked along three lines. The no-glow rule still holds.

Mine, not confirmed: the blaster's look, its thigh holster, the lanyard colours.
The card text and barcode get painted on after the generation.

## Take 1, painted
`ref/redo_take1.png` is the generation; `ref/redo_painted.png` (from
`redo_paint.py`) adds the ID card, a crisp 17385 barcode and Chirp's yellow eye,
at twice the size. The card layout and "V" mark are mine.

**APPROVED** as `ref/mika_base_APPROVED.png`.
