---
version: alpha
name: Soft Editorial
description: "A warm magazine spread aesthetic — the kind of layout a small print quarterly with field-notes pretensions would commission. Cormorant Garamond carries every headline and ornamental moment with mixed roman and italic; Work Sans recedes into supporting body. The palette is cream paper with pastel candy accents (dusty pink, chartreuse lemon, soft peach blush, sage green, lilac) used as colored card backgrounds. Generous rounded cards (24–36px radius) float on translucent white over the cream field. The mood is editorial calm with a sprinkling of riso-print color — closer to a literary research notebook than a corporate deck."
colors:
  paper: "#F2EEDF"
  paper-2: "#ECE6D2"
  ink: "#2A241B"
  ink-soft: "#5C5345"
  pink: "#E1A4C2"
  lemon: "#D6DD63"
  blush: "#E8C9B6"
  sage: "#B7C7A8"
  lilac: "#C9BEDC"
  card-fill: "rgba(255,255,255,0.55)"
  rule-soft: "rgba(42,36,27,0.18)"
  rule-medium: "rgba(42,36,27,0.35)"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If the source was viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, canvas, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Soft Editorial is a warm magazine spread system from small-press literary quarterlies and design-research notebooks. One serif (Cormorant Garamond) does nearly all the talking; a sober humanist sans (Work Sans) supports only where the serif would tire. Every slide sits on cream paper `#F2EEDF` — warm, aged, never screen white. Rounded cards float on it in two registers: translucent white for default content, saturated pastel candy for accent moments.

Density is medium-high inside cards, generous between them. Cards can hold multi-column matrices, dense step grids, and lengthy quotes, but 80px outer padding and 28–36px gaps leave cream field showing through. A broken slide is either cards crammed with no breathing field, or so sparse the paper reads as empty rather than as a deliberate margin: a generously laid-out magazine page where cards group, breathe, and lead the eye.

Key characteristics:

- Cream paper on every slide; pastels only as card fills, never the slide background — except the full-bleed closer, which may fill with pink for one moment, used sparingly.
- Cormorant Garamond for every display, headline, numeral, quote, kicker, and ornament; Work Sans only for body and eyebrows.
- Mixed roman + italic inside headlines: roman weight 500, italic `<em>` dropping to weight 400 — gentle softening, not bold emphasis. This weight drop is the system's typographic signal.
- Five interchangeable pastels with no fixed semantic meaning (matrix convention excepted, below); text on them always ink, never inverted.
- Rounded cards 24–36px (22–36px for color/system cards), pills 999px, translucent white default fill, no drop shadows.
- Page chrome is italic serif (page numerals, footers) plus plain sans (eyebrows) — never mono, never uppercase.
- Drop caps open long-form opener paragraphs at ~132px.

## Colors

- **Paper** `#F2EEDF` — default slide background, the constant. **Paper-2** `#ECE6D2` — slightly cooler cream for adjacent-surface separation, used sparingly; many decks never reach for it.
- **Ink** `#2A241B` — warm near-black, primary text on every surface including pastels; never pure black, never inverted to white. **Ink-soft** `#5C5345` — secondary text: captions, leads, descriptions, page markers, sign-offs, footers.
- **Pink** `#E1A4C2` dusty rose — most-used accent: cover swatches, step cards, full-bleed closer, matrix "no" pills. **Lemon** `#D6DD63` chartreuse — brightest: hero numeral cards, action bars, "yes" pills. **Blush** `#E8C9B6` soft peach — most neutral pastel: step cards, "partial" pills, warm-neutral slots. **Sage** `#B7C7A8` muted green — variety accent: process diagrams, design-system grids, secondary step cards. **Lilac** `#C9BEDC` soft violet-grey — cool counterpart, mostly the fifth slot in five-step flows.
- **Card-fill** `rgba(255,255,255,0.55)` — translucent white, the default card background; assumes paper showing through. **Rule-soft** `rgba(42,36,27,0.18)` — dashed internal hairlines. **Rule-medium** `rgba(42,36,27,0.35)` — heavier major dividers.

Defaults: background paper, primary text and headlines ink, secondary ink-soft, card fill translucent white, eyebrow ink, footer ink-soft. When one accent card is needed: pink warmest, lemon brightest, blush neutral warmth, sage cool variety, lilac fifth slot. The five-pastel palette is closed — a sixth color breaks the system. Pastels carry no semantics outside matrices, where lemon = yes, blush = partial, pink = no; new decks may follow or ignore that convention. Three or four pastels often show on one slide; cycle them for variety.

## Typography

Two families, carefully separated. **Cormorant Garamond** (fallback Garamond, serif) carries headlines at every scale, numerals, quotes, kickers, markers, page numerals, footers, drop caps, and step numerals; its italic is used generously. **Work Sans** (sans-serif) is reserved for body paragraphs, eyebrows, card sub-labels, attributions, and the small uppercase swatch-label; it never carries a headline and never renders italic. No third typeface, no mono. Sentence case throughout — the 11px swatch-label (Work Sans 400, uppercase, 0.06em tracking) is the only uppercase element.

