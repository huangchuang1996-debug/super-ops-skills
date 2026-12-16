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

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Cobalt Grid is a **two-color trend-report editorial system** — "two-color risograph monograph": warm cream paper, electric cobalt ink, and a **permanent graph-paper grid** behind every slide, like architectural tracing paper or a Japanese trend report. The grid is not optional decoration; it is rendered via a `::before` pseudo on every `.stage` and cannot be turned off.

Depth is flat with structural rules: no drop shadows, elevated cards, rounded surfaces, or gradients. Hierarchy comes from the 1.5px cobalt hairline frame, 1.5px topbar rules, 1px faint row dividers, the 10%-opacity grid, and the pixel-glitch / QR-block decorative patches. The QR-block's 1.5px paper-color outset is the only shadow-like effect, and it exists to keep the mosaic readable over the glitch column, not to create elevation.

**Density: medium to dense, structured by the grid.** A correctly composed slide pairs one large Newsreader headline with multiple structured information rows (an index of six trends, a ledger of eight entries, a chart with eight pixel-stack bars); sparse slides elsewhere leave too much grid showing and read as wireframe. The exception is chapter, manifesto, quote, and colophon layouts, which deliberately leave space open and let the graph paper breathe. Index, data, and table layouts are dense.

## Colors

Strictly two-color — cream and cobalt, no accent color. Adding a red callout, green stat, or yellow highlight breaks the risograph identity; for emphasis increase type size, switch Hanken to Newsreader, add a mono delta arrow, or dim with opacity.

- **Paper `#F0EBDE`** — warm cream canvas, closer to newsprint than blank white; the universal slide background and the fill behind QR-blocks. Alias `bg`.
- **Paper-2 `#E6E0CE`** — slightly deeper cream, defined but used sparingly for subtle region differentiation.
- **Ink `#1F2BE0`** — electric cobalt / royal blue, the *only* ink: headlines, body, borders, chrome, grid, pixel-glitch, QR patches. High saturation is intentional; it reads as risograph cobalt, not navy. Alias `rule`.
- **Ink-soft `#5560E5`** — lighter cobalt for secondary marks, used sparingly; most softened cobalt comes from opacity on ink.
- **Grid `rgba(31, 43, 224, 0.10)`** — 10% cobalt, only for the permanent graph paper and the "off" cells in pixel-stack charts.
- **Ink-faint `rgba(31, 43, 224, 0.18)`** — 18% cobalt, only for faint row dividers inside dense lists, tables, and ledgers.

Defaults: surface paper; every headline, body paragraph, label, and mono element ink (cobalt-on-cream is the only text relationship; there is no cream headline); structural rules 1.5px solid ink; row dividers 1px solid ink-faint; grid color never at full strength and never disabled; chart data on = ink, off = grid.

## Typography

Three faces, rigid roles, no fourth face (Google Fonts; exact clamp tokens in the detail file):

- **Newsreader** (contemporary literary serif, low-modulation roman letterforms) — every display moment, headline, and stat numeral; **weight 400 only**, always ink. Hierarchy comes from size, not weight; bold Newsreader does not exist here. Italic is loaded for inline `<em>` and the manifesto treatment.
- **Hanken Grotesk** (humanist sans) — body at 400, labels/kickers/micro-text at **600, uppercase, 0.16–0.18em letter-spacing**. Untracked Hanken caps read as untreated.
- **DM Mono** (monospace, 400) — all chrome: page numbers, mono tags, axis ticks, vertical-stack labels, delta arrows; ink with **0.04–0.08em tracking**. Tighter tracking reads as code, not editorial.

Serif = statement, grotesk = supporting copy, mono = catalogue chrome. Switching any face/weight/case rule reads as a different system. Underline is not used.

Scale ranges (source proportions; translate to the stage): vbig-numeral 110–240px (hero stat), display-hero 100–200px (cover), display-closing 72–180px (colophon), display-chapter 56–130px (section opener), display-manifesto 56–120px, display-quote 50–110px, headline-index 48–100px, headline 46–92px (data/table/chart header), ed-callout 28–50px (subtitle under a hero), row-headline 26–40px, table-name 20–28px — all Newsreader 400. Hanken: body-lede 15–18px, body-stat 15–17px, body 14–15px, micro-strong 13–16px, micro 12–14px, micro-sm 11–12px. DM Mono: mono-tag 13–15px, mono-tick 12–14px, mono-chrome 11–13px.

