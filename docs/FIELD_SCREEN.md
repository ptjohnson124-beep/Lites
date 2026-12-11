# The FIELD screen

Every fielded unit on one broadcast screen, animated, grouped by side — so
players can see who is actually on the table rather than one sprite at a time.

## Where it lives

A fourth entry in `BC_SCREENS`, so it joins the rotation players already watch
(`map → sprites → unit → field`) and picks up the existing tab row for free.
It is a separate screen rather than a band added to the SPRITES screen, which
already carries the actor and target at full size and had no room.

## How it is wired

Three small hooks in the tracker, everything else in `PASS 52`:

1. `BC_SCREENS` gains `"field"`.
2. One `else if (scr === "field")` branch that calls `window.__bbFieldScreen`
   and says so politely if the pass is absent.
3. `spriteFeed.clipFor(unit, role?)` — new. `frameFor` returns a single cell,
   which is all a still preview needs; a panel that *animates* needs the frame
   list and the grid, so this returns those alongside the same already-loaded
   image. Nothing new is fetched, decoded or held.

## One loop, not six

The feed's own comment says a second preview "has no business running a whole
independent copy of the tick/animation engine", and that holds harder at six
units than at one. PASS 52 runs **one** `requestAnimationFrame` for the whole
screen and steps every canvas inside it, each with its own `{i, acc}` against
its own clip fps. Held clips — a death, a collapse — arrive and stay arrived,
matching the main feed's `HOLD_LAST` rule.

The loop **cancels itself** the moment the row leaves the document, so flipping
to the map or unit screen costs nothing.

## Why the DOM is rebuilt only on a real change

`renderBroadcast()` runs often. Rebuilding the row each time would reset every
animation to frame 0 on every render, so the fielded roster is reduced to a
signature — `id:side:name:state` per unit — and the row is rebuilt only when
that string actually changes. Between rebuilds the render call just re-fits
sizes and the loop keeps stepping.

## What it shows

Hostiles above, your side below, each headed with a live count. **The hostiles
band is the smaller of the two** (flex 0.58 against 1, so 127px against 218px
in a 1280x800 window) because there are usually fewer of them and the party is
what players want to look at. Both still flex rather than taking a fixed pixel
height, so neither collapses on a short window. Per unit: the
animated sprite, the name, and a thin HP bar (integrity for hostiles, HP
otherwise). Down and dead units go greyscale and dim. A unit with no sprite art
yet says "no sprite" at the same size rather than collapsing the row — most of
the roster is in that state and it should not look broken.

Canvases are sized in real pixels measured after layout, the same discipline
the battle map uses, because a percentage height here resolves against a parent
that has not been sized yet and silently collapses.

## Verified

- 93 script blocks parse, 0 failures
- 5 fielded units render as `Hostiles · 1` / `Your side · 4`, 3 with art
- canvas contents change over 700ms — confirmed animating, not static
- the loop reports `live:false` after switching away
- regression: 23/23 cast still ready, the GM console's own sprite panel still
  animates, `frameFor` unchanged, 0 console and 0 page errors
