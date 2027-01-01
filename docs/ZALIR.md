# Zalir — design canon

**Bulwark / Anchor · Mortalis / Cyborg · Terralite · Verdant Spiral ·
300 HP.** Earth-elemental soul engine. Grafts: Tremor-Leg (broadcasts
position on revive). Weapon: Sand-Plate Shield — ARM-CORE_v2.0, carried
stowed/folded flat on the left forearm, not held out. Masadi, a
Dustwalker — desert nomad guide. Accent `#6fce88`.

## Base — approved
`sprites/zalir/ref/zalir_base_v2_APPROVED.png`. Prompt:
`docs/zalir_base_prompt.txt`.

- HE IS A CYBORG, not armoured — the machine IS him, not worn over him.
  Reads at a glance as an ordinary kid in travelling clothes.
- Limbs are so high-tier they read as skin, not metal — warm skin tone,
  only extremely fine serration-like seam-lines as the tell (never
  plating, never visible joints).
- One eye stays his normal pale near-white iris; the other is a built
  tracking optic — a small targeting-reticle pattern, cool pale blue-grey.
- Dustwalker travelling gear: open dark hoodie with more travel-worn
  detail (chest strap + rolled bundle, frayed cape-flap at the shoulders,
  hand-stitched route-tally marks, sun-bleached patch where a sect badge
  used to be), a long ronin-style sand-scarf trailing to knee height,
  full-length trousers running all the way to the boot line (no bare leg
  ever visible).
  One thin flat gunmetal halo ring, no glow.
  Carries a plain wooden wanderer's staff (not a weapon) in the base
  version only.

## Error render (hostile impostor) — approved
`sprites/zalir/ref/zalir_reveal_FINAL_APPROVED.jpg`. Prompt:
`docs/zalir_error_reveal_FINAL.txt` (+ `docs/zalir_EDIT_face_aura_burst_chatgpt.txt`
for the final face pass). Shares the HOSTILE_SPRITES.md "Error" family
with other corrupted renders (Anchor/Cadence/Static/Verse Error,
Char-Error) — built from `sprites/zalir/ref/error_template_style_ref.webp`,
used ONLY for its flat colour palette (hot magenta, cyan, white, sick
yellow-green), never its body/halo/hand shape.

- No staff in this version; both hands visible.
- STANCE IS THE KEY MOVE: still, straight, feet together, arms hanging
  symmetrically, doll-like — NOT a braced/aggressive pose. Uncanny comes
  from calm stillness next to visible damage, not from threat-posturing.
  (First pass used an aggressive braced stance; corrected after the user
  flagged it as reading as "monster about to fight" rather than "wrong.")
- Half his face lifts forward off the skull like a loose mask, limp and
  still (never dynamic/flung/exploding). Underneath: hard-edged vertical
  colour BANDS (magenta/cyan/white/yellow-green), never a single flat
  tint. A MASSIVE hard-edged crystalline shard-burst pours off that side
  of his head/shoulder — same faceted rendering language as the broken
  halo, scaled way up. Fine hairline cracks creep into the intact half.
- Both forearms show the base's seam-lines, PLUS a small gap each with a
  dense tangled mass of wires/tendril-appendages hanging well past the
  fingertips. Blood on both hands/forearms, fresh (wet sheen, never
  dried/tacky), plus a few small sparse flecks on the shirt/jacket front
  and jaw — never a heavy smear/splatter.
- Halo fractured into offset jagged arcs with loose drifting splinters,
  colour-flicker at the break points, pixel-noise dust nearby — broken,
  not replaced with a different shape, not glowing.
- Two small "failed render" tells: a magenta/black checkerboard
  missing-texture patch on the clothing, a texture-seam mismatch, a small
  clean clipping error between two clothing layers.
- A thin glitch/scan-tear line and a faint colour-split ghost afterimage
  run down one side of his silhouette.

## Process notes worth keeping
- **Content-policy trigger here was specific phrasing, not gore level.**
  Naming an act of violence against a named character ("drove that hand
  through Felana") got refused twice in a row; dropping the narrative
  framing and keeping only the visual result (blood on his hand) cleared
  it immediately. Later, stacking "blood on clothes" on top of an
  already-extended wire/blood pass got refused again — that one isn't
  about wording, it's about total blood density across the whole figure
  building up over several edits. When a refusal repeats with zero extra
  detail from the service, isolate the newest variable and drop it,
  rather than guessing at word choice a second time.
- **"Bypass" is a line, "rephrase an ambiguous description" is not.**
  Declining to help find ways around a generator's content filter is the
  right call; fixing genuinely ambiguous or over-dense wording so it
  doesn't trip a false positive is a different, legitimate activity.
- **Aggressive ≠ uncanny.** A braced combat stance reads as *threat*; the
  doll-like still stance reads as *wrong*. These are different registers
  and worth distinguishing explicitly when "make it scarier" is the ask.
- **A reference image can donate a concept without donating its style.**
  The aura-burst reference was soft/painterly/blended — scoped explicitly
  as "concept reference for scale and drama only, do not copy the
  rendering," and it worked. Tie the borrowed idea back to an
  already-established in-house rendering language (here: "same faceted
  shard treatment as the broken halo") rather than leaving the house
  style to be inferred.
- **Switching generators mid-task needs a format switch too.** The
  multi-image "IMAGE A/B/C..." build format suits a from-scratch
  generation; moving to ChatGPT to edit a specific prior result needed
  reformatting as a two-attachment "keep this exactly, change only X"
  edit instead — same content, different shape of instruction.
