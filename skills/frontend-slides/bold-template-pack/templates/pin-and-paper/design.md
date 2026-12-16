---
version: alpha
name: Pin & Paper
description: Field-notebook editorial system — yellow legal-pad paper, deep cobalt ink, fractal-noise grain, hand-drawn safety-pin SVGs pinning cream cards to the page, Caveat hand-script annotations, Space Grotesk printed headlines, DM Mono archival labels.
colors:
  paper: "#EFE56A"
  paper-2: "#F5ECA0"
  paper-3: "#E8D85A"
  paper-extra: "#FBE6A4"
  cream: "#F8F1D6"
  kraft: "#C9A66B"
  ink: "#1F3A8A"
  ink-soft: "#2D4FB8"
  ink-line: "#3457C4"
  ink-deep: "#0E1430"
  red: "#C2342B"
  olive: "#6B7A2E"
  orange: "#D8702A"
color-aliases: {c-bg: paper, c-text: ink, c-card: cream, c-stamp: red}
canvas: {width: 1920px, height: 1080px}
spacing:
  pad-edge: 64px
  pad-top: 110px
  pad-bottom: 90px
  card-pad-md: "28px 28px 24px"
  card-pad-lg: "32px 22px 22px"
  card-pad-xl: "36px 28px 28px"
  card-pad-quote: "60px 80px"
  grid-gap-sm: 22px
  grid-gap-md: 28px
  grid-gap-lg: 32px
---

# Pin & Paper

A field-notebook editorial system on one material premise: every slide is yellow legal-pad paper, closer to a lab journal pinned to a corkboard — analog field reports, vintage public-notice boards, scientific diary pages — than a polished deck. Cream cards are pinned to the page with hand-drawn safety-pin illustrations; a hand-script face carries the personal voice in the margins. Exact verbatim token definitions live in the detail file listed at the end; this document carries every value needed to build with the system.

## Fixed-Stage Policy (frontend-slides)

Generate the deck as a **fixed 1920×1080 stage** that scales uniformly to the viewport. Preserve the 16:9 canvas on every screen, phones included; letterbox or pillarbox, never reflow slide content for mobile. This overrides any viewport-fluid behavior (`100vw`, `100vh`, `vw`, `vh`, `clamp()`) in the source template — treat those values as proportions to translate into 1920×1080 coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify screenshots for text overflow and panel overlap. The `<deck-stage>` component manages navigation (keyboard, touch, wheel), scaling, and presenter chrome; without it the canvas renders at native pixel size. Print export depends on the stage's print handling, and the grain overlay may not survive PDF export — test before assuming texture transfers.

## Palette and Defaults

| Token | Value | Role |
|---|---|---|
| `paper` | #EFE56A | Dominant page surface, saturated cadmium yellow |
| `paper-2` | #F5ECA0 | Alternate card fill, breaks adjacent same-tone cards |
| `paper-3` | #E8D85A | `.deep` slide variant, higher contrast |
| `paper-extra` | #FBE6A4 | Most differentiated card variant, usually slightly rotated |
| `cream` | #F8F1D6 | Standard card background, recedes from the loud page |
| `ink` | #1F3A8A | Universal text, border, divider, pin, and shadow color |
| `ink-soft` / `ink-line` | #2D4FB8 / #3457C4 | Lighter cobalt variants, rarely used |
| `ink-deep` | #0E1430 | `.ink` slide variant background |
| `red` | #C2342B | Stamp and negative pill only — never general text, fill, or border |
| `kraft` / `olive` / `orange` | #C9A66B / #6B7A2E / #D8702A | Defined but inactive, reserved tertiary tones |

Defaults: slide surface is always the paper surface with grain (below); headlines and body are `ink` on yellow/cream and `paper` on ink (muted lead at opacity 0.85); cards are `cream`, reaching for `paper-2`/`paper-extra` to break up neighbors; borders are 1.5px `ink`; labels/chrome are `ink` at opacity 0.65–0.75; Caveat is `ink` on yellow/cream and `paper` on ink, never any other color. Cream is the card fill and yellow is the page fill — a yellow card on the yellow page disappears, and a cream page collapses the layered-paper reading.

## Typography: Three Voices

Three web fonts, non-overlapping roles. Switching a voice to another face collapses the editorial register.

