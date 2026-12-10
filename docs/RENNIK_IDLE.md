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

The sheets dropped the hop, the foot tap and the one-lens glint. The user chose
to **drop the hop** rather than re-roll for it — "looks kinda odd" — which
makes these sheets final, since there was never a hop in them to remove.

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

### The one real mismatch left

Both lenses glint in every frame, 2018–2603 white pixels with no variation, so
he never shows an eye in the clip while his approved base shows one lens
glinting and one eye reading. Not fixable in the pipeline — painting an eye
back in is beyond what the keying pass should attempt — and left standing.
