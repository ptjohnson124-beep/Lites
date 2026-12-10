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
