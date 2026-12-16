---
version: alpha
name: Biennale Yellow
description: "Literary-editorial presentation system in the register of an art biennale catalogue or quiet exhibition poster: warm parchment flooded with soft solar-yellow radial blooms, one deep indigo ink, Instrument Serif display, Archivo chrome, JetBrains Mono metadata. No shadows, rounded corners, or bordered cards; hairline 1px ink rules only."
colors:
  paper: "#E9E5DB"
  paper-deep: "#DCD6C4"
  sun: "#F1EE2E"
  sun-soft: "#F8F39B"
  haze: "#F0DA7C"
  ink: "#1B2566"
  ember: "#E26B4A"
color-aliases:
  line: ink
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Biennale Yellow is modeled on European art biennale catalogues, slow exhibition posters, and quarterly literary publications — between a folded museum brochure, a slow-reading literary quarterly, and a Mediterranean exhibition poster. There are no cards, buttons, shadows, or rounded corners. The structural vocabulary is three things: **paper, ink, and yellow**.

Depth is atmospheric, not structural: layered radial yellow blooms and an optional translucent tile underprint, with regions separated only by 1px hairline ink rules. It should feel printed, not engineered.

**Density: editorial-restrained.** Elegant when sparse, broken when crowded. A typical surface holds one large display moment plus a handful of supports (a micro-label, a body paragraph, an ordered list, a bloom). Even dense surfaces (calendar, programme) get density from tabular repetition — many quiet hairline-separated rows — not bordered cells. Generous edge padding lets the canvas breathe.

## Colors

- **Paper `#E9E5DB`** — warm parchment, the near-universal ground. Never white, never gray, never neutral or cold.
- **Paper-deep `#DCD6C4`** — darker parchment for secondary surfaces or a shadow-band suggestion without shadow. Stay inside the warm-paper family.
- **Ink `#1B2566`** — deep indigo navy; the single text and line color for headlines, body, labels, mono, rules, and chart bars. `--line` resolves to ink.
- **Sun `#F1EE2E`** — saturated, slightly green-leaning solar yellow, used three ways: flooded panel, core of radial blooms, 40–70% opacity geometric tiles.
- **Sun-soft `#F8F39B`** and **Haze `#F0DA7C`** — paler buttery and mustard yellows for the middle and outer stops of sun-bloom gradients.
- **Ember `#E26B4A`** — warm peach-orange, only as a 15–22% opacity radial bloom balancing a sun-bloom from the opposite corner. Never a fill, never text.

Defaults: background paper; every line of text ink (contrast comes from size and weight, not color); primary rules 1px ink, secondary row separators ink at 18–20%; poster accent is a sun panel with ink text; chart bars ink, with the featured bar sun-filled and 1px ink-stroked; labels are ink text with no fill. **Never invert** — no yellow or paper text on an ink ground; ink as a ground is reserved for chart bars and small rules. Variability lives behind the text, never in the text color.

## Typography

Three faces, rigid roles (Google Fonts; exact clamp tokens in the detail file):

- **Instrument Serif** (roman + italic) — every display moment, numeral, quote, ledger title, and date rail. High contrast, tall ascenders, slightly flared terminals; closer to a magazine masthead than a book serif. Roman is the statement voice; italic is the feeling voice, reserved for manifesto quotes and emphasis.
- **Archivo** — weight 400 for body, weight 600 for uppercase micro-labels. Never headlines, never intermediate weights.
- **JetBrains Mono** — dates, ledger figures, chart values, page numbers, nav-hint only. Serif numerals are display; mono numerals are data chrome. Do not cross the line.

Scale ranges (source proportions; translate to the stage): cover display 120–240px, panel display 110–200px, closing display 80–200px, italic display 56–120px, jumbo numeral 220–720px, oversized punctuation 120–280px, hero stat 72–144px, headline 40–88px, headline-sm 32–56px, date rail 48–96px, strand numeral 28–38px, strand title 22–32px, ledger title 20–30px, lede 15–18px, body 14–16px, small body 11–13px, micro-label 11–14px (tight 10–12px), rail label 11–13px, mono data 12–14px, mono date 13–16px, pagenum 11–13px.

Defaults when unsure: headline (40–88px) for the primary moment, numeral-md (72–144px) for a hero statistic. Display tokens are for cover/colophon/poster scale only; a cover headline below display size reads as section-level. Do not shrink the jumbo numeral — it is the point of a divider.

Signature treatments, non-optional:

- Instrument Serif is always **weight 400**. Bold serif does not exist here; the face's contrast is its weight signal.
- Display line-height is tight, **0.84–1.06**, with **negative letter-spacing**: −0.018 to −0.04em for display/headline/jumbo, −0.005em for italic display. Large serif must feel stacked, not aerated.
- Every micro-label is **Archivo 600, uppercase, 0.16–0.32em tracking** (0.18em default), ink, no fill. Without wide tracking it reads as code, not editorial; a pill or chip is never a substitute.
- Italic manifesto quotes use the italic display scale (56–120px, line-height 1.04), not headline scale.
- Body is Archivo 400 at line-height 1.5 (never below 1.45). Body in Instrument Serif does not exist.
- `<em>` stays in the same face: italic Instrument inside a serif headline, italic Archivo inside body. Never switch faces inline, and never use accent-colored text.

Do not substitute Inter, Helvetica, or system-ui for Archivo, or Times for Instrument Serif; the font selection is the identity.

## Layout and Components

