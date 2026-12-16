# Vellum — Source-Template Behavior

Detail file for `bold-template-pack/templates/vellum/design.md`. Open it only to understand how the original viewport-fluid template behaved. **None of this overrides the main doc's fixed-stage policy**: generated decks are a fixed 1920×1080 stage scaled uniformly, with no mobile reflow; treat every `vw`/`vh` value here as a proportion to translate into stage coordinates.

## Source canvas

### Canvas System

Vellum targets `100vw × 100vh` — full viewport. Each `.slide` flexes to fill the viewport exactly, and slides sit side-by-side in a horizontal strip. All sizes use viewport-relative units (`vw`, `vh`) so layout scales fluidly.

## Responsive Behavior

Vellum targets a 1920×1080 viewport and uses viewport-relative units (`vw`, `vh`) throughout, so layout scales fluidly between 1280×720 and 2560×1440. There are no media queries and no fixed-pixel sizes except deck-chrome dots and the pin-annotation positioning offsets (which are pad-relative and scale with the slide padding).

### Scaling Behavior

- Display headline scales: 11vw → ~211px at 1920px viewport, ~141px at 1280px.
- Body text scales: 1.05vw → ~20px at 1920px, ~13px at 1280px.
- Pin-annotation positioning is relative to `pad-y` and `pad-x`, so it scales with slide padding.

### Presenter Behavior

The deck is JS-driven, but slide transitions are zero-duration (the system is intentionally still). Slides sit side-by-side and navigate via the deck-stage's translateX, but the user perceives instant cuts rather than animated transitions. There is no entrance animation system — `[data-anim]` attributes have no associated keyframes because animation durations are 0.

Nav dots and a slide counter sit fixed at the bottom of the viewport.

### Print Behavior

There is no embedded print stylesheet. Static export depends on the deck container being unwound for sequential page rendering.
