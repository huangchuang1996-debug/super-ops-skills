---
version: alpha
name: Pink Script (After Hours)
description: A nocturnal couture editorial system rendered in hot fuchsia ink on dim warm-black paper, with a soft film-grain overlay and a hairline interior frame. DM Serif Display carries every script and editorial moment at sizes up to 600px; Inter at weight 300 carries the body voice; JetBrains Mono carries the boutique-catalog metadata. The aesthetic borrows from glossy fashion magazine spreads, late-night perfume advertising, and the editorial pages of high-end zines — closer to a Maison's seasonal lookbook than a startup deck.
colors:
  ink-deep: "#060507"
  ink-violet: "#0F0D11"
  paper-blush: "#F5EDF1"
  pink: "#ED3D8C"
  pink-light: "#FF66A8"
  pink-deep: "#B81D67"
  line-pink: "rgba(237, 61, 140, 0.32)"
  mute-paper: "rgba(245, 237, 241, 0.55)"
  hair-paper: "rgba(245, 237, 241, 0.14)"
color-aliases:
  c-bg: ink-deep
  c-fg: paper-blush
  c-accent: pink
  c-line: line-pink
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If a source value is viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat it as a design proportion to translate into 1920×1080 stage coordinates, not a live responsive rule. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS. `{colors.pink}`-style references below resolve against the frontmatter above and that token file.

## Overview

Pink Script is a **nocturnal couture editorial system**: a deep warm-black surface lit from the upper-left, hot fuchsia script type, and generous negative space. Every slide carries three non-optional layers, and removing any one collapses it into flat dark UI:

1. **Lit surface** — `radial-gradient(ellipse 90% 70% at 30% 30%, #1A1218 0%, #0A0709 55%, #050306 100%)`. The off-center light source, like a studio softbox catching one corner of a magazine spread, is part of the identity.
2. **Film grain** — `.slide::before`, fractalNoise SVG data URI (`baseFrequency=0.9`, octaves=2), opacity 0.08, `mix-blend-mode: screen`. Photographic grain, not digital flatness.
3. **Hairline interior frame** — `.slide::after`, `inset: 36px`, 1px solid `{colors.hair-paper}`. The editorial border of every page.

**Density: sparse-medium with one hero moment.** One oversized script anchors the slide (60–70% of the canvas) and 2–4 small editorial fragments orbit it — a runner, a kicker, a paragraph, a footer. Multiple equally-weighted regions break the late-night magazine feeling. Exceptions, denser by design because their purpose is reference: the stats slide (5 stat rows), the comparison matrix (full-grid table), and the system slide (multiple panels). Process and TOC slides are populated but hierarchical: a giant script header dominates, smaller card rows orbit beneath.

Depth is atmospheric only — those three layers plus the pink halo text-shadow behind hero script (below). **Zero box-shadow on any element**; cards and panels sit flat, defined by a border or left rule, never elevated.

## Colors

Pink is the entire accent system and the only chromatic color in regular use. Don't introduce a second accent.

- **Ink Deep `#060507`** — base surface, near-black with a faint warm shift, under the radial gradient.
- **Ink Violet `#0F0D11`** — lifted dark with a violet cast; reserved alternate, rarely used.
- **Paper Blush `#F5EDF1`** — warm off-white with a pink undertone. Primary editorial text, QR-tile background, secondary highlight surface. Reads as paper, not pure white.
- **Pink `#ED3D8C`** — hot fuchsia. Script title, kicker, inline `<em>`, callout numerals, rules, chart line, pill outline, and the source color of the halo glow.
- **Pink Light `#FF66A8`** / **Pink Deep `#B81D67`** — defined but not used in current slide types; reserved.
- **Line Pink `rgba(237,61,140,0.32)`** — table row dividers, chart axis lines.
- **Mute Paper `rgba(245,237,241,0.55)`** — muted body text and metadata.
- **Hair Paper `rgba(245,237,241,0.14)`** — interior frame, dim pill borders, TOC row dividers.

Defaults: hero script headline in pink; an editorial headline that should read as ink (not highlight) in paper-blush; body paper-blush, muted lead/description mute-paper; soft rule pink at 45% opacity, muted hairline hair-paper; pill outline state; chart pink line primary, muted paper-blush dashed secondary. Never render pink text on a paper-blush surface — the contrast inverts and looks like a typo.

## Typography

Three voices, never swapped — switching any one collapses the register:

- **DM Serif Display** (weight 400 only; no bold, italic not loaded) — every editorial/display moment, 32px table labels to 600px section numerals. Editorial, perfume-magazine, late-night couture. Hierarchy is by size alone — the serif scales freely across that range; choose the size by the slide's hero moment, not a fixed scale.
- **Inter** (loads 300/400/500/600) — body, leads, descriptions, captions, **always weight 300**; 400 reads as a different tone. Calm, contemporary, neutrally elegant.
- **JetBrains Mono** (loads 400/500, used at 400) — every label, kicker, page number, axis tag, runner, footer. **Always uppercase, tracking ≥0.08em** (chrome/labels 0.12–0.18em, cover preamble 0.42em). Archival, boutique-catalog, edition-numbered.

