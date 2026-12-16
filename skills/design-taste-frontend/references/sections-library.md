# Section library

The recipe of every section id in `sections.md`, split across the detail files below so a session
opens only the recipes it uses. Each recipe gives the job, the numbers at 1440 and 390, the copy
with an example, the visual, the motion and the mistakes the checker or a reviewer catches. A
place page follows `sections.md` section 4 wherever it differs. This file holds what every recipe
assumes and the index; open the detail file for each id in the page's plan.

## What every recipe assumes

- **Frame.** `system.css` at 1440: `.wrap` 1280 at x 80 (a place 1200 at x 120), gutter 24, h1 72,
  h2 48; at 390: 342 at x 24. Every section is one or two screens, its h2 first, `--padt` under its
  top (`layout-v4.md`). Never add a number the system lacks; a missing value becomes a token.
- **Splits** are the page's one split pair, text left and the visual right, top-aligned
  (`.grid`, never `.grid--middle` on a split), never mirrored; on a phone text first.
- **Cards.** `cards.md` builds the card, its panel, the ground and the UI on it, and wins over
  anything here except the depth rule: two boxes at most. A card whose panel holds UI is
  `.card--open` (no box: its words on the page ground, the panel under them with four round
  corners) or runs its panel flush (`.panel--flush`); an inset panel holds only a picture. From 640
  to 1023 a card with a panel takes the full row; from 1024 to 1279 span-4 cards with a panel go
  two-up, so a span-4 panel is never under 304px.
- **Grounds in frames (tech).** The page has one effect and one card group's still grounds
  (`effects-usage.md`). Where a recipe says "the card ground", it means that group's dealt id
  with its own seed per panel; "the effect" means the page's one effect, only in the hero or the one
  `[data-visual]` frame. Every other frame takes the lit ground plain (`.frame--lit`), a flat
  `--g-alt` panel, a photograph or a diagram. Product, service and place frames hold photographs on
  flat colour: never a code ground.
