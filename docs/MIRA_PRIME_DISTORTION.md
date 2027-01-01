# Mira's corrupted renders — Prime Distortion & Verdant Echo

Both come from the tracker's own `MIRA CHOIR` block (`BLACKBOX_MERC_OS.html`,
search `WINGS Husk`). Neither is Mira — they're Choir Storm renders of her
waveform, built because "the storm has her waveform and a waveform does not
care how many times it is played." Two distinct entities, not two tiers of
the same thing:

| | Verdant Echo | Prime Distortion |
|---|---|---|
| tracker name | `Choir Husk — Mira, Verdant Echo` | `MIRA — PRIME DISTORTION` |
| count | 6 at a time | 1, boss |
| level | 26 | 60 |
| accent | `#6fce88` — her own green | `#39d3e8` — cyan, not hers |
| CSS treatment | soft green glow outline only, saturate(1.3) | pixelation clip-path glitch + cyan/green text-shadow colour-split |
| flavor | "all of them sure the plan is good" — coherent, amped, armed | "the one render that remembers being a person... cannot hold the shape" |
| weapons | ONE echo-print True Story pistol (mass-issued, plain) + ONE Verdant Sapling Lance (grown, not forged) | TWIN True Story Prime Print pistols (distorted copies of Cole's actual twin pistols) |
| armor piece | none named | ROOT-CROWN — Verdlite lattice, load-bearing |

**The design logic this gives us:** Echo is the shallow, intact copy — it
still looks like her, keeps her real cyan identity colours, just overgrown
with vivid green plant growth and a soft green glow. Prime is the deep
corruption — it has lost coherence badly enough that even its own colour
story breaks (cyan shows up only on a few corruption details now, not her
coat), and that's where the pixel-grid-face / colour-split / chromatic
ghosting belongs. **Keep the two readable apart at a glance: green glow,
no cyan coat, no pixelation = Echo. Cyan glitch bars, dress gone dark and
torn, pixel-grid face = Prime.**

## Prime Distortion — approved

`sprites/mira/ref/mira_prime_distortion_APPROVED.png`. Full prompt:
`docs/mira_prime_distortion_prompt.txt`. Same body proportions as baseline
Mira (measured drawn-height ratio 1.560 vs her 1.561 in `CAST_PROPORTIONS.md`
— literally the same character, not a different build).

Identity: living vine-and-leaf hair replacing her braid, one eye keeps her
normal aperture iris and the other has lost its iris to a flat pixel block,
a small pixel-grid patch breaking up part of her face, a dark tattered
dress (bark skin showing through the tears, vines wrapping both forearms
and both shins, white flowers at fixed points), a low load-bearing
root-crown, and distorted twin copies of Cole's own TRUE STORY pistols
(pixel breakup at the muzzles only) held loose at her sides. Glitch bars
are cyan + green only, never red — the old pre-redo art used red, which is
off-canon; the tracker's own CSS (`miraSplit` keyframe) uses cyan
`#39d3e8` and green `#6fce88`.

## Verdant Echo — approved

`sprites/mira/ref/mira_verdant_echo_APPROVED.png`. Full prompt:
`docs/mira_verdant_echo_prompt.txt`. Nailed the brief in one pass — kept
her real cyan coat intact, green glow only, no pixelation, one plain
mass-issued pistol plus the Verdant Sapling Lance, one in each hand.

Reuses IMAGE A (Mira base) for proportions/coat/style, and the approved
Prime Distortion image for the shared vine-hair/flower family
resemblance — but must NOT inherit Prime's dark torn dress, root-crown,
pixel corruption, or cyan-as-corruption-colour. She keeps her actual white
coat (vines bursting through at a few points instead of replacing it),
her real cyan trim/buttons/circuit-lines/boots, and ADDS a soft green glow
+ vivid, slightly oversaturated colour as the only corruption signature.
No pixelation, no colour-split, no root-crown.

She holds two different weapons, one per hand — a plain "mass-issued"
echo-print of the True Story pistol (same general shape as Cole's, but
without his ornate carved flourishes, since it's a cheap mass copy) and a
Verdant Sapling Lance (living grown green wood, bark-textured shaft, a
sharp woody spearhead, a few small leaves sprouting along the shaft — no
reference image exists for this piece, it's described from scratch).

Expression should read a shade warmer / too agreeable than base Mira's
neutral calm, selling "all of them sure the plan is good" — not the blank
corrupted stare that belongs to Prime.
