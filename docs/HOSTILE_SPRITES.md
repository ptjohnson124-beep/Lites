# Generic hostile sprites

Four category sprites, each standing in for any hostile of that type that has
no sprite of its own — the same role `wingshusk` and `verdant echo` already
play. Prompts are `docs/hostile_*_prompt.txt`, references in
`sprites/hostiles/ref/`.

## What the tracker already says they are

Each prompt is written off the unit's own record rather than off the reference
image alone:

**Error** — `Fractal`, lvl 12, mass deployment, icon `prism`:
> *"a torn-off piece of the Choir Storm, rendering wrong where a body should
> hold shape"* … *"A shard of choir-static given just enough shape to stand —
> limbs that don't finish rendering."*

That last clause is drawn literally: **at least one limb ends in an unrendered
stump.** The elites in the same family are `Cadence Error` (lvl 25, *"gets the
rhythm right and the person wrong"*) and `Anchor Error` (lvl 35, *"the one that
already found the real one, and has been hauling since before anyone
noticed"*), so the generic has to read as a failed render of a *person*, not as
a creature.

**Wire-Bound Cantor Husk** — lvl 24, icon `halo`:
> *"a Cantor husk grown through the scrap barricade — summoned when somebody
> touches the wire"* … *"The wiring the barricade absorbed finished the
> sentence the husk was started on."*

So the cables are not restraints, they are **what finished it**, and the prompt
says so: they plug into hard couplings set in its shoulders and ribs, and they
hold it up — feet barely weighted, heels lifted.

**Choir Husk** — from the variants block:
> *"what a storm leaves where a person was standing: the shape of them,
> rendered out of choir-static."*

Hence a flat black silhouette with ragged edges and no interior detail at all:
a person-shaped **absence**, with the signal bursting out of where the head
should be. The related `Glitch Husk` line — *"the signal keeps trying to finish
a sentence it started decades ago"* — is what the loose curling strands among
the rays are for.

## The elite Cantor is a redesign, not a copy

The reference for it is an ink-sketch demon with a scythe on a red field. The
user's instruction was to **redesign it machine-like**, so the prompt takes
silhouette and attitude from that image and explicitly refuses everything
organic about it: no bone, no chitin, no horns, no spines, no veins, no
weapon. What it keeps is the **conduits** from the plain Wire-Bound Cantor,
which is what makes it read as the same family's heavy version rather than an
unrelated monster.

It also hangs from a hook and chain, like the second reference, which pays off
the plain version's "the cables hold it up" at a larger scale.

## Heights — proposals, set at pack time

The hostile band currently runs Wings Husk 181.4, Guise 185.4, Ralkis 190.6,
Neven 194.2, Husk 200.1, Angi 215.5, M.C.P. 228.5.

| | proposed |
|---|---|
| Error | 178 |
| Wire-Bound Cantor | 200 |
| Wire-Bound Cantor, elite | 222 |
| Choir Husk | 185 |

These are `unit` values written after packing and cost nothing to change.
