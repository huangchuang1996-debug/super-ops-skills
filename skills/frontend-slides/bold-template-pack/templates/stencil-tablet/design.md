# Stencil & Tablet

A West Coast skate-poster meets municipal stencil signage system: poster-loud, type-led, industrial / vintage workshop sign / music festival lineup. Stardos Stencil carries every headline and numeral with its ink-break gaps; Barlow Condensed runs all uppercase metadata and chrome at extra-heavy weights; Inter handles body. Bone and black are energized by a saturated retro-print accent set, soft rounded "tablet" cards (22–26px radius) tile across slides in colored blocks, type runs huge and uppercase with numerals at 160–540px, and color blocks act as the layout.

Exact token values (every typography token, spacing, radii, component specs) are in the tokens detail file; open it before writing CSS. This document holds the rules those values serve.

## Frontend Slides Fixed-Stage Policy

Generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport, preserving a 16:9 slide canvas on every screen including phones; it may letterbox or pillarbox, but must not reflow slide content for mobile. This policy outranks any source-template responsive behavior: if a source value is viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat it as a design proportion to translate into 1920×1080 stage coordinates, not a live responsive rule. Use `deck-stage.js` or an equivalent inline stage scaler — render each slide at 1920×1080, scale the whole stage with one transform — and verify rendered screenshots for text overflow and panel overlap.

## Overview

The emotional split: Stardos = scale and signage; Barlow = metadata and labels; Inter = body; Bowlby = the quote-mark glyph only.

The visual logic is **color blocks as layout**. The bone-cream field is the default page; on it sit rounded tablet cards in saturated retro-print colors that read as printed ink, slightly muted but unmistakably saturated — not pastels. The cards divide the canvas geometrically, identifiable from across the room. A black field with bone type appears on agenda-style and bold-statement slides.

Scale is the primary expressive tool, color the secondary, body text only supporting cast: cover titles 220px, tablet numerals 220–240px, section dividers 540px (more than half the canvas in single-character height), statement headlines 120px, stat numerals from 160px. Depth is flat with rounded chrome — no drop shadows, no gradients; inside cards, dividers are 1.5–2px solid warm-ink hairlines, heavier than a whisper-dashed editorial rule because the system carries more visual weight.

**Density: high and confident.** A typical slide covers most of its canvas in color blocks; the bone field shows mostly as 22–28px gaps between cards and the 64px outer padding. A mostly-empty bone slide is broken in this system — except the section divider, where a single 540px numeral on a dark field is the design and the empty space is intentional. Don't shrink the bone between and around cards to fit more content; if content doesn't fit, reduce content.

## Colors

- **Bone** `#E2DCC9` — default page field; warm cream with a slight green-grey undertone, reads as canvas or slightly aged poster.
- **Black** `#000000` — dark field for agenda-style, section-divider, stats-headline, and quote-panel slides; type inverts to bone.
- **Ink** `#0A0A0A` — near-black text on light surfaces, softer than pure black so it reads as ink.
- **Paper** `#F4EFE0` — lighter cream for cards that sit "lighter" against bone: matrix tables, chart frames, timeline bars.
- **Sienna** `#A06A3C` — warm brown-orange, earthiest accent; process steps, principle cards.
- **Magenta** `#C73B7A` — saturated retro pink-red, loudest warm accent; covers, quotes, statements, matrix "no" pills.
- **Orange** `#EE7A2E` — bright orange, most-used accent and the default for single-color section moments; section dividers, principle cards, cover marks, stat cards.
- **Teal** `#2D7E73` — deep blue-green, cool counterpart to orange and default cool accent; process cards, matrix "yes" pills, chart accents.
- **Blue** `#3F73B7` — mid-tone process blue; fifth-step process cards, cool variety.
- **Mustard** `#D8A93B` — saturated yellow-orange; action bars, stat cards, matrix "partial" pills.
- **Olive** `#6F7A2E` — muted yellow-green, least-used; variety in seven-up palettes or sixth-position cards.

The palette is closed: seven accents plus bone/black/paper, no eighth accent. Text on fills: ink on sienna, magenta, orange, mustard, olive, paper, and bone; bone on teal, blue, and black. Light text on dark fills is always bone, never white — white clashes with the bone/paper register.

**Matrix pill convention** (fixed, earns its weight by repetition): teal fill with bone text = yes; mustard with ink = partial; magenta with bone = no; paper with ink text and a 1.5px ink border = note. Outside the matrix, accents are interchangeable and decorative, not semantic — a process card can be magenta or teal without conveying yes/no.

## Typography

Four families, fixed ladder — crossing the rails breaks the register:

- **Stardos Stencil** (700; a 400 italic for quote text) — every headline, numeral, and featured moment, from 24px matrix-head to the 540px section numeral. The ink-break gaps are the identity.
- **Bowlby One** — only the 320px quote-mark inside quote panels; fatter and more solid than Stardos, reserved for that one glyph.
- **Barlow Condensed** (600–900) — every uppercase chrome, metadata label, pill, legend, footer, and supporting label; the condensed width packs tight uppercase rows at 18–32px.
- **Inter** (400–600) — body paragraphs and card copy at 18–24px, the "quiet" sentence-case voice where Barlow would be too loud.

Key sizes (full scale in the tokens detail file): numeral-mega 540px, quote-mark 320px, numeral-card-xl 240px, numeral-tablet and cover-hero 220px, numeral-stat 160px, section-headline 120px, chart-headline 110px, page-headline 92px, numeral-process 64px, quote-text 60px, date-mark 36px, card-headline 34px, topbar 32px, meta-headline 32px, who-name 30px, card-h3 30px, super 28px, attribution and matrix-row 26px, meta / section-eyebrow / matrix-head / body-lg 24px, footer / process-sub / legend / body 22px, timeline-marker and body-sm 20px, pill / chart-axis / body-xs 18px.

Defaults: page-headline 92px on standard slides (110px only where the headline anchors a chart frame; 120px on section dividers), cover-hero 220px, tablet numeral 220px (240px when the numeral dominates), stat numeral 160px, body 22px in cards and 24px standalone, chrome 22–32px by tier, headline color ink on light fills and bone on dark.

Non-optional treatments:

- Every headline is uppercase Stardos at weight 700; sentence-case stencil does not exist, and Stardos never sets body (under 22px it is illegible).
- Every chrome, metadata, pill, and legend element is uppercase Barlow Condensed with at least 0.04em letter-spacing (most 0.06–0.14em); Barlow without tracking reads as broken, and sentence-case chrome never happens.
- Numerals are always Stardos 700 with negative letter-spacing (typically −0.02em), even at 24px.
- The 540px section-divider numeral always renders in a saturated accent (typically orange or magenta) on a black field; on a light field it breaks the register.
- Tablet cards always carry a numeral above their headline — without one it is a generic card, not a tablet.
- Stat numerals take a Barlow Condensed superscript suffix (%, ×, K, M) at 40px / weight 800, vertical-align top.
- Inter body is always sentence case and never leads as headline or chrome; bold inside body is not used (strong stays 400) — emphasis switches to Barlow uppercase.
- Quote panels always use Bowlby One for the quote-mark, never Stardos.

Line-height runs tight at display scale (0.8–0.92 on numerals and headlines) and opens to 1.4–1.45 on body. Stencil headline tracking is slightly negative (−0.005 to −0.02em) at large sizes; chrome tracking is generous positive (0.04–0.14em).

## Layout

Fixed 1920×1080 canvas via `<deck-stage>`, absolute positioning from slide edges. Outer inset 64px left/right, top chrome at top 48px, bottom chrome at bottom 36px, card internal padding 24–38px (tablet 38px 32px 32px; compact cards 24px 22px), gaps between cards 22–28px — never less than 22px, the bone between cards is structural.

Every standard slide carries chrome: top bar with section name left and one or two meta columns right (24px Barlow), footer with date or slide marker left and deck name right (22px Barlow, 0.75 opacity), all uppercase. Chrome positions are non-negotiable across standard slides. Cover, agenda, section-divider, quote-panel, and CTA slides omit standard chrome and carry their own top labels (the cover's super + lockup, the divider's eyebrow).

## Depth, Shapes, and Borders

Flat by design: no drop shadows, no box-shadows, no gradients. Depth comes from saturated color blocks against bone and 22–26px rounded corners that read "tablet" rather than "rectangle." Tablets are flat siblings, never stacked. The only z-index in the system is the organic-shape background on the dark agenda layout: SVG blobs sit behind each agenda item, number and label floating on top.

Radius ladder: 999px status pills; 26px tablet cards, principle cards, quote panel, CTA panels; 22px standard cards, action bars, process nodes, matrix table, chart frames, consult columns, stats cards; 18px decorative timeline elements (`radius-timeline` token); 14px cover mark and the timeline-bar component; square (0) only chart plot frames and legend bars. Minimum card radius is 22px — square card corners break the tablet register.

Borders: 2px solid ink on chart plot frames (left and bottom edges), consult column h3 underlines, and vertical tag/headline separators in action bars and consult headers; 1.5px solid `rgba(10,10,10,0.35)` matrix cell dividers; 1px dashed `rgba(10,10,10,0.18–0.35)` chart grid lines and source-attribution top rules.

## Components

Full specs in the tokens detail file. The vocabulary:

- **Tablet card** — the namesake: 26px-radius card in any accent or bone, 220px+ stencil numeral filling the upper half, stencil headline and Inter body at the bottom via `margin-top: auto`; text ink on warm/light fills, bone on cool/dark.
- **Color card** — generic 22px-radius accent card for principles, process nodes, stats, consult columns; stencil headline, optional body.
- **Section divider** — 540px accent numeral absolute top-left on black (the number is the layout), small Barlow eyebrow top-right, 120px stencil headline bottom-right. Don't compress it into a smaller frame; the scale is the divider.
- **Action bar** — full-width mustard 22px-radius bar near the top: uppercase Barlow tag, vertical ink rule, 34px stencil headline; for important section openers.
- **Status pill** — 999px pill, 6px 16px padding, uppercase Barlow 18px; matrix colors per the convention above.
- **Matrix table** — paper-fill rounded card, 1.5px-bordered cells (18px 22px padding), head row inverted black with bone stencil type, row labels stencil uppercase, status cells hold pills, last row drops its bottom border.
- **Process node** — 22px-radius card (24px 22px 22px), 64px stencil ordinal, 28px stencil h3 (the 30px card-h3 token is for tablet bottoms), small Inter body; nodes sit in a 5-up grid with arrow connectors, each step a different accent.
- **Timeline bar** — paper-fill bar across the bottom of process diagrams, 50px high, 14px radius, uppercase Barlow markers spread evenly.
- **Cover lockup** — bottom row: 56px rounded-square accent mark (14px radius, default orange), uppercase Barlow name + subtitle stack, 36px stencil date.
- **Quote panel** — magenta (or any saturated accent) 26px-radius panel filling most of the slide, 60px 80px padding, 320px Bowlby One quote-mark beside 60px stencil quote text.
- **Organic blob** — SVG amoeba shapes behind agenda items in a saturated accent; the blob is the background.
- **Legend bar** — flat 32×6px rectangle, no radius, beside an uppercase Barlow chart legend label.
- **Stat suffix** — Barlow 40px/800 superscript beside a 160px stencil numeral.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Strategy A: replace the Latin display face entirely for Chinese elements — Stardos has no CJK glyphs and no CDN Chinese stencil reproduces the ink-break. Pairing: 思源宋体 Noto Serif SC 900 for display, headlines, and numerals (the only weight holding parity with Stardos at 120–540px; Latin/Arabic digits stay in Stardos), Noto Sans SC 700–900 for chrome/pills, Noto Serif SC 400 for body. Adjustments: letter-spacing 0, no uppercase transform, body line-height 1.75–1.85 and display 1.15–1.25, full-width punctuation, no terminal 。 on display headlines, pangu spacing between CJK and adjacent Latin/numerals, one font per sentence. Split mixed headlines (e.g. `STUDIO 工作室`) into separate Stardos and NSC 900 spans. Matrix pills keep their colors with Chinese labels 是 / 部分 / 否; the 540px divider works with 一二三 in NSC 900 (bump two-digit numerals to 600–620px); Chinese quote panels replace Bowlby with 「 or 『 in NSC 900 at 320px.

## Iteration Checklist

1. New headline: Stardos uppercase 700; new numeral: Stardos 700, negative tracking, huge (tablet 220px, stat 160px, divider 540px).
2. New card: 22–26px radius, saturated accent fill; new tablet: numeral above headline, always.
3. New chrome, label, pill, or legend: uppercase Barlow 600–900, tracking ≥0.04em; new body: Inter 18–24px sentence case.
4. Status pills follow teal/mustard/magenta/paper-bordered; don't invent statuses with new colors — reuse the palette.
5. Cool fills (teal, blue, black) flip text to bone; warm/mid fills stay ink; never white text, never an eighth accent, never shadows or gradients.
6. Section divider: 540px numeral + 120px headline + black field. Content that doesn't fit: reduce content, don't shrink gaps or padding.

## Known Gaps (summary)

Depends on external `deck-stage.js` for scaling/navigation (without it, slides render at intrinsic 1920×1080) and Google Fonts for all four families (fallbacks lose the stencil/condensed personality). Stardos is effectively single-weight — the 400 quote-text token renders nearly identically to 700. Bowlby One is dead weight if no quote panel is used. Agenda blobs are hand-tuned inline SVG, not parametric; chart plot SVG coordinates are hardcoded, so data updates mean recomputing points manually. Accent colors carry no enforced semantic role outside the matrix. Negative display tracking can make glyphs touch at very small viewport scaling, which uniform stage scaling avoids in practice. Full text in the source-behavior detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/stencil-tablet-tokens.md` — exact frontmatter tokens (all colors, typography tokens with line-height/letter-spacing, spacing, canvas, component specs), the full type-scale table, and the padding/gap table. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/stencil-tablet-cjk.md` — full CJK pairing table, Strategy A mixed-content rules and CSS stacks, font-loading link, universal CJK adjustments, aesthetic notes, pill/divider/quote translations, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/stencil-tablet-source-behavior.md` — source responsive/scaling behavior (already fixed-stage, no media queries), presenter behavior, print behavior, and the full known-gaps list. Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
