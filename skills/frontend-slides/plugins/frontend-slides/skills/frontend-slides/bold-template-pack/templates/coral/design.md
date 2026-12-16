---
version: alpha
name: Coral
description: "A bold magazine-poster system that runs on three surface registers — coral fire, ink black, and warm cream — animated by Bebas Neue display caps and a constant 45° diagonal hatch pattern. Inter handles body copy; Bebas Neue handles every headline, stat, title, and meta-figure at heavy letter-spacing. The cultural reference is mid-century travel posters, Saul Bass film titles, and modern editorial sport magazines: solid color planes meeting at hard edges, oversized condensed caps as architectural elements, and a single coral hue used both as accent and as full-slide environment."
colors:
  coral: "#E85D5D"
  coral-dark: "#D44A4A"
  cream: "#F5F0E8"
  cream-dark: "#E8E0D4"
  black: "#1A1A1A"
  gray: "#6B6B6B"
  light-gray: "#B0B0B0"
  white: "#FFFFFF"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Coral's defining premise is **solid color planes meeting at hard edges**: a slide splits into a coral half + a cream half + an ink top-section, each region a flat solid color holding its own self-contained composition. There are no gradient transitions between regions; the meeting point of two colors is the layout. This is the populist counterpart to a refined editorial system — closer to a sports magazine cover than a literary catalogue.

**Density: medium-high, structured by region.** Each color region holds one self-contained composition (a column title with one body block, a stat tile with one label, a timeline line with five dots), and regions must feel fully populated within their boundary. A correctly composed slide pairs 2–3 substantive regions, each fully expressed. A slide feels broken when a coral region holds only a sparse fragment, or a cream region carries too many competing elements. An oversized decorative numeral at 12% opacity behind a region's primary title is the standard move to fill a region content alone doesn't occupy.

Depth is **flat with hard color edges** — no drop shadows, no rounded surfaces, no soft elevations. Hierarchy comes from solid region splits, accent borders (4px coral left, 5px coral top, 3px ink top, 4px ink horizontal), the 45° diagonal hatch on coral, and oversized decorative typography (background numerals at 12% opacity, giant quote marks at 35%).

## Colors

Three surfaces — coral, ink, cream — plus neutrals. Aliases: `bg` = cream, `ink` = black. Surfaces have no semantic mapping; choose by compositional balance and contrast, and don't add a fourth surface color or a second accent.

