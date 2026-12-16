---
version: alpha
name: Sakura Chroma
description: "A cassette-package editorial system on warm cream paper with a six-color primary palette and warm-brown ink. Display type runs in Big Shoulders Display (condensed industrial display sans at weight 900); body in Albert Sans; tabular and tag content in JetBrains Mono; occasional Japanese accents in Noto Sans JP. The aesthetic borrows from 1970s consumer cassette packaging, Japanese print catalogues, and lo-fi product zines: petal-cluster blob clusters, diagonal multi-color ribbon bands, 32-point starburst seals, red rectangular stamps, and tracked uppercase micro-labels. The effect is hand-curated industrial editorial — warm but disciplined, playful but tightly typeset, with the cassette as its visual metaphor."

colors:
  paper: "#F1E6CB"
  paper-dk: "#E5D6B0"
  ink: "#3A2516"
  red: "#E5392A"
  pink: "#E54489"
  orange: "#F09131"
  green: "#3D9F47"
  blue: "#3F8BC4"
  yellow: "#F0BC2A"

color-aliases:
  line: ink
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail files listed at the end; open the tokens file before writing CSS.

## Overview

Sakura Chroma is a **cassette-package editorial system**: every slide is a printed product page from a small Japanese audio-products catalogue, pulled from the back-page spread of a 1970s consumer-audio brochure — warm, hand-curated, industrially typeset. The metaphor is total: petal-cluster blob marks, diagonal multi-color ribbon bands, 32-point starburst seals, red rectangular stamps, mono-font spec rows, color-coded chips, equalizer-style bar charts.

**Density: medium-high.** The catalogue register depends on visual richness — product-card grids (4 cards, each name + description + spec rows), ledger tables with 7+ rows, dashboards combining hero stats + equalizer charts, covers stacking brand lockup + petals + ribbons + hero numeral + spec checklist + footer. A lone centered headline is a deliberate manifesto moment; every other slide should feel like a packed catalogue page where every region does concurrent work (topbar title + meta-label, primary visual + secondary panels, a chip/stamp/seal as punctuation).

Depth is **printed, not soft**: hard offset shadows (`8px 8px 0` ink, zero blur, quote callouts only), paper-grain texture, and color-block layering (ribbons behind numerals, petals behind lockups, topstrip tabs on cards, stamps over ribbons). No blurred `box-shadow`, no `drop-shadow` filters, no rgba shadow tints anywhere.

A **paper-grain halftone-dot texture sits over every slide at 16% opacity — required**: `radial-gradient(circle at 1px 1px, rgba(58,37,22,0.55) 1px, transparent 1.6px)` at `background-size: 4px 4px`, z-index 1. Removing it makes the deck read as a flat web template instead of ink on paper.

## Colors

- **Paper** `#F1E6CB` — warm cream canvas, default surface for every slide; darker and warmer than typical off-white. **Paper dark** `#E5D6B0` — tonal sibling for layered/half-region surfaces sitting beneath another paper region.
- **Ink** `#3A2516` — deep warm-brown structural color: all text, borders, dividers, hard-shadow color, seal fills, topbar rules. Never pure black. `line` aliases ink.
- **Red** `#E5392A` — primary emphasis: inline `em` in display headlines, red stamps, first card topstrip, hero numerals.
- **Pink** `#E54489` — cover lockup-bar background, ribbon, second card topstrip, chip.
- **Orange** `#F09131` — petal, ribbon, third card topstrip, chip.
- **Yellow** `#F0BC2A` — petal, ribbon; categorical accent only.
- **Green** `#3D9F47` — petal, ribbon, chip, equalizer bars.
- **Blue** `#3F8BC4` — petal, ribbon, fourth card topstrip, chip, second hero statistic paired with red, and `em` color on quote spreads where red is already overloaded.

Defaults: background paper; headline, body, mono, and every structural border ink (colored borders do not exist); hero numeral red (pair blue for a second stat); stamp red with paper text; seal ink with paper text; text on any primary-color or ink surface is paper cream — the only inversion. Mono key labels may use `opacity: 0.7` for hierarchy. Chip palette order: red → pink → orange → blue → green.

The six primaries have **no fixed semantic meaning** (red is not "danger," green is not "success") — a categorical set, pick by composition — except red's attention register, reserved for `em` and the most-emphasized hero numerals. The palette is locked: no seventh color (no purple, cyan, etc.).

## Typography

Four Google Fonts, each a distinct voice; a slide using Big Shoulders + Albert Sans + JetBrains Mono together reads catalogue-correct, one face alone reads flat:

