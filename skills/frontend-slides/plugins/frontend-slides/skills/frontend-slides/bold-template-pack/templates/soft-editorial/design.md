---
version: alpha
name: Soft Editorial
description: "Warm magazine-spread system in the register of a small print quarterly or literary research notebook: Cormorant Garamond headlines with mixed roman and italic, Work Sans supporting body, cream paper with five pastel candy accents as card fills, generous rounded cards floating on translucent white. Editorial calm with riso-print color, not a corporate deck."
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

# Soft Editorial

A warm magazine spread: one serif doing nearly all the talking on a constant cream paper field, rounded cards in two registers — translucent white for default content, saturated pastel candy for accent moments. It should read as a small-press literary quarterly or design-research notebook, never as a corporate deck.

Exact typography, spacing, and component tokens are in the detail files below — open them before writing CSS. This document holds the rules those tokens serve.

## Frontend Slides Fixed-Stage Policy

When used by the `frontend-slides` skill, generate a **fixed 1920×1080 stage** that scales uniformly to the viewport, preserving 16:9 on every screen including phones. It may letterbox or pillarbox; it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. Viewport-fluid values (`100vw`, `100vh`, `vw`, `vh`, `clamp()`) in source material are design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, position elements absolutely in stage pixels, and verify rendered screenshots for text overflow and panel overlap.

## Colors

Cream plus a closed set of five pastels. A sixth pastel breaks the system.

- **paper `#F2EEDF`** — warm aged cream, the background of every standard slide. Physical paper, not screen white. **paper-2 `#ECE6D2`** is a slightly cooler cream for adjacent-surface separation, used sparingly; many decks never reach for it.
- **ink `#2A241B`** — warm near-black, primary text on every surface including all pastel cards; never pure black, never inverted to white on a pastel. **ink-soft `#5C5345`** — secondary text: captions, leads, descriptions, page markers, sign-offs, footers.
- **pink `#E1A4C2`** dusty rose, the most-used accent (cover swatches, step cards, full-bleed closer, "no" pills); **lemon `#D6DD63`** chartreuse, the brightest (hero numeral cards, action bars, "yes" pills); **blush `#E8C9B6`** soft peach, the most neutral pastel (step cards, "partial" pills, quote mark); **sage `#B7C7A8`** muted green for cool variety; **lilac `#C9BEDC`** soft violet-grey, the fifth slot in five-up grids.
- **card-fill `rgba(255,255,255,0.55)`** — translucent white, the default card fill; the cream bleeding through is what makes the card feel lifted. **rule-soft `rgba(42,36,27,0.18)`** for dashed internal hairlines; **rule-medium `rgba(42,36,27,0.35)`** for heavier dividers.

Pastels are card fills only, never the slide background — the sole exception is a full-bleed pink closer slide, used sparingly or the cream-as-default identity dissolves. The pastels carry no fixed semantic meaning; cycle three or four of them on one slide for variety. The one convention, inside matrix layouts only, is lemon = yes/positive, blush = partial, pink = no/negative; new decks may follow or ignore it. When one accent is needed: pink for the warmest moment, lemon for the brightest, blush for neutral warmth, sage for cool variety, lilac for the fifth slot.

## Typography

Two families in separated roles, no third face and no mono. **Cormorant Garamond** (fallback Garamond, serif) carries personality: every headline at every scale, every numeral, quote, kicker, marker, page numeral, footer, and drop cap. **Work Sans** carries substance: body paragraphs, eyebrows, card sub-labels, attributions, and the small swatch-label. Work Sans never carries a headline and never renders italic.

The typographic signal is **mixed weight inside one headline**: Cormorant at weight 500, with an `<em>` phrase dropping to italic weight 400 — a softening, not bold emphasis. Italic is generous, not reserved: kickers, markers, page numerals, footers, step numerals, sign-offs, and opener paragraphs are all italic serif, never roman. Sentence case throughout; the 11px uppercase Work Sans swatch-label (0.06em tracking) is the only uppercase element.

Scale ladder (exact tokens in the detail file; do not invent sizes):

- Display: **section-headline 96px** is the workhorse and the default when unsure; panel-headline 124px when a headline fills one panel of a two-up; title 188px to display 232px for cover/chapter; closer 168px on a full-bleed colored slide; page-headline and quote-text 88px; card-headline 72px.
- Numerals: numeral-lg 200px for a featured stat, numeral-hero 320px only when one stat dominates (a span-two stat card); step numerals 92px italic, smaller item numerals 64px italic — always lowercase Roman (i., ii., iii.), never arabic or uppercase.
- Subheads and ornament: opener and subhead-lg 56px italic; subhead-md 44px; subhead-sm 38px; kicker 38px italic weight 400; marker 32px italic weight 400; card-sub 32px Work Sans 500 (the only sans subhead); quote-mark 220px italic in blush above a centered pull-quote.
- Body and chrome: body 26px Work Sans, body-md and attribution 24px inside cards; eyebrow 28px Work Sans; page-marker and footer 26px italic serif in ink-soft; drop-cap 132px.

Line-height runs tight at display scale (0.9–0.98) and opens to 1.4–1.55 on body (tokens use 1.5); letter-spacing is −0.01 to −0.02em on the largest sizes and near zero on body. Do not bold inside body — emphasis is italic serif, or rarely a Work Sans strong at weight 500.

