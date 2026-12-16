---
version: alpha
name: Pin & Paper
description: "Field-notebook editorial system: yellow legal-pad paper, deep cobalt ink, fractal-noise grain on every slide, hand-drawn safety-pin SVGs pinning cream cards to the page, Caveat hand-script annotations, Space Grotesk printed headlines, DM Mono archival labels. Analog field report / vintage notice board / scientific diary — a lab journal pinned to a corkboard, not a polished deck."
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
color-aliases:
  c-bg: paper
  c-text: ink
  c-card: cream
  c-stamp: red
---

## Frontend Slides Fixed-Stage Policy

When the `frontend-slides` skill uses this system, generate a **fixed 1920×1080 stage** scaled uniformly to the viewport: 16:9 on every screen including phones, letterboxed or pillarboxed, never reflowing slide content for mobile. This overrides any source-template responsive behavior; treat source `100vw`/`100vh`/`vw`/`vh`/`clamp()` values as proportions to translate into stage coordinates, not live rules. Use `deck-stage.js` or an equivalent inline scaler (one transform on the whole stage) and verify screenshots for text overflow and panel overlap. Without `deck-stage.js` the canvas renders at native pixel size and does not scale; the stage also handles keyboard, touch, and mouse-wheel navigation and presenter chrome.

## Overview

