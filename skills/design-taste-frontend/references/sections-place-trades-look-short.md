# Place: order by trade, look and the short page

The trade orders, palette/type/motion rules and short-page build behind `sections.md` section 4. Read that section first; open this file for the trade's section order, for the look, and whenever a place has under 8 usable photographs.

## Order by trade

Each starts hero, visit; the rest in this order, 4 to 6 screens:
- **Cafe:** menu as text with its composition; the place (its composition or a story row); beans
  or goods only if sold.
- **Bakery:** what it bakes (goods with prices); orders (one card per kind); the process (its
  composition, a `strip` or `trio`, one screen at most). Several shops: a ruled list, each with its street.
  Under 8 frames (the library deals a bakery 4) it is the short page (below).
- **Guesthouse or small hotel:** the hero is the landscape of its region when the brief names one
  (a remote house is sold by where it stands, as Fogo Island Inn is); location as the visit (how to
  arrive, the `address` moment fits); rooms; the house (shared spaces and breakfast in its
  composition, `bleed` for the land around it, no labels); booking. Check-in and check-out beside the rooms and in the footer.
- **Shop or bookshop:** new in (goods with Add); categories as a plain text list; one story row; the
  footer with each shop's address and hours and the newsletter. Nav: four to six category words (`system.md` Nav; four on nav-split).
- **Bike shop:** visit and workshop (usual repair turnaround); workshop prices as ruled rows with
  "Book a service"; new in (cut-outs on white, name and price); brands as a plain text list; story.
- **Florist:** a notice line with delivery area, cut-off and price; delivery and visit as screen 2;
  bouquets (four 4:5 tiles, each with a price from); weddings and events (three photographs of real
  installations, what to send); workshops as ruled rows.

## Look

- **Palette, dealt by trade:** `start.mjs deal --page place --trade <trade>` deals three palettes
  made for the trade (`library/palettes.json`, `trades`: a cafe, a bakery, a guesthouse, a yoga
  studio and a bike shop each have their own), away from the last builds, so two cafes never share
  a ground and an accent. Only grounds that fit a place come (light, low saturation: the `--g-main`
  rule in `backgrounds.md`). Take the first, then `start.mjs css --page place --palette <id> --type
  <pairing>`; the next only when the first clashes with the client's own logo or photographs.
  Plan line 2 names it with one sentence on why it fits the trade, from what the palette answers
  in it ("flour-terracotta: a flour-white ground and the terracotta of a bread oven's tiles"),
  never a fact the brief does not give. The client's own colours (a painted shopfront, a logo, a
  bag label the brief gives) replace the deal: `start.mjs brand --bg "#.." --ink "#.." --accent
  "#.." --type <pairing>`, the ground from its walls, paper or shopfront (colours quoted: a bare `#`
  starts a shell comment).
- **Grounds:** the palette's ground and surface, one full surface band at most; one brand band
  (`backgrounds.md`); no dark section except that band (the nav bar may take the dark ink). Flat
  colour only (`backgrounds.md`).
- **Accent:** the palette's one accent on the primary button, the focus ring and the `colour-band`
  close, as `start.mjs` prints it (`--p-action` and its label). A client's own colour through
  `brand`: darken it in steps until its label passes 4.5:1 and it passes 3:1 on both grounds.
- **Type:** the first pairing `start.mjs deal --page place --trade <trade>` prints (it puts the
  trade's group first), display 400, text 400 and 500: a serif head with a plain sans for a bakery,
  restaurant or guesthouse; one plain sans in two weights for a shop, bike shop, florist or studio;
  a soft sans for a cafe or a yoga studio. Sizes in `layout-v4.md` section 5.
- **Motion:** the hover layer only (`motion.md`), and it must show: the nav words and links draw
  their underline, a linked photograph zooms 1.03 inside its frame while its card lifts 2px,
  buttons step and press, arrows move 3px. On load the hero enters once (`motion.md`); on scroll only
  the dealt moment's own section moves (`moments.md`); nothing else moves by itself.

## The short page (under 8 photographs)

Under 8 usable, whatever the trade (the count in `sections-place-build.md`, Plan and length): three screens, 2,700px at most at 1440 (the tablet
runs longer, below; four with no photograph, Its one moment below): hero, one `--h: 1` section holding the
visit and the offer, footer.closing. With one or two good photographs, the best is the hero's and
the other is the section's, in one row with the groups (With its photograph, below). With none, the hero is a statement on `.ground-brand` (`deal.mjs --hero statement`: the
h1, the sub-line, the inverted button) and the section has no picture on purpose (the one
exception to "two picture-less sections are never neighbours").
- **The section** is open type on the page ground, never a card or a ground box (across the `.wrap`
  that is a band): the offer as ruled text in groups (a maker's tableware and its classes are two
  groups of rows, prices visible), then the visit block as three `span-4` columns on the grid
  (address, hours with today marked, access; a phone only when the brief gives one). A maker's
  story is one 20/30 paragraph at the head of the visit block, never a section of its own.
