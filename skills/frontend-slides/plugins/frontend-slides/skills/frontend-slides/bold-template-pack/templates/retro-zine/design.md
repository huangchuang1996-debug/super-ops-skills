---
version: alpha
name: Retro Zine
description: "Risograph-zine editorial system on warm khaki paper with deep forest-green accent and ink-black structure. Bebas Neue condensed uppercase display, Space Grotesk body at weight 300–500, Caveat hand-script emphasis, SVG grain over every slide, rotated stamps, masking-tape collage, drop caps, and offset paper-on-paper blocks. Hand-printed editorial: warm but disciplined, confident but tactile."
colors:
  bg: "#C8B99A"
  bg-dark: "#B8A98A"
  green: "#008F4D"
  green-light: "#00A85D"
  black: "#1A1A1A"
  white: "#F4EFE6"
---

# Retro Zine

A risograph-zine editorial system borrowing from independent press, mid-century activist posters, and DIY zine culture: condensed industrial display type, hand-script emphasis, slightly rotated stamps, masking-tape collage marks, drop caps, and print grain tying every surface to printed paper. Warm but disciplined, confident but tactile.

Exact typography, spacing, and component tokens are in the detail files below — open them before writing CSS. This document holds the rules those tokens serve.

## Frontend Slides Fixed-Stage Policy

When used by the `frontend-slides` skill, generate a **fixed 1920×1080 stage** that scales uniformly to the viewport, preserving 16:9 on every screen including phones. It may letterbox or pillarbox; it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. Viewport-fluid values (`100vw`, `100vh`, `vw`, `vh`, `clamp()`) in source material are design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

## Colors

Earth + forest. **Green = emphasis** (what to notice), **black = structure** (what holds the page together); reversing them flips the voice. Do not introduce a third brand color — blue or red breaks the palette. The only exception is the categorical chip palette inside tabular ledgers (see Components), never general accents.

- **bg `#C8B99A`** — warm khaki paper canvas, the default surface for every slide. Saturated enough to read as paper-with-history, not a neutral.
- **bg-dark `#B8A98A`** — darker tonal sibling for layered surfaces: one half of a split-screen sitting behind the other, collage pieces reading as paper on khaki paper.
- **green `#008F4D`** — deep forest green, the accent: hero numerals, drop caps, ribbon bars, statement-slide backgrounds, progress bar, RSVP labels, offset slabs, divider stubs on closing. The same hex everywhere; it activates a section and stamps approval.
- **green-light `#00A85D`** — brighter sibling for hover states or a secondary green step-up; rarely used in static slides.
- **black `#1A1A1A`** — ink-black structure: all borders, body text, dividers, closing-slide backgrounds, inverted label fills. Softer than pure black so it sits as warm ink on warm paper. The `line` color alias points here.
- **white `#F4EFE6`** — soft cream, deliberately not pure white: card fills (paper inside paper), text on black/green surfaces, divider stubs on statements. Pure `#FFFFFF` reads digital and is banned.

Defaults: surface `bg`; body text black; every structural border black, no exceptions. Primary section headlines and hero titles are **green** — green-on-khaki is the system's loudest editorial signal, so reach for it when in doubt; black headlines are for body-paired headlines in two-column or split layouts. Emphasis surfaces (statement, hero callout) are green with cream text. On black, text is `bg` khaki (still "ink on paper" in inversion) with green accents lifting it, as on the closing slide. Eyebrows: green for Bebas labels, black for letter-spaced Space Grotesk labels. Drop caps are always green. Hand-script is black on khaki/cream, green on black. Inline highlights are black-on-khaki, never green (green inline reads as a typo).

## Typography

Three Google Fonts, no fourth face. Mix all three in one composition — single-face slides read monotonous; the three-face contrast (loud tracked Bebas → quiet small Space Grotesk → personal Caveat) is the typographic rhythm. No italic (Caveat is a script, not an italic), no underline; emphasis is a face switch or black→green color switch.

