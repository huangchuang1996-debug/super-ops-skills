---
version: alpha
name: Retro Zine
description: "Risograph-zine editorial system on warm khaki paper with deep forest-green accent and ink-black structure. Bebas Neue condensed uppercase display, Space Grotesk body, Caveat hand-script, SVG grain overlay on every slide, rotated stamps, masking-tape collage, drop caps, offset paper-on-paper blocks. Hand-printed editorial — warm but disciplined, confident but tactile."
colors:
  bg: "#C8B99A"
  bg-dark: "#B8A98A"
  green: "#008F4D"
  green-light: "#00A85D"
  black: "#1A1A1A"
  white: "#F4EFE6"
color-aliases:
  line: black
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Retro Zine is a **risograph-zine editorial system** borrowing from independent press culture, mid-century activist posters, and DIY zine layouts: condensed industrial display type, hand-script emphasis, slightly rotated stamps, masking-tape collage marks, drop caps, and a print-grain overlay tying every surface to a printed-paper register.

**Density: medium-high.** The zine register depends on visual richness — collage compositions, multi-column editorial layouts, drop caps, tabular ledgers with chip categories, ribbon-bar headers at angles. A slide holding only one centered headline reads as underdesigned. The correct density is one dominant text moment supported by multiple subordinate components (stamps, eyebrow labels, divider stubs, hand-script attributions, drop caps). Reserve true sparseness for the manifesto/statement moment, where a single large quote dominates a solid green field.

Depth comes from **paper-on-paper offset blocks and slight rotations**, never blurred shadows. The signature card carries a solid green slab 12px down-and-right behind it via `::before`, reading as layered paper or letterpress underprint.

## Colors

Earth + forest: warm khaki paper, deep forest-green, ink-black, soft cream. **Green = emphasis** (what to notice), **black = structure** (what holds the page together); reversing them flips the system's voice.

- **Bg `#C8B99A`** — warm khaki paper canvas, the default surface for every slide. Saturated enough to read as paper-with-history, warm enough to harmonize with the green.
- **Bg-dark `#B8A98A`** — darker tonal sibling for layered surfaces (one half of a split sitting behind the other) and collage pieces reading as "paper on khaki paper."
- **Green `#008F4D`** — deep forest green, the accent and emotional voice: hero numerals, drop caps, ribbon bars, statement backgrounds, progress bar, RSVP labels, card offset slab, closing divider stubs. It activates a section, stamps approval, marks the brand.
- **Green-light `#00A85D`** — brighter sibling for hover states or a secondary green step-up; rarely used in baseline static slides.
- **Black `#1A1A1A`** — ink-black structural color: all borders, body text, dividers, closing-slide backgrounds, inverted label fills. Softer than pure `#000000` so it sits as warm ink on warm paper.
- **White/cream `#F4EFE6`** — soft cream, deliberately not pure white: card fills (paper inside paper), text inside black surfaces, divider stubs on statement slides. Pure `#FFFFFF` reads as digital and breaks the register.

Defaults: surface bg; primary section and hero headlines green (the loudest editorial signal — when in doubt, green), black only for headlines paired with body in two-column/split layouts; body text black; every structural border black; emphasis surface green with cream text; text on green is cream; text on black is khaki bg (type still reads as ink on paper in inversion), with green accents lifting it; Bebas eyebrow labels green, letter-spaced Space Grotesk labels black; drop caps always green; hand-script black on khaki/cream, green on black; inline highlights black-on-khaki.

## Typography

