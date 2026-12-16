# 8-Bit Orbit — Components, Decorative Elements & Implementation Gaps

Detail for `bold-template-pack/templates/8-bit-orbit/design.md`. Open when building specific components, decorative modules, or editing the source template's JS/CSS implementation. Exact token values (colors, shadows, typography, spacing, component specs) are in `8-bit-orbit-tokens.md` in this same directory.

## Decorative element types

- **Pixel corner bracket** — Two outward L-shapes (top-left + bottom-right) bracketing a region. 24×24 with 4px stroke, sits 8px outside the bracketed element. Default cyan; yellow and pink variants. The system's most distinctive non-typographic mark. On stat blocks and feature cards, brackets sit inset at `top: -2px / left: -2px` and `bottom: -2px / right: -2px` so they break the cell edge slightly, reinforcing the pixel-bevel feel.
- **Label pill** — Navy rectangle, neon-yellow Space Mono text at 12px / 0.2em tracking, padding `6px 14px`, uppercase. Universal section eyebrow. Variants flip text to cyan or pink, keeping the navy fill so the pill stays legible.
- **Hero badge** — Outline-only 2px yellow border, yellow Space Mono text (11.2px, 0.1em, uppercase), padding `8px 16px`. Appears in clusters under hero titles as feature tags.
- **Stat block** — Cyan-tinted glass tile (`rgba(94,220,244,0.08)` fill, 2px `rgba(94,220,244,0.2)` border, padding `32px 16px`) with cyan corner brackets at top-left and bottom-right. Holds a large stat numeral (with the 3px navy text shadow) over a Space Mono pink label. Dark surfaces.
- **Feature card** — Frosted-glass white card (`rgba(255,255,255,0.15)`, `backdrop-filter: blur(8px)`, padding `32px 24px`, 2px `rgba(15,27,61,0.2)` border) with inset navy L-brackets at opposite corners replacing rounded corners. Light/colored-grid surfaces.
- **Pixel button** — Cyan rectangle, deep-navy Tektur 700 uppercase text (0.08em), padding `16px 36px`, six-step stacked shadow cascade (cyan body / yellow halo). Pink variant: pink body, cyan halo. On hover, translates +2/+2 and the shadow collapses to a 4-step cascade — simulating a pixel-art key-press.
- **Quote-line** — 60×4 yellow rectangle, `4px 4px 0` deep-navy offset shadow. Separator beneath quote bodies.
- **Timeline node** — 24×24 cyan square, 4px navy border, on a dashed navy rail. Active state swaps fill to neon-yellow.
- **Timeline rail** — 4px wide, `repeating-linear-gradient(to bottom, deep-navy 0, deep-navy 16px, transparent 16px, transparent 24px)` — 16px-on, 8px-off pixel-dashed line. The only dashed border treatment in the system.
- **Date chip** — Inline navy pill, cyan Space Mono 11.2px, padding `2px 10px`, marking timeline events.
- **Pixel face** — 120×120 grouping of square "facial features" (cyan square eyes, pink rectangular mouth) as absolutely positioned divs inside a navy avatar zone. Friendly mascot and system-signature module; anatomy in pixels, not curves.
- **Tier card** — White rectangle, 6px navy offset shadow (`6px 6px 0 rgba(15,27,61,0.15)`). Featured tier: deep-navy fill, 8px yellow shadow, `-12px` translateY lift. Features use a cyan `+` ::before glyph instead of bullets.
- **Pixel landscape** — Row of variable-height navy mountains at the bottom of CTA-class surfaces, opacity 0.3. Pure decoration suggesting an arcade horizon.
- **Bar track (light)** — 32px-high horizontal track, `rgba(15,27,61,0.1)`, for hbar charts on light surfaces. Fill solid navy/cyan/pink with a yellow offset shadow.
- **Vertical bar** — Cyan fill (cycles cyan → pink → yellow), three-piece navy L-shadow (`4px 0`, `0 4px`, `4px 4px` deep-navy).
- **Background grid** — Dark: dark-void ground, cyan grid lines at 7% opacity, 40px cells. Pink/cyan/lavender variants invert: colored ground, low-opacity navy grid lines.
- **Scanlines** — `repeating-linear-gradient(0deg, transparent 0, transparent 2px, rgba(10,14,39,0.04) 2px, rgba(10,14,39,0.04) 4px)`, multiply blend, `::after` z-index 50, every slide.
- **Grain** — SVG fractal noise, opacity 0.035, `::before` z-index 49, every slide.
- **CRT glow** — `radial-gradient(ellipse at center, transparent 50%, rgba(10,14,39,0.25) 100%)`, `::after` z-index 51, dark surfaces only.
- **Starfield** — Small 4–6px colored squares (cyan, yellow, pink), absolutely positioned, 3s twinkle keyframe. Dark surfaces only.
- **Pixel particles** — Floating 8px colored squares, 8s float keyframe. Hero and CTA-type surfaces.
- **Nav dot** — 12×12 hollow square, 2px cyan border, transparent fill; active state has a 2px inset cyan fill (inner 8×8). Fixed vertical rail at right edge. Square pip, not a circle.

## Known implementation gaps

- **Fonts are Google Fonts** (Tektur, Chakra Petch, Space Mono) via preconnect + `<link>`. No fallback beyond `cursive` / `sans-serif` / `monospace` — where Google Fonts fail (offline, restricted networks) the aesthetic collapses to system defaults.
- **Starfield and pixel particles are JS-generated**: inline JS creates a fixed count of absolutely-positioned divs with random positions/delays. Keyframes are in CSS, but elements exist only if the JS runs.
- **Charts are hardcoded**: bar heights, hbar widths, and stat-counter targets live in `data-*` attributes, animated via `setTimeout` staggers triggered by slide-index matching. No data-binding layer — a new chart means copying the HTML pattern and updating the JS slide-index matcher.
- **Pixel landscape is JS-generated** from a hardcoded heights array `[30, 50, 70, ...]`; mountain width varies as `60 + (i % 3) * 20px`. Replace it by editing that array.
- **CRT vignette is a fixed dark-navy radial gradient** — no tokenized intensity; edit the CSS gradient stops to adjust.
- **Cursor is `crosshair` deck-wide**, which may conflict with text-selection expectations when the deck is embedded.
- **Nav hint reads `USE KEYS ↑ ↓`** even though wheel and touch are also wired; no hint covers those fallbacks.
- **Slide counter is fixed `NN / NN` zero-padded**; decks over 99 slides render with a layout-shifting counter.
- **Corner brackets are fixed 24×24 / 4px stroke** and do not scale with viewport; on very large or small viewports they may feel proportionally off.
