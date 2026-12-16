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

This policy outranks any source-template responsive behavior. If the original template was viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS. `{colors.pink}`-style references below resolve against the frontmatter above and that token file.

## Overview

Pink Script is a **nocturnal couture editorial system**: a deep warm-black surface lit from the upper-left by a radial ellipse (`radial-gradient(ellipse 90% 70% at 30% 30%, #1A1218 0%, #0A0709 55%, #050306 100%)`, fading to near-black lower-right — a studio softbox catching one corner of a magazine spread), a film-grain overlay (`.slide::before`, fractalNoise SVG data URI, baseFrequency 0.9, 2 octaves, opacity 0.08, screen blend), and a 1px hairline interior frame (`.slide::after`, paper-blush at 14%, inset 36px). All three on every slide, non-optional; without any one the system collapses into flat dark UI.

Three type voices: **DM Serif Display** (weight 400 only — its sole weight) carries every editorial moment, 32px table labels to 600px section numerals; **Inter at weight 300** carries body, leads, descriptions, captions; **JetBrains Mono** (400) carries labels, kickers, page numbers, axis tags, runners, footers — always uppercase, ≥0.08em tracking.

**Hot fuchsia pink `#ED3D8C` is the single chromatic accent**: script titles, kickers, chart lines, pill borders, inline `<em>` switches, callout numerals, rules, and the halo glow behind hero scripts. Paper-blush `#F5EDF1` is the ink color for headlines and copy; muted paper (55%) is secondary text; hairline paper (14%) is separators and the frame. Never introduce a second chromatic accent — the identity is monochromatically pink.

Depth is atmospheric, never structural: the lit gradient, the grain, and the pink halo text-shadow on hero scripts. Zero box-shadows, zero drop shadows on cards or panels; a "card" is a border or left-rule sitting flat.

**Density: sparse-medium, one hero moment.** One oversized script takes 60–70% of the canvas; 2–4 small fragments (runner, kicker, paragraph, footer) orbit in generous negative space. Multiple equally-weighted regions break the late-night magazine feeling. Exceptions, denser by design because their purpose is reference: stats (5 stat rows side-by-side), comparison matrix (full grid), system slide (multiple panels). Process and TOC slides are populated but hierarchical — giant script header, smaller rows beneath.

## Colors

- **Ink Deep** `#060507` — base surface, near-black with a faint warm shift, under the radial gradient.
- **Ink Violet** `#0F0D11` — lifted dark with violet cast; reserved alternate, rarely used.
- **Paper Blush** `#F5EDF1` — warm off-white with pink undertone; primary editorial text, QR-tile background, secondary highlight surface. Reads as paper, not pure white.
- **Pink** `#ED3D8C` — the accent (uses above). **Pink Light** `#FF66A8` and **Pink Deep** `#B81D67` are defined but unused/reserved.
- **Line Pink** `rgba(237,61,140,0.32)` — table row dividers, chart axis lines.
- **Mute Paper** `rgba(245,237,241,0.55)` — muted body and metadata. **Hair Paper** `rgba(245,237,241,0.14)` — interior frame, dim pill borders, TOC dividers.

Defaults: hero script headline pink, ink headline paper-blush; body paper-blush, muted lead mute-paper; runner/footer/metadata mute-paper (runner brand pink, below); soft rule pink at 45% opacity, muted hairline hair-paper; default pill is the pink outline; chart primary is a pink line, secondary muted paper-blush dashed. Never render pink text on a paper-blush surface — the contrast inverts and reads as a typo.

## Typography

Loaded faces: DM Serif Display 400 (italic not loaded), Inter 300/400/500/600, JetBrains Mono 400/500. Registers: DM Serif is editorial/perfume-magazine/couture; Inter 300 is calm, contemporary, neutrally elegant; JetBrains Mono is archival boutique-catalog, edition-numbered. Body is always Inter 300 — 400 is a different tone, bold breaks the calm prose voice. No italic letterforms, no underline; `<em>` is repurposed as the pink color switch. DM Serif has no bold, so hierarchy is size alone; choose size by the slide's hero moment, not a fixed scale.

Size ladder (exact tokens, line-heights, tracking in the tokens detail file): section mega numeral **600**, hero script **540**, large script **360**, cover script **280**, TOC script **220**, process headline **156**, CTA headline **140** (paper-blush), content/stat/matrix headline **132** (pink script-sm; paper-blush serif-h2 also 132), chart callout numeral **120**, stat figure **116**, quote **92**, chart headline **90**, section supporting headline **88**, TOC numeral **64**, TOC title **56**, quote attribution **48**, process step heading **38**, matrix row label **32** — all DM Serif Display 400. Body **24** Inter 300 (default paragraph), muted lead/description **22**, TOC description 24 muted. Mono: runner/footer **24**, kicker **22 pink**, label 22 paper-blush, cover preamble **28 at 0.42em tracking**, pill **16** — all uppercase, 0.14em tracking unless noted (pill 0.08em).

Defaults when unsure — the canonical rhythm: **22px pink kicker + 132–156px DM Serif headline (one `<em>` word in pink if needed) + 22–24px Inter 300 paragraph in muted paper-blush.** Cover headline 280, section numeral 600, stat figure 116 with a ~36px paper-blush `<sup>` unit suffix (%, ×, M, slight top-padding offset).

Signature treatments, non-optional for their element type:

- Hero scripts (≥280px) carry the pink halo: `text-shadow: 0 0 80px rgba(237,61,140,0.18)`; section mega numerals `0 0 120px rgba(237,61,140,0.22)`. This glow is the only "shadow" in the system.
- Script is always pink; DM Serif in another color is a serif headline, not script. Paper-blush headlines may switch one word to pink via `<em>` (font-style normal).
- Every DM Serif headline gets `padding-bottom: .1em` (`.12em` for the largest script) for descender compensation.
- All mono is uppercase with ≥0.08em tracking (chrome/labels mostly 0.12–0.18em).
- Kicker always pink, above every primary headline. Runner brand (left) always pink, right-side meta muted. Footer page-position is paper-blush with pink `<em>` on the current number: `<em>03</em> / 09`.

Never set body copy in DM Serif or display headlines in Inter; swapping voices collapses the register.

## Layout and Chrome

Fixed 1920×1080 canvas inside `<deck-stage>`; pixel-fixed sizes, stage scales proportionally. Mostly absolute positioning; standard content area `inset: 140px 60px` (140 top/bottom reserve for chrome, 60 side margins; frame inset 36 — full anchor table in the tokens detail file).

Every slide: **top runner** at 60px top/sides, JetBrains Mono 24px/0.14em uppercase — brand left in pink, section/chapter tag right in muted paper-blush. **Bottom footer** at 60px bottom/sides, same mono — source/confidentiality left, page-position right (pink `<em>` current number). **Hairline frame** inset 36px, unconditional.

## Shapes, Borders, Components

**Zero border-radius everywhere** — cards, panels, table cells, QR tiles, and pills (rectangles despite the name). The only round element is the chart-callout circle marker (SVG `<circle>`).

Borders are only ever 1px: hair-paper (frame, TOC dividers, footer separators), solid pink (pill outlines, callout-rail left border, process step top border), line-pink 32% (table dividers, chart axes), dashed pink at 18% (chart grid). Never 2px+, never a rule color outside pink and paper. Rules: pink-rule 1px pink at 45% opacity; hair-rule 1px paper-blush at 25% opacity (the frame/TOC hairlines use the 14% hair-paper token).

- **Hero script title** — DM Serif 220–600px pink, `padding-bottom: .1em`, halo at 280px and above. **Paper-blush serif headline** — 88–140px, optional pink `<em>` word.
- **Callout rail** — 1px pink left border, padding-left 24px, right-aligned content; anchors a stat/callout/chapter note beside a chart or content region.
- **Stat row** — grid `240px 1fr`, large pink serif figure (paper-blush `<sup>` unit) left, mono label + Inter description right, 1px hair-paper border-bottom, padding-bottom 16px.
- **Pills** — mono 16px uppercase 0.08em, padding 6px 14px: outline (1px pink border, pink text; default), solid (pink fill, ink-deep text, weight 500; affirmative/featured), dim (hair-paper border, mute-paper text; de-emphasized).
- **QR tile** — 180×180 paper-blush square, 12px padding, SVG QR inside; the only large light surface, a "ticket" on the CTA slide.
- **Chart** — primary 3px solid pink line; secondary 2px paper-blush dashed; no third color. Inflection point: 9px solid pink circle, 18px hollow ring at 50% opacity, vertical dashed line to the axis. Callout: 120px pink serif numeral with 0.5em paper unit suffix, mono label, 22px muted Inter description, held by a callout rail right of the chart.
- **Process step** — column with 1px solid pink top border, 96px pink serif numeral, 38px paper-blush serif heading, Inter description; 24px gaps, small 24px pink right-arrow glyph between steps.
- **Matrix table** — 4-column grid, first column 32px paper-blush serif labels, header row pink, cells Inter 22px/300 padding 16px 24px with line-pink row dividers and no vertical borders; the "our" column/row washed `rgba(237,61,140,0.08)`.

## CJK Content

Chinese display is **思源宋体 Noto Serif SC weight 900** — DM Serif's single weight is visually heavy, and 900 is its CJK equivalent; 400/500/700 disappear against the dark pink-glow surface. 站酷小薇体 ZCOOL XiaoWei (400) only for genuinely delicate accents at 400px+ (single pull-quote, hairline divider title, cover wordmark); too thin at 40–200px. Body is Noto Serif SC 400 (Inter 300 does not transfer; lightness comes from size and mute-paper), labels/chrome Chinese text Noto Sans SC 400 at the same size with letter-spacing 0 and no uppercase — pure Latin chrome (brand, `01 / 09`) keeps JetBrains Mono. Strategy A stacks: `"DM Serif Display, 'Noto Serif SC', serif"` with explicit `font-weight: 900` on the Chinese run, `"Inter, 'Noto Serif SC', system-ui, sans-serif"`, `"JetBrains Mono, 'Noto Sans SC', monospace"`. The pink halo, `<em>` pink switch, gradient, grain, frame, rail, stat row, and matrix all transfer unchanged. Full pairing table, font-loading link, and universal CJK adjustments are in the CJK detail file; open it before any Chinese deck.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/pink-script-tokens.md` — exact frontmatter tokens (colors, aliases, all 26 typography tokens, spacing, canvas, all component specs), the full type-scale table with per-token use, and the padding/anchoring table. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/pink-script-cjk.md` — full CJK pairing table, Strategy A font stacks, font-loading link, universal CJK adjustments, aesthetic notes, and the known DM Serif weight-900/XiaoWei gap. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/pink-script-source-behavior.md` — presenter behavior (deck-stage navigation), print/PDF notes (halo and grain may render inconsistently), and known gaps (deck-stage.js dependency, feTurbulence Safari/PDF rendering, fixed halo blur at scale extremes, inactive reserved tokens, non-scannable hand-coded QR, manual chart polyline coordinates, hardcoded cover `padding-left: 180px`, runner/footer `nowrap` overflow, hardcoded matrix highlight wash). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
