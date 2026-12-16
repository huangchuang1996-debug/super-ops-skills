---
version: alpha
name: Bold Poster
description: "Populist editorial poster system: vintage Italian sports-magazine Shrikhand display at poster scale, routinely tilted, with Libre Baskerville serif body and Space Grotesk uppercase metadata. White canvas, deep brown-black ink (#1C1410), single saturated tomato red (#D8000F), warm off-white (#F5F2EF). Bold 1.5-3px ink rules; the only shadow is a stacked offset behind white display text on red panels. Loud, confident, print-poster — 1970s European brand annual report or wine merchant's catalogue, not a contemporary slide deck."
colors:
  bg: "#FFFFFF"
  dark: "#1C1410"
  red: "#D8000F"
  light: "#F5F2EF"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Bold Poster is a **populist editorial poster system** from vintage Italian sports magazines, mid-century European brand annual reports, and wine-merchant catalogues. Every slide should feel printed: heavy display type, one strong red accent, white or off-white sheet, grids ruled in ink, decoration kept to a strict minimum.

**Density: high — populist and packed.** Content slides read as authoritative when dense and timid when sparse: a section header plus a grid of 3–6 cells, each with a red numeral/title, a Libre Baskerville paragraph, and 3–6 Space Grotesk bullets. Hero, closing, and statement slides deliberately invert this — one or two huge display elements with massive negative space. Both polarities are deliberate; don't crowd a statement slide with cards.

Depth is structural, not atmospheric: heavy borders, surface inversion, and tilted display type. There are no box-shadows; the single shadow is the stacked text-shadow on white display text on red panels (below).

## Colors

Four colors only. No secondary brand colors, gradients, tints, or semantic state colors (no green for positive, blue for info, yellow for highlight). Categorical differentiation comes from positioning, label, and tilt — never color. If a surface feels monotone, switch its ground; don't add a color.

- **Bg `#FFFFFF`** — pure white canvas, the default ground; fresh newsprint paper. Also the text color on red and dark panels.
- **Dark `#1C1410`** — deep warm brown-black, not pure black. Body text and primary headlines on light surfaces, cell/grid borders, and the full-bleed ground for roadmap-class dense-data slides.
- **Red `#D8000F`** — saturated tomato red, the single accent: numerical figures (except the dark stat-item-num), section eyebrows, leftbar rules, list-bullet glyphs, footer-link underlines, CTAs and active rules, the progress bar, and the full-bleed ground for statement/quote slides. Never body text, never a tint, never a card fill without text on top.
- **Light `#F5F2EF`** — warm off-white for alternating pillar panels (vertical striping) and the hint-pill background.

Defaults: white ground, red for statement, dark for dense-data, white/light alternating in pillars. On white, headlines are dark and numerals/stat display red; on red, display is white with the stacked shadow; on dark, headlines white and numerical accents stay red. Body is dark on light, white on dark/red (opacity 0.5–0.8 for tertiary). Eyebrows are red; smaller cell labels inside grids are dark. Bullet glyphs are always red.

## Typography

Three faces, non-overlapping roles — don't cross them or substitute. Shrikhand body is illegible, Libre Baskerville labels look like book footnotes, Space Grotesk headlines feel like a tech startup.

- **Shrikhand** (Google Fonts, weight 400 only) — display and every numerical figure, 18px inline stats to 320px hero stats. Heavy slab/script hybrid with chunky italic terminals. Rotation is part of its voice: −6° to +2° across a slide.
- **Libre Baskerville** (Google Fonts, 400; 700/italic loaded but sparing) — every paragraph, body cell, metadata line, cite, and close-sub, 11–16px at line-height 1.5–1.75. This is what makes the system feel printed.
- **Space Grotesk** (Google Fonts, 400–700) — metadata/chrome only: tiny uppercase labels (9–12px, 2–3px tracking, weight 600), bullet body in cards/pillars (weight 400), slide counter, footer links. The "stamped metadata" voice.

