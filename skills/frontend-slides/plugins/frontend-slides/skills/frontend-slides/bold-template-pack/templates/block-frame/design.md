---
version: alpha
name: BlockFrame
description: "Maximalist neobrutalist presentation system: 4px solid black borders, 8px hard offset shadows, five saturated pastels (pink, blue, green, yellow, cream) plus black, white, and off-white, Inter 800-900 tight uppercase display, Space Grotesk label chrome, tilted decorations puncturing the grid. Zine layout, 1990s-revival sticker books, toy packaging — bold, joyful, slightly chaotic, never timid."
colors:
  black: "#000000"
  white: "#FFFFFF"
  offwhite: "#FFFDF5"
  pink: "#FE90E8"
  blue: "#C0F7FE"
  green: "#99E885"
  yellow: "#F7CB46"
  cream: "#FFDC8B"
borders:
  primary: "4px solid {colors.black}"
  thin: "3px solid {colors.black}"
shadows:
  default: "8px 8px 0px {colors.black}"
  small: "4px 4px 0px {colors.black}"
  hover: "6px 6px 0px {colors.black}"
  close-yellow: "12px 12px 0px {colors.yellow}"
  close-white: "6px 6px 0px {colors.white}"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

BlockFrame is a **maximalist neobrutalist presentation system** built on five structural laws: every primary region has a 4px black border, every primary elevated element has an 8px hard offset shadow (secondary chrome steps down to 3px/4px), every corner is square, every accent color is a saturated pastel, and every layout is allowed to be a little bit crooked. Its joy comes from the deliberate collision of these laws — bordered cards meet bordered cards, shadows stack against shadows, tilted decorations puncture the grid intentionally. Pastels are paired loudly (pink + blue + green + yellow + cream cycle through every region), never timidly.

**Density: comfortably dense.** The system reads as authoritative when packed and timid when sparse. A typical surface holds a label-pill eyebrow, a large headline, a multi-card grid (3–6 cards), and at least one decorative element (tilted rectangle, star burst, stripe block, corner bracket, deco dots). Empty space within a region reads as broken — fill every card, complete every grid. The visual chatter of many bordered objects in one frame is the point.

## Colors

- **Black `#000000`** — structural: borders, primary text, and shadows by default (inverted close-surface exceptions below). Pure black, no warm bias; the contrast anchor and the default close-surface ground.
- **White `#FFFFFF`** — default card fill, label-pill and nav-button background. Pure white, no warmth.
- **Off-white `#FFFDF5`** — warm canvas; default slide background when no pastel ground is in play, subtly warmer than white so white cards on it still feel layered.
- **Pink `#FE90E8`** — high-key candy magenta, most saturated pastel. Full-surface ground, label-pill/icon-square/star-burst fill, chart series.
- **Blue `#C0F7FE`** — pale cyan-ice; the "intro"/"stats" ground, pill/icon fill, chart series.
- **Green `#99E885`** — bright spring green; ground, pill/icon fill, stripe-block diagonal, chart series.
- **Yellow `#F7CB46`** — the CTA color, brightest pastel: default button fill, close-frame shadow, list-number squares, feature-deco notch, pill fill.
- **Cream `#FFDC8B`** — warm yellow-cream, softer than yellow, more saturated than off-white; "team"/"cover" ground, pill fill, tertiary chart accent.

Pastels are full-bleed surface fills, not subtle accents. Cycle slide grounds for rhythm — a typical deck runs offwhite cover → blue intro → offwhite content → green chart → pink quote → yellow split → offwhite timeline → blue stats → cream team → black close; staying on one ground for many slides flattens the system. The five pastels are interchangeable in role and carry no fixed semantics (green isn't "success"; red doesn't exist). Pair by juxtaposition: pink + blue + green is the common trio, cream + yellow the warm pair, blue + pink the cool-warm contrast. Never introduce a sixth pastel (no purple, orange, or red).

Defaults: background offwhite for content-heavy surfaces, pastel cycle for stronger grounds; headline and body black on light/pastel, white headline and white-or-cream body on the black close (body always solid, never blurred or colored); borders black except the 4px white inverted cases in the border ladder below; card fill white, pastel only when cards in a row need distinct color identity (e.g. timeline steps); button yellow; label-pill white base with pastel variants signaling section type; stat-card deco dot cycling pink/blue/green/yellow; chart series pink → blue → green, yellow/cream for extra series.

## Typography

Two faces only — don't introduce a third. Both are widely available open sans-serifs; the treatment gives them the neobrutalist register.

- **Inter** (400–900) — display, body, stats. Weight 900 hero/close titles and quotes, 800 primary headlines, 700 medium headlines and card titles, 500 body. Display is always uppercase with negative letter-spacing; body always sentence case, default tracking. That contrast is the typographic rhythm.
- **Space Grotesk** (400–700) — label/chrome face, a quasi-monospace "system" voice (not technically monospace; its geometric character plus wide tracking reads as code). Weight 600 labels, 500 mono meta, 700 counter.

