---
version: alpha
name: Capsule
description: "Playful editorial system built on pill-shaped containers, a sun-bleached cream canvas, and a candy palette. Bodoni Moda serif headlines pair with Space Grotesk body — a literary magazine that took a holiday at a 1970s ice-cream parlor. Every text container is a pill (border-radius 9999px; larger panels 2rem) outlined with a 2px ink stroke, casting a soft 4–12px offset shadow. Memphis-meets-editorial: confident typography, generous bordered shapes, decorative floating pills as atmospheric wallpaper."
colors:
  cream: "#F5F5F0"
  ink: "#1A1A1A"
  outline: "#1E1E1E"
  white: "#FFFFFF"
  coral: "#E85D4E"
  lime: "#C4D94E"
  lavender: "#C5B5E0"
  sky: "#8BB4F7"
  violet: "#A06CE8"
  yellow: "#F2D160"
  peach: "#F5B895"
  mint: "#A8E6CF"
  shadow: "rgba(26, 26, 26, 0.08)"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Capsule's defining premise is the **pill**: every text container, icon, bar, and diagram node is a pill. Small containers use `border-radius: 9999px`; larger cards and frames soften to `2rem`. A 2px ink outline wraps every shape, so containers feel inflated, friendly, and graphically distinct — Memphis design and late-70s ice-cream-parlor signage without abandoning editorial discipline. There are no sharp-cornered text containers and no unoutlined rounded containers (a rounded element either carries the outline or sits inside an already-outlined parent).

**Density: medium-high atmospheric.** Slides feel populated. One or two substantive content blocks (a pill-card grid, stat grid, diagram) pair with 5–8 decorative floating pills around the edges as typographic confetti. Empty corners or unrelieved cream on a declarative slide read as broken; dense data layouts are the exception (0 decorative pills).

Depth is a **soft hard-offset shadow**: solid, always bottom-right, never blurred, in `rgba(26, 26, 26, 0.08)` at 4/6/8/12px. At 8% opacity it reads as "lifted," not brutalist "stamped." Most apparent depth comes from the 2px outline against the cream; shadows are reserved for content-bearing containers, never decorative pills or glows, which stay flat.

Persistent chrome: a full-height nav-dot column at the right edge, a mono slide counter at bottom-right, and a keyboard hint at bottom-left.

## Colors

Canvas and ink:

- **Cream `#F5F5F0`** — default slide surface; warm sun-bleached off-white ("magazine paper," not screen white). Also the bar-track interior and any neutral region wanting paper warmth.
- **Ink `#1A1A1A`** — headlines and body text. Aliases: `bg` = cream, `fg` = ink, `outline` = outline.
- **Outline `#1E1E1E`** — functionally ink, reserved for the universal 2px stroke on every pill, card, icon, and frame. Colored borders do not exist.
- **White `#FFFFFF`** — default fill for pill-cards, stat-pills, diagram nodes, and any pill needing highest contrast on cream; always with the 2px outline.

Eight named candy accents, interchangeable, with **no semantic mapping** (none means warning or success); choose by warm/cool balance and adjacency, and don't add another accent — the palette is closed:

- **Coral `#E85D4E`** — warm orange-red, the most "voice-y"; default accent-line color, first card-icon fill in a sequence, most frequent stat-number color.
- **Lime `#C4D94E`** — chartreuse; pairs with coral; default orbit-center fill; frequent stat color; quote-highlight fill.
- **Lavender `#C5B5E0`** — soft lilac; calming header-tag fill, frequent quote-highlight.
- **Sky `#8BB4F7`** — cornflower; the default third accent beside coral and lime; quote-highlight fill.
- **Violet `#A06CE8`** — deeper purple, for when lavender is already in play and a second purple pop is needed.
- **Yellow `#F2D160`** — marigold; default title-pill and closing-pill fill, anything reading "important / featured."
- **Peach `#F5B895`** — pale apricot, the softest; floating decorative pills and circular spots. Used sparingly in the source.
- **Mint `#A8E6CF`** — pale aqua; visual-frame gradients and lower-emphasis decorative pills. Used sparingly in the source.

Shadow is `rgba(26, 26, 26, 0.08)` — the only shadow color; never substitute. Defaults: cream surface, white cards, coral accent line, yellow title/closing pills, lime orbit center. Headlines are always ink, never candy — color lives on stat numerals and pill fills (the orbit numeral stays ink inside its colored circle). Body text is ink at opacity 0.6–0.7. Decorative pills are full saturation, loud on purpose.

Accent order when reaching for a sequence: **coral → lime → sky → violet → yellow → lavender → peach → mint**. With three accents together, pair warm (coral/yellow/peach) + cool (sky/lavender/violet/mint) + neutral-bright (lime); never place two same-family accents adjacent (two purples, two greens, two warms).

## Typography