Scale (exact line-height/tracking per token in the detail file): numeral-hero 320px, display 232px, numeral-lg 200px, title 188px, closer 168px, drop-cap 132px, panel-headline 124px, section-headline 96px, numeral-step 92px italic, page-headline and quote-text 88px, card-headline 72px, numeral-card 64px italic, opener and subhead-lg 56px italic, subhead-md 44px, subhead-sm and kicker 38px (kicker italic 400), card-sub 32px Work Sans 500, marker 32px italic 400, eyebrow 28px Work Sans 400, page-marker/footer/body 26px (marker and footer italic serif ink-soft; body Work Sans), body-md and attr 24px (attr Work Sans 500), quote-mark 220px italic. Headlines weight 500; italic ornament mostly 400, while step/card numerals, opener, subhead-lg, and quote-mark are 500 italic.

Defaults: section-headline 96px is the workhorse primary headline; panel-headline 124px when it fills one panel of a two-up; cover/chapter title 188px to display 232px; body 26px on the open slide, 24px inside cards or dense columns; featured numeral 200px, 320px only when one stat dominates; step numeral 92px on full step cards, 64px on smaller items; kicker 38px, marker 32px. Line-height is tight at display scale (0.9–0.98) and opens to 1.4–1.55 on body (tokens 1.5); letter-spacing −0.01 to −0.02em at the largest sizes, zero or near-zero on body.

Signature treatments, non-optional when the element is used:

- Emphasized headline phrases are italic Cormorant Garamond at weight 400 inside the weight-500 headline.
- Kickers, markers, page numerals, footers, and sign-offs are italic serif, never roman, sans, uppercase, or bold; page numerals and footers 26px ink-soft.
- Eyebrows are plain Work Sans 28px, not italic, not uppercase — the only sans chrome element.
- Step numerals are italic lowercase Roman numerals (i., ii., iii., iv., v.) at 64–92px — never Arabic, never uppercase.
- Drop caps: Cormorant Garamond 500, ~132px, line-height 0.85, float left, padding `8px 14px 0 0`.
- No bold inside body; emphasis switches to italic serif or, rarely, Work Sans weight 500.

## Layout and Chrome

Layout is absolute positioning from the slide edges (`top`/`left`/`right`/`bottom` in pixels) on the fixed 1920×1080 canvas; no viewport-relative units. Spacing: outer padding 80px, top inset 60px, bottom inset 50px; card padding spacious `64px 48px`, medium `48px 52px`, compact `28px 30px` (a loose compact/medium/spacious scale, not strict tokens); gaps 28px between cards, 36px between major panels and stacked text. If a layout needs density, increase card content rather than shrinking the cream field.

Every standard slide carries three chrome elements at fixed positions — do not drift them:

- **Eyebrow** — section name top-left (60px top, 80px left), Work Sans 28px ink.
- **Pagedot** — page numeral top-right (60px top, 80px right), italic serif 26px ink-soft, Roman or Arabic.
- **Footer** — bottom (50px from bottom, 80px each side), italic serif 26px ink-soft, date left, publication name right.

The cover swaps the pagedot for a row of circular pastel swatches at top-right — three by default, 3–5 discs of 56px — the deck's identity mark; preserve it. Full-bleed accent slides (the closer) keep the same chrome positions in dark ink on the colored field.

## Depth, Shapes, and Components

No drop shadows, and no second tier of elevation: cards do not stack on cards. Depth is translucency (card-fill letting warm paper bleed through), saturated pastel fills at full opacity, and generous rounded form. Hierarchy comes from size and color, not z-stacking.

No square corners anywhere: minimum radius 14px. Cards 22–36px (36 large insight/closer, 32 method steps, 28 item/process/chart frames, 24 default panels/consult columns/design-system tiles/action bars, 22 larger system tiles), pills 999px, timeline bar 18px, swatch tiles 16px, smallest decorative chips 14px, legend bars 6px, cover dots 50%. Standard cards have no solid border; internal hairlines are 1px dashed rule-soft (table cells, matrix dividers, source lines, tile separators), major dividers 1.5px solid rule-medium (matrix head-row underlines, column header rules), and 1px solid low-opacity ink appears on chart plot edges and some note pills.

Components (exact values in the detail file):

