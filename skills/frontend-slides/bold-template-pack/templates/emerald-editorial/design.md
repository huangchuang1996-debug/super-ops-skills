---
version: alpha
name: Emerald Editorial
description: "A bold display-serif editorial system in the register of a fashion masthead or vintage magazine cover. Bodoni Moda runs at weight 900 across a wide scale (40–460px), set against a saturated emerald-green canvas with deep navy ink and oat-paper accents. The signature treatment is a stacked double-rule ornament that brackets centered display words like a 19th-century theatrical playbill. The aesthetic borrows from Harper's Bazaar / Vogue / Wallpaper covers: confident, theatrical, paper-and-ink committed, with a tight three-color palette and zero gradients or shadows."
colors:
  bg: "#3CD896"
  bg-2: "#2DC684"
  bg-3: "#25B377"
  ink: "#0F1A5C"
  ink-2: "#1B2774"
  ink-3: "#3A4593"
  paper: "#F1E9D6"
  rule: "rgba(15, 26, 92, 0.22)"
  rule-strong: "rgba(15, 26, 92, 0.85)"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If the source was viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Emerald Editorial is a **bold display-serif editorial system** from fashion magazines and 19th-century theatrical playbills. One face — **Bodoni Moda at weight 900** — runs at unapologetic scale: 92px routine headlines, 130–200px statements and section openers, 460px hero numerals. Every slide leads with type, not image.