- **Space Grotesk** (400/500/600/700) — printed, official, typeset: every headline, display moment, and body paragraph. Stack: `Space Grotesk, Helvetica Neue, Arial, sans-serif`.
- **Caveat** (500/600/700) — handwritten, personal, a note in the margin: marginalia, "me" annotations, step numerals, pill labels, oversized script ordinals. Stack: `Caveat, cursive`.
- **DM Mono** (400/500) — archival, catalog-card: chrome lockup, footer meta, source attribution, axis labels. Stack: `DM Mono, ui-monospace, monospace`, always uppercase with 0.12–0.18em tracking.

| Token | Size/weight | Line-height / tracking | Use |
|---|---|---|---|
| `scribble-mega` | Caveat 360/700 | 0.8 | Decorative oversized quote-mark glyph |
| `display-mega` | Grotesk 196/700 | 1.08 / -0.04em | Cover headline |
| `display-section` | Grotesk 168/700 | 1.05 / -0.04em | Section divider (on ink slide) |
| `display-stat` | Grotesk 168/700 | 0.85 / -0.04em | Hero stat figure |
| `h1-cta` | Grotesk 130/700 | 1.05 / -0.035em | Closing CTA headline |
| `h1-chart` | Grotesk 110/700 | 1.05 / -0.035em | Chart-slide headline |
| `h2` | Grotesk 96/700 | 1.05 / -0.03em | Standard agenda/stats/content headline (default) |
| `h2-md` | Grotesk 84/700 | 1.05 / -0.03em | Heading inside dense slides |
| `scribble-lg` | Caveat 70/700 | 0.9 | Process step numerals |
| `scribble-md` | Caveat 60/700 | 0.9 | CTA step numerals, large script accents |
| `quote-text` | Grotesk 50/500 | 1.1 / -0.02em | Pull-quote body |
| `h2-sm` | Grotesk 50/700 | 1.05 / -0.02em | Notice-slide headline |
| `card-row` | Grotesk 44/600 | 1.0 / -0.02em | Agenda row label |
| `card-h3` | Grotesk 38/700 | 1.02 / -0.02em | Card title (default) |
| `scribble-sm` | Caveat 38/600 | 1.05 | Handwritten marginal note (cover, notice-card meta) |
| `scribble-xs` | Caveat 32/600 | 1.05 | Small in-card annotation |
| `card-h3-sm` | Grotesk 28/700 | 1.05 / -0.015em | Sub-card heading |
| `body` | Grotesk 22/400 | 1.45 | Standard body (default) |
| `body-md` | Grotesk 21/400 | 1.35 | Body inside tables |
| `body-sm` | Grotesk 19/400 | 1.45 | Compact body in dense cards |
| `body-list` | Grotesk 18/400 | 1.4 | List item inside a card |
| `label-top` | DM Mono 18/500 | 0.12em, uppercase | Top chrome |
| `label-meta` | DM Mono 16/500 | 0.18em, uppercase | Date strip, attribution |
| `stamp` | DM Mono 16/500 | 0.18em, uppercase | Stamp text |
| `label-footer` | DM Mono 15/500 | 0.14em, uppercase | Footer chrome |

Rules: every Grotesk display headline is mixed case, weight 700, negative tracking (-0.02 to -0.04em, tighter when larger); body weight 400, dropping to 19px on dense multi-card slides. A `<small>` inside a Caveat numeral renders Caveat at 60px for unit suffixes (`M`, `×`, `%`), preserving the hand-counted feel — stat figures pair `display-stat` with such a suffix. A `.underline` span inside Caveat gets a 2px solid ink underline, like a hand-drawn emphasis line; underline appears nowhere else. No italics. Bold inside body is rare — emphasize with a larger/heavier Grotesk or a Caveat note below. The canonical card rhythm is 38px Grotesk heading + 22px Grotesk body + 32px Caveat note at the bottom: printed headline, printed body, handwritten margin, mono tag.

## Layout, Chrome, Density

Absolute positioning on the fixed canvas: content anchored `left/right: 64px` (`pad-edge`), `top: 110px` (`pad-top`, below the top chrome), `bottom: 100px` for the content stage (`pad-bottom` token is 90px, above the footer chrome), with grid layouts for card rows (gaps 22/28/32px) and pins as absolute overlays. Card padding runs 28–36px top, 22–28px sides, 22–28px bottom (tokens in frontmatter).