- **Coral `#E85D5D`** — the signature warm orange-red, vivid but not neon. Both *the* accent (4px sidebar left border, 5px card top border, 48px icon square, 80×4 accent line, 60×4 quote accent, timeline dot, chart primary series, hover fills, section eyebrows, stat numerals on cream) and an entire environment (full coral panel, cover top-section, coral gradient feature region, two-column left panel, quote left panel).
- **Coral Dark `#D44A4A`** — start stop of the 135° linear-gradient feature region (coral-dark → coral, the system's only intentional gradient), and the chart comparison/secondary series.
- **Cream `#F5F0E8`** — the warm canvas ("magazine paper"). Default slide background, cover bottom-section, info-bar surface, body text on ink, timeline-dot halo.
- **Cream Dark `#E8E0D4`** — slightly deeper cream for subtle region differentiation; defined but sparingly used.
- **Black `#1A1A1A`** — near-black ink. Headlines on cream, full-background ink register for quote and some feature slides, timeline line, title rule, decorative numeral/giant mark inside coral (at 12%/35% opacity).
- **Gray `#6B6B6B`** — body paragraphs on cream, meta labels, sidebar labels, card body copy, quote roles. Never headlines.
- **Light Gray `#B0B0B0`** — defined but sparingly used; tertiary text where gray is too strong.
- **White `#FFFFFF`** — card fills against coral or cream, item text on ink, translucent nav fills.

Defaults by surface:

- Headlines: ink on cream, **ink on coral (never white — ink-on-fire)**, cream on ink. Coral headlines on cream are allowed for emphasis; gray headlines never.
- Body: gray on cream, ink on coral (not white), cream on ink.
- Eyebrow/section label: coral on cream and ink, ink on coral. Coral-on-coral does not exist.
- Accent borders: coral. Chart series: coral primary, coral-dark comparison — no additional series colors.

## Typography

A **two-face hierarchy**, no third face: **Bebas Neue** (tall narrow condensed display, single weight 400) declares; **Inter** (humanist sans, 300/400/600/700) explains. Switching either face breaks the system. No italic, no underline; emphasis is weight, case, color, and surface inversion only.

- Bebas carries every headline, stat, column title, meta figure, bar title, card stat, sidebar value, and decorative numeral. Always native uppercase — sentence-case Bebas does not exist in this system — and always letter-spaced at least 1px (2px standard headlines, 4px hero title, 12px jumbo feature). Untracked Bebas reads as untreated.
- Inter carries every body paragraph, label, eyebrow, meta-label, attribution, role, and chart legend: 300 for pull-quote bodies (the system's voice break — personal rather than declarative, and its only Inter Light use), 400 body, 600 meta labels, 700 section eyebrows. Inter eyebrows, labels, and meta are uppercase with 2–4px tracking (section 4px, item/meta 3px, bar-meta 2px); sidebar-label and quote-role carry 1px tracking with no uppercase in their tokens. Sentence-case eyebrows break the register.
- Line-height: Bebas 0.9–1.0, Inter body 1.6–1.7. Display compression plus open body gives the magazine-poster rhythm.

Type scale (exact tokens in the detail file; sizes are source proportions per the fixed-stage policy):

| Token | Size | Use |
|---|---|---|
| `giant-mark` | clamp(140px, 20vw, 280px) Bebas | Decorative quote mark / character in coral at `rgba(0,0,0,0.35)` |
| `jumbo-feature` | clamp(80px, 15vw, 200px) Bebas, 12px tracking | Single dominant word filling a feature region |
| `background-numeral` | clamp(100px, 15vw, 200px) Bebas | Wallpaper numeral in coral at `rgba(0,0,0,0.12)`, behind the column title |
| `hero-title` | min(120px, 9vw, 13vh) Bebas, 4px tracking, lh 0.9 | Cover title, 3 lines; triple cap prevents overflow on short screens |
| `display-statement` | clamp(42px, 7vw, 100px) Bebas | Big declarative statement on cream |
| `stat-numeral` | clamp(48px, 7vw, 96px) Bebas | Hero stat figure |
| `section-headline` | clamp(40px, 6vw, 80px) Bebas | Primary section headline — the default primary text moment |
| `column-title` | clamp(36px, 5vw, 72px) Bebas | Column/panel title inside a region |
| `card-stat` | clamp(36px, 4vw, 56px) Bebas | Per-card stat figure |
| `bar-title` | clamp(28px, 4vw, 56px) Bebas | Info-bar title |
| `sidebar-value` | clamp(28px, 3vw, 48px) Bebas | Sidebar tile value |
| `card-title` | clamp(24px, 2.5vw, 36px) Bebas, lh 1.1, 1px tracking | Card title |
| `meta-figure` / `meta-date` | min(44px, 3.5vw, 5.5vh) / min(38px, 3vw, 4.8vh) Bebas | Cover meta value (location, date, brand) / date |
| `body-light` | clamp(20px, 2.5vw, 36px) Inter 300, lh 1.5 | Pull-quote body |
| `body` | clamp(15px, 1.4vw, 20px) Inter 400, lh 1.7 | Standard paragraph (default body size) |
| `item-text` | clamp(14px, 1.2vw, 18px) Inter 400 | Item body on ink |
| `card-text` / `body-sm` | clamp(13px, 1.1vw, 16px) Inter 400 | Card / compact body |
| `section-label` | 12px Inter 700, 4px tracking, uppercase | Section eyebrow (default label) |
| `item-label` / `meta-label` | 11px Inter 700 / 600, 3px tracking, uppercase | In-list eyebrow / cover meta label |
| `quote-attribution` | 14px Inter 600, 3px tracking, uppercase | Author below a pull quote |
| `bar-meta` | 12px Inter 400, 2px tracking, uppercase | Info-bar meta |
| `sidebar-label` / `quote-role` | 12px Inter 400, 1px tracking | Sidebar tile label / author role |

## Layout

**Multi-surface composition** is the primary move; the hard color boundary is the layout structure — no soft transitions, no gradients across a boundary, no rounded junction corners. Standard splits:

- `grid-template-rows: 32% 68%` — top accent strip + main body (cover).
- `grid-template-rows: 1fr auto` — large feature region + bottom info-bar.
- `grid-template-columns: 1fr 1fr` — equal vertical split (often coral left + ink right).
- `grid-template-columns: 40% 60%` — narrow accent column + wider content column (quote).
- Single surface — cream or ink whole canvas (statement, three-column, timeline).

Spacing proportions: pad-y clamp(40px, 6vh, 80px), pad-x clamp(40px, 8vw, 100px), pad-y-tight clamp(28px, 4.5vh, 60px) (cover bottom), pad-col clamp(32px, 4vw, 60px), gap-grid 32px (column grid), gap-md 40px (chart container), card-pad clamp(24px, 3vh, 40px), bar-pad clamp(24px, 4vh, 40px). No universal chrome bar; each slide is self-contained, navigation floats per page.

## Shapes, borders, and texture

Only two radius values: **50%** for true circles (nav dot 10px, nav arrow 44px, timeline node 20px) and **0** for everything else — regions, cards, sidebar tiles, icon squares, info-bars, accent lines are strict sharp rectangles.

Border weights: 5px coral top (cards), 4px coral left (sidebar tiles), 4px ink horizontal (timeline line), 4px cream ring (timeline-dot halo), 3px ink at 15% opacity (title rule), 2px translucent (nav dot/arrow: rgba(255,255,255,0.3–0.5) on dark/coral, rgba(26,26,26,0.2–0.4) on cream via the manually applied `.dark` variant).

**45° diagonal hatch** — the signature texture: `repeating-linear-gradient(45deg, transparent, transparent 20px, rgba(0,0,0,0.06) 20px, rgba(0,0,0,0.06) 40px)` as a `::before` overlay on coral regions, per region, not slide-level. Variants: −45° at 30/60px stride on the coral quote-left panel; 90° vertical at 60/62px stride in 10%-opacity black on coral gradient feature regions (the separate pattern overlay). All hatches stay at 6–10% opacity black.

## Components

- **Card (column-card)** — white rectangle, 5px coral top border as its only border, card-pad padding, no shadow/radius. Holds a 48px icon square, Bebas card-title, Inter card-text, coral card-stat at the bottom.
- **Sidebar item** — white rectangle, 4px coral left border only, 20px 24px padding; Bebas sidebar-value + Inter sidebar-label.
- **Icon square** — 48px solid coral square, no radius, one white Bebas glyph at 24px; the standard card mark.
- **Accent line** — 80×4 solid coral sub-headline rule; 60×4 for closing/section-divider and above a quote attribution (quote accent). Always coral, solid, sharp.
- **Title rule** — full-width 3px ink at 15% opacity beneath the cover hero title.
- **Info bar** — flex row spanning the region width, cream background, Bebas bar-title left, uppercase Inter bar-meta right; footer band beneath a feature region.
- **Timeline** — 4px solid ink horizontal line with a `::after` repeating-linear-gradient (20px ink + 10px transparent) for the dashed effect, not `border-style`; points are 20px coral circles with 4px cream halos, evenly distributed.
- **Background numeral / giant mark** — oversized Bebas inside coral at 12% / 35% ink opacity, behind or beside primary content as ordinal wallpaper / half-decorative quote mark.
- **Nav dot / arrow** — 10px / 44px circles, translucent white fill and 2px translucent border (`.dark` ink variant on cream); active dot and arrow hover fill coral.
- **Zigzag layer** — inline SVG thin black zigzag at low opacity over the cover's coral top-section.
- **Chart bars** — Chart.js horizontal bars, coral primary series, coral-dark comparison.

## Rules

- Compose 1–3 surface regions (coral, ink, cream) meeting at hard edges; choose the split by content emphasis. Don't soften boundaries with gradients — the 135° coral-dark → coral feature gradient is the sole exception.
- Every Bebas element uppercase with ≥1px tracking; Inter eyebrows/labels/meta uppercase with 2–4px tracking.
- Every section eyebrow Inter 700, 3–4px tracked, coral on cream/ink or ink on coral.
- Every coral region carries the 45° hatch at 6% opacity; underweight coral regions get a 12%-opacity decorative numeral (or 35% giant mark) as wallpaper — never leave coral sparse.
- Cards: 5px coral top + white + no shadow/radius. Sidebar tiles: 4px coral left + white + no radius. Those borders are the only chrome.
- Quote layouts: coral left panel with a giant mark at 35% opacity, ink or cream right panel, quote body in Inter 300.
- Charts: coral + coral-dark only.
- Don't add drop shadows, elevated cards, rounded rectangles, a fourth surface, a second accent, gray headlines, white headlines/body on coral, or a different body face paired with Bebas.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: 站酷小薇体 ZCOOL XiaoWei (Google Fonts) for display, 悠哉字体 Yozai (cn-fontsource CDN) for body/labels, via Strategy A — CJK face after the Latin face in one `font-family` stack per role, so Latin stays Bebas/Inter and Hanzi fall through automatically. Adjustments: CJK body line-height ~1.8; letter-spacing 0 on Hanzi runs (tracking only on Latin spans — Bebas's uppercase/tracking rule simply doesn't apply to Hanzi); drop `uppercase` on Hanzi labels; full-width Chinese punctuation, never half-width inside a Chinese sentence; no terminal 。 on headlines; a space between Hanzi and adjacent Latin/digits (2026 年, AI 产品); one CJK family per sentence. Region splits, hatch, Latin decorative numerals (01, 02, 03) behind a Chinese title, and coral top borders work unchanged. Known gap: ZCOOL XiaoWei is single-weight with limited coverage (rare/technical Hanzi may fall back to system font), Chinese hero titles run ~20% wider than Latin (a 2-line Chinese title fills a 3-line English hero), and Traditional Chinese decks should swap Yozai for LXGW WenKai TC.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/coral-tokens.md` — exact tokens: color aliases, all typography clamps/weights/tracking/line-heights, spacing, canvas, and the 14 component specs (hatch gradients, accent/quote/title rules, card, sidebar item, icon square, timeline, nav dot/arrow, zigzag, pattern overlay, bar fill). Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/coral-cjk.md` — full CJK pairing table, Strategy A mixed-content stack, font-loading links and CSS variables, universal CJK adjustments, aesthetic notes, and known CJK gaps. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/coral-source-behavior.md` — original viewport-fluid canvas and slide transitions, source scaling behavior (superseded by the fixed-stage policy), presenter keys and nav placement, Chart.js CDN/inline-JS styling, print/export, and known gaps (hardcoded hatch strides and decorative numerals, inline zigzag SVG, manual `.dark` nav variant, sparingly used cream-dark/light-gray). Open with `muse.read` when implementing navigation or charts, exporting, or diagnosing a limitation.
