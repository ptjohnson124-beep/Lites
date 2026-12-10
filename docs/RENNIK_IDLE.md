# Rennik — idle

The user's list: ears that dilate and move robotically, agile in-place hops,
scratching his head, tapping a foot impatiently, adjusting his glasses as they
glint. Five behaviours is a lot for one loop, and for Cole and Mira the answer
was to cut almost all the motion. Here it is the opposite: he is impatient and
jaded, so a twitchy idle is in character. The loop still has to close, so the
structure is a HOME POSE that every beat departs from and returns to — the
accepted base crouch itself.

| # | beat |
|---|---|
| 1 | HOME — exactly the accepted base |
| 2–3 | impatient foot tap, toes lift and strike |
| 4–5 | ears snap out and snap back |
| 6 | loading — hips drop, **pistons compress** |
| 7 | launch — pistons extend, feet just leaving |
| 8 | apex — one foot-length of clearance, ears trailing up |
| 9 | coming down |
| 10 | landing — **pistons driven deepest in the loop**, ears overshoot |
| 11 | settled back into the home crouch |
| 12 | hand lifts toward his head |
| 13 | scratching, head tilted, ears snapped out of the way |
| 14 | hand slides down to the glasses rim |
| 15 | **pushes them up, the glint flares across both lenses** |
| 16 | hand dropping back → near-copy of frame 1 |

Frames 12–15 run the head-scratch and the glasses-adjust as one continuous
movement of the same hand, which is how a person actually does it and buys two
of the five behaviours for the price of one arm.

The pistons do real work here. They compress on the load, extend on the
launch, and are driven deepest of all on the landing — the mechanism reports
the physics, so the hop reads as weight rather than as a float.

Frame 15 is colour-only with the pose explicitly frozen, the Mika glint trick
again: a beat that costs nothing in the step metric. It also pays off the
standing glint — one lens carries it in every frame, both flare for one.

The ears are specified as SNAP-and-HOLD with no easing anywhere, since
"robotically" is the user's word and soft drift is what a generator defaults
to.

Two sheets, generated separately, with sheet 1 fed back in as a reference for
sheet 2 so frame 16 can copy a frame 1 it is actually looking at — the fix for
what broke Cole and Mira's first attempt.

## What came back, and what was kept

The sheets dropped the foot tap and the one-lens glint. **They did not drop
the hop** — I reported that they had, and I was wrong.

The error was measuring the wrong thing. I tracked the figure's lowest ink
row, which sits flat at 405–411 across all sixteen cells, and concluded his
feet never leave the ground. They do not. But a spring does not need them to:
measured as **head-to-ground height** he runs

| position | height |
|---|---|
| 8 | **363** — deepest compression |
| 9 | 385 |
| 10 | **394** — fully extended, tallest |
| 11 | 386 |
| 12 | 378 — settling |

a 31px range, **8.1% of his height**. He loads and springs up with his toes
still down. The bottom of a figure says nothing about whether it jumped when
the jump is a leg extension.

So the sheets are final, and not because a beat was abandoned.

What did come back is an ear-driven idle with the crouch held throughout and a
head-scratch-into-glasses gesture. Played as drawn the loop had to close
16 → 1 at a silhouette delta of 71.4, the worst step in the clip; rotating so
it closes on the 6 → 7 step puts the join at **4.84** and costs nothing.

### Timing

Twice re-timed. The first pass at 3760 ms read as measured rather than
twitchy, wrong for a character whose brief is impatience; cut to 2610 ms.
Then the glasses gesture needed room.

Locating it was worth doing by measurement rather than eye: counting skin
pixels in the upper third of the figure gives 935, 711, 932 and 791 at
positions 14, 15, 16 and 1 against a baseline near 500, so **the gesture runs
straight across the loop join**. Position 15 is the adjust itself — its
largest lens blob drops to 263px against about 600 elsewhere, so the glint
really does change there and was simply too brief to read at 200 ms.

Those four frames now hold **1070 ms** between them against 740, with the ear
section trimmed to pay for most of it. Total 2780 ms, only 170 ms more than
the fast pass. Position 16 takes the longest hold of all at 330 ms because it
is the loop join — the stillest step in the clip at 4.84, so a long hold there
is free.

### Timing the spring

Positions 8 to 12 are now timed as one: the compressed frame **holds at
200 ms** to load, the extension is the **fastest frame in the clip at 90 ms**
so it snaps rather than drifts, and the apex **holds at 190 ms** so the top of
it registers. Total 2800 ms.

### The one real mismatch left

Both lenses glint in every frame, 2018–2603 white pixels with no variation, so
he never shows an eye in the clip while his approved base shows one lens
glinting and one eye reading. Not fixable in the pipeline — painting an eye
back in is beyond what the keying pass should attempt — and left standing.

## The spring removed, without a rebuild

The user wanted it gone. It did not need new sheets, because the spring is
carried by exactly **two** drawn cells.

Measured as head-to-ground height against a 384px baseline, every frame sits
within ±6 except **drawn 14 at −22** (the compression) and **drawn 16 at +10**
(the extension). Dropping those two leaves 14 frames whose head height runs
382–386 with one dip to 378 — a range of **8px against the spring's 31**,
which is ordinary breathing rather than a jump.

Three things get better rather than worse:

- the loop join is untouched at **4.84**
- the worst step in the clip **improves from 71.4 to 62.3**, because the
  extended frame was what caused it
- the median falls from 38.07 to **35.38**

Final: 14 frames, 2500 ms, 179 ms a frame, top gap 6.4%.

The lesson is the same one as the bad measurement that preceded it: knowing
*which* frames carry a beat is worth measuring before deciding what to do
about the beat. "Remove the hop" sounded like a regeneration and was two
deletions.