Every slide is yellow legal-pad paper: base `paper` (#EFE56A, saturated cadmium yellow), two soft radial gradients (upper-left highlight, lower-right shadow; exact values in the detail file), and a non-optional fractal-noise grain overlay. Without the grain the surface collapses into flat cartoon-yellow — the texture is foundational, not decorative.

Density is **medium-dense and populated**: typically 3–6 filled cards per slide, each with a heading, a body block, and often a handwritten marginal annotation; pins appear, and the handwritten layer appears in at least half the slides. A near-empty slide reads as broken, like a mostly blank notebook page. Cover and section-divider slides are sparser by convention but compensate with oversized display type (196px) and large pin illustrations.

## Colors

- **paper** #EFE56A — dominant surface. **paper-2** #F5ECA0 — lighter alternate card fill. **paper-3** #E8D85A — deeper yellow for the `.deep` slide variant. **paper-extra** #FBE6A4 — warmest, most differentiated card variant, often slightly rotated.
- **cream** #F8F1D6 — the card background; its calm ivory lets cards recede from the loud yellow page. Cream is card fill, yellow is page fill: a yellow card on a yellow page disappears, a cream card on a cream page collapses the layered-paper reading.
- **ink** #1F3A8A — deep cobalt; universal text, border, divider, pin illustration, and shadow color. **ink-soft** #2D4FB8 and **ink-line** #3457C4 are rarely used variants. **ink-deep** #0E1430 — near-black blue, background of the `.ink` slide variant.
- **red** #C2342B — cinnabar, used in exactly two roles: the rotated rubber stamp and the negative-state pill. Never general text, fill, border, or accent.
- **kraft** #C9A66B, **olive** #6B7A2E, **orange** #D8702A — defined but inactive in the source; reserved tertiary tones with no current role.

Defaults: headline and body are `ink` on yellow/cream and `paper` on ink (muted lead at opacity 0.85); labels/metadata are `ink` at 0.65–0.75 opacity; Caveat is always `ink` on yellow/cream and `paper` on ink, never any other color. Alternate cream / paper-2 / paper-extra fills to break up adjacent same-tone cards.

## Typography

Three non-overlapping voices; the editorial rhythm depends on them staying in their lanes:

- **Space Grotesk** (400, 500, 600, 700) — printed, official, typeset. Every display headline (weight 700, mixed case) and all body text (400).
- **Caveat** (500, 600, 700) — handwritten, personal, the "me" voice. Marginalia, annotations, step numerals, pill labels, oversized script ordinals. Never body paragraphs.
- **DM Mono** (400, 500) — archival, catalog-card. Top chrome, footer, source attribution, axis labels, stamp text; always uppercase with 0.12–0.18em tracking. Never headlines.

The rhythm is printed headline + printed body + handwritten margin note + mono archival tag. The canonical card is a 38px Space Grotesk heading + 22px body + 32px Caveat note at the bottom. Display headlines use negative letter-spacing, −0.02 to −0.04em, tighter at larger sizes. No italics. Underline appears only on `.underline` spans inside Caveat (2px solid ink, mimicking a hand-drawn underline). Bold inside body is rare; emphasis comes from a heavier/larger Space Grotesk or a Caveat annotation. A `<small>` inside a Caveat number stays Caveat at 60px for unit suffixes (`M`, `×`, `%`), preserving the hand-counted feeling.

| Token | Size | Face / weight | Use |
|---|---|---|---|
| scribble-mega | 360px | Caveat 700 | Decorative oversized quote-mark glyph (composition, not punctuation) |
| display-mega | 196px | Space Grotesk 700 | Cover headline |
| display-section | 168px | Space Grotesk 700 | Section divider (on ink slide) |
| display-stat | 168px, lh 0.85 | Space Grotesk 700 | Hero stat figure, Caveat `<small>` unit suffix |
| h1-cta | 130px | Space Grotesk 700 | Closing CTA headline |
| h1-chart | 110px | Space Grotesk 700 | Chart-slide headline |
| h2 | 96px | Space Grotesk 700 | Default content headline |
| h2-md | 84px | Space Grotesk 700 | Heading inside dense slides |
| scribble-lg | 70px | Caveat 700 | Process step numerals |
| scribble-md | 60px | Caveat 700 | CTA step numerals, large script accents |
| quote-text | 50px | Space Grotesk 500 | Pull-quote body |
| h2-sm | 50px | Space Grotesk 700 | Notice-slide headline |
| card-row | 44px | Space Grotesk 600 | Agenda row label |
| card-h3 | 38px | Space Grotesk 700 | Standard card title |
| scribble-sm | 38px | Caveat 600 | Marginal note, notice-card meta |
| scribble-xs | 32px | Caveat 600 | Small in-card annotation |
| card-h3-sm | 28px | Space Grotesk 700 | Sub-card heading |
| body | 22px | Space Grotesk 400 | Default body paragraph |
| body-md | 21px | Space Grotesk 400 | Body inside tables |
| body-sm | 19px | Space Grotesk 400 | Compact body in dense cards (drop here from 22px) |
| body-list | 18px | Space Grotesk 400 | List item inside a card |
| label-top | 18px | DM Mono 500, 0.12em | Top chrome |
| label-meta | 16px | DM Mono 500, 0.18em | Date strip, attribution |
| stamp | 16px | DM Mono 500, 0.18em | Stamp text |
| label-footer | 15px | DM Mono 500, 0.14em | Footer chrome |

Exact line-heights, tracking, and font stacks per token are in the detail file.

## Surface, Cards, and Depth

**Paper grain (non-optional, every slide):** `.slide::before` with a fractal-noise SVG data URI (`baseFrequency=1.4`, `octaves=2`), opacity 0.35, `mix-blend-mode: multiply`. On ink slides opacity drops to 0.25 with `screen` blend — multiply on the dark slide turns it muddy, so the flip is essential. Some browsers (especially older Safari) render the `feTurbulence` noise inconsistently or skip it in PDF export; print export depends on the deck-stage component, so test before assuming texture transfers.

**Universal card:** cream fill, 1.5px solid `ink` border, 4px border-radius, hard offset shadow `5px 6px 0 0 ink`. All three together — missing the shadow makes the card feel un-pinned, missing the border makes it feel un-printed. This hard shadow (solid, down-right, zero blur) is the system's only depth language; there are no blurred drop shadows anywhere. Variants: `4px 5px 0 0` compact, `6px 7px 0 0 rgba(239,229,106,.25)` chart card, `8px 9px 0 0` largest quote panel. Card padding is 28–36px top, 22–28px sides and bottom (tokens in detail file; quote panel 60px 80px). One or two cards per slide may rotate 0.6–1.5° for the pinned-askew effect — never every card, and never a radius larger than 4px (the micro-radius is the printed-corner signal; larger collapses into generic UI).

**Radius:** 0px stamp/pin glyphs/page numbers, 4px cards/panels/table containers/image wrappers, 999px pills only.

**Borders:** 1.5px solid `ink` universal; 1.5px dashed `rgba(31,58,138,.45)` for agenda-row, CTA-step, and in-card source-note separators (graph-paper line break); 3px solid `red` stamp only; 2px solid `ink` Caveat underline only.

**Table cells** sit inside the same card pattern: padding 18px 22px, bottom/right dividers 1.5px `rgba(31,58,138,.5)`, 21px/1.35 text. Bar and line charts are SVG with manually positioned points; there is no data-binding layer.

## Signature Elements

**Pin illustration** — the defining signature. Hand-drawn safety-pin SVG in `currentColor` (ink, or paper on ink surfaces), width 110–640px, always rotated off-axis (−14° to +20°); a pin at 0° breaks the hand-pinned aesthetic. Two variants: `#pin` closed (viewBox `0 0 360 110`, coiled spring right, shaft sweeping left, oval clasp cap left; "secured" feel) and `#pin-open` (viewBox `0 0 360 130`, clasp lifted, sharp point exposed pointing left; "lifted" feel). Pins overlap card top edges (absolute, top −14 to −22px, left 28–90px, rotate −6 to −12°), decorate the cover, appear oversized on section dividers, and pin agenda rows — the pin explains why the card has a shadow and a rotation. The inline SVG symbol definitions must be present in the document; reference via `<use href="#pin">` / `<use href="#pin-open">`. Recoloring works via `currentColor`; proportions are fixed-path and cannot change without editing the path data.

**Stamp** — cinnabar-red rubber stamp: 3px solid red border, red DM Mono 16px uppercase at 0.18em, padding 6px 16px, zero radius, always rotated −4°. For status marks (CONFIDENTIAL, RECEIVED), placed in a card's upper area.

**Scribble** — Caveat text block, often rotated −1.5 to −3°, for marginal notes and "me" annotations; add a `.underline` span for handwritten emphasis.

**Script numerals** — Caveat 700 at 60–70px are the only step-numbering mechanism in process diagrams and ordered CTA lists; never substitute Space Grotesk numerals. Pair the script numeral with a Space Grotesk card heading.

**Pills** (999px, handwritten letterforms inside a UI pill shape — intentional, though it may read as a UI bug to unfamiliar viewers): *yes* = solid ink fill, paper Caveat 28px/600, 1.5px ink border, padding 4px 14px; *no* = transparent, red border and red DM Mono 16px uppercase 0.14em (the only regular red besides the stamp); *part* = paper-2 fill, ink Caveat.

## Layout and Chrome

Absolute positioning on the 1920×1080 canvas: content anchored left/right 64px, top 110px, bottom ~90–100px, with grid layouts for card rows (gaps 22px process, 28px notice/stats, 32px notecard) and pins as absolute overlays on card stacks.

Every slide carries both chrome bands in DM Mono uppercase. **Top** (44px top, 64px sides, 18px, 0.12em, line-height 1): brand lockup left — brand text plus the inline `#mark` SVG glyph (viewBox `0 0 32 16`, circle right, arrow shaft pointing left; part of the brand identity, not optional) — and a meta-tag pair right. **Footer** (36px bottom, 64px sides, 15px, 0.14em, 65% opacity): source attribution left, page position right. On ink slides both chromes flip to `paper` and the grain shifts to 0.25/screen.

## CJK & International Content

Pin & Paper is the strongest Chinese fit in this library: yellow pad, cobalt ink, pins, and field-notebook register read naturally as a 笔记本 / 手账 page.

| Role | Latin | Chinese | Weight |
|---|---|---|---|
| Display / headline | Space Grotesk 700 | 龙藏体 Long Cang | 400 (only weight) |
| Body | Space Grotesk 400 | 霞鹜文楷 LXGW WenKai | 400 |
| Handwritten / scribble | Caveat | 龙藏体 Long Cang | 400 |
| Label / mono | DM Mono | 霞鹜文楷 LXGW WenKai | 400 (never force monospace on CJK) |

**Mixed content (Strategy A):** append the Chinese face after the Latin face in each stack — display `"Space Grotesk, Long Cang, Helvetica Neue, Arial, sans-serif"`, body `"Space Grotesk, LXGW WenKai, Helvetica Neue, Arial, sans-serif"`, scribble `"Caveat, Long Cang, cursive"`. Latin renders in the original face; CJK falls through. Font-loading markup is in the detail file.

**Universal adjustments:** line-height body 1.75–1.85, display 1.15–1.25; letter-spacing 0 on CJK; no uppercase transform on CJK; full-width punctuation （，。：；！？「」（））; no period on display headlines; pangu spacing 盘古之白 (`使用 Claude`, not `使用Claude`); one font per sentence.

**Why these faces:** Long Cang is a hard-pen handwritten face — the ballpoint-on-paper equivalent of Chinese handwriting — and carries both the display and scribble roles; at 96–168px it reads as a confident field-note headline, and layering two distinct hand faces in pure Chinese is unnecessary. LXGW WenKai is a kaishu-derived screen body face, warm and slightly irregular but legible at 18–22px; set every Chinese body paragraph in WenKai 400. Pins, stamp, cream cards, and hard shadows transfer unchanged; the Caveat pill becomes Long Cang in the same pill shape. The rhythm becomes Long Cang headline + WenKai body + Long Cang margin note, distinguished by size, rotation, and color (38px at −3° in the margin vs 96px upright headline). DM Mono tracked uppercase labels do not transfer: Chinese chrome metadata uses WenKai 400 mixed case at letter-spacing 0; pure Latin metadata (dates, URLs) stays DM Mono.

**Known gap:** Long Cang and WenKai share handwritten kaishu DNA, so the three voices collapse to two in pure Chinese (handwritten display/body, archival Latin only). This is not a bug — pure-Chinese decks read as more uniformly hand-touched, closer to the field-notebook aim.

## Known Gaps

Caveat ligatures may render inconsistently across operating systems; the `cursive` fallback varies wildly.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/pin-and-paper-tokens-and-cjk.md` — verbatim YAML token definitions (exact font stacks, line-heights, spacing and component fields, paper-surface gradient values) and the CJK/Latin font-loading `<link>` markup. Open with `muse.read` when implementing a deck and you need exact token values beyond the condensed tables above.
