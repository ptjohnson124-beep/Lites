# Cast proportions reference

Measured, not estimated. Built so this stops being re-derived every time a
sprite is made.

- **ratio** — `cell_h / unit`. An input to the renderer, NOT on-screen height;
  see the correction below before comparing characters with it.
- **heads** — body proportion, measured with gridlines over the sprite.
- **colours** — distinct colours at 16-step quantisation, normalised to 800px
  tall. A proxy for flat cel versus painted rendering.

| character | age | ratio | heads | colours |
|---|---|--:|--:|--:|
| Mira | child | 1.56 | ~3 | 647 |
| Evie | child | 1.62 | ~3 | **150** |
| **Cole** | child | **1.70** target | **3.5** target | target < 650 |
| Kevanna | young teen | 1.83 | ~3 | 424 |
| Vergil | child | 2.17 | ~4 | 443 |
| Mrs Namesin | adult | 2.15 | ~6 | 362 |
| Neven | adult | 2.25 | ~6.5 | 185 |
| Ralkis | adult | 2.30 | ~6 | 243 |
| Mr Namesin | adult | 2.35 | ~6 | 220 |
| M.C.P. | — | 2.73 | n/a | — |
| **Maverick** | teen | **1.94** | **~5** | **670** |

## The two systems

Children are drawn chibi at three to four head-heights. Adults are drawn
realistically at six to six and a half. These are genuinely different drawing
systems and the cast reads fine because the groups stay separated by height.

## Rendering economy

The whole cast falls between 150 and 647 distinct colours. Nothing in it is
painted with gradients. That range is the real house style, more than any
proportion rule, and it is the cheapest acceptance check for a new sprite:
measure the colour count before looking at anything else.

Cole's first rebuild generation measured 1326, roughly double the cast's
worst and nearly nine times Evie's. That, not his build, is why he looked
like he came from another game.

## Correction: the "Vergil is taller than Mrs Namesin" inconsistency is not real

An earlier version of this file recorded that **Vergil, a child, stands taller
on screen than Mrs Namesin, an adult** (2.17 against 2.15), and proposed
dropping his ratio to about 1.95 to fix it.

That was wrong, and acting on it would have broken him. The error was comparing
`ratio` as if it were on-screen height. It is not. `ratio` is `cell_h / unit`,
and a cell is as tall as the tallest clip packed into it — so a character whose
cell carries weapon or effect headroom gets a high ratio while drawing small.

Measured by **actual rendered body pixels**, the order is the right way round:

| | ratio | body fills cell | DRAWN BODY |
|---|--:|--:|--:|
| Vergil | 2.174 | 0.77 | **151.0** |
| Mrs Namesin | 2.149 | 0.87 | **167.8** |

She is 11% taller on screen. Vergil's ratio is inflated purely because his cell
holds his axe. Dropping him to 1.95 as proposed would have taken him to about
135 — down among Evie (133.8) and Kevanna (132.8), destroying him as the
tallest child in order to fix a problem that did not exist.

**Compare characters by drawn body, never by ratio.** Ratio is an input to the
renderer, not a measurement of the output.

## Drawn body heights (measured, median over every idle frame)

Normalised to 90 px per unit. The feed computes `zoom = target / atlas.unit`,
so these are proportional to what actually appears on screen.

| character | ratio | DRAWN | band |
|---|--:|--:|---|
| Prime Distortion | 1.560 | 129.0 | child |
| Mira | 1.561 | 131.5 | child |
| Verdant Echo | 1.560 | 131.8 | child |
| Kevanna | 1.827 | 132.8 | child |
| Evie | 1.620 | 133.8 | child |
| Cole | 1.700 | 146.6 | child |
| Dahlia | 2.534 | 150.4 | child |
| Vergil | 2.174 | 151.0 | child (tallest) |
| **Maverick** | **1.943** | **161.1** | **teen** |
| Mrs Namesin | 2.149 | 167.8 | adult (shortest) |
| Mr Namesin | 2.351 | 177.2 | adult |
| G:Wings Husk | 2.150 | 180.9 | adult |
| Ralkis | 2.299 | 190.6 | adult |
| Neven | 2.249 | 194.2 | adult |
| M.C.P. | 2.735 | 227.2 | — |

Three bands now, not two: children 129–151, **teen 158–161**, adults 168–194.
Maverick and Justarr are the only characters between the groups, drawn at
~5 heads, between the children's 3–4 and the adults' 6–6.5.