- **Big Shoulders Display** (display) — condensed industrial sans, **weight 900 with negative letter-spacing (-0.012em to -0.025em)** for every display moment: headlines, statements, hero numerals, brand lockups, card names (seal text -0.01em, stamp text +0.02em). Weight 700 is reserved for ledger row titles (`ttl-row`), the only sub-display moment. Never for body paragraphs; never substitute another display face.
- **Albert Sans** (body; weights 400/500/600/700) — clean humanist sans: body 400, emphasis body 600–700, tracked-caps micro-labels 700. Never for display moments.
- **JetBrains Mono** (data; weights 400/500) — spec rows, ledger dates, page numbers, chips, equalizer ticks, meta tags: anything that should read as "data," not "editorial." A spec row in Albert Sans reads as a sentence. Never substitute another mono.
- **Noto Sans JP** (accent; weights 500/700, token 500) — occasional Japanese characters (限定版 "limited edition") in cover footers and brand marks.

**No italic, no underline.** Emphasis is inline `<em>` color shift inside display headlines (red default, blue on quote spreads — never italic style), Albert weight 400 → 700, or switching face. Every micro-label is **uppercase with significant tracking** (0.16em standard, 0.18–0.2em eyebrows, 0.32em loosest manifesto kicker); untracked lowercase reads as a body fragment. Line-height: tight on display (0.84–0.94), generous on body (1.4–1.5), tight on micro/mono (1.0–1.3); inverting these breaks the rhythm.

Size ladder (ranges; exact clamps in the tokens detail file — do not invent new sizes): hero display 120–280, title 80–180, statement 70–168, lockup and large quote 56–130, section 52–100, quote 48–110, brand 32–56, card name 28–48, hero numeral 110–240, medium numeral 70–150, ledger row title 22–30 (700), stamp text 20–28, seal text 22–38, body-emphasis 15–20 (600), body 14–17, body-md 14–15, micro-spec 14–20 (700, 0.04em), micro/micro-lg/micro-xl 12–14 (700), mono-md 14–16, mono-tag 12–14, mono 11–12, Japanese accent inherits size.

Defaults: section/topbar headline = disp-section in ink; single centered statement = disp-statement in ink with optional `em` shift (choose disp-section when the slide has a topbar/body grid, disp-statement when dedicated to one statement); paragraph = body; eyebrow/micro-label = micro in ink; hero statistic = num-hero in red; tabular date/value = mono-md; page number = mono.

## Layout and Chrome

Most content slides use a **frame inset**: 36–72px from top/left/right edges, 72–110px at bottom to clear the page number. Inside, a **topbar** — disp-section title left (optional red `em`), tracked-caps meta-label right, aligned-end, separated from the body by a 1.5px ink rule — opens the slide. Cover, manifesto, and quote spreads break the frame, layering petals, ribbons, hero numerals, and lockups freely. Other spacing: topbar gap 12–22px, card grid gap 16–26px, two-column gap 28–56px, card padding 14–20px × 16–24px (exact tokens in the detail file).

Persistent chrome: **page number bottom-right on every content slide**, JetBrains Mono 11–13px, `NN / TT` format, inset 20–36px / 24–44px — non-optional, part of each slide's composition, not a global overlay. **Nav hint** fixed bottom-left, JetBrains Mono 10–12px reading `← / → · space` at 0.36 opacity, one global element.

Shapes: border-radius **0 everywhere** (cards, stamps, chips, topbars, rows) except petals (50%, perfect circles, never ellipses) and the 32-point starburst seal (polygon clip-path, the only complex primitive). Borders always ink: **1.5px solid** standard (cards, topbar rules, ledger header, qbody-box, cover rules); **2px solid** spec-checklist checkboxes; **1px solid** equalizer ticks/labels separator; **1px solid rgba(58,37,22,0.22)** hairline ledger dividers and off-state equalizer segment borders; **1px dashed** separating a card's description from its mono spec rows.

## Components

Exact specs are in the tokens detail file.