Three Google Fonts with distinct roles; no fourth face (the ledger chip's mono is the one exception), no italic, no underline. Emphasis comes from switching face or switching black to green.

- **Bebas Neue** (display, single weight 400) — condensed all-caps industrial sans, uppercase with 0.02–0.04em tracking, for every headline, statement, statistic, numeral, ordinal, and eyebrow label. Its compressed verticality is the system's identity; substituting any other display sans loses the zine voice.
- **Space Grotesk** (body) — clean humanist geometric sans, weights 300–500 for paragraphs at small sizes, 600 for letter-spaced caps labels. The readable counterpoint to Bebas.
- **Caveat** (hand-script, 400–700) — casual ballpoint cursive for author attributions, side notes, captions on display elements, and RSVP form-field "writing." Substituting another script face (Lobster, Pacifico) loses the personal-note voice.

Scale ranges (source proportions; translate to the stage; exact clamps in the detail file): display-hero 56–160px, display-cover 48–140px, display 48–120px, headline 42–90px, headline-md 36–72px, statement 36–90px, title 24–42px, number-hero 80–160px, number-md 44–80px, drop-cap 48–80px, body-md 14–18px, body 13–16px, label-eyebrow 14–18px tracked 0.2em, label-spaced 12–14px tracked 0.25em, caption-feature 13–15px tracked 0.2em, hand-script 22–36px, hand-script-sm 16–22px, hand-script-lg 24–36px.

Defaults when unsure: headline in green for the primary moment (title is only for collage-piece/region subtitling); display-cover in green for cover/opening; body at 13–16px — the zine register expects small column type, and body over 18px reads overscaled; body-md for lead paragraphs; label-eyebrow in green above headlines; number-hero in green for hero figures; hand-script for attributions/side notes.

Signature treatments, non-optional:

- Every Bebas element is **uppercase** (lowercase glyphs exist but are never used; sentence-case Bebas reads as wrong) with **positive letter-spacing of at least 0.02em**; labels/eyebrows track 0.2–0.25em.
- Every primary section headline is **green** on khaki.
- An editorial column opener may carry a **green Bebas drop cap**, line-height 0.8, floated left — the editorial fingerprint.
- Every hand-script element is **Caveat**; every quote/statement pairs its Bebas quote with a Caveat byline below, or it reads incomplete.
- Inline highlights inside body are **black-on-khaki** marker swipes, never green-on-khaki (green inline reads as a typo).

Rhythm is three-face contrast: loud tracked Bebas → quiet small Space Grotesk → personal Caveat, mixed within one composition. Line-height is tight on display (0.85–1.1), generous on body (1.6–1.7), loose on hand-script (1.3); never invert these.

## Layout and Components

Slide padding 60px (60px 80px for editorial column spreads); card padding 48/32/24px (hero/grid-cell/collage); gaps 60/40/24px (editorial column/standard/tight). Exact tokens and component specs are in the detail file.

Persistent chrome outside the slide composition: a 4px green **progress bar** flush along the bottom-left, growing as the deck advances; a **slide counter** at bottom-right in Bebas Neue 14px inside a 2px-bordered cream chip with khaki ink; a **nav hint** black pill with cream text at bottom-center, fading in only on `body:hover` (desktop-only; touch devices never trigger it).

**Border-as-divider:** a grid parent has a 3px black outer border and each child cell a 1.5px black border making hairline cell dividers. Where split-screen regions abut at a slide edge, the dividing line is 3px black with regions meeting it directly, no gap. In free compositions (collage, hero, manifesto), pieces are absolutely positioned with rotation and overlap, borders on the pieces themselves.

- **Grain overlay** — fixed full-viewport SVG fractal-noise at 0.07 opacity above all content, pointer-events disabled. Required on every slide; removing it breaks the zine voice immediately.
- **Line box** — 3px-bordered card on khaki; the default content container.
- **Card with offset** — cream card, 3px black border, green slab 12px behind via `::before`. The signature paper-on-paper card for hero callouts and RSVP cards.
- **Stamp / stamp-mark** — any element rotated -8° (or +6° stamp-alt) reads as a hand-pressed mark; the stamp-mark variant is black with green text and a 2px green border. Approval seals, "CONTACT US" badges; reserve for moments that earn a stamp, overuse degrades the signal.
- **Collage piece** — free-positioned 3px-bordered panel, rotation -5° to +5°, backgrounds cycling green, cream, khaki-dark, black-inverted, scattered with overlap.
- **Tape** — translucent white rectangle (80×24px) at sharp angles (-40° to +35°) over collage joints, suggesting taped-down paper.
- **Ribbon bar** — solid green block with cream text; eyebrow strips, accent bars, section labels, like a printed ribbon glued on.
- **Drop cap** — oversized green Bebas initial opening an editorial paragraph, floated left.
- **Inline highlight** — black-on-khaki marker swipe lifting a phrase inside body text.
- **RSVP field** — Bebas green label plus Caveat "writing" over a 2px black underline; the filled-by-hand form pattern.
- **Ledger row** — date | title | edition | track | nr, header underlined 1.5px black, body rows divided by 1px hairlines; rows may carry a mono **chip** tagging category. Chip fills (green plus red/orange/pink/blue) are a categorical extension for ledger tags only, never general accents.
- **Divider stub** — short 60–80px × 4px solid rule, centered above/below a hero title or statement; cream on green, green on black.
- **Hand-script element** — any Caveat text: attributions, side notes, captions, RSVP fills, closing sign-offs. The "human voice" signal.

## Shapes and Depth

**No rounded corners** — border-radius 0 system-wide; every card, ribbon, stamp, cell, chip, and stub is a strict rectangle. Border weights: **3px black** structural (cards, region dividers, grid outers, collage pieces, RSVP, hero callouts); **2px black** editorial column rules, RSVP underlines, ed-header bottoms; **1.5px black** grid cell sub-borders and ledger header underlines; **1px rgba(black, 0.22)** ledger row hairlines. Borders are always black; the stamp-mark's green border is the only colored border.

Depth grammar is exactly three things: the offset color block, intentional small rotations (-8°/+6° stamps, -5° to +5° collage — never beyond ±8°, and only on elements meant to read as physical artifacts), and the grain overlay. **No blurred `box-shadow`, `drop-shadow`, or rgba shadow tints** — a modern soft shadow breaks the print aesthetic. Green-on-khaki and black-on-khaki contrast supplies regional depth beyond that.

## Do / Don't

Do: keep the grain overlay on every slide; Bebas uppercase tracked for all display; green as the default headline color; offset cards for hero callouts; small intentional rotations; drop caps opening editorial columns; all three faces mixed in one composition; black-on-khaki inline highlights; a Caveat byline under every statement; tape at sharp angles over collage.

Don't: round any corner; use blurred shadows; substitute Bebas or Caveat; set Bebas in sentence case; introduce a third brand color (khaki + green + black + cream is the system; chip palette stays inside ledgers); highlight inline in green; tilt past ±8°; set body over 18px; use pure white for cards.

## CJK Content

For Chinese or other CJK decks, open the CJK detail file before building — it holds the pairing (思源宋体 Noto Serif SC 900 for display roles, 400/600 for body/labels; Caveat stays Latin-only with no CJK substitute), CDN loading links, and known gaps. Non-negotiable adjustments: letter-spacing 0 on CJK (Bebas tracking would divide each character into a separate word; lean on weight 900); display line-height opens to 1.15–1.25, body 1.75–1.85; no uppercase; full-width punctuation, no period on display headlines; pangu spacing between CJK and Latin/digits; one font per sentence. Drop caps either stay as a Western-editorial nod in green Noto Serif SC or become a 3px green vertical sidebar beside the opening paragraph. Inline highlights, ribbon bars, and stamps translate unchanged. Latin Caveat margin notes on Chinese slides read as translator's annotation and can deepen the small-press voice.

## Iteration Guide

1. Every new slide carries the grain overlay at 0.07 opacity.
2. New headline: Bebas uppercase, weight 400, tracking 0.02–0.04em; headline token in green for the primary moment, black when paired with body in splits/columns.
3. New body: Space Grotesk 13–16px (14–18px lead), line-height 1.6–1.7, never over 18px.
4. New eyebrow: label-eyebrow in green for the most-emphasized label; label-spaced (Space Grotesk 600, 0.25em) for secondary labels.
5. New card: 3px black border on cream or khaki; hero callouts add the 12px-offset green slab.
6. New editorial column: may open with a green Bebas drop cap, floated left, line-height 0.8.
7. New statement/quote: Bebas uppercase quote plus Caveat byline — the byline is not optional.
8. New collage: 3px-bordered pieces at -5° to +5°, tape overlapping the joints, backgrounds cycling green/cream/khaki-dark/black-inverted.
9. New ledger: ledger-row pattern (1.5px header, 1px hairlines), categorical tags as mono chips.
10. Status/approval stamps: stamp-mark — black, green text, green 2px border, -8°.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/retro-zine-tokens.md` — exact typography clamps, spacing tokens, and component specs (grain, borders, stamp, tape, card-offset, ledger, chip, and the rest). Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/retro-zine-cjk.md` — full CJK pairing table and rationale, font-loading links and stacks, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/retro-zine-source-behavior.md` — original viewport-fluid responsive behavior (superseded by the fixed-stage policy), presenter keys/swipe/transitions, print note, and known gaps (font CDN, grain rendering variance, offset-slab clipping, RSVP underscores, closing-slide grain). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