- **Soft card** — default container: translucent white, 24–36px radius, 28–64px padding; stats, columns, panels, content blocks.
- **Color card** — pastel fill, 22–36px radius, compact padding; numerals, step content, featured items; text stays ink/ink-soft.
- **Status pill** — 999px radius, `4px 14px`, weight 500; pastel-filled for yes/partial/no, translucent white with a soft 1px border for notes. Pills are sub-headline emphasis, not chrome.
- **Action bar** — full-width lemon card, 24px radius, `24px 36px`, tag separator plus serif headline; callouts and CTAs.
- **Cover swatch row** — 56px pastel discs top-right of the cover. **Swatch tile** — 1/1.2 aspect, 16px radius paint chip for palette displays.
- **Italic step numeral** — Roman numeral atop a step card, above serif headline and sans body. **Quote mark** — single italic `"` at 220px in blush above a centered pull-quote; the soft-peach color is its signal, not ink.
- **Legend bar** — 28×12px, 6px radius, chart accent color plus label. **Source line** — dashed top rule with italic serif attribution/sign-off at the bottom of a column or panel.

## Do / Don't

Do: Cormorant Garamond 500 headlines with italic `<em>` at 400; paper background on every standard slide; translucent-white cards by default, pastels only when a card needs color or status; ink text on every surface; italic serif for all small ornament; drop caps on long-form openers; lowercase italic Roman step numerals; Work Sans only for body, eyebrows, attributions, swatch-labels; 80px insets and 28–36px card gaps with cream breathing around cards.

Don't: fill the slide background with a pastel (full-bleed pink closer excepted, sparingly); invert text to white on pastels; use square corners; add drop shadows; add a third typeface or mono; bold inside body; render kickers/markers/footers in roman serif; use uppercase outside the 11px swatch-label; crowd cards edge-to-edge.

## CJK Content

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 霞鹜文楷 LXGW WenKai 400 for display/headlines and kicker/marker/page-numeral ornament, 思源宋体 Noto Serif SC 400 for body (body switches from sans to serif in CJK to preserve the literary register; Noto Sans SC only for very dense data; 28px eyebrows stay in Noto Sans SC for a small register shift from the body). Keep Latin in Cormorant Garamond / Work Sans and let CJK glyphs fall through (Strategy C, literary): `'Cormorant Garamond', 'LXGW WenKai TC', 'Noto Serif SC', serif` for headlines, `'Work Sans', 'Noto Serif SC', sans-serif` for body — replacing Cormorant strips the old-style serif personality.

Non-negotiable adjustments: no synthesized italic (LXGW WenKai has none) — emphasis drops to ink-soft or a faint underline, and the headline weight-drop cannot be reproduced in CJK; line-height body 1.75–1.85, display 1.15–1.25; letter-spacing 0 on CJK, never the Latin negative tracking; no uppercase on CJK; full-width punctuation `，。：；！？`; no terminal `。` on display headlines; pangu spacing between CJK and Latin/numerals (`使用 Claude`, `2024 年`); one CJK family per sentence. Drop the drop cap entirely for Chinese openers — kaiti drop caps look severed; rely on the kicker above. Watch baseline mismatch in mixed-script display lines (Cormorant x-height sits lower than WenKai's optical center; mitigations in the detail file); pure-CJK headlines have no issue. For pure Simplified decks, prefer Noto Serif SC as the primary CJK face and reserve LXGW WenKai for accent moments, since the TC cut may render some Traditional glyph forms.

## Iteration Guide

1. New headline: Cormorant Garamond 500, italic `<em>` at 400, size from the scale — 96px when unsure.
2. New card: translucent white at 24–36px radius by default; pastel only for color/status moments.
3. New step ordinal: italic lowercase Roman numeral, 64–92px.
4. New kicker, marker, page numeral, footer, or sign-off: italic serif 26–38px in ink or ink-soft.
5. New color: none — the five pastels are closed.
6. New pill: 999px radius, pastel or translucent white.
7. Cover: preserve the pastel swatch row at top-right.
8. Chrome stays at its fixed absolute positions on every standard slide.
9. Long-form reads open with the 132px drop cap (Latin only).
10. Denser layout: grow card content, not shrink the cream field.

Known limits: `deck-stage.js` is an external runtime dependency for scaling/navigation (without it slides render at intrinsic 1920×1080, unscaled; each slide carries a `data-label` for presenter UI; no embedded print stylesheet — PDF export renders each slide as one 1920×1080 page). Cormorant Garamond and Work Sans load from Google Fonts; fallback to Garamond/serif and Helvetica/sans-serif degrades the editorial character significantly. Drop-cap `:first-letter` metrics vary slightly across browsers. Full list in the source-behavior detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/soft-editorial-tokens.md` — exact frontmatter tokens (all 28 typography styles with size/weight/line-height/tracking/style, spacing, canvas, component values), the type-scale table, padding/gap table, border-radius table, and decorative element definitions. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/soft-editorial-cjk.md` — full CJK pairing table and rationale, Strategy C stacks, baseline-mismatch mitigations, font-loading links, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/soft-editorial-source-behavior.md` — scaling/presenter/print behavior and known gaps (deck-stage and font dependencies, closer restraint, matrix semantics, drop-cap variance, card-fill assumption, loose card-padding scale). Open with `muse.read` when preserving presenter behavior, exporting/printing, or diagnosing a limitation.