A fixed two-face conversation, both from Google Fonts at variable weights; no third face, no substitute companion:

- **Bodoni Moda** (serif, 400–900, opsz axis) — every display, headline, stat numeral, card title, and quote. Its didone thin–thick contrast is the editorial-glamour register; display and headline weights are always 700+ (800 for the largest) to keep stroke presence; quote-display is the 600 exception. Sentence case (title case for proper nouns), never uppercase, always ink, negative letter-spacing −0.01em to −0.03em.
- **Space Grotesk** (sans, 300–700) — every body paragraph, label, pill text, and subtitle. Small text (subtitle, label, pill-text, chip) is always uppercase with ≥0.08em tracking; never sentence case there. Body weight 400.

Scale (source proportions; translate to the stage; exact tokens in the detail file): display clamp(3rem, 8vw, 7rem)/800/0.9; closing-display clamp(2.5rem, 6vw, 5rem)/800/0.95; headline clamp(2rem, 4vw, 3.5rem)/700/1.05; section-headline clamp(1.8rem, 3.5vw, 3rem)/700/1.05; quote-display clamp(1.6rem, 3.5vw, 3rem)/600/1.35; card-headline 1.5rem/700/1.1; stat-number clamp(2rem, 3.5vw, 3rem)/800/1; orbit-numeral 2.5rem/700. Body clamp(0.95rem, 1.2vw, 1.15rem)/1.6; body-sm 0.9rem/1.55; subtitle clamp(0.8rem, 1.5vw, 1.1rem) uppercase 0.15em; pill-text-md 0.85rem/600 uppercase 0.12em; pill-text-sm 0.7rem/600 uppercase 0.1em; label 0.75rem/500 uppercase 0.1em; mini-label 0.65rem/500 uppercase 0.08em.

Defaults when unsure: section-headline for a slide's primary text moment (headline for split/two-column layouts), display for cover/opening, body for paragraphs, label for inline chips, stat-number for hero stats. Card-headline is block-level within a card, not the slide headline.

Line-height tightens at scale (display 0.9, headline 1.05, body 1.6) — that contrast is the editorial breathing rhythm. Italic appears only via `<em>` inside Bodoni headlines and quote bodies. Underline is not used. **Pill-encapsulation is the emphasis mechanism**: wrapping a phrase in a candy-filled `quote-highlight` pill (Space Grotesk uppercase on lime/sky/another candy, 2px outline) replaces bold-italic.

## Layout, Atmosphere, and Shapes

Default slide padding `3rem 4rem`; gaps 4rem (two-column gutter) / 3rem / 2rem / 1.5rem / 0.75rem (mini-pill inline); card padding `2.5rem 2rem`; pill padding large `1.5rem 3.5rem` (title/closing), medium `1rem 2.5rem`, small `0.4rem 1.2rem` (header tags), xs `0.35rem 1rem` (mini chips). Exact tokens in the detail file.

Every slide layers two baseline atmospheric treatments on the cream — not optional decoration:

1. **Radial glows** — one to three `radial-gradient(ellipse at X% Y%, rgba(accent, 0.06–0.15), transparent)` washes anchored to corners or center.
2. **Grain overlay** — fractal-noise SVG fixed at `inset: 0`, opacity 0.04, `mix-blend-mode: multiply`, z-index 9999, pointer-events none. Always present, always identical.

**Decorative pill wallpaper:** small pills (60–160px wide × 35–90px tall, some circular) tilted −20° to +25°, placed absolutely on the background, each with a single uppercase Space Grotesk word (0.55–0.85rem) on a candy fill. No informational role, no shadow. 5–8 per cover/closing/quote/declarative slide; 0 on dense data layouts. Pick neutral atmosphere words ("VISION", "FUTURE", "NEXT"), not content-specific text.

Radius ladder: 9999px for all small pills (title/closing/decorative/header-tag/mini-chip/bar track and fill/accent line/orbit pill/quote highlight/diagram node); 2rem for pillar-cards, stat-pills, chart container, visual frame; 1.5rem for the visual frame's inner dashed frame; 50% for circles (card-icon 60px, step-node 56px, orbit-center 160px, nav dots 10px); 0 only for grain, the slide itself, and gradient regions inside a visual frame.

Border weights: 2px solid outline everywhere; 2px dashed outline only on the visual frame's inner frame ("image placeholder"); 4px solid ink only on the timeline line joining step nodes.

Shadow ladder: 4px step nodes and small pills; 6px orbit pills, stat-pills, diagram nodes; 8px pillar-cards and chart container; 12px visual frame (most lifted).

## Components

Full specs in the detail file. The vocabulary:

- **Pill** — universal container: 9999px radius, 2px outline, Space Grotesk 500 (title/small pill text 600), 0.02em tracking, nowrap; any accent or white fill.
- **Pillar-card** — 2rem white card, 8px shadow, `2.5rem 2rem` padding; circular card-icon on top, Bodoni card-headline, Space Grotesk body. In 3- and 4-card grids.
- **Card-icon** — 60px circle, accent fill, Bodoni 700 1.5rem, holding a 1–3 character Roman numeral or letter.
- **Stat-pill** — 2rem white card, 6px shadow, `2rem 1.5rem` padding; colored Bodoni stat number, small uppercase label, tiny 40×4 accent bar at the bottom. In 3- or 4-column grids.
- **Bar-track / bar-fill** — 36px pill track, cream interior, 2px outline, overflow hidden; fill is a candy child pill with 2px outline right edge (that end-cap is what keeps bars pill-like — don't remove it) and the value label printed at the right edge inside the fill.
- **Header tag pill** — small candy pill (typically lavender, ≈0.7rem text), pill-pad-sm, centered above a section headline.
- **Title pill / closing pill** — yellow, pill-pad-lg, uppercase Space Grotesk, above the largest display headline on cover and closing slides.
- **Accent line** — 60×4 coral pill rule under a headline; 80×4 on closing slides.
- **Orbit composition** — 160px lime circle with a Bodoni ordinal, ringed by 4–6 tilted candy satellite pills at 8–45% offsets with 6px shadows.
- **Step-node** — 56px white circle, Bodoni 700 1.3rem, 4px shadow, accent fill class for the step color; timeline/sequence marker.
- **Diagram-node + connector** — pill node, white or candy, `1rem 2rem` padding, 6px shadow; joined inline by a 50×4 ink bar with a triangular arrowhead. Arrows are always ink.
- **Visual-frame** — 2rem frame, 12px shadow, tri-stop linear gradient (default lavender → sky → mint), dot-grid overlay at 0.15 opacity, inner dashed border. Hero visual moments.
- **Quote-highlight** — inline candy pill (lime, sky, lavender, or another accent) around one phrase inside a Bodoni quote.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 站酷小薇体 ZCOOL XiaoWei (Google Fonts) for display/headline, 悠哉字体 Yozai (cn-fontsource CDN) for body/pill text, via Strategy A — CJK face after the Latin face in one `font-family` stack per role, so Latin glyphs stay Bodoni/Space Grotesk and Hanzi fall through automatically. Adjustments: body line-height ~1.7; letter-spacing 0 on Hanzi runs; no `uppercase` on Hanzi pills/labels; full-width Chinese punctuation, never half-width inside a Chinese sentence; no terminal 。 on headlines; a space between Hanzi and adjacent Latin/digits (2026 年, AI 产品); one CJK family per sentence. Decorative pills take one- or two-character words (愿景, 未来, 下一步). Known gap: ZCOOL XiaoWei is single-weight with a smaller glyph set — rare/technical Hanzi may fall back to system font; for Traditional Chinese swap Yozai for LXGW WenKai TC.

## Iteration Checklist

1. New text container: pill geometry — 9999px small, 2rem card. No sharp corners.
2. New pill/card/icon/frame: 2px solid outline stroke. No unstroked shapes, no colored borders.
3. New headline: Bodoni Moda 700+, ink, sentence case, negative tracking. Never colored, never Space Grotesk, never uppercase.
4. New body/label/pill text: Space Grotesk; small text uppercase + ≥0.08em tracking.
5. New card: `8px 8px 0 rgba(26,26,26,0.08)` (4px small nodes, 6px stat/diagram/orbit, 12px visual frame). Never blurred, never recolored, never on decorative pills.
6. Accent choice: from the closed palette in coral → lime → sky → violet → yellow → lavender → peach → mint order, warm + cool adjacency, no same-family neighbors, no new color.
7. New declarative slide (cover, closing, quote, statement): 5–8 tilted decorative pills plus radial glows; no bare corners. New data slide: one or two radial glows, no decorative pills.
8. Every slide: cream canvas, radial glow(s), grain overlay at 4% multiply.
9. Inline emphasis in a Bodoni quote: quote-highlight pill — no bold, italic only via `<em>`.
10. New component must inherit pill geometry + 2px outline + 4–12px offset shadow; if it breaks any of the three, redesign it before adding.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/capsule-tokens.md` — exact frontmatter tokens (all typography clamps/weights/tracking, spacing, canvas, and the 14 component specs), type-scale table, and padding/gap table. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/capsule-cjk.md` — full CJK pairing table, Strategy A mixed-content stack, font-loading links and CSS variables, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/capsule-source-behavior.md` — original viewport-fluid canvas and slide transitions, responsive breakpoints (superseded by the fixed-stage policy), presenter keys/swipe/chrome, print/export behavior, and known gaps (unused Bodoni axes, inline bar widths, hand-tuned decorative pills, hardcoded gradient, grain as inline SVG, sparingly used peach/mint). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
