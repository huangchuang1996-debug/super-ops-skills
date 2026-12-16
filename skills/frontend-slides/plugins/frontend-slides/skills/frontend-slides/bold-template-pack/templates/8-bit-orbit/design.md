---
version: alpha
name: 8-Bit Orbit
description: Retro-futuristic pixel-art presentation system — deep cosmic navy lit by cyan, hot pink, and yellow neons, Tektur display type with Chakra Petch body and Space Mono HUD labels, stacked hard offset shadows on a 4px pixel unit, CRT scanlines, grain, vignette, and animated starfields. Between an arcade cabinet and a Tron-era boardroom.
---

# 8-Bit Orbit

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; letterbox or pillarbox, but do not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If a detail file describes the original template as viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

## Identity

A retro-futuristic pixel-art system fusing 16-bit arcade nostalgia with editorial discipline — intentionally lo-fi, engineered to feel as if it just booted up. The foundation is the **4px pixel unit**: shadow offsets, borders, corner brackets, and label heights resolve to multiples of 4px (borders 2px or 4px, shadow offsets 4px/8px, brackets 24×24 with 4px stroke, background grid 40px, card padding in multiples of 8). Off-grid values break the rasterized feel.

Density is **moderately dense and atmospherically loaded**. Clean, unaccompanied surfaces read as broken — without scanlines, grain, vignette, particles, or a colored grid, the type looks like generic web typography. Always layer the atmosphere. Inside content regions keep breathing room: 24–32px card gaps, heavy stat-tile padding, hero text allowed to dominate. A typical slide carries one display moment plus a small constellation of supporting elements (badges, labels, a chart, a small grid) on a fully decorated background.

## Colors

- **Dark Void `#0A0E27`** — deepest ground; `<body>` and dark-grid base, black-with-blue-bias under the vignette.
- **Deep Navy `#0F1B3D`** — structural color: shadow stacks, label fills, dark cards, button text on neon, chart bar text. Ground vs. figure against the void.
- **Neon Cyan `#5EDCF4`** — primary glow: headlines on dark, primary button fill, stat numerals, primary chart bars, timeline nodes, nav dots, corner brackets, dark grid lines at 7% opacity.
- **Neon Pink `#F0A6CA`** — warm accent: colored surface ground, secondary button fill and chart bars, pixel-avatar mouth, tertiary brackets.
- **Neon Yellow `#F4D03F`** — high-key alert: button and featured-card shadow halos, active timeline node, hero badges, label-pill text, quote-line, first text-shadow layer.
- **Soft Lavender `#E2D5F2`** — calm pastel surface for a reprieve from neon-on-navy, with the same etched-navy grid.
- **White `#FFFFFF`** — text on dark/neon surfaces only, never a slide background.

Surfaces alternate: dark navy (cyan grid, white text, neons glowing in front) and colored grounds (pink, cyan, or lavender with navy text and low-opacity navy grid lines). For a softer or warmer slide, switch the grid variant; typographic rules stay the same. Neons are reserved for headlines, stat numerals, accent rules, and label fills — never body text, and never neon text on a neon ground. Pair every navy region with at least one neon accent; pure navy reads as a dead screen. Do not introduce a fourth neon (no green, no orange).

Defaults: surface is dark-void with the 40px cyan grid plus the overlay stack; headline is neon-cyan on dark, deep-navy on colored grids; body is `rgba(255,255,255,0.7)` on dark and `rgba(15,27,61,0.75)` on colored grids; label pill is deep-navy fill with neon-yellow text (cyan or pink text variants keep the navy fill); callout/stat accent and corner brackets default to cyan; chart series order is cyan → pink → yellow.

## Typography

Three faces, each locked to its role — never substitute (Inter, Roboto, or Space Grotesk collapses the system) and never cross roles:

- **Tektur** (display) — chunky, semi-pixelated grotesque for hero titles, headlines, stat numerals, quote marks, large numerals, and button text. Never body text. Keep native or slightly positive tracking (+0.04em at hero scale); negative tracking deforms it. Left-aligned and planted; centering only on hero/CTA titles. No italic.
- **Chakra Petch** (body) — humanist sans for paragraphs, hero taglines, quote bodies. Sentence-case only, no letter-spacing, line-height ≥ 1.6 (spec 1.7–1.8), weight 400 (500 for quotes). No italic, never chrome/HUD.
- **Space Mono** (HUD) — exclusively labels, badges, chart values/axes, counters, date chips. Always uppercase with wide tracking: 0.05em chart labels, 0.08–0.2em pills/badges, 0.3em standalone eyebrows. Sentence-case mono does not exist here. Never headlines.

Scale (source `clamp()` proportions; exact tokens in the detail file): pixel-hero 48–128px Tektur 900 (cover/CTA only), display 32–64px 700, headline 24–45px 700 (the section workhorse — default when unsure), subhead 17.6–24px 700, stat-number 32–56px 900; body 14.4–18.4px, hero-tagline 14.4–19.2px, quote-body 17.6–25.6px; label-pill 12px Space Mono 700, label-eyebrow 13.6px, badge/chart-label/date-chip 11.2px, chart-value 12px 700, counter 12.8px.

Signature treatments are non-optional: every pixel-hero carries `text-shadow: 4px 4px 0 neon-yellow, 8px 8px 0 deep-navy` on cyan text; every stat numeral carries `3px 3px 0 deep-navy`; every label pill is Space Mono 12px at 0.2em tracking in the navy pill (never a plain text eyebrow); every chart value and axis label is Space Mono.