Scale ranges (source proportions; translate to the stage; exact tokens in the detail file): heading-xl 48–96px/900, heading-lg 32–64px/800, heading-md 24–40px/700, close-title 40–80px/900, quote-text 28–52px/900, stat-number 36–64px/900, card-title 22px/700, step-num 48px/900, body 16–20px/500, body-card 15px/500, list-body 16px/500; Space Grotesk label 13px/600, mono-tag 14px/600, mono-meta 15px/500, subtitle-mono 18px/500, counter 14px/700, legend-item 13px/600.

Defaults when unsure: heading-lg for the slide's primary text moment; heading-xl for cover/hero; heading-md only for region/chart titles (the only Inter heading not uppercase by default, though uppercase is permitted). Display weight 800 or 900 — 700 only for heading-md/card titles. Sentence-case display at 800+ does not exist. Body weight 500 (400 reads too light, 700 oversized), sentence case, line-height 1.6 (list-body 1.5). Display tracking −0.01em (heading-md) to −0.03em (heading-xl); Space Grotesk label/chrome tracking 0.05–0.10em.

Signature treatments, non-optional:

- Every Inter display element (heading-xl, heading-lg, quote-text, close-title) is **uppercase with negative tracking**. Sentence-case or default-tracked heavy Inter is a different aesthetic.
- Every card-title is uppercase Inter 700.
- Every label-pill carries 3px border + 4px shadow + uppercase Space Grotesk 13px/600 at 0.08em tracking. Without all three it is not a label-pill, just stray text; never render it as plain text, and never omit it — every region starts with the eyebrow.
- Every Space Grotesk label/chrome/counter is uppercase at 0.05–0.1em tracking, except body-adjacent metadata (mono-meta, inline mono).
- Every stat numeral is Inter 900, line-height 1 — a display moment, not data chrome.
- Step numbers in timeline-step cards are 48px/900 at **opacity 0.6**; full opacity overwhelms the step title.

Voice contrast is bold uppercase display ↔ sentence body ↔ wide-tracked label. Italic and underline are never used; emphasis is weight contrast and the uppercase/sentence-case switch only. Let display dominate the canvas at poster scale, leaning to the upper bound of each size range.

## Layout, Depth, and Shapes

Slide padding 60px; slides with bottom-anchored grids (timeline, team, chart with stat column) add `padding-bottom: 110px` to clear the fixed counter/nav chrome. Default flow is a centered column; two-column splits (intro, split image+text) switch to row. Card padding 60px (hero/quote frames), 36px feature, 28px intro, 22px team/small cells; gaps 48px major sections, 32px feature cards, 24px intro/stat cards, 16px intra-card/list items. Exact tokens in the detail file.

Persistent chrome on every slide, outside `.slides-container` and the slide composition, overlapping the bottom edge: slide counter bottom-left (3px border, white fill, 4px shadow, Space Grotesk 14px/700 uppercase, NN / NN) and nav controls bottom-right (two 48px square buttons, 3px border, white fill, 4px shadow).

The primary layout pattern is **cards on grounds on grounds**: a colored ground, a white card on it (4px border + 8px shadow), smaller cards or icon-squares inside that. Each nesting level carries its own border weight — 4px outer, 3px inner chrome — which produces the dense, packed feel.

