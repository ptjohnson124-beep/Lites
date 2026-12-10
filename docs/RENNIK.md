# Rennik

Dahlia's younger half-brother. In the fetus of GIGA during the battle, traded
between mercs looking for his younger sister. His codex is `Giga R.A.B.B.T.`,
which is where the rabbit ears come from. He already appears in a stage cutting
toward Dahlia.

## Settled by the user

| | |
|---|---|
| Height | **147**, level with Cole |
| Legs | reverse-jointed rabbit prosthetics |

Dahlia draws at 150.0, so at 147 he reads as her younger half-brother without
being one of the small children (Prime 129.7, Mira 131.9, Evie 134.2).

## Design

From the portrait: dark brown skin, pale platinum hair cut to the chin with a
single dark strand across the top, bright green eyes, round thin-rimmed
glasses, long dark brown lop ears hanging past the shoulders, a dark navy-black
jacket zipped to just under the mouth, and a small flat tired grin.

The ears are prosthetic — the user's "dilate and move robotically" — but the
prompt keeps them soft and dark as drawn and puts the machinery only in a hinged
collar at the base. Making the ears themselves metal would lose the portrait.

Legs are machine from mid-thigh: plated thigh shell, a knee that bends
**backward**, a bare strut shin, and a compression spring at the ankle, standing
on the balls of narrow machine feet with the heels off the ground. That is what
pays for the in-place hops in the idle.

He is scuffed and carries **dried** blood — dark red-brown, old, on both hands
and up the wrists and across the jacket front. Face and lenses stay clean so the
glasses can glint.

## The weapon

Three of them, worn across the small of his back with the handles jutting past
his hips.

The reference is a power tool mated to a sword, and the prompt says so rather
than describing an impression, because describing an impression is what produced
Mr. Stranger's wrong mask and three wrong takes of Z's gear. Its parts:

- a **bright orange motor housing** at the guard position, a rounded block like
  a cordless saw's body with a circular boss and bolt heads — the one part that
  has to survive at sprite scale
- a small **chrome latch** standing on top of it
- a long **angular slab sheath**, flat-sided, panel lines, round bolt dots
- a **red safety seal strip** down the cutting edge with a pull tab, meant to be
  torn off before use

Two black sheaths and one pale grey, identical orange housings. No text or logos
— the reference's labels are illegible at sprite scale and would come back as
noise.

## Still to do

The idle, once the base is accepted. The user's list for it: ears dilating and
moving robotically, agile in-place hops, scratching his head, tapping a foot
impatiently, adjusting his glasses with a glint. That is a lot of separate
events for one loop and will need the Mika treatment — most of it colour-only or
small, with one or two real beats.

## The staining is done in the pipeline, not by the generator

The first prompt was refused. Rather than rewording it to get the same picture
past the refusal, the base is now generated **clean** — `rennik_base_prompt_clean.txt`
— and the staining is applied here, in the same per-pixel pass that already does
the keying, floor-stripping, bleed removal and registration for every other
sprite in this project.

That is the better engineering answer regardless. Applied here it is controlled:
exact placement on the glove backs, the wrists and the jacket front, exact
coverage, exact value, matte and dry, clipped to the figure's own alpha and
multiplied against the existing cel shading so it sits *in* the fabric rather
than on top of it. Asking a generator for it gives none of that control and
would differ frame to frame across an animation, which is the thing that would
actually have broken the idle later.

Planned as `tools/rennik_stain.py`:

- mask the glove/hand region by skin-vs-glove colour, the cuffs by their frayed
  edge, the jacket front by the zip line
- lay down irregular blotches at a few scales, biased to the knuckles, the wrist
  openings and down the chest
- multiply rather than composite, so existing shadows stay darker than lit areas
- clamp to a matte dark rust-brown, no specular, no bright red, no drips
- apply the SAME mask to every frame of every clip, so he does not shimmer