- **Bebas Neue** (display, weight 400 only — it ships single-weight and reads bold from dense vertical strokes): every headline, statement, statistic, numeral, ordinal, and eyebrow label. **Always uppercase** (lowercase glyphs exist but are never used; sentence-case Bebas is wrong) with **positive tracking 0.02–0.04em**, labels/eyebrows 0.2–0.25em. Substituting another display sans loses the zine voice entirely.
- **Space Grotesk** (body, weights 300–500, 600 for tracked-caps labels): paragraphs at small sizes. The zine register expects magazine column density — body 13–16px, lead/emphasized body 14–18px, **never above 18px**; modern 20px+ body reads overscaled.
- **Caveat** (hand-script, weights 400–700): author attributions, side notes, captions on display elements, RSVP form "writing." Substituting another script (Lobster, Pacifico) lands elsewhere.

Scale defaults (exact tokens in the detail file): cover/opening `display-cover` 48–140px and closing/oversized cover `display-hero` 56–160px, both in green; primary section headline `headline` 42–90px in green — when unsure between `headline` and `title` (24–42px) for the dominant moment, take `headline`, since `title` is region/collage-piece subtitling; hero numeral `number-hero` 80–160px in green; eyebrow `label-eyebrow` 14–18px green tracked 0.2em (secondary labels use `label-spaced`, Space Grotesk 600 tracked 0.25em); hand-script attribution 22–36px.

Line-height: tight on display (0.85–1.1), generous on body (1.6–1.7), loose on hand-script (1.3). Never invert.

Signature treatments, non-optional when the element type is used: editorial columns opening a feature-length body column may carry a **green Bebas drop cap** (floated left, line-height 0.8, text wraps) — the editorial fingerprint; every quote/statement pairs its Bebas uppercase quote with a **Caveat byline** below (without it the statement reads incomplete); inline highlights use the black-on-khaki marker swipe.

## Layout and Density

**Density: medium-high.** The zine voice expects editorial richness — collage, multi-column spreads, drop caps in body text, tabular ledgers with chips, ribbon-bar headers at angles. One dominant text moment supported by multiple subordinate components (stamps, eyebrows, divider stubs, hand-script attributions, drop caps). A lone centered headline reads underdesigned; reserve true sparseness for the manifesto/statement moment, one large quote on a solid green field.

Padding: slide 60px standard, `60px 80px` for editorial column spreads; card padding 48/32/24px by size; gaps 60/40/24px (exact tokens in the detail file).

**Border-as-divider:** a grid container carries a 3px black outer border and each cell a 1.5px black border, making hairline cell-to-cell dividers. Where regions abut at a slide edge (split-screen), the divider is 3px black with regions meeting it directly — no gap. Free compositions (collage, hero, manifesto) instead position pieces absolutely with rotation and overlap; borders sit on individual pieces, not the slide grid.

Persistent chrome outside the slide composition: a **4px green progress bar** flush along the bottom edge anchored bottom-left, growing as the deck advances; a **slide counter** at bottom-right (Bebas Neue 14px in a 2px-bordered cream chip with khaki ink); a **nav hint** at bottom-center (black-fill pill — the one rounded chrome exception — cream text, fading in on `body:hover` with a 0.4s opacity transition, desktop-only since hover never triggers on touch).

## Depth, Shapes, Borders

Depth is paper, not web shadow: **no blurred `box-shadow`, no `drop-shadow`, no rgba shadow tints** anywhere. The grammar is three things:

- **Paper-on-paper offset block** (signature): a card's `::before` pseudo-element sits 12px down-and-right behind it, filled green, z-indexed behind — a layered sheet showing at the bottom-right edges, like letterpress underprint. Used on hero RSVP cards and primary callouts. The card needs `position: relative` and a parent that does not clip overflow, or the slab is cut off.
- **Rotation:** stamps at -8° or +6°, collage pieces -5° to +5° — always intentional, reserved for physical artifacts (stamps, taped pieces, applied labels). Never tilt beyond ±8° (tape is the exception, at sharp angles); beyond that hand-placed becomes broken.
- **Grain overlay:** a subtle SVG fractal-noise layer over **every** slide at 0.07 opacity, above all content, pointer-events disabled. Removing it breaks the zine voice immediately. It is much less visible over the black closing slide, where the print register is weaker.

Green-on-khaki and black-on-khaki contrast is the secondary depth signal: a green ribbon bar projects forward from khaki; a black region behind a cream card recedes.