Edge padding 40–76px, panel/region padding 40–80px, bottom padding with footer band 56–88px, region gap 20–48px, strand gap 14–22px, footer column gap 20–44px. Every meaningful element respects the edge inset; only full-bleed panels, blooms, and tiles may bleed. Exact spacing tokens and component grid values are in the detail file.

- **Pagenum** — `NN / NN` in JetBrains Mono at bottom-right of every slide, ink at 75% opacity, inset 22–42px bottom and 24–48px right. The only persistent chrome; there is no dot rail, progress bar, or thumbnail bar.
- **Hairline rule** — 1px solid ink; the only border treatment. Separates header bands, ledger rows, footer columns. Soft variant (ink 18–20%) for secondary separators inside dense lists. No 2px, 3px, or 4px borders anywhere.
- **Sun-bloom** — large soft radial solar-yellow gradient, off-center or behind a focal element, 42–70% of the stage in the larger axis. At least one per surface; a flat parchment slide reads as broken. Stops: 0% sun at 70–95% opacity, ~30–40% sun at 40–65%, ~55–65% haze at 18–22%, 80–90% fading to transparent paper. Cover blooms sit centered at about 42% × 38%; chapter blooms anchor a corner at ~720px radius; closing blooms rise from the bottom at about 55% × 50%.
- **Ember-bloom** — small peach radial at 15–22% opacity in the corner opposite the sun-bloom, always smaller and subordinate. If a surface feels flat, add this — never a card border or shadow.
- **Block-tile underprint** — translucent sun rectangles (40–70% opacity) on an 8-row × 4-column grid behind cover/colophon surfaces, suggesting a layered poster underprint. Decorative geometry, not content regions.
- **Yellow panel** — a column, half, or third flooded with solid sun, ink text on top at full opacity, no border or shadow. The strongest color statement in the system.
- **Footer band** — four-column metadata strip at the bottom of cover/colophon surfaces; each cell has a hairline top border, a micro-label tag, and a short plain statement.
- **Strand row** — numbered editorial list row: serif numeral cell + serif title + sans body, separated by hairline-soft. For programmes, agendas, curated lists.
- **Ledger row** — four-column tabular row: mono date + serif title + sans venue + mono duration right-aligned, separated by hairline-soft. For calendars and itineraries.
- **Vertical rail label** — rotated (−90°) Archivo uppercase at the left edge of chapter/divider surfaces, 0.32em tracking, as a section marker.
- **Date rail** — large serif date or date-range stacked top-right on covers, en-dash for spans.
- **Chart bars** — solid ink rectangles whose width carries the value; the featured/current bar is sun fill with a 1px ink stroke. Layout is mono label + bar + mono value rows. There is no chart engine; widths are inline percentages.

## Shapes and Depth

Zero border radius on everything; every shape is a strict rectangle (blooms fade out, so they show no edge). Zero drop shadows — no `box-shadow`, `text-shadow`, or `filter: drop-shadow()`. Depth comes only from blooms, tile underprint, yellow panels, and hairlines.

## Do / Don't

Do: start every surface on paper with at least one sun-bloom and the pagenum pinned bottom-right; set all text in ink; use serif 400 tight for display; hairlines for every separator; wide-tracked Archivo 600 for labels; a yellow panel for poster-scale color commitment; mono only for numerical/metadata chrome.

Don't: add shadows; round corners; use borders over 1px; bold the serif; introduce a second text color (yellow text, ember text, muted ink); crowd with cards, button stacks, or container grids; invert onto ink grounds; substitute fonts; set body or headlines in mono; omit the bloom.

## CJK Content

For Chinese or other CJK decks, open the CJK detail file before building — it holds the font pairing (得意黑 Smiley Sans Oblique for poster display, 思源宋体 Noto Serif SC for editorial/body, 思源黑体 Noto Sans SC for labels), CDN loading links, and known gaps. Non-negotiable adjustments: line-height up ~15–25% (body 1.75–1.85, display at least 1.0, 1.15+ multi-line — Latin display compression makes CJK glyphs collide); letter-spacing 0 everywhere including labels; no `uppercase`; full-width punctuation, no trailing 。 on display headlines, 至 or full-width — in date ranges; a space between CJK and adjacent Latin/digits (盘古之白); one CJK family per sentence rather than mid-paragraph face switching. Compensate for lost label tracking with 思源黑体 600 plus a hairline-soft rule beneath the label.

## Iteration Guide

1. New surface: paper ground, at least one sun-bloom, pagenum bottom-right.
2. New headline: Instrument Serif 400, tight, negative tracking — headline token by default, display only at cover scale.
3. New body text: Archivo 400/1.5; lede size after a chapter headline.
4. New eyebrow/tag: micro-label treatment, never a pill.
5. New separator: 1px hairline, soft variant inside dense lists.
6. New date/figure/page number: JetBrains Mono; serif numerals only as display.
7. New poster-scale color statement: yellow panel with ink text.
8. New programme list: strand rows. New itinerary: ledger rows.
9. Flat surface: add an ember-bloom opposite the sun-bloom.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/biennale-yellow-tokens.md` — exact frontmatter tokens (all typography clamps, spacing, component grid/layout values) and hardcoded implementation notes (tile positions, footer column fractions, chart-bar widths). Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/biennale-yellow-cjk.md` — full CJK pairing table, font-loading links, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/biennale-yellow-source-behavior.md` — original viewport-fluid responsive behavior (superseded by the fixed-stage policy), presenter keys/swipe/crossfade, print and mobile notes, and known gaps (font loading, no chart engine, no nav indicator). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
