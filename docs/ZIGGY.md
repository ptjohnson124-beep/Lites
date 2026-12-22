# Ziggy — design canon

**Recon / Signal · Heavenly Attuned · Echolite · Concord Unbound ·
170 HP.** `POW 12 · PREC 20 · SOUL 18 · DEF 10 · EVA 36 · ATK 10` —
highest evasion and precision-leaning stats in the party; lowest DEF/ATK.
Accent `#6fce88`. Icon: `moth`. Exo: `Molt-Shell` (25/25, regen 4/round).

**Correction worth recording**: `PARTY_SPRITE_DATA.md` attributes
"Borrowed Limb Grafts" to him — that's wrong, it belongs to a different
character entirely, **Merov** (Revenant/Merc, Mortalis/Artificial, a
mechanical-snake graft and an ocular drone array). Ziggy's own tracker
record has NO equipped items and NO grafts field at all — "no weapon kit,
room to decide" is accurate, but not for that reason.

**Personality, from his pick-lines**: scattered, hyper-aware, and
visibly distracted by insects mid-conversation — *"What KIND of insect
are you — no I'm serious, focus, is that a mantis on your shoulder—"* /
*"Okay! Okay. Focused. Mostly focused. There's a moth on you, by the
way."* / *"(already tracking three things that aren't the fight)."*
Down-quote: *"(swarm scatters)."* This isn't flavor text to skip — a
recon specialist whose attention is constantly split between the fight
and the insect life around everyone is the whole character.

## Design decisions — revised against the user's own reference set

The user supplied a much better identity reference than the old chibi:
`sprites/ziggy/ref/ziggy_portrait_ref.jpg` — his actual design. Corrects
several guesses from the first pass:

- **The "choker" is a live centipede**, wrapped around his throat in
  place of a collar/choker — confirmed directly in his own portrait
  reference, not a chain.
- **Both his covered and visible eye carry a spiral motif** — the
  diamond patch over one eye has a drawn eye-and-spiral design printed on
  it, and his real visible eye also has a spiral iris pattern. Not a
  plain dark diamond marking as first guessed.
- **He has real antennae of his own** — a bio-attunement feature, not
  jewelry or a sensor gadget. Reference for SHAPE ONLY:
  `sprites/ziggy/ref/antenna_shape_ref.jpg` (a character's helmet-horns
  next to a giant water bug) — take only the curved antenna shape from
  it, recoloured to his own navy/green scheme. Nothing else about that
  reference (the armour, the weapons, the gold colouring) belongs to him.
- **He keeps several small, well-cared-for insects on his person** — "he
  takes great care of them." Per the user: present somehow, small, in
  his hair and on him. Reference images supplied for variety/shape, not
  all meant to appear at once:
  `insect_pillbug_ref.png` (a cute rolled/unrolled iridescent pillbug),
  `insect_mantis_ref.png` (a green mantis-like winged insect),
  `insect_stagbeetle_ref.jpg` (two ornate stag-beetle colour variants),
  `insect_beetle2_ref.jpg` (a red/purple/blue ornate beetle),
  `insect_bluebeetle_ref.jpg` (a blue metallic stag-beetle, dynamic
  flying pose), `insect_goldbeetle_ref.jpg` (a gold jewelled stag-beetle
  with a hanging crescent-moon charm). Scope decision for the base
  sprite: the centipede-choker and the moth (already grounded in his own
  dialogue) are the two must-haves; adding 1-2 more small beetles tucked
  in his hair for variety, not all six at once, to keep the illustration
  legible. Open to the user asking for more if they want the fuller
  "covered in bugs" effect pushed further.
  `maple_dragon_UNCLEAR.jpg` (the "Japanese Maple Dragon" concept sheet)
  doesn't fit the insect set — flagged to the user rather than guessed
  into the design.
- **Molt-Shell reads as partial insect-carapace plating** — segmented,
  a little cracked/flaking at the edges like something recently shed and
  regrowing, not a clean uniform armor piece. Matches the name and the
  regen mechanic.
- Keep from his portrait: dark navy messy hair, a dark jacket with a
  visible strap, a small teardrop earring, his easy grin.
- Same general young-teen cast bracket as the rest of the party (no
  evidence either way in the tracker, defaulting to the house norm this
  session has used for everyone without a stated adult build) — but
  notably SMALL/SHORT, not Vergil-scale (Vergil is the cast's tallest
  child elsewhere in these docs, so using him as Ziggy's size target was
  a mistake).

## Added lore, from the user directly
- **His full name**: Ziggy **Hemipterolala** — a last name built on
  "Hemiptera," the true-bug insect order. Matches the project's pattern
  of thematically-loaded names.
- **Origin: experimented on at "Engene Inc."** — a company, logo
  unspecified beyond "it should have one." His insect nature (antennae,
  kept insects, Molt-Shell) traces back to this, not an unexplained
  mutation.
- **He carries a lab ID badge from Engene Inc on his satchel** — his own
  face, his last name, a blood splotch, and the company logo. This is
  the one deliberate exception to the house "no readable text" rule used
  everywhere else this session — flagged to the user that small legible
  text/logos are a known weak spot for image generators and may need a
  dedicated redo pass.
- **His default demeanor is a daze**, not just "distracted" — most of
  the time he's looking down at centipedes crawling on his own hands,
  which is the actual cause of his unfocused gaze, not a vague
  stylistic choice.
- **Footwear note for the whole cast going forward**: the user flagged
  that recent base-sprite redos have defaulted to similar heavy buckled
  boots repeatedly. Vary footwear per character from here on rather than
  reusing the same boot design.