- **With its photograph** (a bakery deals 4 frames, so this is the usual case): the groups and the
  photograph in one `.grid.grid--top` row, the photograph last (the next frame after the hero's, its
  `<img>` as `photos.mjs fetch` prints it), its top level with the group
  labels; the visit block across under the row at `margin-top: var(--s-7)`. Three groups: each on
  `span-3` and `<figure class="pl-photo span-3" style="--pl-r: 1">` (1:1, 282x282). Two groups: each
  on `span-3` and `<figure class="pl-photo span-6" style="--pl-r: 1.5">` (3:2, 588x392). Content
  about 560px at 1440, the page 2,700. A 4:3 `span-6` beside the groups runs to 852px, past 828
  (`section-height`). Every group holds the same number of rows and every name fits one line
  beside its price on `span-3` (about 24 characters: "Rye chocolate cake, 10 slices" wraps,
  245/270px, `row-lines`; shorten it, "Rye cake, 10 slices"). Under 640, `--hm: 2` on the section
  (`style="--h: 1; --hm: 2"`) and the photograph after the groups at 16:9, a
  second page-CSS rule: `@media (max-width: 639px) { #shop .pl-photo > img { aspect-ratio: 16 / 9;
  } }` (at 1:1 the section runs 119px past its two screens).
- **Nav and the main action:** three or four words, one per group, each pointing at an `id` on that
  group (`#tableware`, `#classes`, `#visit`); the main action points at the group that does it
  (`sections.md` section 1, One page). One section has no scroll-marked word: leave `aria-current` off.
- **Re-dealt without pictures** (`sections.md` section 2): `nav-split` with no panel, the close as the head row
  of `close-word` without the name. Either the brand band (the close on `colour-band`) or the name
  set wide in the footer, not both.
- **Its one moment** (the gate holds `moment-none` on every page). With a photograph in the section,
  it is `picture-develops` on that photograph: `data-moment="picture-develops"` on its
  `<figure>` (the moment wants half the wrap or more: two groups and the `span-6` photograph), dealt with `moments.mjs pick --page place --count 1 --fits section --photo`, and dealt
  again with `--exclude photo-chapters` when it gives `photo-chapters` (three or four screens of its
  own, past the short page). With no photograph, add one statement section of one screen
  (`--h: 1`) after the hero for `word-highlight` (`--fits statement`): one statement of 12 to 40
  words from the brief, so the page is four screens, 3,600px at 1440.
- **What the deal drops.** The page has no place section and no second offer:
  of the printed deal build the nav, footer, rhythm (`space`), buttons, mark and the offer's
  groups, and skip the place's composition, the type moment and the rooms layout (the `address`
  moment is not built; the visit block's three columns are the address). Write "not used" beside
  each skipped part on plan line 2.
- **At the tablet (640 to 1023) the section stays one screen,** content 600 to 830px at 768x1024.
  Stacked, the groups and the visit block run to about 1,600px: `section-height` and `one-section`
  FAIL, and `--h: 2` on that stack leaves a `hole` (768) and a `section-air` WARN, 48% (820). So keep
  the three groups and the three visit columns across, one page-CSS rule (use the ids as built):
  `@media (min-width: 640px) and (max-width: 1023px) { #shop .grid { grid-template-columns:
  repeat(3, minmax(0, 1fr)); } #shop .grid > .span-4 { grid-column: auto; } #shop .visit__cols {
  grid-template-columns: repeat(3, minmax(0, 1fr)); } }`, which makes the content about 700px, and
  `--hm` under 640. With a photograph in the section, `--h: 2` at the tablet, read as two screens:
  screen 1 the h2 and the photograph full width down to the screen's bottom padding, screen 2 the
  groups across and the three visit columns, `--padt` under its top (no `hole`; content 1,640 of
  2,048 at 768). This rule replaces the one above (with two groups `repeat(2, minmax(0, 1fr))` on
  `#shop .grid`): `@media (min-width: 640px) and (max-width: 1023px) { #shop { --h: 2; } #shop .grid {
  grid-template-columns: repeat(3, minmax(0, 1fr)); } #shop .grid > :not(.pl-photo) { grid-column:
  auto; } #shop .grid > .pl-photo { grid-column: 1 / -1; order: -1; } #shop .pl-photo > img {
  aspect-ratio: auto; height: calc(var(--pl-room) - 1.25 * var(--t-h2) - var(--head-gap));
  margin-bottom: calc(var(--padt) + var(--padb) + var(--bar) - var(--card-gap)); } #shop .visit__cols
  { grid-template-columns: repeat(3, minmax(0, 1fr)); } }` (the photograph's height leaves room for
  an h2 of one line: keep the h2 to one line at the tablet). The page is 3
  screens at 1440 and 3 or 4 at the tablet.

No mood stock, code ground, drawing, empty box or note. The report lists the shots to take
(`photos.md`). At 8 good photographs it grows to the compact page, at 12 to the full page. A place
with no photographs of its own takes the draft path and a live search first (`sections-place-build.md`, Plan and length); the
short page is for a place whose frames, counted as in `sections-place-build.md` (Plan and length), total under 8.
