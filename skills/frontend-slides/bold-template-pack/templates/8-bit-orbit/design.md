---
version: alpha
name: 8-Bit Orbit
description: Retro-futuristic pixel-art presentation system — 16-bit arcade nostalgia with editorial discipline. Tektur display, Chakra Petch body, Space Mono HUD labels. Deep cosmic navy lit by cyan, hot pink, and yellow neons plus soft lavender. Depth from stacked hard offset shadows in 4px increments, CRT scanlines, grain, vignettes, animated starfields — between an arcade cabinet and a Tron-era boardroom, as if it just booted up.

colors:
  dark-void: "#0A0E27"
  deep-navy: "#0F1B3D"
  neon-cyan: "#5EDCF4"
  neon-pink: "#F0A6CA"
  neon-yellow: "#F4D03F"
  soft-lavender: "#E2D5F2"
  white: "#FFFFFF"

shadows:
  pixel-stack-cyan-yellow: "4px 0 0 0 {colors.deep-navy}, 0 4px 0 0 {colors.deep-navy}, 4px 4px 0 0 {colors.deep-navy}, 8px 4px 0 0 {colors.neon-yellow}, 4px 8px 0 0 {colors.neon-yellow}, 8px 8px 0 0 {colors.neon-yellow}"
  pixel-stack-pink-cyan: "4px 0 0 0 {colors.deep-navy}, 0 4px 0 0 {colors.deep-navy}, 4px 4px 0 0 {colors.deep-navy}, 8px 4px 0 0 {colors.neon-cyan}, 4px 8px 0 0 {colors.neon-cyan}, 8px 8px 0 0 {colors.neon-cyan}"
  pixel-l-shape: "4px 0 0 0 {colors.deep-navy}, 0 4px 0 0 {colors.deep-navy}, 4px 4px 0 0 {colors.deep-navy}"
  pixel-text-shadow: "4px 4px 0 {colors.neon-yellow}, 8px 8px 0 {colors.deep-navy}"
  pixel-text-shadow-small: "3px 3px 0 {colors.deep-navy}"
  card-offset: "6px 6px 0 rgba(15, 27, 61, 0.15)"
  card-featured: "8px 8px 0 {colors.neon-yellow}"

typography:
  pixel-hero: {fontFamily: "'Tektur', cursive", fontSize: "clamp(48px, 10vw, 128px)", fontWeight: 900, lineHeight: 1.05, letterSpacing: 0.04em}
  display: {fontFamily: "'Tektur', cursive", fontSize: "clamp(32px, 5vw, 64px)", fontWeight: 700, lineHeight: 1.15}
  headline: {fontFamily: "'Tektur', cursive", fontSize: "clamp(24px, 3.5vw, 45px)", fontWeight: 700, lineHeight: 1.15}
  subhead: {fontFamily: "'Tektur', cursive", fontSize: "clamp(17.6px, 2vw, 24px)", fontWeight: 700, lineHeight: 1.15}
  stat-number: {fontFamily: "'Tektur', cursive", fontSize: "clamp(32px, 4vw, 56px)", fontWeight: 900, lineHeight: 1}
  body: {fontFamily: "'Chakra Petch', sans-serif", fontSize: "clamp(14.4px, 1.2vw, 18.4px)", fontWeight: 400, lineHeight: 1.7}
  hero-tagline: {fontFamily: "'Chakra Petch', sans-serif", fontSize: "clamp(14.4px, 1.5vw, 19.2px)", fontWeight: 400, lineHeight: 1.8}
  quote-body: {fontFamily: "'Chakra Petch', sans-serif", fontSize: "clamp(17.6px, 2.2vw, 25.6px)", fontWeight: 500, lineHeight: 1.8}
  label-pill: {fontFamily: "'Space Mono', monospace", fontSize: 12px, fontWeight: 700, lineHeight: 1, letterSpacing: 0.2em, textTransform: uppercase}
  label-eyebrow: {fontFamily: "'Space Mono', monospace", fontSize: 13.6px, fontWeight: 400, lineHeight: 1, letterSpacing: 0.3em, textTransform: uppercase}
  badge: {fontFamily: "'Space Mono', monospace", fontSize: 11.2px, fontWeight: 400, lineHeight: 1, letterSpacing: 0.1em, textTransform: uppercase}
  chart-value: {fontFamily: "'Space Mono', monospace", fontSize: 12px, fontWeight: 700, lineHeight: 1}
  chart-label: {fontFamily: "'Space Mono', monospace", fontSize: 11.2px, fontWeight: 400, lineHeight: 1, letterSpacing: 0.05em}
  date-chip: {fontFamily: "'Space Mono', monospace", fontSize: 11.2px, fontWeight: 400, lineHeight: 1}
  counter: {fontFamily: "'Space Mono', monospace", fontSize: 12.8px, fontWeight: 400, lineHeight: 1, letterSpacing: 0.15em}

