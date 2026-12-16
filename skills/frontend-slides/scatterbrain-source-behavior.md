# Scatterbrain — Source Template Behavior

Detail file for `bold-template-pack/templates/scatterbrain/design.md`. This records how the original viewport-fluid template behaved. **It is source history, not generation guidance:** under the main doc's fixed-stage policy, generate a fixed 1920×1080 stage that scales uniformly and never reflows for mobile, and treat `100vw`/`100vh`/`clamp()` values as proportions to translate into stage coordinates. Open this file only when you need to understand or reproduce the source behavior (navigation keys, wheel lock, print rule) — e.g. when wiring presenter controls to match it.

## Canvas and scaling

The source targeted `100vw × 100vh` with `clamp()` throughout for fluid scaling: display headlines scaled over ranges like `clamp(2.5rem, 5vw, 4.5rem)`, body text from 1rem to 1.25rem. Post-it padding, drop shadows, pin and tape sizes, and decorative SVG sizes were fixed regardless of viewport. Each `.slide` was absolutely positioned to fill the viewport, `display: none` by default, with the `.active` slide `display: flex` centered. A single media query at `max-width: 900px` reflowed multi-column grids and timelines to single-column, neutralized some rotations (the versus-circle became inline rather than absolute), and stacked compare-cards vertically.

## Presenter behavior

- Advance: `ArrowRight`, `ArrowDown`, `Space`, or `PageDown`. Reverse: `ArrowLeft`, `ArrowUp`, or `PageUp`. `Home` jumped to the first slide, `End` to the last.
- Touch swipe horizontal advanced/reversed on mobile.
- Mouse wheel advanced/reversed, locked for 700ms between scrolls to prevent multi-skip on trackpads — unusual, and trackpad users may find the wheel-step behavior counter-intuitive.

## Print behavior

A `@media print` rule set `page-break-after: always` on each slide with `min-height: 100vh`, producing a sequential page-per-slide output.