Signature treatments, non-optional where the element is used:

- **Script is pink by definition.** DM Serif Display in `{colors.pink}` is "script"; in paper-blush it is a serif headline. Hero scripts (≥280px) carry the halo: `text-shadow: 0 0 80px rgba(237,61,140,0.18)`, section-divider mega numerals `0 0 120px rgba(237,61,140,0.22)` — light bleed of neon-saturated type on photographic paper. This is the only "shadow" in the system; it is a glow, not a drop shadow.
- **`<em>` inside a paper-blush serif headline switches that word to pink**, font-style normalized upright. The primary headline emphasis; italic letterforms and underline are not used.
- **`<sup>` inside a stat figure** renders ~36px paper-blush with a slight top offset — unit suffixes (%, ×, M).
- **Every DM Serif Display headline gets `padding-bottom: .1em`** (`.12em` for the largest script) so descenders align on the visual baseline.
- **Kicker always pink**; runner brand (left) always pink, right-side meta mute-paper; page-position footer paper-blush with the current number in pink `<em>`: `<em>03</em> / 09`.

Canonical rhythm when unsure: 22px pink kicker + 132–156px DM Serif Display headline (one `<em>` word in pink if emphasis is needed) + 22–24px Inter 300 paragraph in muted paper-blush. Defaults: content headline `script-sm` 132px, cover `script-cover` 280px, section numeral `script-section` 600px, body 24px, muted 22px, kicker 22px, runner/footer 24px, stat figure 116px.

Type scale (exact tokens, line-heights, and tracking in the detail file):

| Token | Size | Use |
|---|---|---|
| `script-section` | 600px DM Serif, pink | Section-divider mega numeral |
| `script-huge` | 540px DM Serif, pink | Hero script, feature display |
| `script-giant` | 360px DM Serif, pink | Large editorial script title |
| `script-cover` | 280px DM Serif, pink | Cover script title |
| `script-large` | 220px DM Serif, pink | TOC primary script |
| `script-med` | 156px DM Serif, pink | Process slide headline |
| `serif-cta` | 140px DM Serif, paper-blush | Closing CTA headline |
| `script-sm` / `serif-h2` | 132px DM Serif, pink / paper-blush | Stat- and matrix-slide headline / editorial h2 |
| `callout-num` (component) | 120px DM Serif, pink | Chart callout numeral |
| `serif-stat` | 116px DM Serif, pink | Stat row figure |
| `serif-quote` | 92px DM Serif, paper-blush | Quote body |
| `serif-chart-h` / `serif-section-h` | 90px / 88px DM Serif, paper-blush | Chart headline / section supporting headline |
| `serif-toc-num` / `serif-toc-title` | 64px pink / 56px paper-blush DM Serif | TOC row numeral / title |
| `serif-quote-attr` | 48px DM Serif, paper-blush | Quote attribution name |
| `serif-process-h` / `serif-matrix-label` | 38px / 32px DM Serif, paper-blush | Process step heading / matrix row label |
| `body` / `body-toc-desc` | 24px Inter 300, paper-blush / mute-paper | Paragraph / TOC row description |
| `body-muted` | 22px Inter 300, mute-paper | Muted lead and description |
| `mono-cover-pre` | 28px JetBrains Mono, 0.42em | Cover preamble |
| `mono-runner` | 24px JetBrains Mono, 0.14em | Runner and footer |
| `mono-kicker` / `mono-label` | 22px JetBrains Mono, 0.14em, pink / paper-blush | Kicker eyebrow / standard label |
| `mono-pill` | 16px JetBrains Mono, 0.08em | Pill text |

## Layout

Fixed 1920×1080 canvas inside a `<deck-stage>` component; all sizes pixel-fixed, the stage scales proportionally. Mostly absolute positioning, edge-anchored. Standard content area `inset: 140px 60px 140px 60px` (140px top reserve for runner + headline, 140px bottom for footer, 60px side margins); interior frame inset 36px.

Chrome on every slide, JetBrains Mono uppercase 24px at 0.14em tracking:

- **Top runner** — `top/left/right: 60px`. Brand name left, always pink (the persistent identity signal); section/chapter tag right, mute-paper.
- **Bottom footer** — `bottom/left/right: 60px`. Source/confidentiality left; page position right, current number pink via `<em>`.

## Shapes, borders, rules

**Zero border-radius on everything** — cards, panels, table cells, QR tiles, and pills (rectangles despite the name). The only round element is the chart-callout circle marker (SVG `<circle>`).

Borders and rules are 1px only — no 2px-or-thicker border or rule anywhere (chart lines, below, are the sole exception), and no rule color outside pink and paper:

- 1px hair-paper — interior frame, TOC row dividers, footer separators, stat-row dividers.
- 1px solid pink — pill outlines, callout-rail left border, process-step top border.
- 1px line-pink (32%) — table dividers, chart axes.
- 1px dashed pink at 18% — chart grid lines.
- Soft separators: pink rule (1px pink, opacity 0.45) or hair rule (1px paper-blush, opacity 0.25 — distinct from the 14% hair-paper dividers above).