spacing:
  pixel-unit: 4px
  pad-slide-y: "3vh"
  pad-slide-x: "4vw"
  pad-card-lg: "32px 40px"
  pad-card-md: "28px"
  pad-card-sm: "16px 20px"
  gap-grid-lg: 32px
  gap-grid-md: 24px
  gap-grid-sm: 16px
  content-max-width: 1200px

canvas: {width: 100vw, height: 100vh}

components:
  label-pill: {background: "{colors.deep-navy}", color: "{colors.neon-yellow}", padding: "6px 14px", fontFamily: "'Space Mono', monospace", fontSize: 12px, fontWeight: 700, letterSpacing: 0.2em, textTransform: uppercase}
  pixel-button: {background: "{colors.neon-cyan}", color: "{colors.deep-navy}", padding: "16px 36px", fontFamily: "'Tektur', cursive", fontWeight: 700, letterSpacing: 0.08em, textTransform: uppercase, boxShadow: "{shadows.pixel-stack-cyan-yellow}"}
  pixel-corner-bracket: {width: 24px, height: 24px, borderWidth: 4px}
  feature-card: {background: "rgba(255, 255, 255, 0.15)", backdropFilter: "blur(8px)", padding: "32px 24px", border: "2px solid rgba(15, 27, 61, 0.2)"}
  stat-block: {background: "rgba(94, 220, 244, 0.08)", border: "2px solid rgba(94, 220, 244, 0.2)", padding: "32px 16px"}
  bar-track-light: {height: 32px, background: "rgba(15, 27, 61, 0.1)"}
  bar-vertical: {background: "{colors.neon-cyan}", boxShadow: "{shadows.pixel-l-shape}"}
  timeline-node: {width: 24px, height: 24px, background: "{colors.neon-cyan}", border: "4px solid {colors.deep-navy}"}
  timeline-rail: {width: 4px, background: "repeating-linear-gradient(to bottom, {colors.deep-navy} 0px, {colors.deep-navy} 16px, transparent 16px, transparent 24px)"}
  date-chip: {background: "{colors.deep-navy}", color: "{colors.neon-cyan}", padding: "2px 10px", fontFamily: "'Space Mono', monospace", fontSize: 11.2px}
  hero-badge: {border: "2px solid {colors.neon-yellow}", color: "{colors.neon-yellow}", padding: "8px 16px", fontFamily: "'Space Mono', monospace", fontSize: 11.2px, letterSpacing: 0.1em, textTransform: uppercase}
  bg-grid: {backgroundColor: "{colors.dark-void}", backgroundImage: "linear-gradient(rgba(94, 220, 244, 0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(94, 220, 244, 0.07) 1px, transparent 1px)", backgroundSize: "40px 40px"}
  scanlines: {background: "repeating-linear-gradient(0deg, transparent 0px, transparent 2px, rgba(10, 14, 39, 0.04) 2px, rgba(10, 14, 39, 0.04) 4px)", mixBlendMode: multiply}
  grain: {opacity: 0.035}
  crt-glow: {background: "radial-gradient(ellipse at center, transparent 50%, rgba(10, 14, 39, 0.25) 100%)"}
  starfield: {description: "4-6px cyan/yellow/pink squares, 3s twinkle, dark surfaces only"}
  pixel-particles: {description: "Floating 8px colored squares, 8s float, hero/CTA surfaces"}
  nav-dot: {width: 12px, height: 12px, border: "2px solid {colors.neon-cyan}", background: transparent}
  quote-line: {width: 60px, height: 4px, background: "{colors.neon-yellow}", boxShadow: "4px 4px 0 {colors.deep-navy}"}
---

## Frontend Slides Fixed-Stage Policy

When used by the `frontend-slides` skill, generate a **fixed 1920×1080 stage** scaling uniformly to the viewport: 16:9 on every screen including phones, letter/pillarboxing allowed, no mobile reflow. This overrides any source-template responsive behavior below — treat `100vw`/`100vh`/`vw`/`vh`/`clamp()` values as proportions to translate into stage coordinates, not live rules. Use `deck-stage.js` or an equivalent inline scaler (one transform), and verify screenshots for text overflow and panel overlap.

