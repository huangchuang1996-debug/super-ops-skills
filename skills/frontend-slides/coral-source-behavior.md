# Coral — source behavior, presenter, charts, and known gaps

Detail for `bold-template-pack/templates/coral/design.md` and its nested copy at `plugins/frontend-slides/skills/frontend-slides/bold-template-pack/templates/coral/design.md` (both under `~/workspace/custom-skills/frontend-slides/`). Open with `muse.read` when implementing navigation, charts, print/export, or debugging source-template behavior. The fixed-stage policy in the main document overrides the source's viewport-fluid behavior: everything below about `100vw`/`100vh`/`clamp()` scaling is source history and design proportions to translate into 1920×1080 stage coordinates, not the target generation model.

## Source canvas and chrome

The source canvas is `100vw × 100vh` — full viewport with hidden overflow. Each `.slide` is absolutely positioned to fill the viewport; one slide carries `.active` (opacity 1, visibility visible) at a time. Transitions are 0.6s opacity + visibility fades.

There is no universal chrome bar. Each slide is its own self-contained composition with its own padding, region structure, and color treatment. Navigation is per-page (nav arrows + nav dots + slide counter) and floats over the active surface with `.dark` variants for cream surfaces.

## Source scaling behavior

The source is viewport-fluid with `clamp()`, `min()`, and viewport-relative units throughout, and no explicit responsive breakpoints — every dimension scales between minimum and maximum bounds.

- Hero title scales via `min(120px, 9vw, 13vh)` — capped by both width and height so the 3-line title cannot overflow a short laptop screen.
- Jumbo feature scales from 80px at minimum viewport to 200px at maximum.
- Body text scales from 15px to 20px.
- Padding scales via `clamp` per region.
- Borders, icon squares (48px), nav dots (10px), nav arrows (44px), and timeline dots (20px) are fixed and do not scale.

## Presenter behavior

- Slides advance via `ArrowRight` or `Space`; reverse via `ArrowLeft`.
- Nav dots float at the right edge; nav arrows at bottom-left; slide counter at bottom-right. All three carry `.dark` variants for cream surfaces (ink-translucent fills) and standard variants for coral/ink surfaces (white-translucent fills).
- The active nav dot fills with coral `#E85D5D` regardless of surface.

## Charts

Charts are rendered with Chart.js (loaded via CDN). Primary series uses coral `#E85D5D`; comparison series uses coral-dark `#D44A4A`. Chart styling is configured inline in the JS; restyling requires editing JS, not CSS.

## Print / export

Not explicitly handled. Each slide is a `100vw × 100vh` block in the source; export workflows should snapshot each slide at 1920×1080. The 45° hatch overlays should render correctly in PDF capture.

## Known gaps

- The 45° diagonal hatch stride values (20px/40px standard; 30px/60px variant; 60px/62px vertical) are hardcoded per usage; there is no parameterized hatch component.
- Decorative oversized numerals are placed as inline content with hardcoded values; there is no generative ordinal system.
- The cover composition's SVG zigzag layer is inline SVG in the source — adjusting the zigzag pattern requires editing SVG markup.
- The timeline line's dashed effect is a `::after` repeating-linear-gradient overlay rather than `border-style: dashed` — precise dash control, but unusual.
- The cover uses `min(120px, 9vw, 13vh)` triple-cap sizing to prevent the 3-line title overflowing on short laptops; new cover variants should follow the same multi-axis cap pattern.
- The pull-quote layout uses Inter weight 300; Inter 300 is loaded explicitly but not used elsewhere — the system's only Inter Light deployment.
- The `cream-dark` and `light-gray` palette tokens are defined but used sparingly; available for new compositions needing additional neutral shades.
- The nav-dot and nav-arrow `.dark` variant must be manually applied on cream-surface slides; there is no automatic surface detection.
- Linear-gradient feature regions (135° coral-dark → coral) are the only intentional gradient; all other surfaces are flat. Gradients elsewhere break the flat-surface aesthetic.
