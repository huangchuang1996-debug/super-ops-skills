# Blue Professional — source behavior and known gaps

Detail for `bold-template-pack/templates/blue-professional/design.md` and its copy at `plugins/frontend-slides/skills/frontend-slides/bold-template-pack/templates/blue-professional/design.md`. Open when implementing presenter controls, transitions, print/export behavior, or checking a known limitation. The responsive/viewport-fluid behavior below is source history: the fixed 1920×1080 stage policy in the main document overrides it for `frontend-slides` generation.

## Responsive Behavior

Blue Professional is designed as a **1920×1080 presentation system** (effective 100vw × 100vh). Sizing uses CSS `clamp()` for type and `vw / vh / rem` for spacing. The system has minimal responsive behavior — it's built for landscape presentation contexts. In the source implementation slides are absolutely positioned and animated in via opacity + translateX (40px → 0) on 500ms ease; only the `.active` slide is `opacity: 1`, and the previous slide gets a `.prev` class translating −40px out of view. Source slide padding was asymmetric (extra bottom space reserving room for the fixed counter/nav chrome at `bottom: 2.5vh`); see the tokens detail file for the padding values and a prose/token discrepancy note.

### Scaling Behavior
- h1 scales 44.8px → 67.2px on viewport width.
- h2 scales 28.8px → 41.6px.
- Body scales 13.6px → 16.8px.
- Metric values scale 35.2px → 48px.
- Card padding (rem-based) scales with the user's font-size setting; default cards stay around 24-26px internal padding.
- Borders (1px, 1.5px, 2px), border-radii (10-14px), and pill radius (100px) are fixed and do not scale.

### Component Adjustments at Low Viewport Heights
A single `@media (max-height: 700px)` block tightens spacing on dense slides:
- Slide padding reduces to 2.5vh / 3vw (source text gives the starting padding as 3.5vw / 8.5vh; see the padding discrepancy note in the tokens detail file).
- Agenda grid gap reduces.
- Metric and detail card padding reduces to 1rem.
- Bar item padding reduces.

This ensures the system fits on shorter laptop screens without breaking the structural layout.

### Presenter Behavior
- Slides advance via `ArrowRight`, `Space`, or `PageDown`.
- Slides reverse via `ArrowLeft` or `PageUp`.
- `Home` jumps to first, `End` to last.
- Horizontal touch swipe with a 50px threshold advances/reverses.
- Slide transitions are 500ms ease with opacity fade + 40px translateX slide-in/out.
- Nav-buttons disable at first/last slide (opacity 0.3).
- Progress bar at the bottom edge animates to the current slide percentage with a 400ms ease.

### Print Behavior
The system has no `@media print` rule. The slide transition is screen-only; printing produces only the active slide. For static export, screenshots of each slide preserve all atmospheric elements (cover decoration, dots, concentric circles are all CSS).

### Interactive States
- Nav-buttons invert on hover (cobalt fill, cream icon).
- Agenda items get a subtle `{colors.card-bg}` background on hover (200ms transition).
- CTA button lifts -2px on hover with a soft cobalt drop shadow (the only shadow in the system).
- Bar fills animate from 0 to data value with a 0.8s ease transition — most visible on slide entry.

## Known Gaps

- **Space Grotesk and Inter are loaded from Google Fonts** via a preconnect + `<link>`. There are no system fallbacks beyond `sans-serif` — in environments where Google Fonts fail, the system collapses to system defaults and loses its character.
- **The directional change colors (`{colors.positive}` and `{colors.negative}`) are inline-only.** There is no token-level support for status fills, success/error badges, or alerts beyond these two inline text colors.
- **The single-accent discipline limits categorical color encoding.** Multi-series charts must distinguish through positioning or labeling — there is no design-system answer for "show 4 categorical series in different colors". This is intentional but limits chart expressiveness.
- **The agenda-item hover state** (see Interactive States) may not work as expected in static screen-share contexts.
- **Bar-fill animation state is not preserved**: only the active slide's bars are visible, and re-entering a slide replays the animation.
- **The progress bar reads as decorative on slide 1** (it's at ~10% on a 10-slide deck) and not very informative until later in the deck. Combine with the slide-counter for explicit position cues.
- **The 40px translateX slide transition** is barely perceptible on very wide displays and may feel jarring on small displays.
- **The system loads Inter weights 300-600**, but body text uses 400 and labels use 500–600; weight 300 is unused, so loading it is technically wasteful.
- **The metric-change indicator uses HTML entities (`&uarr;`, `&darr;`)** for arrow glyphs. These render correctly in most browsers but may render as small/inconsistent glyphs depending on the system font; replacing with SVG or Unicode characters would standardize rendering.
- **The closing-decoration concentric circles are absolutely positioned with fixed 500px / 360px sizes.** On very small viewports they may exceed the viewport bounds; on very large viewports they may feel undersized.
- **The cover-decoration uses clip-path** which is widely supported but not universal. Browsers without clip-path support will render the panel as a full right column rectangle.
