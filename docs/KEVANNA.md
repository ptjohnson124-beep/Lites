# Kevanna — design canon

**She is a teenager, and she is not drawn small or soft.** Lean, wiry and
tall for her age — long-limbed, flat and hard through the torso, with a
SHARP face: defined jaw, high cheekbones, narrow chin. Someone who has been
doing this far too long for her age. About five and a half head-heights, and
fully covered: her shirt buttons to the collarbone. Her presence comes from
her height, her arsenal, her coat and her face — never from her figure. Her `adult_state` gate is a MECHANICAL
state in her engine (it gates TIGER_MANIFEST and the exposed lattice); it is
not her appearance, and her sprites are not drawn as an adult.

She had no design doc, which is why her sprites have been drawn from the
art alone. Everything here is from her tracker record.

**Blade / Striker · Mortalis / Cyberpsychosis · Hungerlite (Outlier) ·
Emberine Cradle · 280 HP · accent `#ff6b70`**
`POW 24 · PREC 18 · SOUL 18 · DEF 10 · EVA 36 · ATK 28` — the party's
highest attack and lowest-but-one defence. She closes, she does not block.

`soulEngineType: "hellish"` · `ico: "tiger"` · Hz band 15–560, stable
210–430 — by far the widest frequency range in the party.

## The one line that decides her look

> Hardware: right arm (Ossia rail-arm), skull (jaw frame + optic),
> brainstem (redwire hub). **Everything else is meat — but the soul engine
> has overcharged her whole nervous system red.**

**She is not a chrome body.** Only three places are machine. The red is her
own nerves, overcharged and glowing through skin. Draw red as LIGHT UNDER
MEAT, branching the way veins branch — never as tubes, plating or cable.

## Her three machine parts, and nothing else

| part | where | note |
|---|---|---|
| **Ossia Rail-Arm** | **right** arm, rail-grafted to the shoulder | her strike arm; broken she hits a quarter lighter |
| **Jaw Frame & Optic** | skull plate, jaw, one optic | broken, "she loses her footing on the world" |
| **Redwire Hub** | brainstem | the hub her red wire-nerves run through |

## The Unbound Collar

Her soul engine has a physical form and it is **a segmented obsidian
collar, throat-fused**, coated in "Hunger-glaze". It consumes power at
death. It should be on every drawing of her and has been missing so far.

## The Tiger is not a motif — it is a passenger

**ASTERION-W, the Warden-Custos Protocol.** A bound **divine guardian
construct**, fused into her at near-death, living as an embedded executive
process inside the Redwire lattice. It cannot currently be summoned
separately. `TIGER_MANIFEST(){ GATE:adult_state }` — the Redwire builds it
out of itself, and "Tiger Manifest" is a status that makes her tail read as
*the construct's own* limb rather than hers.

So: a holy guardian animal, trapped inside a woman whose nerves are on
fire. That tension is the character.

## The Junkyard Demon

Her own first line is **"Junkyard Demon. Don't wear it out saying it."**
A whole merc grade is named after her, "whether she likes it or not."

It is a mechanical state, not a nickname:
`THE_TITLE__JUNKYARD_DEMON()` — requires ASSIMILATED ≥ 2 or DELUSION ≥ 50 ·
+15% damage · **fear aura** · talk-down −0.20 · **auto-fires at DELUSION ≥ 80**

And the crucial line: **"the Demon has no body of its own — it IS
Kevanna's."** When the Demon is out, it is wearing her. There is no second
creature to draw.

## Why she behaves the way she does

- `NUMB()` — shakes off Staggered/Stunned/Disoriented/Rattled at 70%, and
  banks the pain as debt. **"She barely reacts to pain; it all arrives
  later."**
- `THE_BILL()` — at pain debt 100 it all lands at once: Stunned, −20 PMF,
  +10 CYBER.
- `LAPSES()` — each round she may LOSE THE TARGET, OVERLOOK THE FLANK,
  FORGET THE BUFF, IGNORE THE TELEGRAPH, use the WRONG TOOL, or FORGET AN
  ALLY. Her attention fails, not her body.
- `SCRAP_FEAST__INGEST()` — **she eats tech.** Heals her, repairs her
  cyberware, raises CYBER and DELUSION. DORMANT FEAST is a jaw weapon,
  and she is the one who **bit the front off Cole's True Story.**

## Her kit

MIX N' BITCH (claw) · RED-LINNER · **DORMANT FEAST (jaw)** · BPM GUN ·
BOMBTASTIC END (warhead) · PROUD LUV (MF shotgun, Pyrelite) ·
**EXO-EXTENSION (redwire tail, pierce)**

Draw three or four, not seven. The tail, the jaw, the rail-arm and one gun
is already a full silhouette.

## Her three states

Her sprite system already names them: the feed's AFTER map hands
`cyberpsychosis` on to `unchained`, and her engine is the "Junkyard Demon,
**Unbound** variant" wearing the **Unbound** Collar.

| state | she is | the tell |
|---|---|---|
| **baseline** | bored, contained | flat face, collar sealed, blades retracted |
| **cyberpsychosis** | delighted, manic | enormous grin, slouched on her tail coil, blades out, RED-LINNER drawn |
| **unchained** | **empty — nobody home** | collar split open and pouring light, maw deployed, standing too straight |

The arc is **bored → delighted → empty**, and the third beat works by
inverting the second rather than escalating it. More grin and more energy
would read as "winning"; a slack face on a body standing perfectly to
attention reads as someone else driving. `THE_TITLE__JUNKYARD_DEMON()`
auto-fires at DELUSION 80 with a fear aura, and "the Demon has no body of
its own — it IS Kevanna's", so there is never a second creature to draw.