## Overview

Retro-futuristic pixel-art system built on the **4-pixel unit**: shadow offsets, borders, corner brackets, label heights all resolve to multiples of 4px, as if rasterized on an old CRT and dragged into HTML. **Density: moderately dense, atmospherically loaded** — clean unaccompanied surfaces read as broken/generic; always layer scanlines, grain, vignette, particles, colored grid. Inside content regions keep breathing room (24–32px card gaps, heavy stat-tile padding, dominant hero text): typically one display moment plus a small constellation (badges, labels, a chart, a small grid) on a fully decorated background.

## Colors

- **Dark Void** `#0A0E27` — deepest ground, `<body>` and dark-grid base; black-with-blue-bias under the vignette.
- **Deep Navy** `#0F1B3D` — structural: shadow stacks, label fills, dark cards, button text on neon, chart bar text. Ground vs. figure against dark-void.
- **Neon Cyan** `#5EDCF4` — primary glow: dark-surface headlines, primary button, stat numerals, primary chart bars, timeline nodes, nav dots, corner brackets, dark grid lines at 7%.
- **Neon Pink** `#F0A6CA` — warm accent: colored surface ground, secondary button/bars, pixel-avatar mouth, tertiary brackets.
- **Neon Yellow** `#F4D03F` — high-key alert: button/featured-card shadow halos, active timeline node, hero badges, label-pill text, quote-line, text-shadow layer 1.
- **Soft Lavender** `#E2D5F2` — calm pastel surface for reprieve slides, same etched-navy grid.
- **White** `#FFFFFF` — text on dark/neon only, never a slide background.

Surfaces alternate dark navy (cyan grid, white text, neons glowing in front) with colored pink/cyan/lavender grids (navy text, low-opacity navy lines); neons should feel illuminated, not printed. Defaults: surface = dark-void + 40px cyan grid + scanlines/grain/crt-glow; headline cyan on dark, deep-navy on colored grids (neon on neon is illegible); body `rgba(255,255,255,0.7)` on dark, `rgba(15,27,61,0.75)` on colored; label pill navy/yellow (text may swap to cyan/pink on colored grids if contrast holds); callout/stat accent cyan; chart order cyan → pink → yellow; bracket cyan. Softer/warmer slide: navy-on-pink, navy-on-cyan, or navy-on-lavender grid — relationship inverts, typographic rules unchanged. Neons are for headlines, stats, rules, label fills — never body text. No fourth neon.

## Typography

Three faces, locked roles, never substitute or cross-mix: **Tektur** display (hero, headlines, stat numerals, quote marks, large numerals — chunky semi-pixel grotesque; Inter/Roboto/Space Grotesk breaks it), **Chakra Petch** body (paragraphs, taglines, quote bodies; reads cleanly at 14–22px), **Space Mono** HUD only (labels, captions, badges, chart values/axes, dates, counters — mono + wide tracking reads as system readout, not caption).

Scale (frontmatter tokens): pixel-hero 48–128px/900 cover-CTA only; display 32–64/700 section opener; headline 24–45/700 section workhorse (default when unsure); subhead 17.6–24/700 card/region title; stat-number 32–56/900; body 14.4–18.4/400; hero-tagline 14.4–19.2/400; quote-body 17.6–25.6/500; label-pill 12/700; label-eyebrow 13.6/400 standalone; badge 11.2; chart-value 12/700; chart-label 11.2; date-chip 11.2; counter 12.8.

Non-optional treatments: every pixel-hero carries `4px 4px 0 yellow, 8px 8px 0 navy` on cyan; every stat numeral `3px 3px 0 navy`; every Space Mono element uppercase with wide tracking (0.05em chart labels, 0.08–0.2em pills/badges, 0.3em standalone eyebrows; sentence-case mono does not exist); Tektur keeps native/slight-positive spacing (+0.04em hero, never negative); Chakra Petch line-height ≥1.6, sentence-case, no letter-spacing, left-aligned; label pill always Space Mono 12px/0.2em. Italic never in display/body (only implicit tilt on pixel-art decorative elements). Tektur left-aligned/planted, centered only on hero/CTA titles.

## Layout & Atmosphere

Pixel unit: borders 2/4px, shadow offsets 4/8px, brackets 24×24/4px stroke, grid 40px, card padding multiples of 8 (16/24/32/48). Source proportions: padding `3vh 4vw`, content max-width 1200px centered (translate to stage coordinates per policy above).