Scale ranges (source proportions; translate to the stage; exact tokens in the detail file): stat-big 120–320px red −6°; hero-title-red 84–260px red −4°; close-big 80–260px red −5°; hero-title 72–220px; hero-title-bottom 64–200px +2°; red-quote 32–90px white on red with stacked shadow; section-header-lg 36–72px; section-header 32–64px; pillar-num 36–64px red; stat-item-num 28–56px dark; cell-number 28–52px red; card-title 22–36px (service/global cards), card-title-sm 20–32px (global cards); roadmap-title 18–32px white on dark; pillar-title 18–28px; inline-stat 18–28px red. Body: body 13–16px/1.75, body-card 12–14px/1.6, body-cell and body-small 11–13px, hero-meta 11–14px, red-cite 13–16px white, close-sub 14–18px, tag-body 13–16px. Space Grotesk: label/label-red 10px, tag-label 10–12px, rm-label 9px (3px tracking, red), bullet-body 10–12px, counter 11px, link 10–12px, fc-micro 10px.

Defaults when unsure: section-header (dark Shrikhand) for a primary section opener, optionally preceded by a red eyebrow; hero-title triple for covers; stat-big only for hero-stat moments; cell-number-md red for tabular numerals; body for paragraphs, body-card in cards.

Signature treatments, non-optional:

- Every hero is a **multi-line Shrikhand stack** (standard: three lines at different sizes, top-left → bottom-right, smallest at the bottom, boldest red rotation in the middle) with at least one rotated line and at least one red line. A single untilted line collapses into a generic display moment.
- Every numerical callout — tabular cells, pillar numbers, inline mini-stats, percentages — is **Shrikhand in red** at its scale. Dark numerals break the hierarchy; red is the data signal. (Stat-item-num is the one dark exception, for supplementary stats.)
- Every section eyebrow is **Space Grotesk 600, red, uppercase, 2–3px tracking**. No exceptions.
- Statement display (stat-big, close-big) is **red and tilted −5° to −6°**. Untilted red Shrikhand at hero scale reads as a misplaced word.
- White display text on red panels carries the **stacked text-shadow**: `2px 2px 0 rgba(28,20,16,0.25), 4px 4px 0 rgba(28,20,16,0.2), 6px 6px 0 rgba(28,20,16,0.15)` — printed-and-pressed, stamped slightly off-register. The system's only shadow.
- Every list bullet is a **red em-dash (—, weight 700) or round bullet (•)** at position absolute left, body indented 14px (dash) or 12px (bullet). Default disc bullets do not exist.
- Libre Baskerville body line-height is **≥1.5, preferably 1.6–1.75**; tighter collapses the editorial register.
- Inline emphasis: `<strong>` inside a Libre Baskerville paragraph **switches face to Space Grotesk 600** — the change of face is the emphasis signal, not serif bold. Italic is rare (inline emphasis only); underline is reserved for footer links.
- Section headers on white are dark, not red — red headlines are only the rotated statement elements (stat-big, close-big, hero-title-red) and numerals/labels.

## Layout, Depth, and Shapes

Default slide padding 48px 56px; hero slides shift top-left (source `5vh 7vw`), roadmap 40px 48px, pillars 0 (columns pad themselves). Cell padding 22px 20px (summary cells 20px 24px), pillar 32px 24px, card 24px; grid gaps 24px 32px standard, 28px 36px roadmap, 48px stat row, 20px within a stat stack; content max-width 1100px (services 1000px); 40px bottom clearance. Exact tokens in the detail file.

Persistent chrome on every slide: **progress bar** — 5px red strip at the bottom edge, width growing with slide index, doubling as poster trim; **slide counter** bottom-right (`bottom: 18px; right: 24px`), Space Grotesk 600 uppercase NN / NN at 50% opacity; **hint pill** bottom-center, Space Grotesk uppercase in an off-white pill, padding 6px 14px, radius 4px, 10px, opacity 0 fading to 0.5 on `body:hover`.

Five surface treatments cycle: white content (default), off-white striped pillar panels, full-bleed red statement panel, full-bleed dark roadmap panel, and bordered tabular grids.

The tabular grid is the signature structural pattern: **3px solid dark outer border + 1.5px solid dark inner cell borders** touching at intersections — a double-border, printed-newsprint quality. Each cell holds a red Shrikhand numeral, a Space Grotesk uppercase label, a Libre Baskerville paragraph, and an optional Space Grotesk micro line at the bottom.

Border ladder is fixed, all solid (no dashed/dotted): 5px red progress bar; 4px red editorial leftbar (3px on dark surfaces); 3px dark grid outer border and pillar separator; 2px red footer-link underline; 2px dark global-card outline; 1.5px dark tabular cell; 1px `rgba(28,20,16,0.08)` hairline between pillar bullet rows (last row drops it).

