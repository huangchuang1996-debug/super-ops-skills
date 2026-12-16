---
version: alpha
name: Cobalt Grid
description: "A Japanese-magazine trend-report system built on warm cream paper, electric cobalt ink, and a graph-paper grid that lives permanently behind every slide. Newsreader serif headlines tower at 18vh while DM Mono carries chrome and ticker text. The signature decoration is a pixel-glitch column — vertical scanlines stair-stepped down the right edge of declarative slides — paired with QR-style 8×8 grid patches. The cultural reference is WIRED Japan, Shift magazine, and architectural trend reports printed in two-color risograph: cream + one cobalt."

colors:
  paper: "#F0EBDE"
  paper-2: "#E6E0CE"
  ink: "#1F2BE0"
  ink-soft: "#5560E5"
  grid: "rgba(31, 43, 224, 0.10)"
  ink-faint: "rgba(31, 43, 224, 0.18)"

color-aliases:
  rule: ink
  bg: paper
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it should not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The source was viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not as live responsive rules in the generated deck.

Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for both text overflow and panel overlap.

## Overview

Cobalt Grid is a **two-color trend-report editorial system** on three immovable foundations: warm cream paper (`{colors.paper}`), electric cobalt ink (`{colors.ink}`), and a **permanent graph-paper grid** behind every slide, rendered via a `::before` pseudo on every `.stage`. The grid is not optional decoration and cannot be turned off; it gives the deck the feel of architectural tracing paper or a Japanese trend report printed in two-color risograph.

**Density: medium to dense, structured by the grid.** A correctly composed slide pairs one large Newsreader headline with multiple structured rows — an index of six trends, a ledger of eight entries, a chart with eight pixel-stack bars. Sparse slides leave too much grid showing and read as wireframe. The exception is chapter, manifesto, quote, and colophon layouts, which deliberately leave space open and let the graph paper breathe; do not crowd them. Index, data, and table layouts are dense.

## Colors

Strictly two-color: cream paper is the only surface, cobalt the only ink — for headlines, body, borders, page numbers, the graph paper, the pixel-glitch decoration, and the QR patches. There is no accent color; a red callout, green stat, or yellow highlight breaks the risograph identity. For emphasis, increase type size, switch from Hanken to Newsreader, add a mono delta arrow, or dim with opacity.

- **Paper** `#F0EBDE` — warm cream canvas, closer to newsprint than blank white; also the fill behind QR-blocks so they read as discrete patches against the pixel-glitch column.
- **Paper-2** `#E6E0CE` — deeper cream, defined but used sparingly for subtle region differentiation. Never introduce a third surface tone beyond it.
- **Ink** `#1F2BE0` — electric cobalt at full saturation (risograph cobalt, not navy). Default color for headlines, body, labels, mono chrome, and structural borders (1.5px solid).
- **Ink Soft** `#5560E5` — lighter cobalt, used sparingly; most softened cobalt comes from opacity on ink instead.
- **Grid** `rgba(31, 43, 224, 0.10)` — only for the permanent graph-paper grid and the "off" cells in pixel-stack charts. Never at full strength, never disabled.
- **Ink Faint** `rgba(31, 43, 224, 0.18)` — only for 1px row dividers inside dense index lists, tables, and ledgers. Full-strength cobalt is reserved for major structural rules.

Chart data: on = `{colors.ink}`, off = `{colors.grid}`.

## Typography

Three faces, strict roles, no fourth face: **serif = statement, grotesk = supporting copy, mono = catalogue chrome.**

- **Newsreader** (serif) carries every display moment, headline, and stat numeral, at **weight 400 only** — hierarchy comes from size, not weight; 600/700 is not used. Always in cobalt; a cream serif headline does not exist. Italic is loaded for inline `<em>` and the manifesto treatment (below). Display sizes are enormous: `display-hero` up to 18vh (≈194px on a 1080-tall display), `vbig-numeral` to 240px.
- **Hanken Grotesk** (sans) carries body at 400 and every label, kicker, and micro-text at **600, uppercase, 0.16–0.18em letter-spacing**. Untracked Hanken caps read as untreated.
- **DM Mono** carries all chrome — page numbers, mono tags, axis ticks, vertical-stack labels, delta arrows — in cobalt with **0.04–0.08em tracking**; tighter reads as code, not editorial.

Display elements carry negative letter-spacing: `display-hero` −0.008em, `vbig-numeral` −0.015em, chapter/closing/manifesto/quote −0.005em. Line-height collapses at the top (display-hero/vbig-numeral 0.92, display-chapter 1.0) against open body at 1.5; that contrast is the trend-report rhythm. Underline is not used.

Defaults: cover/hero `display-hero`; chapter opener `display-chapter`; primary section header on index/data/table `headline` (or `headline-index` for index layouts) — reach for `headline`, not `display-chapter`, when unsure; body `body`; uppercase label `micro`; mono chrome `mono-tag`.

## Layout and Chrome

Every slide inherits a four-piece chrome frame from `.stage`, `.hairlines`, `.pagenum`, and `.nav-hint` — do not author these per-slide, and do not suppress any piece:

1. **Graph-paper grid** — 28–44px squared cells in 10%-opacity cobalt behind everything (z-index 1).
2. **Top and bottom hairlines** — 1.5px solid cobalt, inset left/right by `{spacing.edge}`; top ≈2.6vh from the top, bottom at `bottom: clamp(20px, 2vh, 32px)` (≈2vh).
3. **Page number** — DM Mono cobalt, bottom-right at `bottom: clamp(48px, 4.8vh, 76px)`, with clear space above the bottom hairline; never on the hairline.
4. **Nav hint** — DM Mono cobalt at 40% opacity, bottom-left at the same level as the page number.

On index, data, table, and chapter layouts a nested `.frame` content rectangle sits inside the chrome at `inset: {spacing.pad-top} {spacing.edge} {spacing.pad-bottom}`, keeping content clear of the hairlines, page number, and nav hint. Manifesto-style centered statements use the larger `{spacing.edge-inner}` inset, narrowing the content column.

## Depth, Shapes, Borders

Flat with structural rules: no drop shadows, no elevated cards, no gradients, **zero rounded corners and no circular elements** — every shape is a strict rectangle. Hierarchy comes from the hairline frame, the topbar rule, faint row dividers, the grid, and the decorative patches.

Border weights, all cobalt: 1.5px solid ink for hairlines, topbar rule, table head, and chart baseline; 1px solid ink for attribution rules; 1px solid ink-faint for row dividers; 1px grid color for the graph paper. The only shadow-like effect is the QR-block's 1.5px paper-color outset — an anti-shadow that clears the grid/glitch behind the QR cells for readability, never elevation. If a new component breaks zero-radius, no-shadow, or no-gradient, redesign it before adding.

## Components and Layout Types

- **Pixel-glitch column** — signature decoration on declarative slides (cover, chapter, quote, colophon). Inline SVG of stair-stepped rectangles filled with evenly-spaced cobalt vertical scanlines on cream, steps narrowing as the column descends. Absolutely positioned at the right edge (left edge on the colophon, mirroring the cover), z-index 3, pointer-events disabled, decorative only. 16vw × full-height compact to 32vw × full-height on the cover; opacity 0.6 as background to 1.0 as primary decoration.
- **QR-block patch** — 8×8 mosaic of cobalt cells (`.on` = solid, default = paper), 58–100px square, typically top-right as compositional punctuation. Always with paper fill, 4px internal padding, and the 1.5px paper outset; without them it is unreadable against the glitch column. Pair with pixel-glitch when the composition needs a discrete graphic anchor.
- **Vertical-stack label column** — DM Mono labels in `writing-mode: vertical-rl`, `text-orientation: mixed`, anchored to the right edge, vertically centered, evenly spaced. Catalogue metadata along the slide edge, replacing the Korean vertical column of the reference.
- **Topbar** — universal section header on index/data/table layouts: Newsreader headline left, mono lab-tag right, 1.5px cobalt rule beneath.
- **Index list** — 2×3 grid of equal-flex rows; each row a 56px num-tag column plus a Newsreader row-headline and Hanken body paragraph, separated by 1px faint dividers.
- **Pixel-stack bar chart** — 8 vertical stacks, each a flex column-reverse of small horizontal cells with 3px gaps (off = 10% cobalt, `.on` = solid cobalt; cell counts are the values), with a 1.5px cobalt axis rule and mono tick labels beneath. Data as grid units, echoing the glitch. Never a single solid filled bar.
- **Ledger table** — dense 5-column rows (76px num-tag / 0.6fr Newsreader name / 1.4fr Hanken description / 0.7fr mood-tag / 0.5fr mono delta-tag), faint dividers between rows, 1.5px solid header rule. Delta tags prefix `↑` (up), `↓` (down, 60% opacity), or `—` (flat, 60% opacity) via `::before`.
- **Manifesto** — centered `display-manifesto` statement; italic Newsreader body with inline `.roman` (non-italic) spans as the emphasis moments — the inverse of typical italic emphasis. Below, a 1px cobalt top border with a Hanken who-tag and mono meta-tag side by side.
- **Quote** — Hanken kicker above a `display-quote` Newsreader pull, 1px cobalt attribution rule beneath, compact pixel-glitch column at the right edge.
- **Colophon** — right-aligned closing: kicker above a large `display-closing` title, pixel-glitch anchored left, footer with a 3–4 column grid of paragraph credits.

## CJK Content

Pair Newsreader with Noto Serif SC 700 for display and Hanken Grotesk with Noto Serif SC 400 for body/labels, declared after the Latin font in the same stack; DM Mono chrome stays Latin/digit-only.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/cobalt-grid-tokens.md` — exact typography, spacing, canvas, and component tokens (original `clamp()` proportions to translate to the 1920×1080 stage), token uses, and font-loading families/weights. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/cobalt-grid-cjk.md` — full CJK/international guidance: Chinese font pairing, mixed-content strategy, loading snippet, universal adjustments, aesthetic notes, known CJK gap. Open with `muse.read` before any Chinese/CJK deck in this template.
- `~/workspace/custom-skills/frontend-slides/cobalt-grid-source-behavior.md` — source canvas and fluid scaling (history, superseded by the fixed-stage policy), presenter behavior, print/export, and known gaps (hand-authored glitch/QR/chart markup, vertical-text rendering, font-load fallback). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
