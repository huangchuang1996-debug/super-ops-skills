# BlockFrame — source-template behavior and known gaps

Detail for the BlockFrame design docs at `bold-template-pack/templates/block-frame/design.md` and `plugins/frontend-slides/skills/frontend-slides/bold-template-pack/templates/block-frame/design.md`. Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation. The responsive behavior below describes the original viewport-fluid source template; it is **superseded for generation** by the fixed 1920×1080 stage policy in the main document. Treat `100vw`/`100vh`/`vw`/`vh`/`clamp()` values as design proportions to translate into stage coordinates, not live responsive rules.

## Source canvas and scaling

The source targets `100vw × 100vh` per slide (designed as a 1920×1080 presentation system). Slides are absolutely positioned and toggled via `display: none` / `display: flex` on the `.active` class. Sizing uses CSS `clamp()` for type and fixed px for borders, shadows, and structural padding:

- Heading-xl scales 48px → 96px on viewport width; heading-lg 32px → 64px; body 16px → 20px.
- Borders (3px, 4px), shadows (4px, 8px), and structural padding (60px slide-pad) are fixed and do not scale.

## Source component breakpoints

- `max-width: 1024px` — slide padding shrinks 60px → 40px, two-column splits stack vertically, feature card row stacks vertically, timeline track stacks vertically with step-connectors hidden, stats grid collapses to 2 columns, team grid collapses to 2 columns. Split visual loses its left border and gains a top border.
- `max-width: 640px` — stats grid collapses to 1 column, team grid collapses to 1 column, hero-frame padding shrinks to 32px, quote-frame padding shrinks to 32px.

## Presenter behavior

- Slides advance via `ArrowRight` or `Space`; reverse via `ArrowLeft`.
- Horizontal touch swipe with a 50px threshold advances/reverses.
- Slide transitions are instant, with no crossfade. Adding a fade or slide animation requires modifying the JS and adding transition CSS.

## Print behavior

The system has no `@media print` rule. Slides are absolute-positioned and only one is visible at a time — printing produces only the active slide. For static export, screenshots of each slide preserve all borders, shadows, and decorations (all are CSS, not image assets).

## Interactive states

The hover-press behavior on buttons and nav-buttons (values in the main document) is unusual for a presentation system; it reflects BlockFrame's hybrid identity as both deck and interactive product mockup. It assumes a pointing device — on touch devices the lift-and-press feedback only triggers on tap and may feel inconsistent.

## Known gaps

- **Inter and Space Grotesk are loaded from Google Fonts** via inline `@import`. There are no system fallbacks beyond `sans-serif` and `monospace` — in environments where Google Fonts fail, the system collapses to system defaults and loses its identity.
- **The system uses `@import` inside the `<style>` block** rather than a `<link>` preconnect. This is slower than the standard `<link>` approach and may delay first paint of typography.
- **The chart is rendered as inline SVG with hardcoded coordinates** (`viewBox="0 0 800 360"`, hardcoded `x/y/width/height` per `<rect>`). Adding new chart slides requires manual coordinate math; there is no data-binding layer.
- **The tilt on stat cards is hardcoded with `:nth-child(odd)` −2deg and `:nth-child(even)` +2deg.** Re-ordering cards changes which tilts which direction — there's no per-card tilt control beyond ordering.
- **The decorative star uses a CSS clip-path polygon with 10 points.** Browsers without clip-path support (very old IE/Edge) will render the star as a colored rectangle.
- **The slide-counter and nav-controls overlap the slide content area at the bottom edge.** The 110px bottom padding on certain slides (slide-4, slide-9) reserves space, but other slides may have content that crowds the bottom-left counter pill.
- **The black close-surface uses pure `#000000` ground with white text** — accessibility-wise this is high-contrast and fine, but the colored decorations on this surface (yellow shadow, white border) don't pass the WCAG color contrast checks at small sizes.
- **The dot-grid background is a CSS radial-gradient.** At very large viewport sizes the dots may look too small to read as a grid; at very small sizes they may visually merge into solid noise.
