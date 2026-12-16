# Retro Zine — Exact Tokens and Component Specs

Detail file for `bold-template-pack/templates/retro-zine/design.md`. Open before writing CSS for this template. Values are the source template's proportions; under the fixed-stage policy, translate `clamp()`/`vw` values into 1920×1080 stage coordinates rather than using them as live responsive rules.

## Typography Tokens

All Bebas Neue tokens are weight 400; display/headline/statement/title/label tokens are uppercase.

| Token | Font | Size | Line-height | Letter-spacing |
|---|---|---|---|---|
| display-hero | Bebas Neue | clamp(56px, 10vw, 160px) | 0.85 | 0.04em |
| display-cover | Bebas Neue | clamp(48px, 10vw, 140px) | 0.88 | 0.04em |
| display | Bebas Neue | clamp(48px, 8vw, 120px) | 0.9 | 0.04em |
| headline | Bebas Neue | clamp(42px, 6vw, 90px) | 0.95 | 0.03em |
| headline-md | Bebas Neue | clamp(36px, 5vw, 72px) | 0.95 | 0.03em |
| statement | Bebas Neue | clamp(36px, 6vw, 90px) | 1.1 | 0.02em |
| title | Bebas Neue | clamp(24px, 3vw, 42px) | 1.1 | 0.04em |
| number-hero | Bebas Neue | clamp(80px, 12vw, 160px) | 1.0 | 0.02em |
| number-md | Bebas Neue | clamp(44px, 6vw, 80px) | 1.0 | 0.02em |
| drop-cap | Bebas Neue | clamp(48px, 6vw, 80px) | 0.8 | 0.02em |
| body | Space Grotesk 400 | clamp(13px, 1.2vw, 16px) | 1.7 | — |
| body-md | Space Grotesk 400 | clamp(14px, 1.3vw, 18px) | 1.6 | — |
| label-eyebrow | Bebas Neue | 14–18px | 1.2 | 0.2em |
| label-spaced | Space Grotesk 600 | 12–14px | 1.2 | 0.25em |
| caption-feature | Bebas Neue | 13–15px | 1.2 | 0.2em |
| hand-script | Caveat 600 | clamp(22px, 3vw, 36px) | 1.3 | — |
| hand-script-sm | Caveat 400 | clamp(16px, 2vw, 22px) | 1.3 | — |
| hand-script-lg | Caveat 600 | clamp(24px, 3vw, 36px) | 1.3 | — |

Uses: display-hero closing/oversized cover; display-cover cover/opening; display major declarative/callout; headline primary section; headline-md editorial section header; statement long-form quote; title region/collage-piece; number-hero hero statistic; number-md tile/sub-stat; body-md lead/emphasized body; label-eyebrow above headline; label-spaced tracked small label; caption-feature caption/feature callout; hand-script attribution/note/byline; hand-script-sm small handwritten label; hand-script-lg larger handwritten subtitle.

## Spacing Tokens

| Token | Value | Use |
|---|---|---|
| slide-pad | 60px | Standard slide outer padding |
| slide-pad-wide | 60px 80px | Editorial column-spread outer padding |
| card-pad-lg | 48px | Hero cards (RSVP, large callout) |
| card-pad-md | 32px | Grid-box cells |
| card-pad-sm | 24px | Collage pieces, smaller card cells |
| gap-lg | 60px | Editorial column gap |
| gap-md | 40px | Standard region gap |
| gap-sm | 24px | Tight inline gap |

Source canvas: `100vw × 100vh` (superseded for generation by the fixed 1920×1080 stage; see design.md).

## Component Specs

- **grain-overlay** — fixed, full-viewport SVG fractal-noise filter, base 200×200 tile, opacity 0.07, z-index 9999, pointer-events disabled, above all content. Required on every slide.
- **line-box** — 3px solid black border on khaki background; default content container.
- **line-divider** — 3px solid black rule (top/bottom/left/right) dividing regions; meets adjacent borders without gap.
- **line-thin** — 2px solid black rule inside a section (editorial column rule, ed-header bottom rule).
- **line-fine** — 1.5px solid black rule for cell separation inside a 3px-bordered grid.
- **stamp** — `display: inline-block`, rotate(-8deg), or rotate(6deg) as stamp-alt; for badges, callouts, decorative overlays.
- **stamp-mark** — black background, green Bebas Neue text 18px, letter-spacing 0.1em, padding 10px 24px, 2px solid green border, rotate(-8deg). Approval/status "stamp of authenticity" callout.
- **ribbon-bar** — green background, cream text, padding 4–8px 12–20px; section labels, accent strips, inline highlight bars.
- **inline-highlight** — black background, khaki (`bg`) text, padding 2px 8px, weight 600; marker-pen swipe inside body paragraphs.
- **drop-cap** — Bebas Neue, clamp(48px, 6vw, 80px), green, line-height 0.8, floated left, margin-right 12px; body text wraps around.
- **card-offset** — cream background, 3px solid black border, `::before` slab offset 12px down and 12px right, green background, z-index -1. Paper-on-paper offset; no box-shadow. Card needs `position: relative` and a parent that does not clip overflow, or the slab is cut off.
- **collage-piece** — 3px solid black border, padding 24px, absolutely positioned, rotate(-5deg to 5deg); backgrounds vary across pieces (cream, khaki-dark, green, black-with-inversion).
- **tape** — 80×24px, background rgba(255,255,255,0.4), 1px solid rgba(0,0,0,0.1), absolutely positioned, rotate(-40deg to 35deg); always semi-transparent white.
- **divider-stub** — 60–80px wide, 4px tall, cream or green; centered visual breath above/below a statement or closing title.
- **rsvp-field** — 2px solid black bottom border, padding-bottom 8px; small Bebas Neue green label with hand-script value over the underline, mimicking a written form.
- **ledger-row** — date | title | edition | track | nr; header bottom border 1.5px solid black, body rows 1px solid rgba(black, 0.22), padding 10–18px 0.
- **chip** — JetBrains Mono (else ui-monospace/monospace), 11–12px, cream text, uppercase, letter-spacing 0.06em, padding 4px 10px; fill from green / red-stamp / orange / pink / blue categorical palette, for ledger row categories only.
