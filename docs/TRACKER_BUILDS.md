# Two builds diverged, and the merge

A build `BLACKBOX_MERC_OS_39.html` was supplied that was **not** the same
lineage as the repo tracker. Both share everything to PASS 43, then split:

| | `_39` | repo |
|---|--:|--:|
| size | 26.87 MB | 37.73 MB |
| **cast entries** | **3** (dahlia, vergil, cole) | **19** |
| PASS blocks | 45 | 49 |
| PASS 45 means | **STAGE 3-4 THE CRACK (John snaps)** | THE FIGHT |
| unique to it | the John stage | PASS 44, 46, 47, 48, 49 |

The sprite feed is identical in both — same `commonFigure`, `HOLD_LAST`,
`AFTER`, `RESTING`, 36 `dsp-state` rules — so content moves between them
safely.

**Merged toward the repo**, because it was ahead on everything except the
John stage: 16 more cast entries and five more PASS blocks against one
block and one stage entry the other way.

Two pieces were ported out of `_39`:

1. **The PASS 45 block** — `module TheCrack`, 23,928 chars. Renumbered to
   **PASS 50** because the repo already uses 45 for THE FIGHT. Syntax-checked
   on its own before injection.
2. **The `VST({ id: "3-4" })` stage entry** — 966 chars, which lives in the
   stage list *outside* the PASS block and would have been missed by porting
   the block alone. Inserted before 5-3. Every dependency it names
   (`Writ-Shade`, `Choir Proxy — Guise`, `GUISE-HOUND`, `Lass`, `Gadara`,
   `ECON`, `VST`) was already defined in the repo.

## What the stage is

```
module TheCrack {                      // Stage 3-4 // branch // Day Two 10:40 a.m.
  track CRACK: 0..12    start 4
  phase HAIRLINE (4..7)  +1/rd   John is still John, on the party's side
  phase CRACKED  (8..11) +2/rd   THE SNAP: John flips hostile, atk 30->44,
                                 no stun on spew, RUN THROUGH + BONE BREAK
  phase FLOOD    (>=12)          OPEN THE RESERVOIR on every body; CRACK -> 8;
                                 a second flood is LOST
  +1 per WRIT-SHADE that reaches him at round end
  +2/rd if Lass is Down      -2 per Rev CLEAR      -1/rd while John is pinned
  SEAL = PIN + CLEAR(CRACK<=4) + NAME, all in the SAME round
  outcomes: CLEAN (<=2) | HARD (<=4) | LATE (a flood fired first) | LOST
}
```

> *"The last Guise does not leave. It turns its lens on John's chest and
> begins to read the seal out loud."*
>
> *"Subdue or stop John, never kill him... The GM chooses the name — do not
> hand it to them."*

The stage is the reason the corrupted-John sprite exists, and it was in the
other file the whole time.

## Going forward

**The repo copy is canonical.** It now holds everything from both lineages.
Anything generated in a different build needs porting across before that
build is discarded, and stage data in particular lives in two places — the
PASS block *and* the `VST` list.