Depth is hard offset shadow only: **8px** on primary cards (hero-frame, feature-card, quote-frame, chart-frame), **4px** on secondary chrome (intro/stat/team cards, timeline-steps, label-pill, button, nav, counter), always solid black, zero blur, bottom-right. Border and shadow are coupled — 4px border ↔ 8px shadow, 3px ↔ 4px — non-negotiable. Border-only (no shadow) is for secondary cells inside multi-card grids where stacked shadows would compound into noise; a bordered card still reads as an object, the shadow makes it lifted. On the dark close-surface only, shadows invert: 12px yellow on the close-frame (the system's loudest depth statement, its only pastel-colored shadow) and 6px white on the close button. Hover lifts buttons/nav −2/−2 while the shadow grows to 6px (a peel-up); active presses 2/2, shadow 2px. A blurred shadow such as `0 4px 12px rgba(0,0,0,0.1)` does not exist here.

Border ladder is fixed at 2/3/4px — no 1px, no 5px+. 4px black on primary cards (hero, feature, quote, chart); 3px black on secondary chrome and compact cards (label-pill, button, intro/stat/team cards, timeline-step, icon-square, list-number, avatar, corner-bracket, nav, counter, stripe-block, star-burst); 2px black only on 16×16 legend swatches and stat-deco dots; 4px white only on the inverted close-frame, visual-box, and its `::after` offset frame on the dark split-visual surface. No colored borders otherwise. Stat/team/timeline cards use the `card-small` spec (3px + 4px shadow), not 4px.

Corners are **square (0px radius) everywhere** — cards, pills, buttons, icon-squares, list-numbers, avatars, badges. The single round shape is the 12px circular stat-deco dot. Rounded corners immediately read as a different aesthetic.

**Tilt is the playful structural signature.** Stat cards alternate −2deg/+2deg, tilt-cards rotate ±2deg or ±8deg, decorative rectangles, stars, and badges tilt up to ±12deg, the yellow hero button tab −3deg. Never align every card perfectly. Tilted elements break grid alignment intentionally and create perceived dimensionality without perspective; a perfectly aligned deck reads too uniform.

## Components and Decoration

Full specs (sizes, clip-path, gradients) are in the detail file. The vocabulary:

- **Card-elevated / card-flat / card-small** — 4px+8px-shadow primary card (white, or offwhite/colored on darker surfaces); 4px border-only secondary grid cell; 3px+4px-shadow compact card for intro/stat/team/timeline.
- **Label-pill** — the universal section eyebrow: 3px border, 4px shadow, white or pastel fill, Space Grotesk uppercase. Every region begins label-pill → headline → content.
- **Button-primary** — yellow fill, black text, 3px border, 4px shadow, Inter 700/16px, padding 14×32px.
- **Corner-bracket** — 24×24px L-brackets (tl + br, tr + bl available) inside a card's corners: frame-within-frame.
- **Icon-square** — 64×64px pink/blue/green square, 3px border, single uppercase letter at Inter 700/28px; feature-card icons.
- **Feature-deco notch** — 48×48px yellow square protruding from a feature card's top edge (absolute, top −12px, right 24px), breaking the border line like a staple-on.
- **Stat-deco dot** — 12×12px circle, 2px border, pastel fill cycling pink/blue/green/yellow, pinned top-right of a stat card; the only round shape.
- **Avatar-square** — 72×72px pastel square (default pink, fills cycle), 3px border, two uppercase initials at Inter 900/28px; team grids.
- **List-number** — 36×36px yellow square, 3px border, Space Grotesk 700/14px numeral; numbered-list bullets.
- **Star-burst** — 10-point star via CSS clip-path with a 3px border, pastel (default pink) fill; pinned to corners of close-frames and feature cards.
- **Stripe-block** — black + pastel diagonal stripes (4px on, 8px off, 45deg) in a 3px border; poster-class attention block.
- **Dot-grid** — 1.2px radial-gradient dots at 24×24px spacing, 30–40% opacity, faint overlay on light surfaces and in slide/card corners.
- **Step-connector** — 28×4px black bar on the right edge of a timeline-step, mid-height, linking adjacent steps.

Decorative disruption is composition, not background: place tilted rectangles, stars, badges, and dot grids absolutely so they puncture borders and the grid. Every surface gets at least one; a surface with none reads too clean. If a surface feels too noisy, drop a decoration — never a border or shadow; those are structural, decorations are tunable.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Use 思源黑体 Noto Sans SC as the single family (900 display/stat, 700 card title, 600 labels, 400–500 body; its Latin glyphs cover mixed sentences — one font per sentence, no mid-sentence fallback to Inter/Space Grotesk), loaded via Google Fonts CDN. Adjustments: line-height +15–25% (body 1.75–1.85, display 1.15–1.25); letter-spacing 0 everywhere; no `uppercase`; full-width punctuation; no trailing 。 on display headlines; a space between CJK and adjacent Latin/digits (盘古之白). The identity is 80% structural, 20% typographic, so borders, shadows, pastel rotation, and tilted decoration carry it once uppercase disappears; render label-pills at Noto Sans SC 600, 0 tracking, 11–12px, keeping the pastel fill rotation.

## Iteration Checklist

1. New elevated card: 4px or 3px black border + matched 8px or 4px offset shadow; border-only only for secondary cells inside multi-card grids.
2. New region: label-pill eyebrow (white or pastel fill) → headline → content.
3. New headline: heading-lg by default, heading-xl at cover/hero scale, uppercase Inter 800+ with negative tracking (heading-md 700 only for region/chart titles).
4. New fill: one of the five pastels; never a sixth.
5. New CTA: button-primary pattern (yellow, 3px border, 4px shadow).
6. New chart: series pink → blue → green (yellow/cream extra), legend swatches 2px border.
7. New stat: Inter 900 numeral, line-height 1, Space Grotesk uppercase label below, stat-deco dot in a pastel.
8. New slide: cycle the ground color and add at least one decorative disruption.
9. Closing surface: black ground, white text, 4px white close-frame border, 12px yellow shadow — the only pastel-colored shadow.
10. Too noisy: drop a decoration, not a border or shadow.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/block-frame-tokens.md` — exact frontmatter tokens (all typography clamps, spacing, canvas, and component specs including star clip-path and stripe/dot gradients), and token-use notes. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/block-frame-cjk.md` — full CJK pairing table, mixed-content strategy, font-loading links, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/block-frame-source-behavior.md` — original viewport-fluid responsive behavior and breakpoints (superseded by the fixed-stage policy), presenter keys/swipe, print behavior, interactive states, and known gaps (Google Fonts `@import`, hardcoded SVG chart, nth-child tilt, clip-path support, chrome overlap, contrast, dot-grid scaling). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