**Drop cap:** long-form opener paragraphs open with a floated first letter, Cormorant Garamond 132px weight 500, line-height 0.85, padding `8px 14px 0 0`. It is the system's most distinctive editorial moment; any other spec reads as a different system.

## Layout and Chrome

- Padding: 80px outer inset, 60px top, 50px bottom. Card padding is a loose scale, not strict tokens: compact `28px 30px`, medium `48px 52px`, spacious `64px 48px`. Gaps: 28px between cards, 36px between major panels and stacked text.
- **Density: medium-high inside cards, generous between them.** Cards may hold matrices, dense step grids, long quotes; the canvas keeps air around them. A slide is broken if cards are crammed with no breathing field, or so sparse the paper reads as empty rather than as margin. To go denser, add card content — never shrink the field or the gaps.
- Chrome sits at fixed absolute positions on every standard slide; do not drift it. **Eyebrow** top-left (60px top, 80px left), Work Sans 28px in ink, plain — not italic, not uppercase, the only sans chrome element. **Pagedot** top-right (60px top, 80px right), italic serif 26px in ink-soft. **Footer** bottom 50px, 80px from each side, italic serif 26px in ink-soft, date left and publication name right. Page numerals and footers are never sans, uppercase, or bold.
- The cover swaps the pagedot for a row of three circular 56px pastel swatch discs at top-right (3–5 in the component spec) — the identity mark of the palette; preserve it. Full-bleed accent slides keep the chrome positions with dark ink on the colored field.

## Depth, Shapes, Components

**No drop shadows, no second elevation tier, no cards on cards.** Depth is translucency on the cream field, pastel color contrast, and rounded form; hierarchy comes from size and color, not z-stacking. There are no square corners: cards are 22–36px radius (soft cards 24–36px, color cards 22–36px; 36px large insight/closer, 32px method steps, 28px item/process/chart, 24px default panels and action bars, 22px system tiles), pills fully rounded at 999px, and even the smallest decorative chip is 14px (18px timeline bar, 16px swatch tile, 6px legend bar, 50% cover dots).

Standard cards have no solid border. Internal hairlines are 1px dashed in rule-soft (table cells, matrix dividers, source lines); major dividers are 1.5px solid in rule-medium (head-row underlines, column rules); 1px low-opacity ink appears on chart plot edges and "note" pills.

- **Soft card** — translucent white, the default container for stats, columns, panels, content blocks. **Color card** — saturated pastel for stats, steps, insights, featured items; text stays ink/ink-soft.
- **Status pill** — 999px radius, padding `4px 14px`, weight 500, mixed serif/sans contents; pastel-filled for yes/partial/no, translucent white with a 1px ink border for notes. Pills are sub-headline emphasis, not chrome.
- **Action bar** — full-width lemon card, 24px radius, padding `24px 36px`, tag separator plus serif headline, near the top of a slide for CTAs and callouts.
- **Swatch tile** — aspect 1/1.2, 16px radius paint chip for palette displays. **Legend bar** — 28×12px, 6px radius, in the chart's accent color. **Source line** — dashed top rule with italic serif attribution or sign-off beneath content.

## CJK Content

For Chinese decks use Strategy C (literary): keep Cormorant Garamond for Latin glyphs and let CJK fall through to 霞鹜文楷 LXGW WenKai for headlines and ornament, 思源宋体 Noto Serif SC for body (body switches sans→serif in CJK; Noto Sans SC only for very dense data or eyebrows). LXGW WenKai has no italic and one weight, so emphasis shifts to ink-soft or a faint underline — never synthesize italic — and the drop cap is dropped entirely for Chinese openers. Full pairing table, font stacks, loading link, baseline-mismatch fixes, and universal CJK adjustments (looser line-height, zero letter-spacing, full-width punctuation, Pangu spacing) are in the CJK detail file; open it before any Chinese/CJK deck.

## Known Gaps

- Depends on the external `deck-stage.js` for scaling and navigation; without it slides render at intrinsic 1920×1080 with no viewport scaling. Presenter and print behavior are in the source-behavior detail file.
- Cormorant Garamond and Work Sans load from Google Fonts; on failure the serif falls back to Garamond/serif and the sans to Helvetica/sans-serif, and the editorial character degrades significantly without Cormorant.
- The translucent card fill assumes the paper field beneath it; on another background it reads differently. The drop cap depends on `:first-letter` rendering, whose metrics vary slightly across browsers and are tuned for Cormorant.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/soft-editorial-tokens.md` — exact frontmatter tokens (colors, aliases, all typography, spacing, canvas, components), the type-scale use table, padding/gap and border-radius tables, and decorative element specs. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/soft-editorial-cjk.md` — Chinese pairing, mixed-script strategy and font stacks, loading link, baseline-mismatch mitigations, universal CJK adjustments, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck in this template.
- `~/workspace/custom-skills/frontend-slides/soft-editorial-source-behavior.md` — scaling, presenter, and print behavior of the source template, plus the full known-gaps list. Open with `muse.read` when preserving presenter behavior, exporting/printing, or diagnosing a limitation.
