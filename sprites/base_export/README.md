# Base sprite export

One still per character — the first frame of each one's `idle` clip (or its
first clip, for anyone without an idle), pulled straight out of the atlases
packed into `tracker/BLACKBOX_MERC_OS.html`, cropped to its ink and saved
with transparency.

- `<name>.png` — 33 individual sprites, transparent background.
- `all_base_sprites.zip` — all of them together.
- `_ALL_BASE_SPRITES.png` — contact sheet, 7 across.

**The contact sheet is scaled by atlas `unit`, not by cell.** A cell is as
large as the biggest clip packed into it, so fitting cells would draw Dahlia
(unit 73 in a 324px cell) tiny beside Yaviel (unit 108 in a 96px cell).
`unit` is what makes two characters comparable, so heights on the sheet are
the real relative heights.

Regenerate by re-running the extractor against the tracker; nothing here is
hand-edited.

## Not in here

These exist as finished art but are not packed into an atlas yet, so they
cannot be exported this way:

| character | where it is |
|---|---|
| Charity | `sprites/charity/ref/charity_FINAL.webp` |
| The Fusion | `sprites/fusion/ref/fusion_FINAL.webp` |
| Vergil (new) | `sprites/vergil/ref/vergil_FINAL.webp` — the atlas still has the old one |
| Cole (new) | not yet generated |

Yaviel IS packed, so the sheet shows her current sprite.