Corners are **square (0px radius) everywhere** — cards, cells, panels, callouts, and bar tracks if used. The only exception is the 4px hint pill. Rounded corners collapse the printed-poster feel into generic web.

Tilt is depth: standard rotations are −6° stat-big, −5° close-big, −4° hero-title-red, +2° hero-title-bottom.

## Components

Full specs in the detail file. The vocabulary:

- **Hero title stack** — three Shrikhand lines, varying sizes, rotation and red contrast; the signature opener.
- **Red panel / dark panel** — full-bleed grounds; red carries white display with stacked shadow plus white Libre Baskerville cite, dark carries white text with red labels, 3px red leftbars, and red bullets.
- **Tabular bordered grid** — 3px outer + 1.5px inner, cells as described above; for financial figures and summary highlights.
- **Red leftbar card** — 4px red left rule, 18px left padding (thin variant 3px/16px on dark), holding Shrikhand title + Libre Baskerville body + Space Grotesk red-bullet list. No outline; the card cantilevers off the rule. The primary editorial card.
- **Pillar panel** — flex column, 32px 24px padding, 3px dark vertical separator, alternating white/off-white; red Shrikhand numeral, Shrikhand title, Libre Baskerville lead, Space Grotesk bullets split by hairlines.
- **Global card** — for global-presence layouts: 2px dark outline, 24px padding, red Space Grotesk label + Shrikhand title + Libre Baskerville body + inline stats row; heavier and more contained than the leftbar.
- **Footer link** — Space Grotesk uppercase, 2px red underline, 4px padding-bottom; hover swaps text to red.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 思源宋体 Noto Serif SC 900 for display/numerals and 400 for body, 思源黑体 Noto Sans SC 500 for chrome (no transform, no tracking), loaded via Google Fonts CDN; one font per sentence, no mid-word fallback to the Latin faces. Adjustments: line-height up ~15–25% (body ~1.8, display 1.1–1.25, never the tight Latin 0.82–0.9); letter-spacing 0; no `uppercase`; full-width punctuation; no trailing 。 on display headlines; a space between CJK and adjacent Latin/digits (盘古之白). Shrikhand has no Chinese equivalent, so compensate with the non-typographic signatures: keep all rotations, the stacked shadow, the single red, double-border grids, red leftbars, and red em-dash bullets. Inline `<strong>` switches 思源宋体 400 → 思源黑体 600.

## Iteration Checklist

1. New content slide: dark Shrikhand section-header, optionally preceded by a red Space Grotesk eyebrow.
2. New numerical callout: red Shrikhand at the matching cell/pillar/inline scale.
3. New body paragraph: Libre Baskerville 400, dark, line-height 1.5–1.75.
4. New editorial card: red leftbar pattern (4px rule, 18px padding) with Shrikhand title, serif body, red-bullet list.
5. New data grid: 3px outer + 1.5px inner double border; numeral + label + body + optional micro line per cell.
6. New statement slide: full-bleed red, white Shrikhand with stacked shadow, white serif cite, massive negative space.
7. New dense-data slide: full-bleed dark, white text, red labels, 3px red leftbars, red round bullets.
8. New list: red em-dash or round-bullet glyphs, absolute left — never disc bullets.
9. New hero: multi-line Shrikhand stack, at least one rotated, at least one red — never a single horizontal title.
10. Too monotone: switch the surface ground (white → red / dark / off-white) — never a second accent, third typeface, rounded corner, or drop shadow.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/bold-poster-tokens.md` — exact frontmatter tokens (all typography clamps, spacing, canvas, and component specs), typography scale table, and padding/gap table. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/bold-poster-cjk.md` — full CJK pairing table, mixed-content strategy, font-loading links, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/bold-poster-source-behavior.md` — original viewport-fluid canvas, responsive breakpoints (superseded by the fixed-stage policy), presenter keys/click/swipe, print behavior, interactive states, and known gaps (single-weight Shrikhand, Google Fonts dependency, shadow tuning, fixed rotations, border overlap, pillar scrollbars, hero tagline positioning, progress-bar overlap, click-vs-link conflict, unused global bullet class). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