## Where the ratios live

`tools/bb_atlas.py` computes `unit = idle_h * 0.596`, and on-screen height is
`cell_h / unit`. The per-character value is overridden after packing to place
a character against the rest of the cast.

## Updated after the Angi / Husk / Guise pass

| character | DRAWN | band |
|---|--:|---|
| Prime Distortion | 129.0 | child |
| Mira | 131.5 | child |
| Verdant Echo | 131.8 | child |
| Kevanna | 132.8 | child |
| Evie | 133.8 | child |
| Cole | 146.6 | child |
| Dahlia | 150.4 | child |
| Vergil | 151.0 | child (tallest) |
| **"Z"** | **152.4** | **child (tallest), tall for her age** |
| **Justarr** | **158.4** | **teen** |
| **Maverick** | 161.1 | **teen** |
| Mrs Namesin | 167.8 | adult (shortest) |
| Mr Namesin | 177.2 | adult |
| G:Wings Husk | 180.9 | adult |
| **Guise** | **185.0** | — a presence, not a person |
| Ralkis | 190.6 | adult |
| Neven | 194.2 | adult |
| **Temper Husk** | **200.1** | — a large winged creature |
| **Angi** | **214.9** | — the tallest character in the cast |
| M.C.P. | 227.2 | — |

Angi is deliberately above every other character and still below M.C.P.,
which is not a person. Each of the three was set from its **measured drawn
body**, never from the ratio — see the Maverick entry for why the ratio
misleads.


## Measuring it

`tools/bb_drawn.py` does this measurement, so it never has to be done by
hand again. It reads each packed atlas, takes the **median** body height
over the idle clip's frames (the max would read a character's height off the
top of their breathing bounce), divides by `unit`, and pins the scale by
holding Maverick at the 161.1 recorded above.

Run against the cast as it stood when the tool was written, it reproduced
every published figure to within about 1 px — prime 129.7 against 129.0,
cole 147.0 against 146.6, namesin / ralkis / neven / husk exact. That
agreement is what makes it safe to set a new character's height from it.

**Justarr** is what it was written for. She packed at `unit` 102.5, which
drew her at **151.0** — level with Vergil, the tallest *child*, when she is
a schoolgirl. Overriding `unit` to 97.7 puts her at **158.4**: clear of
Vergil by 7 px, just under Maverick, unmistakably in the teen band.

## The style moved, and this table did not

Everything above describes the ORIGINAL sprites. It no longer describes what
the cast is being redrawn into.

The finals built most recently — Vergil, Yaviel, Charity and the Fusion — are
a different drawing system: slim anime proportions at roughly **five to six
heads**, fine line weight that varies along its run, two-step cel shading with
hard speculars on metal, and heavy hardware detail (every strap buckled, every
plate seamed, wear and staining on worn gear). They are not chibi and they do
not use a thick even outline.

This file's "children are drawn chibi at three to four head-heights" line is
what sent Cole's first rebuild back as a big-headed mascot. **Children in the
new system are drawn in proportion and simply SHORT.**

But do not swing the other way, which is the second mistake made here. Height
is PER CHARACTER and is already decided in each character's own doc — read
that before writing a prompt. `COLE_REBUILD.md` revision 4 settles Cole at
**five head-heights, a genuine ten-year-old: shorter legs, larger head,
softer face**. Vergil's final reads nearer six. Taking Vergil's proportions as
a cast-wide target produced a Cole who looked fourteen.

**The per-character docs are authoritative over this file.** `COLE_PROMPTS.md`,
`COLE_REBUILD.md`, `COLE_IDLE.md` and `COLE_IDLE_V2.md` between them already
fix his gold eye rings, the red lattice under his flesh arm and shin, the
burning left arm, the back-mounted Grasp, the spine nodes and his colour
assignments. A prompt written from the tracker alone will miss every one of
them.

Colour counts have moved with it. On this file's own metric — 16-step
quantisation normalised to 800px tall:

| sprite | colours |
|---|--:|
| Charity final | 467 |
| Vergil final | 539 |
| Cole, old accepted base | 925 |
| Yaviel final | 948 |
| Fusion final | 1305 |

The 150–647 band above holds only for the older flat sprites. Anything built
recently runs higher, and the fusion is highest because it was given a
deliberate high-production rendering pass. Measure against the recent finals,
not against the table.