**Border-radius is 0 system-wide** — cards, ribbon bars, stamps, chips, divider stubs are strict rectangles. Border weights: **3px black** structural (cards, region dividers, grid outers, collage pieces, RSVP cards, hero callouts); **2px black** inside sections (editorial column rules, RSVP-field underlines, ed-header bottoms); **1.5px black** grid-cell sub-borders and ledger header underlines; **1px rgba(black, 0.22)** ledger row hairlines. Borders are always black; the sole colored border is the green border on the stamp-mark.

## Components

Exact specs are in the tokens detail file; the patterns:

- **Line box** — 3px-bordered card on khaki; the default content container.
- **Card with offset** — cream card, 3px black border, 12px-offset green slab behind via `::before`. For hero callouts and RSVP-style cards.
- **Stamp / stamp-mark** — any element rotated -8° (or +6° alt) reads as a hand-pressed mark; the stamp-mark variant is a black rectangle with green Bebas text and 2px green border at -8°, an approval/status seal ("CONTACT US" badges, editorial stamps). Reserve for moments that earn a stamp; overuse degrades the signal.
- **Collage piece** — free-positioned 3px-bordered panel, small rotation, backgrounds cycling green / cream / khaki-dark / black-inverted across pieces, scattered with overlap.
- **Tape** — translucent white rectangle (always semi-transparent) at sharp angles (-40° to +35°) over collage joints, suggesting taped-down paper.
- **Ribbon bar** — solid green block with cream text: eyebrow strips, accent bars, inline section labels, like a printed ribbon glued on.
- **Drop cap** — oversized green Bebas initial opening an editorial paragraph, floated left.
- **Inline highlight** — black-on-khaki marker swipe inside body paragraphs.
- **RSVP field** — Bebas green label plus Caveat "writing" over a 2px black underline; the filled-by-hand form pattern. The source uses character underscores (`_________`) as blank lines, which will not align perfectly across system fonts.
- **Ledger row + chip** — data rows (date | title | edition | track | nr), 1.5px header underline, 1px hairline row dividers. Category tags are mono-font chips (JetBrains Mono, else default mono) filled green or from the categorical extension (red-stamp / orange / pink / blue) — **that palette is for ledger chips only** and must not appear elsewhere.
- **Divider stub** — short 4px rule, 60–80px wide, centered as a visual breath above/below a statement or closing title; cream on green, green on black.
- **Hand-script element** — any Caveat text: the human-voice signal for attributions, side notes, captions, form fills, closing sign-offs.

## CJK Content

Chinese decks use a single CJK family, **思源宋体 Noto Serif SC**, for every typeset role: weight 900 for display/headline/number/drop-cap/eyebrow roles (its serif strokes echo letterpress/woodblock, closer to the activist-poster lineage than any Chinese sans), 400 body, 600 spaced labels. Caveat stays Latin-only — attributions and margin notes in Latin even on Chinese slides, reading as a translator's annotation. Bebas tracking drops to 0 on CJK, display line-height opens to 1.15–1.25, body stays 13–16px, and drop caps may be replaced by a 3px green vertical sidebar. Full pairing table, loading link, font stacks, and universal adjustments are in the CJK detail file; open it before any Chinese/CJK deck.

## Known Gaps

- Three Google Fonts load from a CDN; Bebas Neue is single-weight (400), so heavier weights fall back. Self-host for production. Caveat's casual American handwriting does not pair with non-Latin scripts — Cyrillic decks need a different hand-script.
- The grain overlay is an inline SVG data URI with `feTurbulence`; rendering varies slightly across browsers, especially older Safari and Firefox.
- No `@media print` rule is defined; the deck is web/viewport-first. Presenter keys, swipe, transitions, and the source's superseded responsive behavior are in the source-behavior detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/retro-zine-tokens.md` — exact typography, spacing, and component tokens with each token's use. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/retro-zine-cjk.md` — Chinese pairing, mixed-script strategy, font loading, universal CJK adjustments, and the known CJK gap. Open with `muse.read` before any Chinese/CJK deck in this template.
- `~/workspace/custom-skills/frontend-slides/retro-zine-source-behavior.md` — source canvas, responsive and presenter behavior, print behavior, and full known gaps. Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
