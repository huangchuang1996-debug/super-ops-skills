# Sections

A page is built from its kind's plan; a deal changes the parts a template would fix. Every id has a
recipe in `sections-library.md`; the kind and what it may carry: `SKILL.md` sections 1 to 3 and
`effects-usage.md`; heights and edges: `layout-v4.md`. Granular gaming, product and place rules are
in the detail files at the end.

## 1. Plan in screens

Plan before building: line 1 the kind, line 2 the deal, then one line per section — id, one idea,
picture, screens (1 or 2, from content height, `layout-v4.md` section 2) and, on tech, the
effect/scene/moment holder.

- **Every section shows the real thing:** a photograph, portrait, real icons, the client's UI, a
  diagram card or (tech only) the effect. Picture-less only for a price list, FAQ, specs table,
  booking form or a dealt statement moment's section, once each, never neighbours (the no-photograph
  short page is the one exception, section 4). A quote needs a face or merges up. The picture takes
  a real share: half a tile or more, 50/50 in a split, a whole screen as a layer; the close is its
  own picture (photograph, big button or name set wide).
- **One object never carries the page** (in testing, one object in six sections capped at 4 to
  4.5). The object shown whole leads the hero and **at most two more sections**; every other picture
  section is carried by another visual kind below, no kind more than twice. A new angle, recolour
  or crop is the object again; a use photograph counts as use only when its setting fills half the
  frame or more. Write each plan line's kind; three object lines at most.

  Carries the other sections — software: UI fragments of its subject, a diagram card, real tool
  icons, a type moment, a named quote with its face, the effect or scene; gaming: the world
  (in-engine shots, else setting photographs), the crew at work (the client's screenshots), trailer
  frame, screenshot strip, type moment, real platform marks; tech hardware: its use, parts close
  up, motion video frame, diagram card held still, type moment (one figure large), context
  photograph of the trade; product: its use, people with it, parts close up, diagram card held
  still, type moment, context photograph. The object whole: `app-frame` (software), key art
  (gaming; none: setting photograph under the game's name), product photograph (hardware — or the
  client's CAD render — and product; a render only when the brief asks for 3D).
- **The client's own assets get designed slots.** Trailer, key art, in-engine screenshots, CAD,
  exploded model or motion video the brief names each gets a finished-looking slot: final-ratio
  frame, stand-in photograph (kept live-search frame; kit render still only if 3D asked), comment
  naming the client's file, never empty/grey/broken/noted missing (`sections-client-slots.md`).
  Report lists slot, file, stand-in.
- **One idea per section,** one h2, one action at most besides the main one (a pair only in the
  hero, or where a product needs "compare" beside "buy"). A two-screen section holds one list,
  table or form, or one idea in two groups, never two ideas.
- **The main action** reads the same, word for word, in the nav, the hero, the close (or the
  booking) and the phone bar, and nowhere else as a filled button (a place whose action is Get
  directions keeps it out of the nav, section 4).
- **Merge short blocks:** a quote, logo row, stat row or FAQ under 495px alone (464 at 390) goes
  into the section above as its last element, 64 to 96px under its content, no heading or ground of
  its own; an FAQ reaching 495px open is its own section.
- **Repeats:** a card layout at most twice a page; neighbours never share a layout; on software,
  product and service a calmer section after at most two visual ones, the back third calm before
  the close; repeat the section scaffold so it is learned once.
- **Proof as small exact objects,** only from the brief: named quote with a face, footnoted figure,
  press lines, rating line, real logos with permission. No big-stat rows, filler strips, check-icon
  lists or logo walls.
- **Two boxes deep at most:** a card and its picture panel, or a panel and its UI. A card whose
  panel holds UI drops its box (`.card--open`) or runs the panel flush (`.panel--flush`).
- **One page, real links:** every nav word, button and footer link to an `#id`, the logo to `#top`;
  the main action to where it is done (booking/order id, `#visit` for Get directions, else a
  `mailto:` on `.example`, `copy.md`). Never `#contact` from outside the footer (it is
  `footer.closing`'s id; the checker WARNs). Privacy, Terms and Imprint (only with the company's
  details) are small pages you write, or left out. Never `/contact`, `/[page]` or a bare `#`.
- **At 390** keep the desktop's grounds, photographs and order, each photograph after its text.
- **At 768 and 820** plan the screens again: stacked content within its screens (832px a screen at
  768x1024), else two screens there or less that stacks; the first screen ends on a whole picture or
  a clear bleed (`layout-v4.md` sections 2 and 3); write a differing tablet count on the plan line.

## 2. The deal

Deal the parts a template fixes from your kind's lists, never by taste:

```bash
node -e "for(const l of process.argv.slice(1)){const o=l.split('|');console.log(o[Math.floor(Math.random()*o.length)])}" "<nav>" "<footer>" "<close>" "<rhythm>" "<buttons>" "wordmark|initial|arc|ring|stack|dots"
```

The hero comes from `assets/layout/deal.mjs`, the pairing from `start.mjs`, never this line; a
place takes the place hero. Write the results on plan line 2 and in the `<body>`-top comment, and
build exactly those; deal one part again only when its recipe's "use" does not fit. With no
photograph, re-deal these without them, never draw them: `nav-cards` (or any photograph-card panel)
to `nav-split` with no panel or `nav-centre`; `close-photo` to the head row of `close-word` without
the name; `media-band` to `space` (a game without art keeps it: its setting photograph is the
layer); a place's hero to `statement` on `.ground-brand`. Write the change and reason on plan line 2.

- **Nav** (one fixed, opaque bar on the `.wrap`; `system.md`): `nav-mega` (link columns, one picture
  card), `nav-cards` (three or four picture cards), `nav-centre`, `nav-split` (words left, name
  middle); `nav--tone` inverse, tech only.
- **Footer** (`footer.closing` row 2): `footer-columns`, `footer-dark`, `footer-statement` (lit,
  tech only), `footer-visit` (place or service with a door).
- **Close** (row 1): `close-type` (h2, line, big button), `close-photo` (head row, then photograph),
  `close-word` (h2, button, name across the `.wrap`).
- **Rhythm:** `dark-band` (one inverse section mid-page or later, strongest visual), `media-band`
  (one full-width photograph layer mid-page, never a place), `surface-pairs` (one surface band of
  one or two sections), `space` (one ground, parted by space), `brand-band` (product: one
  `.ground-brand` section, second half). No hairline rhythm.
- **Buttons** on `<html data-buttons>`: `solid`, `pill`, `tonal`, `arrow`, `block`. **Mark** beside
  the name in nav and footer (`system.md`); a client's own logo replaces it.

## 3. The plans

Optional parts in brackets; each list is the order on the page. Tell it as a story: say what it
does, show it, prove it, let people explore. Tabs only on software, click only.

**Software** (and AI, developer tools, fintech). nav, hero, [logo-row docked in hero],
**app-frame** (list beside open item, one window across the `.wrap`, section 2 or 3;
`sections-app-frame.md`), two or three feature sections, different layouts (features-2x2, bento,
split-text-left, tabs-tour, chapter, steps), [integrations diagram card; grid only for 9+ listed
tools], [quote-stat or customer-proof-row; neither: pricing/FAQ is the calm section], [pricing or
comparison], faq, footer.closing. Pictures: client's screens live, else `assets/ui` fragments
rewritten to its names showing its own subject (`cards.md`); diagram cards; real tool icons;
effect/moments/scene as `effects-usage.md` deals them.
Nav `nav-mega|nav-cards|nav-centre` · footer `footer-dark|footer-statement|footer-columns` · close
`close-type|close-word` · rhythm `dark-band|surface-pairs|space` · buttons `solid|pill|tonal|arrow`.
Never: stock people at screens; an object render in place of the product; a page whose product
shows only as small fragments centred on coloured panels (in testing: about 3.5 points under Linear).

**Gaming** (page type software, site-kind gaming). nav, hero (the game, named), [trailer frame],
the world (one or two sections, full bleed), what you do (screenshot strip, three to five open
cards, one verb each with its capture), [a game system as diagram card], platforms and editions
(real icons, prices from), [press lines or given quote], [faq], footer.closing (wishlist,
pre-order). Hero carries the given launch date or status, never invented; key art full bleed; no
art files: type-led over a setting photograph, never an effect or random object. Open
`sections-gaming-product.md` (Gaming) for every gaming page.
Nav `nav-mega|nav-centre|nav-cards` · footer `footer-dark|footer-statement` · close
`close-word|close-type` · rhythm `dark-band|media-band|space` · buttons `solid|pill|block`.
Never: a hero that never names the game; an abstract effect, pattern or `statement` hero in place
of key art; UI fragments from `assets/ui` (no UI kit on gaming), a dashboard, SaaS widgets on
panels; a toy object of another kind, a drawn SVG or an empty panel in place of the world; stock
players at screens.

**Product.** nav, hero, range or line-up within three sections, two or three feature sections (one
benefit, own composition each), specs, proof (given review/press line), [visit-map], [faq, five at
most], footer.closing with newsletter. Every main section shows the product's world, two or three
photographs a screen (one per feature of the part it names; a grid of 4 to 8 cut-outs on one
backdrop); whole in three sections at most, use/parts/people in the rest. "From" prices on cards or
in a table, never a plan table or monthly switch; given prices only (none: "Price on request" or
none, `copy.md`). Client photographs first, else stand-ins. Tech product may take the effect, any
other none; a render only when the brief asks for 3D.

Open `sections-gaming-product.md` (Product) for every product page: the seven rules in full — big
where shown whole, never mid-size in a grey panel; whole in three sections at most, a different
picture each, never one view twice; every headline promise shown in a picture or cut; dealt
compositions, neighbours never the same, one contrasting ground; the colour choice changes the
picture and every colour offered is shown; no fact twice; buttons step and press through the motion
layer — plus no-photograph stand-ins of its own kind (full page, hero first, order card last, never
hidden, never a render) and the render only when the brief asks for 3D or a render.
Nav `nav-cards|nav-split|nav-mega` · footer `footer-columns|footer-dark` · close
`close-photo|close-type|close-word` · rhythm `dark-band|brand-band` (one contrasting ground, rule
4) · buttons `arrow|solid|block|pill`.
Never: a photograph of something else; screens of an app the product does not have; logo rows;
tabs; anything that apologises for what is missing; the product mid-size in a grey panel; the
product whole in more than three sections; one view twice; a promise not shown; a colour offered
and never shown; a fact twice.

**Service** (clinics, firms, agencies, studios, trades). nav, hero, services-list (one line and a
price from when given; peek-list when each has its own photograph), work (3 to 6 project
photographs or photo-pair), steps, people-row, proof (a given quote), [pricing-two or `rows`],
[faq], booking-form with the address, footer.closing. Pictures: the work, team and rooms, one or
two a screen; real icons for tools really used.
Nav `nav-mega|nav-split|nav-centre` · footer `footer-visit|footer-dark|footer-columns` · close
`close-type|close-photo` · rhythm `surface-pairs|dark-band|space` · buttons `solid|tonal|block|arrow`.
Never: product UI the firm does not run; stock handshakes; logos of invented clients; tabs.

## 4. Place

Cafes, bars, bakeries, restaurants, guesthouses, small hotels, shops, bookshops, florists, bike
shops, local studios (pottery, yoga; an agency stays service; a visited maker who teaches or sells
online stays a place — the door decides, the web shop is its goods section).
`<html data-type="place">`, `<meta name="page-kind" content="place">`, CSS under
`html[data-type="place"]`. Real stills, type, flat colour; one ground, one ink, hairlines, one
button style. Where a recipe and this section differ, this section wins. Feel (never copy): Daunt
Books, Prufrock, Bourke Street Bakery, Gail's, Tartine, Bonanza (a still where it has film). Open
`sections-place-build.md` and `sections-place-trades-look-short.md` for every place page.

**Never on a place:** effect, WebGL, canvas, gradient, grain, glass, print, scene, a moment beyond
the dealt one (two on a long page), loop, count, UI fragment, diagram; feature/plan cards, tabs,
accordions, switches, logo rows, timelines, fact strips, calendar card, map of an ungiven street;
ungiven rating/review/figure/quote; words on, or rounded/filtered, photographs; see-through/blurred
nav; outline/pale/blurred/rotated display type; SaaS furniture; dark section except the brand band.

**Plan and length.** Nav is not a screen; `footer.closing` is one. **Full:** 12 to 20 photographs,
at most 6 screens — hero, visit, offer, place, [orders/booking last], footer; over 6 drop the place, never
booking. **Compact:** 8 to 12 photographs, 4 or 5 screens — hero, visit, offer, [place], footer.
**Short:** under 8 usable, 3 screens, 2,700px at most at 1440. Names mean only these lengths. No client
photographs: draft path (`photos.mjs pick --trade <trade> --sections <words> --draft-lead
--pictures 12`) leads with photographs, hero always a photograph when a frame fits, land-led trade
with its region's landscape. Count decides, not trade; stand-ins listed in the report, page silent.
Mechanics: `sections-place-build.md`.

**The deal.** Never by taste; the hero and the splits are never dealt, the close is `close-photo`
while a photograph is left to show (else the re-deal of section 2):

```bash
node -e "for(const l of process.argv.slice(1)){const o=l.split('|');console.log(o[Math.floor(Math.random()*o.length)])}" "nav-split|nav-cards" "footer-visit|footer-columns" "surface-pairs|space|colour-band" "block|solid|arrow" "dots|arc|ring|petal|leaf|stack" "pair|strip|tall-small" "bleed|trio|strip|pair|wall|story" "address|name" "row|side"
```

Read them in order: nav, footer, rhythm, buttons, mark, the offer's composition, the place's
composition (deal it again while it equals the offer's), the type moment, the rooms layout. Rhythm:
`surface-pairs` (the offer on one full `--g-alt` band; the visit section on the page ground with its
panel on `--g-alt`), `space` (one ground throughout, sections parted by space), `colour-band` (the
close on `.ground-brand`, a flat fill in the place's own colour; then the footer has no name across
it).

**Designed variety without effects.** Creativity from photographs, arrangement and one type
moment. Never two sections round one picture: visit keeps its 6/6 split; every other photographed
section takes a composition, offer and place different ones, neighbours never the same; text beside
one photograph once besides the visit. Five compositions (dimensions in `sections-place-build.md`):
`bleed` full-viewport, once, never after the hero; `pair` two same-ratio, tops level; `trio` three
sizes, one subject family; `strip` four or six square details; `tall-small` tall beside h2 and a
small square. Offer deals `pair|strip|tall-small`, place `bleed|trio|strip|pair|wall|story`; rooms
their own grid. One type moment (`address|name`): street large under the visit h2, or name across
the close; never outline, pale, rotated or on a photograph. Linked photographs zoom 1.03, card lifts
2px, one such link per section after the hero. One main action a screen; Get directions hero +
phone bar (+ nav on desktop), nav "Visit" to `#visit`, footer address map-linked, never a button.
List text 16px+; credits one footer line.

**The sections** (1200 column; build in `sections-place-build.md`): hero (what, where, one fact,
one button); visit, screen 2, panel/photograph 6/6, address/hours/directions never footer-only, map
only with a given street; offer under a head row — menu/prices ruled text, whole, prices visible,
never image/PDF/tabs/accordion; rooms (4:3, facts, price from, booking link, `row|side`); goods
(four linked cards); the place (composition, `wall` or `story`); orders (lead time, collection,
price from); booking (photograph beside form, never under it); close `close-photo`, unused 1:1;
footer; required phone bar; still notice line when needed; splits 6/6 text left, never mirrored.

**Order by trade** (hero, visit first; specifics in `sections-place-trades-look-short.md`): cafe —
menu, place, goods if sold; bakery — bakes, orders, process; guesthouse — rooms, house, booking;
shop — new in, categories as text, story; bike shop — workshop, prices, new in, brands as text,
story; florist — delivery, bouquets, events, workshops.

**Look.** Palette and type dealt by trade (`start.mjs deal --page place --trade <trade>`; client
colours replace the deal); light low-saturation grounds, one surface band at most, one brand band,
no other dark section, flat colour only; one accent (primary button, focus ring, `colour-band`
close); display 400, text 400/500; hover-layer motion only, and it must show. Detail:
`sections-place-trades-look-short.md` (Look).

**The short page** (under 8 photographs): hero, one section holding visit and offer,
footer.closing; one or two good photographs split hero/section; none: a `statement` hero on
`.ground-brand` and a picture-less section on purpose, plus a statement section for its
`word-highlight` moment (four screens; with a photograph the moment is `picture-develops` on it).
No place section or second offer; skipped dealt parts written "not used" on plan line 2. Build and
tablet rules: `sections-place-trades-look-short.md`. At 8 photographs compact, at 12 full.

## 5. Visuals

- **UI** (`cards.md`): paste the fragment into its recipe's slot; rewrite names, numbers, subject,
  logo, loop `data-ui-opts` text. Sample icons become the client's tools (`data-icon`;
  `icons.mjs scan --colour` fetches). Own subject only, never a stand-in fragment; `data-ui-load`
  sample text drafts only; none on gaming.
- **Diagram cards** (`diagrams.md`): when the point is how things connect; tech 0 to 2 with pulses,
  product and service one held still, place none.
- **Real icons** (`icons.md`): every tool, app or file type the page names, in its own colours; on
  other pages only tools the client really uses.
- **Shader grounds** (tech only): the one effect and the card group's still grounds
  (`effects-usage.md`).
- **Photographs** (`photos.md`): the client's, else `photos.mjs pick`; every `<img>` carries
  `data-source` and `data-subject`.

## Detail Files

- `references/sections-gaming-product.md` — gaming rules; product's seven rules, stand-ins,
  render. Open with `muse.read` for every gaming/product page, after section 3.
- `references/sections-place-build.md` — place length, draft path, variety, composition
  dimensions, type moment, section builds. Open with `muse.read` for every place page.
- `references/sections-place-trades-look-short.md` — order by trade, look, short page. Open with
  `muse.read` for every place page, and under 8 photographs.
