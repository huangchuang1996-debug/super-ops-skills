# Emerald Editorial — Source Behavior and Known Gaps

Detail file for `plugins/frontend-slides/skills/frontend-slides/bold-template-pack/templates/emerald-editorial/design.md`. Open when preserving presenter behavior, exporting, or diagnosing a limitation. The fixed 1920×1080 stage policy in the main document outranks any viewport-fluid source behavior.

## Scaling, Presenter, Print

This is a fixed 1920×1080 presentation system rendered through `deck-stage.js`. There are no media queries, breakpoints, or fluid sizing; every measurement is fixed pixels at 1920×1080. `deck-stage.js` wraps each `<section class="slide">` and scales the canvas uniformly to fit the viewport, letterboxing as needed; type, padding, gaps, and rule weights scale proportionally. Navigation is delegated to `deck-stage.js`; each slide section is one frame and the runtime handles transitions.

Fixed-pixel measurements inside a 1920×1080 canvas export cleanly to PDF at 16:9. Bodoni Moda renders well at print resolution because the heavy display weight carries the page even at large physical sizes. There is no `@media print` rule.

## Ornament Variant Switch

The `:root[data-ornament]` attribute controls a global ornament style: `"double"` (default, two stacked rules), `"single"` (one rule centered), or `"none"` (no rule, word floats alone). It is a presentation-level decision per deck, not per slide or per ornament — switching applies deck-wide.

## Known Gaps

- The Google Fonts request loads Bodoni Moda, Playfair Display, DM Serif Display, Rozha One, Yeseva One, and Manrope. In practice only Bodoni Moda and Manrope are used; the other four serif families are dormant, loaded but not referenced in the CSS. They are available as alternate display voices but must be wired in explicitly — and are not part of the published voice.
- The system depends on `deck-stage.js` for canvas scaling and slide navigation. The script is not described in design.md; treat it as a runtime dependency.
- The ink-2 / ink-3 and bg-2 / bg-3 color tokens are defined but not actively used in the published CSS; reserved for tonal variation, currently dormant.
- The bar chart uses hand-set bar heights (CSS `%`). There is no data-binding layer; extending the chart requires manually computing percentages.
- Offline rendering falls back to system serif (likely Georgia) for Bodoni and system sans (likely SF/Segoe) for Manrope. The Bodoni fallback dramatically flattens the display voice; self-hosting is recommended for offline / print reliability.
- The 92px Bodoni headlines maintain WCAG AA contrast at navy-on-emerald and emerald-on-navy, but smaller text (24–28px Manrope) on the same pairings approaches the contrast floor. Keep small text in navy-on-emerald (the more contrastful direction) when possible.
- Masthead and footline strings are hardcoded placeholders in the source (publication name, date, page numbers); edit them per deck.
- No responsive breakpoints; fixed 1920×1080, relying on `deck-stage.js` for viewport adaptation.
