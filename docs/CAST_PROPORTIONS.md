# Cast proportions reference

Measured, not estimated. Built so this stops being re-derived every time a
sprite is made.

- **ratio** — on-screen height in the tracker, the atlas `unit` multiplier.
- **heads** — body proportion, measured with gridlines over the sprite.
- **colours** — distinct colours at 16-step quantisation, normalised to 800px
  tall. A proxy for flat cel versus painted rendering.

| character | age | ratio | heads | colours |
|---|---|--:|--:|--:|
| Mira | child | 1.56 | ~3 | 647 |
| Evie | child | 1.62 | ~3 | **150** |
| **Cole** | child | **1.70** target | **3.5** target | target < 650 |
| Kevanna | child | 1.83 | ~3 | 424 |
| Vergil | child | 2.17 | ~4 | 443 |
| Mrs Namesin | adult | 2.15 | ~6 | 362 |
| Neven | adult | 2.25 | ~6.5 | 185 |
| Ralkis | adult | 2.30 | ~6 | 243 |
| Mr Namesin | adult | 2.35 | ~6 | 220 |
| M.C.P. | — | 2.73 | n/a | — |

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

## Known inconsistency

**Vergil, a child, is taller on screen than Mrs Namesin, an adult** — 2.17
against 2.15. He is also drawn chibi at four heads while she is realistic at
six, so at those ratios a chibi child stands over a realistic adult.

Not urgent and nothing depends on it, but worth knowing before the next pass
over the cast. The cheap fix is dropping Vergil's ratio to about 1.95, which
keeps him the tallest child while putting every adult above every child.

## Where the ratios live

`tools/bb_atlas.py` computes `unit = idle_h * 0.596`, and on-screen height is
`cell_h / unit`. The per-character value is overridden after packing to place
a character against the rest of the cast.