Every slide carries both chrome bands. **Top chrome** at `top: 44px; left/right: 64px`: brand lockup left with the inline `#mark` SVG glyph (viewBox `0 0 32 16`, circle right, arrow shaft left — part of the identity, not optional), meta tags right, DM Mono 18px, line-height 1. **Footer chrome** at `bottom: 36px; left/right: 64px`: source attribution left, page position right, DM Mono 15px at 65% opacity. On ink slides both chromes flip to `paper`.

**Density is medium-dense and populated.** The system reads as authoritative with 3–6 cards pinned across the page, each with heading, body, and often a handwritten note; the handwritten layer appears on at least half the slides. A near-empty slide reads as a blank notebook page — broken. Cover and section-divider slides are the exception, compensating with oversized type (196/168px) and large pin illustrations.

## Components, Depth, Shapes

**Paper surface.** `radial-gradient(120% 90% at 20% 10%, rgba(255,255,255,.18), transparent 60%), radial-gradient(140% 100% at 80% 95%, rgba(0,0,0,.05), transparent 55%)` over `paper` — upper-left highlight, lower-right shadow, reading as physical paper under raking light.

**Paper grain (non-optional).** `.slide::before` carries a fractal-noise SVG data URI (`baseFrequency=1.4`, `octaves=2`) at opacity 0.35, `mix-blend-mode: multiply`. On ink slides opacity drops to 0.25 with `screen` blend — multiply on the dark surface turns it muddy. Without the grain the surface collapses into flat cartoon-yellow; the texture is foundational, not decoration.

**Pinned card (universal pattern).** `cream` fill, 1.5px solid `ink` border, 4px border-radius, hard offset shadow `5px 6px 0 0 ink`, padding `28px 28px 24px`. All three of border, micro-radius, and shadow together — missing the shadow un-pins it, missing the border un-prints it. Variants: `paper-2` fill to break up neighbors; `paper-extra` fill with `rotate(0.6deg)` to 1.5deg for a pinned-askew card (one or two per slide, never every card).

**Hard offset shadow is the only depth language.** Solid ink, offset down-right, zero blur: `4px 5px 0 0` compact cards, `5px 6px 0 0` standard, `6px 7px 0 0 rgba(239,229,106,.25)` chart card, `8px 9px 0 0` largest quote panel. No blurred drop shadows anywhere. Grain adds surface-level depth; pins supply the narrative for why cards lift and tilt.

**Pin illustration.** Hand-drawn safety-pin SVG in `currentColor` (`ink`, or `paper` on ink surfaces), width 110–640px, always rotated off-axis (-14deg to +20deg; a pin at 0deg breaks the hand-pinned aesthetic). Two glyphs, referenced as `<use href="#pin">` / `<use href="#pin-open">` with the symbol definitions present in the document: `#pin` closed (viewBox `0 0 360 110`, coiled spring right, shaft sweeping left, oval clasp cap left — "secured" feel) and `#pin-open` (viewBox `0 0 360 130`, clasp lifted, sharp point left — "lifted" feel). Typical placement overlaps a card's top edge: `position: absolute; top: -14 to -22px; left: 28–90px; transform: rotate(-6 to -12deg)`. Also used as cover decoration, oversized divider accents (to 640px), and on agenda rows. The path is fixed — recolor via `currentColor`, proportions cannot change without editing path data.

**Scribble.** Caveat block, line-height 1.05, often rotated -1.5deg to -3deg, optional `.underline` spans. Marginal notes and personal voice only, never body paragraphs.

**Stamp.** Cinnabar-red rubber stamp: 3px solid `red` border, `red` DM Mono 16px uppercase text, padding `6px 16px`, zero radius, always `rotate(-4deg)`. Status marks like CONFIDENTIAL or RECEIVED, placed in a card's upper area. One of only two red roles.

**Pills (999px radius, the only round shape).** `pill-yes`: solid `ink` fill, `paper` text, 1.5px ink border, padding `4px 14px`, Caveat 28px/600 — handwritten letterforms inside a UI pill, intentionally unusual. `pill-part`: `paper-2` fill, `ink` Caveat text. `pill-no`: transparent, `red` text and 1.5px red border, DM Mono 16px uppercase at 0.14em — the other red role.

**Script numerals.** Caveat 700 at 60–70px in `ink` is the only step-numbering mechanism in process diagrams and CTA lists, paired with a Grotesk card heading. Never substitute Grotesk numerals; ordering should feel hand-counted.

