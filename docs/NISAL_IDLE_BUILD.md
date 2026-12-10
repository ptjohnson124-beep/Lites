# Nisal's idle — built

16 frames, 4650 ms, 16 ANMF, 304x457, top gap 6.6%.

| | |
|---|---|
| median step | **12.60** |
| max step | 21.41 |
| loop join | 18.25 |
| CoV | **0.25** |

**The stillest clip in the project**, and that is the point rather than a
problem: the brief was a man who has been standing in one spot for a while.
Mika's calm idle runs a median of 24.1, Cole and Mira's quiet v2 ran 17.3.
Nisal runs 12.6.

It is also the slowest — 4650 ms against Mika's 3720 — with the two longest
frames on the two beats that are him doing nothing: **480 ms** on "he has read
all of this before" and **520 ms** on the pause where he has neither put the
phone away nor looked back at it. Those two frames are the clip.

## What the generator got right without being corrected

The ground line arrived at 423–424 across all sixteen cells, so registration
moved nothing vertically. His boots drifted only 3.8px horizontally, the
tightest of any sheet pair so far — the sack and the planted haft gave it two
fixed landmarks to hold onto, which a single standing figure usually lacks.

## A measurement that lied

A first pass counted pale-blue pixels across the upper third of the figure to
check the blade's manifestation cycle, and reported a 97% swing that did not
return to its starting value — which would have meant a visible brightness pop
at the loop. Cropping the blade tip across frames 13→16→1→2 and looking showed
the tip consistent throughout. The detector was picking up varying amounts of
background edge inside a band whose height depended on the figure's own bbox,
not the blade.

Worth recording alongside the Rennik spring, which was the same error in the
other direction: a number that disagrees with the picture is a bad number
until the picture says otherwise.
