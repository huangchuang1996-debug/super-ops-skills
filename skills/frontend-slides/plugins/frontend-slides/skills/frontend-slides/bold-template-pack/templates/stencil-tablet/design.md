---
version: alpha
name: Stencil & Tablet
description: "A West Coast skate-poster meets municipal stencil signage system. Stardos Stencil carries every headline, numeral, and chunky display moment with its characteristic ink-break gaps; Barlow Condensed runs all metadata and uppercase chrome at extra-heavy weights; Inter handles body. The palette is bone (#E2DCC9) and black, energized by a saturated retro-print accent set — sienna, magenta, orange, teal, blue, mustard, olive. Soft rounded \"tablet\" cards (22–26px radius) tile across slides in colored blocks. Type runs huge and uppercase, numerals dominate at 160–540px, and color blocks act as the layout. The mood is industrial poster, vintage workshop sign, and music festival lineup all at once."
colors:
  bone: "#E2DCC9"
  black: "#000000"
  ink: "#0A0A0A"
  paper: "#F4EFE0"
  sienna: "#A06A3C"
  magenta: "#C73B7A"
  orange: "#EE7A2E"
  teal: "#2D7E73"
  blue: "#3F73B7"
  mustard: "#D8A93B"
  olive: "#6F7A2E"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If a later section or the source describes viewport-fluid CSS (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Stencil & Tablet is a **poster-loud, type-led** system: industrial poster, vintage workshop sign, and music-festival lineup at once. One display face — Stardos Stencil, its ink-break gaps in every glyph — handles every headline, numeral, and featured moment. Barlow Condensed (extra-heavy, uppercase, generously tracked) runs all metadata, chrome, pills, and legends. Inter handles the small body copy that captions the loud type above it. Bowlby One appears for exactly one glyph, the quote mark.

The visual logic is **color blocks as layout**. On the bone field sit rounded "tablet" cards in saturated retro-print colors — printed ink, slightly muted but unmistakably saturated, never pastels. Cards divide the canvas; a slide's structure reads from across the room because the blocks tile geometrically. A black field with bone type inverts agenda-style, section-divider, stats-headline, and quote-panel slides.

Type runs **huge and uppercase**, and scale is the primary expressive tool, color the secondary, body text only supporting cast: cover titles 220px, tablet numerals 220–240px, section-divider numerals 540px (more than half the canvas in one character), statement headlines 120px, stat numerals from 160px.

Depth is **flat with rounded chrome**: no drop shadows, no gradients. Saturated fills and 22–26px radii are the entire depth system; tablets are flat siblings, never stacked. The only z-index is the organic SVG blob behind each agenda item. Inside cards, dividers are 1.5–2px solid warm-ink hairlines.

**Density: high and confident.** A typical slide covers most of its canvas in color blocks; the bone field shows mostly as 22–28px gaps between cards and the 64px outer padding. A mostly-empty bone slide is broken in this system. The exception is the section divider, where a single 540px numeral against a dark field is the design and the empty space is intentional.

## Colors

Closed palette — seven accents plus bone, black, ink, paper. Don't introduce an eighth accent.

- **Bone `#E2DCC9`** — default page field; warm cream with a slight green-grey undertone, like canvas, kraft, or aged poster. Also the only light text color on dark fills.
- **Black `#000000`** — dark field for agenda, section-divider, stats-headline, and quote-panel slides; type inverts to bone.
- **Ink `#0A0A0A`** — near-black text on light surfaces, softer than pure black so it reads as ink.
- **Paper `#F4EFE0`** — lighter cream for cards sitting lighter against bone: matrix tables, chart frames, timeline bars.
- **Sienna `#A06A3C`** — warm brown-orange, earthiest accent; process steps, principle cards.
- **Magenta `#C73B7A`** — saturated retro pink-red, loudest warm accent; covers, quotes, statements, matrix "no" pills.
- **Orange `#EE7A2E`** — bright orange, most-used accent and default for single-color and warm moments; section dividers, principle cards, cover marks, stat cards.
- **Teal `#2D7E73`** — deep blue-green, cool counterpart to orange and default cool accent; process cards, matrix "yes" pills, chart accents.
- **Blue `#3F73B7`** — mid-tone process blue; fifth-step process cards, cool variety.
- **Mustard `#D8A93B`** — saturated yellow-orange; action bars (its fixed role), stat cards, matrix "partial" pills.
- **Olive `#6F7A2E`** — muted yellow-green, least-used; variety in seven-up palettes, sixth-position cards.

Text-on-fill rule: ink on sienna, magenta, orange, mustard, olive, paper, and bone; bone on teal, blue, and black. Text never inverts to pure white — bone keeps the system tied to its bone/paper register.

Matrix status pills follow a fixed convention, earned by repetition: teal fill with bone text = yes; mustard with ink = partial; magenta with bone = no; paper with ink text and a 1.5px ink border = note. Outside the matrix, color is decorative, not semantic — a process card can be magenta or teal without conveying yes/no, and loose conventions (orange primary, teal secondary) are not enforced.

## Typography

Four faces, non-overlapping roles. Crossing them — Stardos for body, Inter uppercase for chrome — breaks the register.

- **Stardos Stencil** (700; effectively single-weight, so the 400 quote-text token renders nearly identically) — every headline, numeral, and featured moment, 24px matrix-head to 540px section numeral. Always uppercase; sentence-case stencil does not exist here. Never body text: under 22px it is illegible.
- **Bowlby One** — only the 320px quote-mark glyph inside quote panels; fatter and more solid than Stardos, reserved for that element. If no quote panel is used, drop it from the font load.
- **Barlow Condensed** (600–900 in use) — every chrome label, metadata, pill, legend, and footer, 18–32px, always uppercase with letter-spacing at least 0.04em (most 0.06–0.14em); without tracking it reads as broken.
- **Inter** (400–600) — body paragraphs and card body, 18–24px, always sentence case; the quiet voice against the loud type. Never headlines or chrome, and no bold within body — emphasis switches to Barlow Condensed uppercase instead.

Scale anchors (exact tokens in the detail file): numeral-mega 540px; quote-mark 320px; numeral-card-xl 240px; numeral-tablet and cover-hero 220px; numeral-stat 160px; section-headline 120px; chart-headline 110px; page-headline 92px; numeral-process 64px; quote-text 60px; date-mark 36px; card-headline 34px; meta-headline and topbar 32px; card-h3 and who-name 30px; super 28px; attribution and matrix-row 26px; matrix-head, meta, section-eyebrow, and body-lg 24px; footer, process-sub, legend, and body 22px; timeline-marker and body-sm 20px; pill, chart-axis, and body-xs 18px.

Defaults when unsure: page-headline 92px for a standard slide (110px only when the headline anchors a chart frame), 120px on section dividers, cover-hero 220px; tablet numeral 220px, 240px when the numeral dominates, 540px for dividers; stat numeral 160px; body 22px in cards, 24px standalone; chrome 22–32px by tier; headline ink on light fills, bone on dark.

Signature treatments, non-optional for their element types:

- Numerals are always Stardos Stencil 700 with negative letter-spacing (typically −0.02em), at every size.
- The 540px section-divider numeral always renders in a saturated accent (typically orange or magenta) on a black or near-black field; on a light field it breaks the register. Don't compress dividers into smaller frames — the scale is the divider.
- Tablet cards always carry a numeral above their headline; without one it is a generic card, not a tablet.
- Stat numerals take a Barlow Condensed superscript suffix (40px, weight 800, vertical-align top) for units such as %, ×, K, M.
- Quote panels always use Bowlby One for the quote mark, never Stardos.

Line-height runs tight at display scale (0.8–0.92 on numerals and headlines) and opens to 1.4–1.45 on body. Stencil headlines track slightly negative (−0.005 to −0.02em) at large sizes; chrome tracks positive (0.04–0.14em).

## Layout, Depth, and Shapes

Fixed 1920×1080 canvas, absolute positioning from slide edges. Standard insets: left/right 64px, top chrome at 48px, bottom chrome at 36px. Card padding 24–38px (compact to spacious); gaps between cards 22–28px, never less — the bone showing between and around cards is structural, so if content doesn't fit, reduce content rather than shrink the field.

Every standard slide carries chrome: top bar with section name left and one or two 24px Barlow meta columns right; footer with date or slide marker left and deck name right, 22px at 0.75 opacity. Cover, agenda, section-divider, quote-panel, and CTA slides omit standard chrome and carry their own labels (cover super and lockup, divider eyebrow, and so on). Chrome positions are non-negotiable across standard slides.

Border radius: 999px status pills; 26px tablet, principle, quote, and CTA panels; 22px standard cards, action bars, process nodes, matrix table, chart frames, consult columns, and stats cards; 18px decorative timeline bar; 14px cover mark and timeline tablet. Square corners only on chart plot frames, legend bars, and the organic SVG. Minimum card radius is 22px — square cards break the tablet register.

Border weights, all solid except chart gridlines: 2px ink for chart plot left/bottom edges, consult-column h3 underlines, and vertical tag/headline separators in action bars and consult headers; 1.5px `rgba(10,10,10,0.35)` for matrix cells; 1px dashed `rgba(10,10,10,0.18–0.35)` for chart gridlines and source-attribution top rules.

## Components

Full specs in the detail file. The vocabulary:

- **Tablet card** — the namesake: 26px radius, padding 38px 32px 32px, any accent or bone fill, holding a 220px+ stencil numeral in the upper half above a stencil headline and Inter body pushed to the bottom (`margin-top: auto`).
- **Color card** — generic 22px-radius accent or paper card for principles, process nodes, stats, and consult columns: stencil headline, optional body and accent elements.
- **Section-divider numeral** — 540px accent numeral absolute top-left on black, small Barlow eyebrow top-right, 120px stencil headline bottom-right. The numeral is the layout.
- **Action bar** — full-width mustard 22px-radius bar near the slide top: uppercase Barlow tag, vertical ink rule, 34px stencil headline. For important section-opening callouts.
- **Status pill** — 999px radius, padding 6px 16px, uppercase Barlow; matrix colors per the convention above.
- **Matrix table** — paper-fill rounded card of 1.5px-bordered cells (padding 18px 22px); head row inverts to black with bone stencil type, row labels stencil uppercase, status cells hold pills, last row drops its bottom border.
- **Process node** — 22px-radius card, padding 24px 22px 22px, 64px stencil ordinal, stencil h3, small Inter body; each step a different accent, in a 5-up grid with arrow connectors.
- **Timeline bar** — paper fill, 14px radius, 50px high, padding 0 28px, across the bottom of process diagrams with uppercase Barlow markers spread evenly.
- **Cover lockup** — bottom row: 56px rounded-square accent mark (14px radius, default orange), uppercase Barlow name with small subtitle, stencil date.
- **Quote panel** — magenta or saturated-accent 26px panel filling most of the slide, padding 60px 80px, 320px Bowlby One quote mark beside 60px stencil quote text.
- **Organic blob** — SVG amoeba in an accent color behind each dark-agenda item; number and label float on top. The system's only layered element.
- **Legend bar** — flat 32×6px rectangle, no radius, beside an uppercase Barlow chart-legend label.
- **Stat suffix** — 40px Barlow Condensed 800 superscript beside a 160px stencil numeral.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 思源宋体 Noto Serif SC 900 for display and Chinese numerals, 思源黑体 Noto Sans SC 700–900 for chrome and pills, Noto Serif SC 400 for body; Arabic digits inside Chinese decks stay in Stardos for the stencil break. Strategy A: replace the Latin display face entirely with Noto Serif SC 900 for any element rendering Chinese — there is no CDN Chinese stencil face — and split mixed-script headlines into separate Stardos and NSC spans. Noto Serif SC 900 is critical; 700 or below reads thin beside Stencil Latin. Adjustments: line-height body 1.75–1.85, display 1.15–1.25; letter-spacing 0; no uppercase transform; full-width punctuation `，。：；！？`; no terminal `。` on display headlines; pangu spacing between CJK and adjacent Latin/numerals (`使用 Claude`, `2024 年`); one font per sentence. Matrix pills become NSC 700 labels `是` / `部分` / `否`, slightly wider, same 999px radius. Chinese section numerals `一二三` work at 540px NSC 900 on black; two-digit numerals may need 600–620px. Quote panels replace Bowlby with `「` or `『` in NSC 900 at 320px. Accept that Chinese chrome feels wider than Latin — Barlow Condensed has no condensed CJK equivalent.

## Iteration Checklist

1. New headline: Stardos Stencil uppercase 700 at the matching scale; never lowercase, never Inter.
2. New card: 22–26px radius, saturated accent fill, tiled across the bone field with 22–28px gaps.
3. New tablet: stencil numeral above headline above Inter body, or it is not a tablet.
4. New chrome, label, pill, or legend: uppercase Barlow Condensed 600–900, tracking at least 0.04em, sentence case never.
5. New body paragraph: Inter 18–24px sentence case, emphasis by switching face, not bold.
6. New matrix status: reuse teal/mustard/magenta/paper-bordered; don't invent statuses or colors.
7. New numeral: Stardos 700, negative tracking, huge — tablet 220px, stat 160px, divider 540px on dark only.
8. Text color: ink on warm/mid fills, bone (never white) on teal, blue, and black.
9. Too empty or too monotone: add or recolor color blocks; never shadows, gradients, square corners, or an eighth accent.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/stencil-tablet-tokens.md` — exact frontmatter tokens (all colors, 33 typography tokens with line-height/tracking, spacing, canvas, and component specs), the type-scale table, and the padding/gap table. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/stencil-tablet-cjk.md` — full CJK pairing table, mixed-content Strategy A, font-loading links, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/stencil-tablet-source-behavior.md` — source fixed-stage behavior (already 1920×1080 `deck-stage`, no media queries), presenter navigation (`data-label`, `data-om-validate`), print behavior, and known gaps (deck-stage and Google Fonts dependency, single-weight Stardos, Bowlby dead weight, hand-tuned organic blobs, hardcoded chart SVG, non-semantic palette outside the matrix, negative-tracking glyph contact at tiny scale). Open with `muse.read` when preserving presenter behavior, exporting to print/PDF, or diagnosing a limitation.
