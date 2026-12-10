# Brit's idles — built

| | frames | ms | loop join | median step |
|---|---|---|---|---|
| **A — the recording** (primary) | 18 slots / 16 cells | 4850 | 29.58 | 35.13 |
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

## Timing, second pass

The first pass ran 3270 ms and three things were wrong with it.

**The dance was too short.** Only two drawn cells carry the echo's gesture
before Brit starts laughing. Holding them longer would have made the section
last longer *while looking laboured* — a hand gesture at 300 ms a frame reads
as slow, not as more. Instead the play order **repeats those two cells**:
`1, 2, 3, 4, 3, 4, 5, 6, ...`. The gesture is cyclic by construction — level,
tilt, level, tilt — so playing them twice reads as the echo doing it twice, at
200 ms a frame, which is a natural pace. The dance now runs **800 ms over four
slots from two cells**, and no new art was needed.

Repeats cost nothing downstream either: `bb_atlas` stores unique cells once
and the manifest is a list of indices, so an 18-slot sequence over 16 cells
packs exactly as 16 cells.

**The phone slip went by before you saw it** — 110 ms, now **220**.

**The punchline needed to land.** The thumbs down was 380 ms and is now
**620**, the longest frame in the clip by 300 ms. Impacts snap; verdicts sit.

**The echo filming her needed room too**, and it took the opposite fix. That
beat is *stillness* — the echo holds the camera steady and she is caught in it
— so it gets long holds, **460 + 440 = 900 ms** across its two cells against
580 before. Repeating those cells would have re-played her noticing after she
had already noticed.

That is the rule the two fixes land on: **repeat cells for motion, hold cells
for stillness.** The dance got repeats because a held gesture looks laboured;
the filming got holds because a repeated reaction looks like a stutter.

Total 4850 ms, with the four beats at 800 (dance), 220 (slip), 900 (filming)
and 620 (thumbs down).

The largest step, 128.9, is the echo tearing apart at frame 14. That is a
whole second figure leaving in one frame and is meant to be abrupt.