## Components

- **Hero script title** — DM Serif Display 220–600px, pink, `padding-bottom: .1em`, halo glow at 280px and above. The defining moment of its slide.
- **Paper-blush serif headline** — DM Serif Display 88–140px; may switch one word to pink via `<em>`.
- **Pink kicker** — 22px JetBrains Mono uppercase pink eyebrow above a headline.
- **Callout rail** — 1px pink left border, `padding-left: 24px`, right-aligned content; anchors a stat, callout, or chapter explanation beside a chart or content region.
- **Stat row** — grid `240px 1fr`, 1px hair-paper bottom border, 16px bottom padding: large pink serif figure (paper-blush `<sup>` unit) left, mono label + muted Inter description right.
- **Pills** — 0-radius rectangles, mono 16px uppercase: outline (1px pink border, pink text, `6px 14px` padding; default), solid (pink fill, ink-deep text, weight 500; affirmative/featured), dim (hair-paper border, mute-paper text; de-emphasized).
- **QR tile** — 180×180px paper-blush square, 12px white padding around the SVG QR. The only large light-surface element; a "ticket" object on the CTA slide.
- **Chart callout** — 120px pink serif numeral with 0.5em paper-colored unit suffix, small mono label, 22px muted Inter description, anchored right of the chart by a callout rail.
- **Chart** — 3px solid pink primary line; 2px paper-blush dashed secondary; no third color. Inflection point: 9px solid pink circle, 18px hollow ring at 50% opacity, vertical dashed line to the axis.
- **Process step** — column with 1px solid pink top border, 96px pink serif numeral, 38px paper-blush serif heading, Inter description; steps 24px apart, connected by a 24×24px pink right-arrow SVG.
- **Matrix table** — 4-column grid, first column 32px paper-blush serif labels, header row pink, cells Inter 300 22px `16px 24px` padding with 1px line-pink row dividers and no vertical borders; the highlighted row variant (`matrix-cell-us`, marking the "our" column) tinted `rgba(237,61,140,0.08)`.

## Rules

- Don't put body copy in DM Serif Display or display headlines in Inter, and don't substitute a second display face.
- Don't use blurred shadows anywhere (the hero halo glow is the only shadow-like effect), don't round anything, and don't add a second chromatic accent — red, blue, or green breaks the monochromatically pink identity.
- Don't crowd a slide with multiple equally-weighted regions; one hero moment dominates, outside the denser reference exceptions in Overview.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: display **思源宋体 Noto Serif SC weight 900** (non-negotiable — DM Serif Display's single weight is visually heavy, and 400/500/700 Chinese disappears against the pink glow and dark paper); 站酷小薇体 ZCOOL XiaoWei 400 only for genuinely delicate accents at 400px+ (too thin at 40–200px); body Noto Serif SC 400 (Inter 300 does not transfer; lightness comes from size and mute-paper color); labels/runner Noto Sans SC 400, never forced monospace. Strategy A: append the CJK face after the Latin face in each token's `fontFamily` (`"DM Serif Display, 'Noto Serif SC', serif"` with `font-weight: 900` on the Chinese run, `"Inter, 'Noto Serif SC', system-ui, sans-serif"`, `"JetBrains Mono, 'Noto Sans SC', monospace"`), so Latin renders in its own face and CJK falls through. Adjustments: body line-height 1.75–1.85, display 1.15–1.25; letter-spacing 0 and no uppercase on CJK; full-width punctuation; no period on display headlines; Pangu spacing between CJK and Latin; one font per sentence. Pure-Latin chrome (brand name, `01 / 09`) keeps JetBrains Mono; Chinese chrome uses Noto Sans SC 400 at 24px, letter-spacing 0. The surface, grain, frame, pink halo (apply to every pink Chinese display moment), `<em>` pink switch (wrap one character or phrase), callout rail, stat row, and matrix cell all transfer unchanged.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/pink-script-tokens.md` — exact tokens: colors and aliases, all typography tokens (sizes, weights, line-heights, tracking), spacing, canvas, and the 19 component specs (surface gradient, grain, frame, runner, footer, rules, glows, callout rail, matrix cells, pills, QR tile, stat row, callout numeral, arrow glyph), plus the type-scale and padding/anchoring tables. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/pink-script-cjk.md` — full CJK pairing table, Strategy A mixed-content stacks, font-loading links, universal CJK adjustments, aesthetic notes (Noto Serif SC 900 vs ZCOOL XiaoWei, glow and `<em>` transfer, body/chrome handling), and the known CJK gap. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/pink-script-source-behavior.md` — presenter and print behavior of the `<deck-stage>` component, and known gaps (deck-stage dependency, grain in older Safari/PDF, single DM Serif weight, fixed glow blurs, inactive pink-light/pink-deep/ink-violet tokens, hand-coded non-scannable QR SVG, manual chart coordinates, hardcoded cover `padding-left: 180px`, runner/footer `nowrap` overflow, hardcoded matrix highlight wash). Open with `muse.read` when implementing navigation, exporting/printing, or diagnosing a limitation.