Every slide, z-order: (1) surface grid, (2) starfield/particles z-1 inside surface, (3) `.slide-content` z-10, (4) grain z-49 opacity 0.035, (5) scanlines z-50 multiply, (6) CRT vignette z-51 dark surfaces only. This stack is the identity — without it a slide looks like a wireframe; never omit it, even on chart/table slides.

Persistent chrome: nav-dot rail (12×12 cyan-bordered squares, fixed `right:24px`, vertically centered, active inner 8×8 cyan fill); slide counter Space Mono `01 / 10`, fixed `bottom:24px` centered, dark-navy semi-transparent pill; nav hint `USE KEYS ↑ ↓`, Space Mono 11px 50% opacity, `bottom:24px right:24px`; cursor `crosshair` deck-wide.

## Depth, Shapes, Components

Depth = **stacked hard offset shadows, zero blur, down-right in 4px steps only** (no blurred, left, or upward shadows): three-step navy L-shape (chart bars, small chrome); six-step button cascade — three navy at 4px, three colored halo at 8px (buttons only; pink variant = pink body/cyan halo); two-layer text-shadow (display; the only colored text shadow is the yellow→navy cascade). Cards: `6px 6px 0 rgba(15,27,61,0.15)` normal, `8px 8px 0 yellow` featured with `-12px` lift.

Radius effectively zero — no rounded buttons/cards/pills (border-radius only for SVG donut geometry); nav dots are square pips, pixel-face features square/rectangular. Borders solid navy/neon: 2px cards/badges/nav/stat frames, 3px SVG chart axes, 4px brackets/timeline nodes/quote-line/button bevel; dashed only the timeline rail (16px on/8px off).

Signature components (full specs in Detail Files): L corner brackets top-left+bottom-right replace rounded corners/full outlines on regions, cards, stat tiles; navy label pill as universal eyebrow (never plain text eyebrow); cyan pixel button with cascade shadow; frosted feature cards on colored grids, cyan-glass stat blocks on dark; outline hero badges in clusters; quote-line, timeline nodes/date chips, tier cards, pixel face/landscape. Pair navy ground with at least one neon glow per region — pure navy reads as dead screen. Animated starfields/particles wallpaper dark hero/CTA surfaces — ambient atmosphere, not decoration.

## CJK Content (summary)

Use 思源黑体 Noto Sans SC as the single family (900 display/stat, 400 body, 500 labels; Latin glyphs built in — one font per sentence, no mid-sentence fallback). Line-height +15–25% (body 1.75–1.85, display 1.15–1.25), letter-spacing 0, no uppercase, full-width punctuation, no trailing 。 on headlines, 盘古之白 spacing around Latin/digits. No Chinese pixel/mono CDN face exists, so compensate with the stacked text-shadow, all atmospheric overlays, and label pills at weight 500/0 tracking/10–11px. Full pairing, loading snippet, and gaps: Detail Files.

## Iteration Checklist

1. New slide: full overlay trio (crt-glow dark only) + 40px etched grid. Never skip.
2. Display Tektur, body Chakra Petch, labels/badges/counters/chart values Space Mono — no role crossing, no substitution.
3. Headline cyan on dark / navy on colored, hero scale with stacked text-shadow; stat numerals with small shadow.
4. Eyebrow = label pill (navy, yellow Space Mono 12px/0.2em/uppercase).
5. Cards/regions get opposite-corner L brackets, not full outlines.
6. Every measurement snaps to 4px; every shadow hard-edged (button cascade / card 6-or-8 / text two-layer).
7. Charts cycle cyan → pink → yellow, Space Mono numerals/labels.
8. Warmer/softer = pink/cyan/lavender grid variant, typographic rules intact.
9. Animated elements (starfield, particles, chart-bar grow, counter rollup) respect `prefers-reduced-motion`; atmospheric overlays are not animated and stay on always.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/8-bit-orbit-components.md` — every decorative/component type in full (brackets, pills, badges, stat/feature/tier cards, button hover, timeline, pixel face/landscape, bars, grid/overlay CSS, nav dots) and known implementation gaps (Google Fonts fallback, JS-generated starfield/charts/landscape, fixed vignette/cursor/counter/bracket size). Open with `muse.read` when building specific components or editing source JS/CSS.
- `~/workspace/custom-skills/frontend-slides/8-bit-orbit-cjk-and-source-behavior.md` — full CJK pairing/loading/adjustments/gaps, plus source-template responsive scaling, breakpoints, presenter keys/swipe/wheel, animation triggers, and print behavior (superseded for generation by the fixed-stage policy). Open with `muse.read` for Chinese decks or source-behavior questions.