**Table cell.** Padding `18px 22px`, bottom and right dividers 1.5px solid `rgba(31,58,138,.5)`, 21px/1.35, inside the standard card pattern.

**Borders and radius.** 1.5px solid `ink` is universal (cards, panels, table containers). 1.5px dashed `rgba(31,58,138,.45)` separates agenda rows, CTA steps, and source notes inside cards — the graph-paper line break. 3px solid red is stamp-only; 2px solid ink is Caveat-underline-only. Radius: 0px stamp/pin glyphs/page numbers, 4px cards/panels/tables/image wrappers (a printed corner with slight bleed, not rounded UI), 999px pills only. Never exceed 4px on a card.

## Do / Don't

- Do apply grain to every slide; set every card with border + 4px radius + hard shadow; headline in Grotesk 700 mixed case with negative tracking; Caveat for every personal-voice moment; DM Mono uppercase tracked for every archival tag; rotate every pin off-axis; populate 3–6 cards; stamp at -4deg for status; Caveat numerals for steps; slight rotation on one card per slide; alternate cream/`paper-2`/`paper-extra` fills between neighbors; on ink variants flip text to `paper` and grain to 0.25 screen.
- Don't omit the grain, substitute step numerals, use red outside stamp and negative pill, render a pin at 0deg, use blurred shadows, fill a card yellow on the yellow page, set body copy in Caveat or headlines in DM Mono, exceed 4px card radius, rotate every card, or compose a near-empty slide.

## CJK & International Content

This is the strongest Chinese fit in the library: yellow legal-pad, cobalt ink, pins, and field-notebook register read naturally as a 笔记本 / 手账 page. Pairing: display and Caveat roles take **龙藏体 Long Cang** (400, only weight) — a hard-pen handwritten face, the ballpoint-on-paper equivalent of Chinese handwriting, confident at 96–168px headlines and carrying both headline and scribble roles (two distinct hand faces are unnecessary in pure Chinese). Body and label roles take **霞鹜文楷 LXGW WenKai** (400) — kaishu-derived, warm, legible at 18–22px; do not force monospace on CJK. Strategy A: append the Chinese face after the Latin face in each stack — `"Space Grotesk, Long Cang, Helvetica Neue, Arial, sans-serif"`, `"Space Grotesk, LXGW WenKai, Helvetica Neue, Arial, sans-serif"`, `"Caveat, Long Cang, cursive"` — so Latin renders in the original face and CJK falls through. Font-loading markup is in the detail file.

Universal adjustments: body line-height 1.75–1.85, display 1.15–1.25; letter-spacing 0 on CJK; no uppercase on CJK; full-width punctuation （，。：；！？「」（））; no period on display headlines; pangu spacing between CJK and Latin (`使用 Claude`, not `使用Claude`); one font per sentence.

Pins, stamp, and cards transfer unchanged; the Caveat pill becomes Long Cang in the same pill and reads hand-counted. The rhythm becomes Long Cang headline + LXGW body + Long Cang margin note, distinguished by size, rotation, and color rather than face. DM Mono tracked labels do not transfer: Chinese chrome metadata uses LXGW WenKai mixed case at letter-spacing 0, while pure Latin metadata (dates, URLs) stays DM Mono. Known gap: Long Cang and LXGW WenKai share handwritten kaishu DNA, so the three-voice pairing collapses to two in pure Chinese — more uniformly hand-touched, which suits the field-notebook aim rather than counting as a bug.

## Known Gaps

- Depends on `<deck-stage>` via `deck-stage.js`; without it, no scaling.
- Pin symbols must be defined in the document for `<use>` references to render; pin proportions are fixed-path.
- `feTurbulence` grain renders inconsistently in older Safari and may drop in PDF export.
- Caveat ligatures vary by OS; the `cursive` fallback varies wildly.
- `kraft`, `olive`, `orange` are inactive reserved tokens with no current role.
- `pill-yes` (handwriting in a UI pill) may read as a UI bug to unfamiliar viewers.
- Chart components are SVG with manually positioned points; there is no data-binding layer.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/pin-and-paper-tokens-and-cjk.md` — verbatim YAML token definitions for every color, typography, spacing, and component token, plus the CJK font-loading `<link>` markup. Open with `muse.read` when you need exact token fields or loading code rather than the condensed tables above.
