---
version: alpha
name: Emerald Editorial
description: "Bold display-serif editorial system in the register of a fashion masthead or vintage magazine cover: Bodoni Moda weight 900 at 44–460px on a saturated emerald canvas with deep navy ink and oat-paper accents, signature stacked double-rule ornament bracketing centered display words like a 19th-century theatrical playbill. Tight three-color palette, zero gradients or shadows."
colors:
  bg: "#3CD896"
  ink: "#0F1A5C"
  paper: "#F1E9D6"
---

# Emerald Editorial

A type-led editorial system rooted in fashion magazines (Harper's Bazaar / Vogue / Wallpaper) and 19th-century theatrical playbills. Every slide leads with type, not image: **Bodoni Moda at weight 900** at unapologetic scale on a saturated emerald canvas, deep navy ink, oat-paper accents. It reads as printed ink on paper, not a digital interface.

Exact typography, spacing, and component tokens are in the detail file below — open it before writing CSS. This document holds the rules those tokens serve.

## Frontend Slides Fixed-Stage Policy

When used by the `frontend-slides` skill, generate a **fixed 1920×1080 stage** that scales uniformly to the viewport, preserving 16:9 on every screen including phones. It may letterbox or pillarbox; it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. Viewport-fluid values (`100vw`, `100vh`, `vw`, `vh`, `clamp()`) in source material are design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap. Slides are `<section class="slide">` elements at exact width/height; there are no media queries, breakpoints, or fluid sizing, and no `@media print` rule. Fixed pixels export cleanly to PDF at 16:9.

## Colors

Three primaries carry the whole system; do not introduce a fourth chromatic family (red, yellow, orange, lavender shatters the editorial commitment).

- **bg / emerald `#3CD896`** — dominant slide canvas and default background.
- **ink / navy `#0F1A5C`** — text on emerald and paper, inverse-panel fill, rule and border color. The structural color. Use as a full slide surface only for gravity moments: section openers, closing.
- **paper `#F1E9D6`** — oat-cream secondary surface: alt tile in a row of ink tiles, alt bar-chart series, anywhere a warm third surface breaks monotony. Carries ink text.

Reserved, defined but dormant in published slides — reach for them only for tonal separation between adjacent like surfaces: bg-2 `#2DC684`, bg-3 `#25B377`, ink-2 `#1B2774`, ink-3 `#3A4593`. `rule` `rgba(15, 26, 92, 0.22)` is for subtle internal grid lines only, never structural rules; `rule-strong` `rgba(15, 26, 92, 0.85)` is a near-solid rule alternative.

Pairings are fixed. Headline, body, and label text: ink on emerald or paper, bg on navy — emerald-on-navy is the only display color flip. Inverse tile: ink background, bg text. Paper tile: paper background, ink text; rotate the two across a row. Delta pill inside an ink tile: bg background, ink text; inside a paper tile, invert. Do not add another flip (paper-on-ink, ink-on-paper) without a clear semantic reason.

## Typography

Role split is strict: **Bodoni Moda is display only; Manrope is body and chrome only** (never above 28px). Bodoni never appears at body/label scale; Manrope never at display scale. No third typeface: Playfair Display, DM Serif Display, Rozha One, and Yeseva One are loaded in the Google Fonts request but dormant and not part of the voice — wire one in explicitly only as a deliberate new variant.

- Bodoni weight **900** is the default for every display moment. Weight 800 is for ornament words and tile titles only, 700 for the smallest ornament prepositions; never 500 or lighter, and never 700/800 for a primary headline (it reads as a sub-headline).
- Every primary headline: weight 900, negative letter-spacing (−0.01em to −0.03em; −0.04em on the 460px numeral), tight line-height 0.9–0.96 (routine 92px headline: 1). Changing any of the three reads as a different system.
- Manrope body at weight 500. Every Manrope label, eyebrow, tag, caption, footline, and credit is **uppercase with 0.05em–0.18em letter-spacing**; sentence case or default tracking reads as web-app body, not editorial chrome.
- Italics are loaded but unused — keep them out unless intentionally adding a pattern. No underline; emphasis comes from size, color inversion, and ornamentation.

Scale ladder (exact tokens in the detail file; do not invent new sizes):

- Display: routine headline **92px** (the default when unsure); headline-xl 104px for chart/data intros; display-sm 120px process intro; display-md 128px KPI-row intro; display 130px statement/pull-quote; display-cover 184px cover title; display-section 200px agenda/section hero; numeral-jumbo 460px hero numeral. The 120–200px tier is reserved for section openers, statements, and KPI intros — using it for routine headlines flattens the hierarchy.
- Figures and titles: kpi-figure 144px (+60px unit suffix; smaller KPI sizes are not in the system); stat-figure 92px (+48px unit); ornament words 84/76/68px at weight 800; title-card 64/48/44px; step numeral 80px, step title 40px.
- Body: 28px lede, 26px standard, 24px inside tiles. Chrome: 24/26/28px (eyebrow 28px/800/0.18em; label 26px/700/0.08em; label-tight 26px/700/0.05em; tag 24px/800/0.12em; caption 24px/700/0.1em; credit 28px/700/0.18em).

## Signature Ornament and Rules

The **double-rule ornament** is the system's identity: a centered serif word framed on **both sides** by two stacked 4px horizontal rules, 3px apart — a playbill bracket, the "The [word] of [word]" framing device. It is the cover's centerpiece and recurs as a statement bracket, especially around small connector words ("of", "in", "for") between display headlines. A one-sided ornament breaks the symmetry. `:root[data-ornament]` switches it deck-wide (never per slide or per ornament): `"double"` default, `"single"`, `"none"`. Cover ornament rules are 5px, heavier next to the 184px headline. The inline variant (ornament-vertical) brackets a small preposition within a sentence: stacked 4px rules, 8px apart, 64px bars each side.

Rules: **4px solid ink** is the universal structural rule — every section separator, list-row border, tile divider and top rule. Never 1px/2px/3px structural rules, never dashed or dotted, never colored beyond ink; inside a tile use `currentColor` so the rule matches the tile's text. 2px is reserved for subtle chart grid lines.

## Layout, Depth, Shapes

- Padding: standard/statement slides `110px 110px 70px`; cover `56px 110px`; closing `80px 110px`.
- Cover and closing carry a **masthead** (top: 56px) and **footline** (bottom: 56px), each a flex space-between row of two Manrope label-tight strings between 80px side insets (e.g. publication name + date; section + page number). Do not omit them — the chrome makes cover/closing read as magazine title pages. Content slides typically skip both and lean on the 110px top padding. Masthead/footline strings are hardcoded placeholders in the source; edit per deck.
- **Density: medium-full and centered.** One display headline (92–200px) plus 3–4 supporting elements (stat row, KPI grid, process flow, chart card). Six small elements reads as broken; one giant headline plus three tiles reads as authoritative. When crowded, enlarge the headline rather than adding elements. Exception: the agenda list is naturally dense and should fill the canvas vertically.
- **Flat, no shadows.** No box-shadow, text-shadow, gradient, blur, glow, or glass. Elevation is color-block inversion (a navy tile on emerald is the elevated element) plus 4px rules.
- **Zero border-radius anywhere** — cards, tiles, pills, bars, panels are strict rectangles; the only curves are the Bodoni glyphs themselves.

## Components

Exact paddings and token values are in the detail file; the patterns:

- **Inverse tile** (ink/bg text, padding 32–36px): chart-card container, KPI tile, process step, side panel. **Paper tile** (paper/ink text) is its alt, rotated across a row (ink → paper → ink → paper).
- **Pills** are strict rectangles at 24px uppercase: mark pill (ink on bg, category/section tag), tag pill (smaller, inside chart sides and KPI tiles), delta pill (bg on ink, e.g. "↑ 12% YoY", at a KPI tile's corner; inverted inside a paper tile).
- **Agenda row**: three-column grid (130px / 1fr / 320px), 26px vertical padding, 4px ink top border, last row also bottom-bordered to seal the list; serif ordinal, serif name, Manrope kind label. Stacked rows are the table-of-contents pattern.
- **Chart card**: ink panel (padding 36px 50px 30px) holding bg (primary) and paper (alt) rectangular bars, value labels in Bodoni 30px above bars, y-axis labels Bodoni 26px, x-axis Manrope 24px, grid lines 2px at 22% bg-on-ink. Bar heights are hand-set CSS percentages — no data-binding layer; compute percentages manually.
- **Section opener / ornament numeral panel**: full-bleed two-column split, left a solid ink panel holding one jumbo Bodoni numeral (460px, weight 900) centered with topbar/footline strings in the corners, right the emerald canvas with eyebrow + headline + lede + category marks. An opener pattern, not a routine layout. Jumbo numerals (200px+) live on inverse navy panels — never a 460px numeral on bare emerald.

## CJK Content

For Chinese decks use Strategy C: keep Bodoni Moda as the Latin display face and let CJK glyphs fall through to LXGW WenKai (display) or Noto Serif SC (body), Noto Sans SC for chrome — replacing Bodoni would break the playbill register. Full pairing table, font stacks, loading link, and universal CJK adjustments (loosen line-height, drop negative tracking and uppercase on CJK, full-width punctuation, Pangu spacing) are in the CJK detail file; open it before any Chinese/CJK deck.

## Known Gaps

- Depends on `deck-stage.js` for scaling and navigation; treat it as a runtime dependency (presenter/print behavior in the source-behavior detail file).
- Offline, Bodoni falls back to system serif (likely Georgia) and Manrope to system sans (likely SF/Segoe); the Bodoni fallback flattens the voice — self-host for offline/print reliability.
- 92px headlines meet WCAG AA in both directions, but 24–28px Manrope approaches the contrast floor; keep small text navy-on-emerald (the more contrastful direction) when possible.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/emerald-editorial-tokens.md` — exact typography, spacing, canvas, and component tokens plus each token's use. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/emerald-editorial-cjk.md` — Chinese pairing, mixed-script strategy, font loading, universal CJK adjustments, and the jumbo-numeral gap. Open with `muse.read` before any Chinese/CJK deck in this template.
- `~/workspace/custom-skills/frontend-slides/emerald-editorial-source-behavior.md` — scaling, presenter, and print behavior, the ornament switch, and full known gaps. Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