Defaults when unsure: `headline` for the primary section header (`headline-index` on index layouts), not `display-chapter`, which is for chapter-opening moments only; `display-hero` for a cover; `body` for paragraphs; `micro` for uppercase labels; `mono-tag` for mono chrome.

Signature treatments, non-optional: display letter-spacing is negative (display-hero −0.008em, vbig-numeral −0.015em, chapter/closing/manifesto/quote −0.005em); line-height collapses at the top (display-hero and vbig-numeral 0.92, display-chapter 1.0, other display 0.95–1.05) against open body at 1.5 — that contrast is the trend-report rhythm.

## Layout and Chrome

Spacing ranges (exact clamps in the detail file): edge inset 36–80px, edge-inner 60–160px (manifesto-style centered statements), frame pad-top 76–130px, pad-bottom 100–150px, gaps large 28–56px / medium 20–36px / small 14–24px / extra-small 10–18px.

Every slide carries the same four-piece chrome frame, rendered by `.hairlines`, `.pagenum`, and `.nav-hint` — inherit it, do not author it per slide, and do not suppress it:

1. **Top hairline** — 1.5px solid ink at ≈2.6vh from the top, inset by edge left/right.
2. **Bottom hairline** — 1.5px solid ink at `bottom: clamp(20px, 2vh, 32px)`, inset by edge.
3. **Page number** — DM Mono ink, bottom-right at `bottom: clamp(48px, 4.8vh, 76px)`, clear above the bottom hairline; they must not collide.
4. **Nav hint** — DM Mono ink at 40% opacity, bottom-left at the same level as the page number, 10–12px.

On index, data, table, and chapter layouts a nested `.frame` content rectangle (`inset: pad-top edge pad-bottom`) holds the content clear of the chrome. Within it, content typically uses a topbar block, a pixel-glitch column at one edge, a QR-block punctuation mark, a vertical-stack mono label column, or a dense ledger/index of equal-flex rows with faint dividers.

## Components

- **Graph-paper grid** — permanent `.stage::before`, 28–44px squared cells in 10% cobalt (two 1px linear-gradients), z-index 1, behind every slide. It is the canvas tone.
- **Pixel-glitch column** — stair-stepped inline SVG of vertical cobalt scanlines on cream, steps narrowing as the column descends (or vice versa); absolutely positioned at the right edge (left on the colophon, mirroring the cover), z-index 3, decorative only, pointer-events disabled; 16vw × full-height compact to 32vw × full-height on the cover, opacity 0.6–1.0. Primary decoration on declarative slides: cover, chapter, quote, colophon.
- **QR-block** — 8×8 mosaic (`.on` cells solid cobalt, the rest paper), 1.5px gaps, 4px padding, paper fill plus 1.5px paper outset so it reads as a discrete patch over the glitch column; typically 58–100px square, top-right. Never render it without the paper fill and outset.
- **Topbar** — Newsreader headline left, small mono lab-tag right, 1.5px solid ink rule beneath; the universal section header on index, data, and table layouts.
- **Index list** — 2×3 grid; each row a 56px num-tag column plus Newsreader row-headline and Hanken body, separated by 1px ink-faint dividers.
- **Pixel-stack bar chart** — 8 vertical stacks of small cells (flex column-reverse, 3px gaps), solid ink for "on" and 10% grid cobalt for "off", so data reads as pixelated bars made of grid units; 1.5px ink axis rule with mono tick labels beneath. Never a single solid filled bar.
- **Ledger table** — dense 5-column rows (76px num-tag / 0.6fr Newsreader name / 1.4fr Hanken description / 0.7fr mood-tag / 0.5fr mono delta-tag), 1px ink-faint row dividers, header row on a 1.5px solid ink rule. Delta tags prefix `↑` (up), `↓` (down, 60% opacity), or `—` (flat, 60% opacity) via `::before`.
- **Vertical-stack label** — DM Mono column at the right edge, `writing-mode: vertical-rl`, `text-orientation: mixed`, vertically centered; catalogue metadata along the slide edge.
- **Manifesto** — centered display-manifesto Newsreader, italic body with inline `.roman` (non-italic) emphasis moments; below, a 1px ink top border with a Hanken who-tag and mono meta-tag side by side.
- **Quote** — Hanken kicker above a display-quote Newsreader pull, 1px ink attribution rule beneath, compact pixel-glitch column at the right edge.
- **Colophon** — right-aligned display-closing title with kicker above, pixel-glitch anchored left, footer of 3–4 columns of paragraph credits.