## Layout and Persistent Chrome

Source proportions: slide padding `3vh 4vw`, inner content capped at 1200px and centered while the background fills the stage; card padding 32×40px / 28px / 16×20px; grid gaps 32/24/16px. Translate these into stage coordinates under the fixed-stage policy.

Three chrome elements appear on every slide: a vertical **nav-dot rail** of 12×12 cyan-bordered hollow squares fixed at `right: 24px`, vertically centered (active dot gets an inner 8×8 cyan fill — square pips, not circles); a **slide counter** in Space Mono `01 / 10` format, fixed bottom-center on a semi-transparent dark-navy pill; and a **nav hint** `USE KEYS ↑ ↓`, Space Mono 11px at 50% opacity, bottom-right. The deck-wide cursor is `crosshair`.

## Atmosphere and Depth

Every slide carries the overlay stack: surface background (40px etched grid, cyan-on-navy or a colored variant) at the back; optional starfield (4–6px cyan/yellow/pink squares, 3s twinkle, dark surfaces only) and floating pixel particles (8px squares, 8s float, hero/CTA surfaces) at z-index 1, behind content at z-index 10; and above content, grain (SVG fractal noise, opacity 0.035) at z-index 49, CRT scanlines (4px stripes, multiply blend) at z-index 50, and CRT vignette glow at z-index 51 on dark surfaces only. Never omit the overlays, even on chart- or table-heavy slides — a slide without them looks like a wireframe. Animated elements (starfield, particles, chart-bar grow, counter rollup) respect `prefers-reduced-motion`; the overlays are not animated and stay on.

Depth is **stacked hard offset shadows**, zero blur, stepping down-right only — blurred or off-axis shadows do not exist here:

- **Three-step navy L-shape** (`4px 0`, `0 4px`, `4px 4px` deep-navy) on chart bars and small chrome.
- **Six-step button cascade**: three navy offsets at 4px, then three colored halo offsets at 8px (cyan button/yellow halo, or pink button/cyan halo). Buttons only. On hover the button translates +2/+2 and the shadow collapses to four steps, like a pixel key-press.
- **Two-layer text shadow** as above for Tektur display.
- **Cards**: `6px 6px 0 rgba(15,27,61,0.15)` for ordinary tier cards; featured tier is deep-navy fill with `8px 8px 0 neon-yellow` and a −12px lift.

**L-shaped corner brackets** (24×24, 4px stroke, top-left + bottom-right) replace rounded corners and full outlines on regions, cards, and stat tiles — two brackets imply the frame. On stat blocks and feature cards they sit inset at −2px so they break the cell edge. Border radius is effectively zero everywhere (only SVG donut geometry may be round); rounded buttons, cards, or pills break the aesthetic immediately. Borders are solid navy or neon — 2px (cards, badges, nav dots, stat frames), 3px (SVG chart axes), 4px (brackets, timeline nodes, quote-line, button bevel) — and dashed only for the timeline rail (16px-on/8px-off pixel dash).

## Components in Brief

Label pill (navy, neon Space Mono, universal eyebrow), pixel button (cyan/pink, six-step cascade), hero badge (outline-only yellow chip, clustered under hero titles), stat block (cyan-tinted glass tile, bracketed, numeral over pink mono label), feature card (frosted white glass, navy brackets, colored-grid surfaces), tier card (white, `+` glyph bullets; featured navy/yellow/lifted), quote-line (60×4 yellow rule, navy offset), timeline (square nodes on dashed rail, navy date chips, active node yellow), charts (cyan→pink→yellow, mono numerals, L-shadow bars), pixel face (120×120 square-feature mascot), and pixel landscape (navy mountains, opacity 0.3, CTA surfaces). Exact specs and implementation gaps are in the detail files.

## CJK Content

For Chinese/CJK decks, collapse the three Latin voices to **思源黑体 Noto Sans SC** via CDN (900 display/stat, 400 body, 500 HUD) and let weight plus the stacked shadows carry hierarchy; lean harder on overlays, grid, and brackets since no CDN Chinese pixel or mono face exists. Set letter-spacing 0, drop `uppercase`, raise line-height ~15–25%, use full-width punctuation with no trailing 。 on headlines, and keep 盘古之白 spacing. Full pairing, loading snippet, and adjustments are in the CJK detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/8-bit-orbit-tokens.md` — exact token YAML (colors, shadows, typography `clamp()` values, spacing, component specs). Open with `muse.read` when implementing CSS and exact values are needed.
- `~/workspace/custom-skills/frontend-slides/8-bit-orbit-components.md` — decorative element types in full (brackets, pill, badges, stat/feature/tier cards, button, quote-line, timeline, pixel face/landscape, bars, grid, overlays, nav dot) and known implementation gaps (Google Fonts fallback, JS-generated starfield/particles/landscape, hardcoded charts, fixed vignette/cursor/counter/bracket size). Open when building specific components or editing the source template's JS/CSS.
- `~/workspace/custom-skills/frontend-slides/8-bit-orbit-cjk-and-source-behavior.md` — CJK pairing, loading, universal adjustments, aesthetic compensation and gaps, plus source-template responsive/presenter/animation/print behavior (superseded for generation by the fixed-stage policy). Open for Chinese/CJK decks or when source behavior is needed.