- **Petal cluster** — signature mark: bounded container of 4–5 overlapping perfect circles in mixed primary colors (never all one color), absolutely positioned by percentage. Brand anchor in slide corners, ornament on quote spreads. A single **petal** is the atomic circle.
- **Ribbon band** — 5 stacked solid bars (pink, orange, yellow, green, blue; band height 40–96px), each ribbon 16–18% tall, 160% wide, rotated -22° or +22°, anchored to one edge and bleeding off the opposite, reading as parallel rays. Atmospheric layering for cover, closing, and stripe spreads only — not a routine slide element.
- **Rosette seal** — 32-point starburst clip-path (never simplify to 8/16 points), ink fill, paper text, 60–110px square, carrying a 1–4 character glyph (year "26", "VOL 26", abbreviation) in Big Shoulders 900. Authority mark for covers/colophons; overuse degrades it.
- **Red stamp** — red rectangle, paper Big Shoulders 900 uppercase text tracked +0.02em, padding ~8–14px × 12–22px, optional -3° rotation. Status badges (COMPLETE, AS SEEN ON, LIMITED), product callouts.
- **Product card** — catalogue grid unit: 1.5px ink border, paper background, colored **topstrip** (18–32px full-width band, red/pink/orange/blue variant, reads as a Pantone tab), then card name (Big Shoulders 900) → description (Albert 400) → extras → dashed rule → mono spec rows.
- **Spec checklist** — column of checkbox + tracked-caps label rows (COLOR, LO-FI, STEREO, LP). Checkbox: 14–20px square, 2px ink border; checked fills ink with a cream `×` in Big Shoulders 900 (not a checkmark). Also used in the cover footer.
- **Ledger row** — 5-column grid `96px 1.4fr 0.9fr 0.6fr 64px`: date (mono) | title (Big Shoulders 700) | edition (Albert) | chip | nr indicator (square boxes); padding-y 10–18px; header 1.5px ink border-bottom, body rows 1px hairline.
- **Chip** — mono uppercase tag, 4px 10px padding, 11–12px, 0.06em tracking, paper text on a primary-color background (red/pink/orange/blue/green).
- **Equalizer bar chart** — 8 columns × 6 equal tiles; `column-reverse` stacking puts "on" segments (one primary color per column) at the bottom like a VU meter; "off" segments are translucent ink tint (`rgba(58,37,22,0.10)` fill, `0.22` border).
- **Qbody-box** — quote callout: paper, 1.5px ink border, hard `8px 8px 0` ink shadow, padding 20–40px × 28–48px; sits on diagonal ribbons as paper-on-ribbons. The only shadowed element.
- **Brand lockup** — Big Shoulders 900 wordmark over Albert Sans 600 sub-mark, positioned absolutely near the cover petals.

## CJK Content

For Chinese decks: **站酷小薇体 ZCOOL XiaoWei** (single weight) for all Big Shoulders display roles, **霞鹜文楷 LXGW WenKai** for Albert Sans body/micro roles and for CJK in mono roles; Noto Sans JP accents unchanged on Latin decks, swapped to LXGW WenKai on Chinese-primary decks so characters read as Chinese, not a Japanese loan. The pairing preserves "industrial display + warm body" in a hand-curated, slightly feminine register matching the petal motifs.

Adjustments: letter-spacing 0 on CJK (negative display tracking and tracked-caps both drop — bold weight and ink color carry the label signal; mixed labels keep tracking on Latin only); no uppercase; body line-height 1.75–1.85, display 1.15–1.25; full-width punctuation; no period on display headlines; pangu spacing (`使用 Claude`); one font per sentence. `em` color shifts, petals, ribbons, stamps, and seals work unchanged; the seal takes a single Chinese character (限, 新, 季) as a maker's mark. Spec rows stay mixed: Latin values mono (`44.1 KHZ`), Chinese descriptors LXGW WenKai inline. Known gap: ZCOOL XiaoWei has no 900 weight, so reserve CJK display for cover/quote elegance and keep hero numerals as Latin figures in Big Shoulders 900. Full pairing table, loading links, font stacks, and rationale are in the CJK detail file; open it before any Chinese deck.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/sakura-chroma-tokens.md` — exact frontmatter tokens verbatim (all 25 typography clamps with weight/line-height/tracking, spacing, canvas, 17 component specs), the full type-scale table, and the padding scale with uses. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/sakura-chroma-cjk.md` — full CJK pairing table, Strategy A rationale, font-loading links, font stacks, universal CJK adjustments, aesthetic notes, and the single-weight display gap. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/sakura-chroma-source-behavior.md` — original viewport-fluid canvas/scaling behavior (superseded by the fixed-stage policy), presenter keys/swipe, print behavior (no `@media print` rule), and known gaps (font loading/self-hosting, fixed 4px texture, hardcoded starburst polygon, ribbon coverage on tall viewports, equalizer `column-reverse` fragility, hero-stat sub-unit pattern, single-use Noto Sans JP, faint nav hint). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
