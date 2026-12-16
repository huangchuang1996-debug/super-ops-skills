# Grove — Source Behavior, Presenter Mechanics, and Known Gaps

Detail file for `bold-template-pack/templates/grove/design.md`. Open when implementing navigation or animation, exporting/printing, or diagnosing a limitation. The fluid-canvas behavior below is source history: the fixed 1920×1080 stage policy in the main document outranks it for generated decks.

## Source canvas and scaling (superseded for generation)

The source template is viewport-fluid: each `.slide` is `100vw × 100vh` with `padding: 6.5vh 8vw`, slides sit side-by-side in a horizontal `#deck` flex strip and translate via `transform: translateX(...)` with the 0.9s `cubic-bezier(0.77, 0, 0.175, 1)` transition. Only one slide is `is-active`; non-active slides hold `[data-anim]` content at `opacity: 0` until the active class triggers entrances. Type sizes, padding, and gaps are vw/vh-proportional (the 36px coral rule and 1px hairlines are fixed-pixel), so the same composition renders on 1280×720, 1920×1080, and 2560×1440 without breakpoints:

- Display headline scales linearly with width (10vw → 192px at 1920, 128px at 1280).
- Body text scales likewise (1.05vw → 20.16px at 1920, 13.44px at 1280), except list-slide body where the `max(1.4vw, 17px)` floor prevents unreadable text on smaller viewports.
- Padding, gaps, and the watermark numeral scale proportionally with vw/vh.
- 1px hairline borders are fixed-pixel and do not scale, appearing proportionally finer at larger viewports. By design.

## Presenter behavior

- Advance: right/down arrow, space, page-down. Reverse: left/up arrow, page-up (handled by the deck JavaScript).
- The `#deck` strip translates `translateX(-N * 100vw)` between slides in the source; under the fixed-stage policy, slide change happens inside the scaled 1920×1080 stage instead.
- Each slide's `is-active` class triggers the staggered entrance animations on its `[data-anim]` elements.
- Bottom nav-dots reflect position; clicking a dot jumps to that slide.

## Animation definitions

`[data-anim]` + `[data-delay]` (0–6), all entrances at `cubic-bezier(0.16, 1, 0.3, 1)`, 0.7s, delays 0 / 0.08s / 0.18s / 0.3s / 0.44s / 0.6s / 0.78s:

- `fade-up`: opacity 0 → 1, translateY 28px → 0
- `fade-in`: opacity 0 → 1
- `reveal-right`: clip-path `inset(0 100% 0 0)` → `inset(0 0 0 0)`
- `reveal-left`: clip-path `inset(0 0 0 100%)` → `inset(0 0 0 0)`
- `scale-in`: opacity 0 → 1, scale 0.94 → 1

## Print / export

No `@media print` rule. Print export inherits the horizontal-strip layout and is unlikely to paginate cleanly. Grove is screen-first; PDF export requires a dedicated print stylesheet.

## Known gaps and source quirks

- **Fonts load via Google Fonts `<link>`** (Playfair Display, Jost, JetBrains Mono, Noto Serif SC / Noto Sans SC). Offline rendering falls back to Georgia, system-ui, monospace, and system serif/sans — rough character preserved, typographic identity lost. Self-host for offline/print reliability.
- **Loaded-but-unused weights**: Playfair 500 and Jost 200/400/500 (and JetBrains Mono 400) are loaded but not used in published CSS. Using them breaks the single-weight commitment.
- **`<em>` italic is browser-default, not CSS-set.** The rule `.h1 em, .h2 em, .h3 em { color: var(--c-accent); }` sets color only (its comment block is empty); italic comes from default `<em>` styling. A stylesheet override removing default italic strips the accent's italic character.
- **Watermark at extreme widths**: 18vw becomes very large on 3000px+ viewports and may push into the slide-foot area; `bottom: -0.15em` absorbs some overflow, but very tall numerals may need adjustment. (Under the fixed stage this is a fixed 345.6px — check foot overlap in screenshots instead.)
- **Disabled sidebar**: `.grove-sidebar` (a chapter-tab decoration) is loaded but `display: none !important` — it read as clutter; the slide-chrome bar already gives the section name.
- **Disabled fixed counter**: `#slide-counter` is off because the slide-foot already shows `NN / TT`.
- **Empty rule blocks**: `.h1 em { }`, `.grove-stat-val em { }`, `.quote-text { ... }` are inert leftover stubs; removable without effect.
- **Bilingual support is structural, not active**: Chinese fallbacks are wired, but the published source contains no Chinese content. See `grove-cjk.md` for the recommended pairing.
- **Image placeholder is a reservation, not an image**: replacing the placeholder div with an `<img>` requires manually matching the parent's flex behavior and background.