The palette is three colors: saturated, slightly cool **emerald** (`bg` #3CD896) as the dominant surface, deep **navy ink** (`ink` #0F1A5C) as text and inverse-panel surface, and **oat paper** (`paper` #F1E9D6) as the alternate tile surface. Every text body is navy-on-emerald, emerald-on-navy, or navy-on-paper. **Manrope** (humanist geometric sans) supports at weight 500 for body and 700–800 uppercase wide-tracked for labels, tags, eyebrows, captions, and footlines; it never enters display territory (28px max).

The signature is the **double-rule ornament**: a centered serif word framed by two stacked 4px rules on each side, 3px apart — a playbill "The [word] of [word]" bracket, used as the cover centerpiece and recurring statement bracket. It is configurable via `:root[data-ornament]` (`double` default, `single`, `none`), deck-wide, but double is the identity.

Depth is flat and ink-based: no shadows, gradients, blur, or glow. Elevation is color-block inversion (a navy tile on emerald) plus 4px ink rules. It reads as printed ink on paper.

**Density: medium-full and centered.** One display headline (92–200px) plus 3–4 supporting elements (stat row, KPI grid, process flow, chart card), 110px padding, masthead/footline chrome anchoring top and bottom. Six small elements reads as broken; one giant headline plus three tiles reads as authoritative — reach for fewer, larger elements. Exception: the agenda list (large-numbered rows separated by 4px rules) is naturally dense and should fill the canvas vertically.

## Colors

- **BG / Emerald `#3CD896`** — dominant canvas, default slide background. Saturated enough to feel like printed ink, not a CSS preset.
- **BG-2 `#2DC684` / BG-3 `#25B377`** — darker emerald variants, reserved; reach for them only when adjacent emerald surfaces need separation.
- **Ink / Navy `#0F1A5C`** — structural color: text on emerald and paper, inverse-panel background, rule and border color.
- **Ink-2 `#1B2774` / Ink-3 `#3A4593`** — lighter navy variants, reserved for tonal contrast inside ink-on-ink; rarely used.
- **Paper `#F1E9D6`** — oat-cream secondary surface: alt tile fill in process/KPI rows, alt bar-chart series, a warm third surface breaking a row of navy tiles. Carries ink text.
- **Rule `rgba(15, 26, 92, 0.22)`** — subtle internal grid lines only (e.g. chart grids), never structural. **Rule-strong `rgba(15, 26, 92, 0.85)`** — near-solid rule alternative.

Defaults: background emerald; full navy slide surface only for gravity moments (section opener, closing). Headline/body/label ink on emerald and paper, emerald (`bg`) on navy — emerald-on-navy is the only display color flip. Rules ink at 4px solid, always. Inverse tile ink with `bg` text; alt tile paper with ink text. Delta/pill inside an ink tile: `bg` ground, ink text; inside a paper tile, invert.

Never introduce a fourth chromatic family (red, yellow, orange, lavender). The bg-2/3 and ink-2/3 variants exist for tonal nuance and should rarely be needed.

## Typography

Google Fonts loads Bodoni Moda, Playfair Display, DM Serif Display, Rozha One, Yeseva One, and Manrope — **in practice only Bodoni Moda and Manrope are used**; the other serifs are dormant and not part of the voice. Do not add a third typeface.

Bodoni Moda runs almost exclusively at **weight 900**; 800 for ornament words and tile titles (so they don't compete with the headline), 700 only for the smallest ornament prepositions, never 500 or lighter. Manrope: 500 body, 700–800 uppercase chrome with 0.05em–0.18em tracking. The role split is strict — Bodoni never at body/label scale, Manrope never at display scale. Italics are loaded but unused; underline is not used. Emphasis comes from size, color inversion, and ornamentation.

Scale (exact tokens in the detail file): numeral-jumbo 460px, display-section 200, display-cover 184, display 130, display-md 128, display-sm 120, headline-xl 104, headline 92, ornament words 84/76/68 (800), KPI figure 144 + 60px unit, stat figure 92 + 48px unit, title-card 64/48/44 (800), step numeral 80, step title 40 (800); Manrope body 28/26/24 (500), eyebrow 28 (800, 0.18em), label 26 (700, 0.08em), label-tight 26 (700, 0.05em), tag 24 (800, 0.12em), caption 24 (700, 0.1em), credit 28 (700, 0.18em).

Defaults when unsure: routine headline 92px; hero/cover 184 or 200px; body 26px (24px inside tiles); eyebrow 28px; tag/pill 24px; KPI figure 144px with optional 60px unit. The 120–200px tier is reserved for section openers, statements, and KPI-row headlines — using it routinely flattens the hierarchy.

Signature treatments, non-optional for their element type:

- **Every primary Bodoni headline: weight 900, negative letter-spacing (-0.01em to -0.04em), tight line-height (0.9–0.96; headline 1).** Changing any of the three reads as a different system; weight 700/800 reads as sub-headline.
- **Every Manrope label, eyebrow, tag, caption, footline, credit: UPPERCASE, letter-spacing at least 0.05em.** Sentence case or default tracking reads as web-app body, not editorial chrome.
- **Double-rule ornament is bilateral** — rules both sides of the centered word. One-sided breaks the bracket symmetry.
- **Every section separator and tile divider is a 4px solid ink rule** — never 1px/2px structural, never another color.
- **Inverse tiles are ink ground with `bg` text; paper tiles paper ground with ink text.** No other pairings, and no third color flip (paper-on-ink, ink-on-paper) without a clear semantic reason.
- **Bodoni numerals at 200px+ live on inverse navy panels.** A 460px numeral bare on emerald breaks the panel-anchored playbill voice.

## Layout and Components

Slides are `<section class="slide">` at exact 1920×1080, fixed pixels throughout, scaled by `deck-stage.js`. Padding: default/statement `110px 110px 70px` (less bottom for the footline), cover `56px 110px`, closing `80px 110px`; masthead/footline inset 56px top/bottom, 80px sides.

Cover and closing carry a **masthead** (top) and **footline** (bottom): absolutely positioned flex `space-between` rows of two Manrope label-tight uppercase strings (e.g. publication + date; section + page). Content slides typically skip both and lean on the 110px top padding. Never omit the chrome on cover/closing — it makes them read as magazine title pages. The source strings are hardcoded placeholders; edit per deck.

**Zero border-radius anywhere** — cards, tiles, KPI panels, pills, bars, ornament rules are strict rectangles; only Bodoni glyph curves are round. Rule weights: 2px chart grid lines only, **4px universal structural** (separators, list borders, tile top rules), 5px cover ornament rules (heavier beside the 184px headline), 18px double-ornament span. Rules are ink, or `currentColor` inside tiles (ink in a paper tile, `bg` in an ink tile); never dashed or dotted.

Components (exact values in the detail file):

- **Double-rule ornament** — centered Bodoni 800 word, two stacked 4px rules each side, 3px apart. Cover, statements, theatrical bracketing, especially around connector words ("of", "in", "for") between display headlines.
- **Vertical side-bracket** — inline pair of stacked 4px rules (8px apart, 64px bars) either side of a small serif preposition, inside a sentence.
- **Agenda row** — three-column grid `130px / 1fr / 320px`, `26px 0` padding, 4px ink top border (last row also bottom, sealing the list); serif ordinal, serif name, Manrope kind label. Stacked rows are the table-of-contents pattern.
- **Inverse tile** — solid ink, `bg` text, 32–36px padding. Chart-card container, KPI tile, process step, section-opener panel, side panel. The default elevated element.
- **Paper tile** — solid paper, ink text; rotate against inverse tiles across a row (ink → paper → ink → paper) to break monotony.
- **Mark pill** — ink ground, `bg` text, `10px 22px`, 24px uppercase; category mark/section tag, e.g. in a section opener's bottom margin. **Tag pill** — same pairing, `8px 20px`, inside chart sides and KPI tiles. **Delta pill** — `bg` ground, ink text (inverted in paper tiles), `6px 16px`, 800 weight; change indicator (e.g. "↑ 12% YoY") at a KPI tile corner. All strict rectangles.
- **Chart card** — ink panel, `36px 50px 30px` padding, bar chart in `bg` (primary) and paper (alt) rectangular bars with Bodoni 30px value labels above; y-axis Bodoni 26px, x-axis Manrope 24px, grid lines 2px at 22% emerald-on-navy. Bar heights are hand-set CSS percentages; there is no data-binding layer.
- **Ornament numeral panel / section opener** — full-bleed split: left solid ink panel with a single centered 460px Bodoni 900 numeral (topbar/footline strings in the panel corners), right emerald canvas with eyebrow, headline, lede, category marks. Ceremonial magazine title-page device, not a routine layout.

## Depth

Zero shadows — no `box-shadow`, `text-shadow`, gradient, blur, glow, glass, or neumorphism. Depth is only: (1) color-block inversion, (2) 4px ink rules reading as paper-fold creases, (3) solid strict-rectangle panels with the weight of printed ink blocks.

## Do / Don't

Do: Bodoni 900 with negative tracking and tight leading for every display headline; Manrope uppercase tracked for every chrome line; emerald default ground, navy full-surface only for openers/closing; 4px ink rules everywhere structural; double-rule ornament for theatrical framing; inverse tiles as the elevated element with paper tiles rotated in; aggressive display scale (130–460px) for hero/opener/statement moments; strict rectangles.

Don't: add shadow, gradient, or blur; use the dormant serif families or any third typeface; run Bodoni at 500 or lighter; set Manrope sentence-case or untracked; introduce a fourth color family; round any corner; use 1px/2px structural rules; place a 460px numeral on emerald without the ink panel; crowd six small elements onto a slide; omit cover/closing masthead and footline.

## CJK Content

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 霞鹜文楷 LXGW WenKai for display (Noto Serif SC 900 fallback and for KPI/jumbo mass), 思源宋体 Noto Serif SC 400 body, 思源黑体 Noto Sans SC 700–800 chrome. Keep Bodoni Moda as the Latin display face and let CJK glyphs fall through (Strategy C): `'Bodoni Moda', 'LXGW WenKai TC', 'Noto Serif SC', Georgia, serif` for display, `'Manrope', 'Noto Sans SC', system-ui, sans-serif` for chrome/body — replacing Bodoni breaks the playbill register.

Non-negotiable adjustments: line-height up 0.05–0.08 (display 1.0–1.1, body 1.55–1.65); letter-spacing 0 on CJK headlines (0.02em at most), never Bodoni's negative tracking; no `uppercase` on CJK runs; full-width punctuation `，。：；！？「」『』（）`; no 。 ending headlines; pangu spacing between CJK and Latin/digits (`2026 年 5 月`); one CJK family per sentence. The ornament works in Chinese — bracket one word (「春」), connector 之/与/的 in the small-prep slot in LXGW WenKai 400. Chrome becomes Noto Sans SC 700–800 with 0.05em tracking, no fake uppercase. Watch baseline wobble in mixed-script jumbo lines; prefer all-numeric or all-Chinese section-opener panels.

## Iteration Guide

1. New display headline: Bodoni 900, negative tracking, tight leading; size from the ladder (92 / 104 / 120 / 128 / 130 / 184 / 200), never invented.
2. New chrome line: Manrope 700/800 uppercase, 0.05em–0.18em tracking, 24 / 26 / 28px.
3. New separator or row border: 4px solid ink. No 1px/2px/3px structural rules.
4. New tile: inverse (ink/`bg`) or paper (paper/ink), rotated across a row.
5. New pill/tag/chip: strict rectangle, tag-pill or delta-pill pairing.
6. New KPI figure: 144px, optional 60px unit; smaller KPI sizes are not in the system.
7. New ornament: double-rule by default; single/none only via the global `:root[data-ornament]`.
8. New section opener: half-bleed ink panel + jumbo numeral; right half eyebrow + headline + lede + marks.
9. New color: only `bg` / `ink` / `paper` (reserved variants for tonal nuance). No yellow, red, or third accent.
10. Layout feels crowded: enlarge the display headline instead of adding elements.

Known limits: `deck-stage.js` is a runtime dependency for scaling/navigation; offline font fallback (Georgia/system sans) flattens the display voice — self-host for offline/print; 24–28px Manrope on emerald/navy approaches the contrast floor, so keep small text navy-on-emerald where possible. Full list in the source-behavior detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/emerald-editorial-tokens.md` — exact frontmatter tokens: all 29 typography styles (size/weight/line-height/tracking), spacing, canvas, and component values. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/emerald-editorial-cjk.md` — full CJK pairing table and rationale, Strategy C stacks, font-loading links, universal CJK adjustments, aesthetic notes, and the jumbo-numeral known gap. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/emerald-editorial-source-behavior.md` — scaling/presenter/print behavior, the global ornament switch, and known gaps (dormant fonts and color variants, hand-set chart bars, offline fallback, contrast floor, hardcoded chrome placeholders). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
