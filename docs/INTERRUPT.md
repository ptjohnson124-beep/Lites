# The Interrupt — PASS 53

An alert that takes the broadcast screen, names the character it is about,
and says why.

## What it replaces

`#gigaBanner`: one static gold `<div>` in the GM console that toggles a class.
It never reaches the stream, so the players — the people the warning is
actually about — never see it. It is still there and still works; the
interrupt offers the same condition as something the GM can put on air.

## Nothing reaches the stream without the GM

A condition becoming true only ever puts a row in a queue in the console. It
sits there until the GM presses **PUT ON AIR**. This is not a railing that can
be switched off, and that is deliberate: a screen that took itself over the
moment a stat crossed a line would fire mid-sentence, spoil a reveal, and
announce a character's collapse before the GM had decided it happened.

The table decides what is *worth offering*. The GM decides what is true.

| | tone | fires when | holds |
|---|---|---|--:|
| `cyberpsychosis` — CONTROL LOST | violet | `sub === "Cyberpsychosis"` and `cyber >= 100`, alive | 7 s |
| `virus_pmf` — CARRIER FAILING | crimson | `hasWingsVirus(u)` and `pmf < 30`, alive | 7 s |
| `giga` — TELEMETRY COMPROMISED | gold | any unit with `giga`, outside spar mode | 6 s |
| `break` — SYSTEM BREAK | cyan | round 20 or later | 6 s |
| `will_fail` — LOST, FOR A MOMENT | bone | a failed Will of Faith save, under 70 PMF, on a roll | 7 s |

## The will-save alert is an EVENT, not a state

The other four read the engine every 800 ms and offer anything newly true. A
failed save cannot work that way: it happens and is then over, and by the next
poll there is nothing left on the unit to read. So `will_fail` is offered from
the failure site itself — both of them, the bracket-crossing check and the
DC15 second check — through `window.__bbWillFail(u, label)`.

Three gates, in order, all of which matter:

1. the save actually failed (the hook is only called on failure)
2. **PMF is under 70** — a strong character shrugging one off is not an event
3. **a roll**, default 35%. This is the save that fails most often in the
   game, and an alert that fired every single time would stop meaning
   anything by the second fight. Tune it live with
   `window.__BB_WILL_ALERT_CHANCE = 0.5` — no rebuild.

Measured over 400 failures at 45 PMF: 130 offered, 33%. Over 200 failures at
85 PMF: none, as intended.

Its line is picked at random from five, because this is the one that fires
most often and the same words every time would turn the most ominous alert in
the set into furniture by the third showing. The failed save's own label and
the character's PMF are appended — *"(slight disorientation, at 45 PMF)"*.

Event rows are exempt from the scan's "still true?" filter, since they
describe something that already happened and never will be true again.

Each state condition is offered **once**. A condition that goes false clears its
memory, so the same character failing twice in a session is offered twice —
but a character *holding* at a bad number is not re-offered every second.
**SKIP** dismisses one without airing it.

## It works with no art

Every alert draws its own hazard bars, tone, type and text. A clip, when one
exists, goes in behind that as a full-bleed layer. So the mechanic can be
built, tested and played before a single frame is generated, and art is purely
additive.

## Two things found by testing it

**It has to be fixed and full-viewport, not absolute inside the stage.** The
first version parented the overlay to `.bc-stage`. The stage is not the top of
the stack: the GM's sprite panel is `position:fixed` at `z-index:9800` and
floats clean over it, so the alert was drawn *under* the panel and lost its
left half. `z-index:9850` clears that layer and stays below the procession
sequence (99990) and the panic veil (2147483000), both of which outrank any
alert.

**It is built only on the stream.** `__BB_STREAM` separates the players' view
from the GM's console, and on the console the overlay is not built at all —
not hidden, not built. An interrupt that blacked out the GM's own screen every
time they approved one would be unusable by the person operating it. The GM
sees what is on air, with a **CUT** button, in the queue panel.

## Console API

```js
__bbInterrupt.kinds()        // every alert, its tone, hold, and whether it has a clip
__bbInterrupt.pending()      // what is waiting on the GM right now
__bbInterrupt.fire(key, who) // put one on air immediately — for auditioning a clip
__bbInterrupt.cut()          // take it off air
__bbInterrupt.info()         // what is showing, queue depths, which clips are loaded
```

`fire()` has no unit behind it, so `line` is handed a stand-in carrying the
name passed in. Handing it a bare `{}` put the word "undefined" on the
players' screen.

## The clips

Prompts: `docs/alert_<key>_prompt.txt`. Build: `tools/alert_clips.py`.

They are **backgrounds, not text cards**. The overlay draws the headline, the
character's name and the reason live, so two rules shape every prompt:

1. **No headline text in the art.** Small illegible readout noise is welcome;
   anything readable from across a room collides with the real headline.
2. **The centre stays dark and quiet** — an oval about 60% of the width and
   45% of the height, near black, where the words go. All activity lives in
   the outer margins.

Six frames in a 3×2 sheet, 16:9 cells, built to 960×540 at ~900 ms a loop.
Each prompt is a different idea so four alerts do not become one look: two
lattices that never reconcile (violet), hazard chevrons over draining meters
(crimson), an instrument field measuring the same scale twice and disagreeing
(gold), a wireframe grid fracturing from the edges inward (cyan). Worst
vocabulary overlap between any two is 0.29.

Lossy WebP, unlike the sprite atlases. These play once, full-bleed, under a
scrim that is 42–86% black. Lossless would cost megabytes in a 37 MB tracker
and nobody would see the difference through the scrim. The build tool reports
each clip's centre luma and warns if it is too bright for text.