- **Fragments** are pasted from `assets/ui/<name>/fragment.html` into their slot and rewritten:
  every name, number, subject, app and logo becomes the client's (`data-ui-load` shows the kit's
  sample text: drafts only). They sit in a `.stage` at their true size (`meta.json` `size`,
  `fluid`), never scaled, at the place the recipe names (else `meta.json`'s `place`). A `.fit` slot
  takes only a fragment whose minimum width fits it (`cards.md`): 324 in a 2x2 card at 1024, 256 in
  a span-4 card. The edge rule (every edge 24px clear, or cut by 24px or more with a fade) holds at
  1440, 1280, 1024 and 768; move `--ax`/`--ay` until it does. On the phone cards.css places each
  fragment 16px in, its top at `--ay-sm` (24px unless set).
- **Motion.** Fragments hold their finished picture; the one loop of a card group, split or wide
  frame carries `data-ui-loop` and its pause button; below the hero two loops are never on one
  screen; nothing moves because the page scrolled. Every timing: `motion.md`. Other kinds: no loops.
- **Classes.** Only the system's, cards.css's and the kit's. Where a recipe needs one more rule it
  says "page CSS"; that only ever sits inside a visual, plus a place's visit panel (`sections.md` section 4).
- **Photographs** lead every main section of a product, place or service page: the client's own,
  else picked with `photos.mjs` (`photos.md`), one look, shown plain, credited in the one footer
  line. No caption, name, price or link line under a bare picture: a sold item's name and price sit
  inside its card's padding.
- **Names** in the examples (Ferrow, Rotaro, Kestrow, Ledgewick, Clausewise, Fenn, Halden...) are
  invented to show the form. Copy how they are written, never the words. Proof, quotes, customers
  and figures come only from the brief (`copy.md`).
- **Logo, buttons, links.** `.nav__logo` holds the client's SVG, else the dealt mark and the name
  (the same in the footer). Buttons take the dealt look from `<html data-buttons>`; the nav's main
  action is `.btn.btn--primary` at the one button height (`system.md` Nav). Nav words, buttons and footer links go to `#ids`, the logo
  to `#top`, Contact to `#contact`; Privacy and Imprint to pages you write, or left out.

## Recipe index

### Navigation, heroes, proof — `sections-nav-heroes-proof.md`

- `nav-mega` — the company's map one hover away: product grouped by what the visitor wants, each link explained in one grey line, newest release in one picture card. Software with 6 to 12 feature pages, or several product lines.
- `nav-cards` — two to four distinct products as picture cards with a plain name and one line; a studio's service lines, or a place's offer as photograph cards.
- `nav-centre` — the quietest bar: words in the middle, logo left, main action right. Software and services with four or five plain words.
- `nav-split` — a place, shop, restaurant or studio: name in the middle, three short words left, main action right; one word opens photograph cards of what is offered.
- Heroes — the ten heroes and the place hero (numbers in `layout-v4.md` section 3; paste the dealt `assets/layout/hero-<id>.html`): copy, pictures, window heroes, and where the dimension drawing may and may not go.
- `logo-row` — real customer logos docked under the hero, software and product only; only customers whose logos may be shown.
- `quote-stat` — a named customer's quote beside one number that backs it up; merged into the section above under 495px.
- `customer-proof-row` — three named customers, one measured result each. B2B software, studios, products sold to businesses.

### Features — `sections-features.md`, and `sections-app-frame.md`

- `product-statement` — one plain paragraph on what the product is and what makes it different, then the product in one wide picture with three facts. Products, never a place.
- `features-2x2` — four features of equal weight in one screen, each with its own small working visual; one feature matters more, use the bento.
- `bento` — one main feature large and four small. Software with one lead feature, or a product with photographs of its main part and four details.
- `split-text-left` — one thing the product does, in a few sentences and three facts, beside a picture that shows exactly that. The workhorse split.
- `tabs-tour` — software only: three to six jobs, one at a time, in a frame that stays still. Click only, never timed.
- `chapter` — one feature area in depth: paragraph, link, wide frame of the product doing it, four feature names; two to four in a row for a platform.
- `app-frame` (in `sections-app-frame.md`) — the product itself big: one real app window across the `.wrap`, the list beside the open item. Every software page has one, in the hero or within the first three sections; never gaming, product, service or place.
- `steps` — how the product is used, in order, each step's result shown. Only with three real steps.

### Photographs, rooms, services, people, content — `sections-photos-services.md`, and `sections-client-slots.md`

- `photo-band` — one photograph across the screen as the section's layer, a headline on its calm, dark part. Product and service, never a place.
- `photo-pair` — two photographs side by side: inside and out, a detail and the whole, two cases of work.
- `line-up` — the models or sizes of a product, picture first, each with a price from.
- `rooms-list` — rooms, cabins or studios to rent; on a place, `sections.md` section 4 governs.
- `services-list` — what a clinic, firm or trade does, each service one line and a price from, beside one photograph; never icon cards.
- `peek-list` — a short list beside one photograph that changes to the row under the pointer, focus or tap; every row needs its own photograph.
- `people-row` — the people a client will meet, a portrait each; only the real team the brief gives.
- `integrations-grid` — which tools and file types the product works with, by their real full-colour icons; the big grid only for 9 or more tools.
- `calendar-frame` — the dates the product deals with, on the client's real month. Tech only, with real dates.
- `timeline-rail` — four dated moments in order on one line, each with a small panel. Software and product only, never a place.
- `menu-in-type` — a menu or price list in readable type beside a photograph; on a place, `sections.md` section 4 governs.
- `visit-map` — where it is, when it opens, how to get there, practical facts as rows; on a place this recipe gives only the map.
- `booking-form` — send a booking request, at most six fields; when the client books through a system, its link is the button instead.
- `client-slots` (in `sections-client-slots.md`) — frames for the client's own trailer, key art, screenshots, CAD renders, exploded model or motion video, finished now with a stand-in and taking the client's file later with one line changed.

### Price, questions, closes, footers — `sections-price-close-footer.md`

- `pricing-three` — software: three plans side by side, the middle recommended, optional monthly/yearly switch.
- `pricing-two` — a free and a paid plan, or two fixed prices; what both include said once.
- `comparison-table` — plans or models, or the product against how the job is done today, row by row.
- `faq` — the buyer's last questions, every answer open; merged into the section above under 495px.
- `close-type` — one big line and one big primary button, no picture. Any kind.
- `close-photo` — the main action beside a photograph of the place or product in use. Always the close on a place.
- `close-word` — h2 and button, then the client's name set across the `.wrap`. Software, product and service.
- `footer-columns` — the quiet footer on the base ground: company in one plain line, sitemap, legal row.
- `footer-dark` — dark ground, the name set large, link columns. Software and product.
- `footer-visit` — a place's or local firm's footer: where it is set large, the way there, the hours.
- `footer-statement` — close and footer as one designed slab on the page's lit ground. Tech only.

### Page plans — `sections-page-plans.md`

Five worked deals, one per kind (a game apart from software): Software, Product (plus the
no-photographs-yet variant), Gaming (plus the no-art-files variant), Place, Service. Yours comes
from the dealers; neighbours never share a layout, splits keep one side, a calm section follows
at most two visual ones, a card layout shows at most twice.

## Detail Files

All in `references/` beside this file. Open with `muse.read` only the file(s) holding the ids in
the page's plan; each recipe is complete in its file and assumes the shared rules above.

- `sections-nav-heroes-proof.md` — the shared nav bar, `nav-mega`, `nav-cards`, `nav-centre`, `nav-split`, the heroes' copy/picture/window/drawing rules, and proof (`logo-row`, `quote-stat`, `customer-proof-row`). Open for every page's nav and hero, and when the brief gives real proof.
- `sections-features.md` — `product-statement`, `features-2x2`, `bento`, `split-text-left`, `tabs-tour`, `chapter`, `steps`, with fragment placement numbers per card. Open when the plan carries feature sections.
- `sections-app-frame.md` — `app-frame`: the two-pane table by product kind, the full page CSS, and the 1024/768/390 behaviour. Open for every software page.
- `sections-photos-services.md` — `photo-band`, `photo-pair`, `line-up`, `rooms-list`, `services-list`, `peek-list`, `people-row`, `integrations-grid`, `calendar-frame`, `timeline-rail`, `menu-in-type`, `visit-map`, `booking-form`. Open for product, place and service pages, and for those content sections on any kind.
- `sections-client-slots.md` — `client-slots`: the `CLIENT FILE` comment, trailer/motion frame, screenshot strip, CAD/exploded frame and key art, with stand-in rules. Open when the brief names client files, supplied or not.
- `sections-price-close-footer.md` — `pricing-three`, `pricing-two`, `comparison-table`, `faq`, the three closes and the four footers. Open for every page's close and footer, and when it prices or answers questions.
- `sections-page-plans.md` — the five worked deals (Software, Product, Gaming, Place, Service) with their section order and dealt choices. Open when planning a page's order or checking a deal against a worked example.