## Shapes and Borders

Zero border radius on everything; no circular elements — every shape is a strict rectangle, part of the trend-report identity. Border weights: 1.5px solid ink for primary structural rules (slide hairlines, topbar rule, table head, chart baseline); 1px solid ink for attribution rules; 1px solid ink-faint for row dividers in dense lists; 1px grid cobalt for the graph paper; 1.5px paper box-shadow only as the QR-block outset. All borders are cobalt at some opacity; there is no other border color.

## Do / Don't

Do: Newsreader 400 ink for every headline; Hanken 600 uppercase tracked labels; DM Mono tracked chrome; keep the grid and both hairlines on every slide with page number and nav hint above the bottom hairline; pixel-glitch as the primary decoration on declarative slides, paired with a QR-block when the composition needs a discrete anchor; topbar + 1.5px rule for section headers; 1px ink-faint dividers inside dense rows (full-strength ink is for major structural rules); pixel-stack charts.

Don't: introduce a second ink color or third surface (paper-2 is available but rarely needed); set Newsreader at 600/700; disable the grid or suppress the hairlines; round any corner; add drop shadows, elevated cards, or gradient fills; use untracked Hanken caps; put the page number on the bottom hairline; render the QR-block without its paper fill and outset; crowd manifesto, quote, or colophon layouts — their open grid is the contemplative register.

## CJK Content

For Chinese or other CJK decks, open the CJK detail file before building — it holds the pairing (思源宋体 Noto Serif SC 700 for display, Noto Serif SC 400 for body/labels, DM Mono kept Latin/digit-only), the fallback-stack strategy, loading links, and known gaps. Non-negotiable adjustments: CJK body line-height ~1.7; letter-spacing 0 on Hanzi runs (keep tracking only on Latin spans); no `uppercase` on Hanzi labels; Chinese full-width punctuation in Chinese sentences, half-width in Latin, never mixed; no terminal 。 on headlines; a space between Hanzi and adjacent Latin/digit runs (盘古之白, e.g. `2026 年`); one CJK family and weight per sentence. Noto Serif SC has no italic, so manifesto emphasis becomes weight contrast (700 vs 400) or a faint-cobalt tone.

## Iteration Guide

1. New slide: inherits grid, hairlines, page number, nav hint from `.stage` / `.hairlines` — do not author them per slide.
2. New headline: Newsreader 400 ink; `headline` by default, display sizes only at cover/chapter/closing scale.
3. New label: Hanken 600 uppercase, 0.16em+ tracking, ink. New chrome: DM Mono ink, 0.04–0.08em tracking.
4. New index/data/table slide: topbar with 1.5px ink rule; dense rows divided by 1px ink-faint.
5. New chart: pixel-stack cells, ink on / grid-cobalt off.
6. New declarative slide (cover, chapter, quote, colophon): pixel-glitch column, plus a QR-block if it needs a graphic anchor; keep it sparse.
7. New component: zero radius, no shadow, no gradient, one ink, one surface — if it breaks any of these, redesign it before adding.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/cobalt-grid-tokens.md` — exact source tokens (all typography, spacing, and component clamps/values), token-use mapping, chrome positions, and component measurements. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/cobalt-grid-cjk.md` — full CJK pairing table, fallback strategy, font-loading links and CSS variables, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/cobalt-grid-source-behavior.md` — original viewport-fluid canvas/scaling (superseded by the fixed-stage policy), presenter crossfade/navigation, print/export notes, and known gaps (hand-authored glitch/QR/chart markup, font loading). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