**Not hers:** `TERMINAL_CYBER_MANIA` and `QuietMania` belong to YAVIEL's
FatalFetalChromism module, not to Kevanna. They are easy to misattribute
when searching the tracker for deeper psychosis states.

## Her other side

She built **Cole's lattice arm and his right leg**, and those docs call
that work *"careful and well made."* Her own body is savage; her
craftsmanship is precise. Both are true and the contrast is worth keeping.

Down-quote: **"Fuck.."** Pick lines are bored and hungry, never cruel.

## Colour

`#ff6b70` is a **coral-red**, not magenta and not hot pink.

| colour | the one place it goes |
|---|---|
| crimson | the nerve lattice, the optic ring, the tail's core |
| obsidian black | the throat collar |
| silver | the rail-arm and the jaw graft |
| **bright pink** | **the MIX N' BITCH and PROUD LUV housings only** |
| red / black / gold | RED-LINNER |
| violet-purple | her organic eye |
| crimson and purple | the oversized jacket |

Pink belongs to her manufactured weapon housings and reads brilliantly
against the dark coat. It never goes on her body, her lattice, her optic or
her tail — those are crimson. The two reds doing different jobs is the
point.

## She carries all of it

Seven weapons is not too many for her, and stripping her back was a mistake.
Her arsenal is one coherent system — all of it hers, all of it built or
taken by her — and the sheer mass of hardware stowed across her back is a
large part of why she reads as dangerous. PROUD LUV across the upper back,
RED-LINNER diagonal, MIX N' BITCH on the rail-arm, DORMANT FEAST in her jaw,
the tail. Draw the lot.

## Generation-process lesson — stop regenerating, start repainting

Five full regenerations in a row each fixed some things and broke others:
an extra floating hand appeared, then the grip read as loose claws, the
tail lost its visual weight, the jaw degraded. Full regeneration re-rolls
EVERY element each time, including the ones that were already working —
it is not a safe way to fix one remaining problem.

The one clean result in this whole run was a narrow repaint: a single
attached image, "keep everything else exactly as it is," one change
requested. It is both cheaper and more reliable, because nothing that
already works is put back at risk.

**Once a generation has most of the design right, stop regenerating from
the full prompt. Switch to narrow, single-purpose repaints for whatever
remains wrong, one at a time, each verified before the next.** This
applies beyond Kevanna — treat it as the default once a character's base
is close.

## Second process correction — keep edits one sentence, not one essay

Even the "narrow repaint" still bundled six fixes with full paragraphs of
reasoning per fix, and the result degraded further: a duplicated sword
hilt with no blade, a repositioned arm, eyes that read as biological
mutation rather than digital glitch. A repaint with six instructions and
six pages of justification is still a full rewrite in disguise — the
model has just as much room to reinterpret as a fresh generation.

**The actual fix: one change per edit, stated in one or two plain
sentences, with no design rationale attached.** "Make the tail longer,
same style, nothing else changes" is a different and much safer request
than a multi-paragraph section explaining the tail's full route and why.
Reserve full construction specs for a genuine first build; once a
character exists, every later change is this short.

## Third process correction — the terse isolated edit did not register at all

The minimal one- or two-sentence edits ("make the tail longer, same style,
nothing else changes") produced a result nearly identical to the clean
base — no length change, no eye glitch, nothing visibly different. That is
a different failure from the earlier bundled-repaint one: that time the
model over-applied and redesigned things; this time it under-applied and
effectively ignored the instruction.

The likely cause: with an attached reference image, this pipeline leans
heavily toward reproducing it, and a very short text diff does not carry
enough weight to pull the output away from that anchor. The lesson is not
"shorter is always safer" — it is **one vivid, concrete paragraph per
element that is actually changing, and total silence about everything
else**, rather than either a multi-page justification-laden rewrite or a
single clipped sentence. A real pose or behaviour change (stance, what is
held, how something moves) is not a small diff at all and should be
treated as a full, focused generation — concise, but complete enough to
actually move the output.

## Canon — she is the FIRST demon, and the word is a misnomer

Dropped mid-session and worth preserving precisely: no utterance of a
"demon" existed before her. She coined the term — the Junkyard Demon title
is not a reused myth, it is the origin of one. And it is a misnomer on
purpose: **DELUSION is the correct word for what she has, not possession.**
ASTERION-W, the thing bound into her Redwire lattice, is a captured DIVINE
guardian construct, not an infernal one. People call it a demon because
that is the only word they have for something that frightening living
inside a person — they are wrong, and she has never corrected them.

**Her true demonic Delusion state is tied to gaining the WINGS VIRUS**, and
the in-progress STORM mechanic is partly modelled on her. This connects
UNCHAINED to something more specific than "DELUSION hits 80": it may be the
moment she is infected with Wings and the mislabeled "demon" finally has
something to point at that looks the part. Revisit this before designing
Unchained — it is no longer just a numeric threshold, it has an infection
event behind it, and it ties her into the Storm/Wings-virus arc rather than
sitting alone.

## The Fear Husk (`JUNKYARD DEMON — Fear Husk`, stage 4-2)
Not part of her and not a second passenger: what she fears, rendered by the
storm. GIGA's Custodial Shunt had been recording it, and that is where the storm
got the shape (GM reveal in 4-3). Her true demon state stays tied to the Wings
virus, which is when this could stop being a husk.

Look: the user's reference, signed by another artist (kept out of the repo;
credit if shared). Glow moved from magenta to crimson. Maw, red wire and antenna
spine come from its tracker grafts. Prompt: `kevanna_fear_husk_prompt.txt`.

Approved: `sprites/kevanna/ref/fear_husk_APPROVED.png`, first generation.
