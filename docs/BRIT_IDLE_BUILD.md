# Brit's idles — built

| | frames | ms | loop join | median step |
|---|---|---|---|---|
| **A — the recording** (primary) | 16 | 3270 | 29.58 | 34.20 |
| **B — the summon** (secondary) | 16 | 2910 | 28.30 | 23.65 |

Brit's own height holds to **1px** and her position to **0.8px** across A.

## Two things were wrong with the sheets, and neither was visible by eye

**The sheets were drawn at different scales.** Sheet 1 came back 1536x1024 and
sheet 2 1448x1086, with Brit herself **444px tall in the first and 484px in the
second**. Played straight she grows 9% the instant the clip crosses the sheet
join, and the ground line sat 456 against 496.

Her *own* height is the thing to measure, not the cell and not the pair's
bounding box — the echo is a second full figure that is present in some cells
and absent in others, so any bbox measure swings with it. She is also the only
object in frame with dark pixels, the echo being pale cyan and her boots white,
so her dark mass finds her columns and the ink in those columns is her.
Scaling sheet 2 by 0.9174 took the height range from 40px to 1px and the loop
join from 47.9 to 29.6.

**The grid was not a grid, again.** Sheet 1's content sits at a 383px pitch
where an even quarter is 384 — close, but its cuts land 13px off. Sheet 2
produced five gaps rather than three, because frame 15 is nearly empty and
opens a gap of its own, so it correctly fell back to an even split; its dark
centroid confirms that was right, holding within 4px across the row.

## Timing

The punchline gets the longest frame in the clip: **380 ms on the thumbs
down**, against 110 for the phone slipping and 130 for the echo dissolving.
The two fast frames are impacts and should snap; the verdict should sit there.

The largest step, 128.9, is the echo tearing apart at frame 14. That is a
whole second figure leaving in one frame and is meant to be abrupt.
