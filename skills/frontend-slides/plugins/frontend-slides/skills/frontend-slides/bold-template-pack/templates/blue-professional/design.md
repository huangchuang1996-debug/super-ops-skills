---
version: alpha
name: Blue Professional
description: "Restrained, consulting-grade presentation system on a warm cream canvas (#fdfae7) with a single saturated cobalt blue (#1e2bfa) as the only accent. Space Grotesk for headlines, numerals, and chrome; Inter for body. Cards are cobalt tinted at 4% with translucent borders and 10-14px corners. Investment-research / McKinsey-briefing / financial-dashboard register: measured, data-dense without crowding, built for executive readability at distance."
colors:
  bg: "#fdfae7"
  primary: "#1e2bfa"
  text: "#111111"
  text-muted: "#6b6b6b"
  text-light: "#9a9a9a"
  accent-light: "rgba(30, 43, 250, 0.08)"
  accent-medium: "rgba(30, 43, 250, 0.15)"
  border: "rgba(30, 43, 250, 0.2)"
  card-bg: "rgba(30, 43, 250, 0.04)"
  positive: "#059669"
  negative: "#dc2626"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, radii, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Blue Professional is a consulting-grade system for executive briefings, research deliverables, and quarterly reviews. Its premise is **restraint with one strong commitment**: a warm cream canvas and a single saturated cobalt that carries every accent, metric, CTA, eyebrow, and chart fill. No secondary brand color, no pastels, no warm/cool pairing — cream, cobalt, and a tight ladder of muted grays. That single-cobalt discipline is the identity; differentiate categories by positioning, sizing, or labeling, never by adding hues (orange, teal, purple all break it). The cost is intentional: multi-series charts have no categorical color encoding.

**Density: balanced, data-dense without crowding.** The system is built to carry information — six-stat dashboards, six-detail-block grids, seven-bar rankings, multi-column splits with callouts and mini-stats. It reads authoritative when populated and timid when sparse. A typical surface holds a slide-header (eyebrow + tag pill), a section h2, and a grid or list of 3–6 information cells, with moderate card padding (~1.5rem) and inter-card gap (1.2–1.5rem). Quote/cover surfaces (one bold statement in space) and dashboard surfaces (six dense cards) must still feel like one system. If a surface feels sparse, add information — more stats, more detail blocks — not a second accent or a heavier border.

## Colors

- **Bg `#fdfae7`** — warm, slightly green-cream canvas; the universal ground on every slide. Never pure white, never gray. Do not switch background per slide.
- **Primary `#1e2bfa`** — saturated cobalt, the only accent: eyebrows, metric/stat/agenda numerals, bar percentages and fills, CTA fills, step circles, accent lines, progress bar, highlight-block left rule.
- **Text `#111111`** — near-black for h1–h3 headlines, primary content, metric labels. Headlines are never cobalt; cobalt is for accent moments only, and reversing this collapses the hierarchy.
- **Text-muted `#6b6b6b`** — default body color: paragraphs, metric descriptions, captions. Body in full black is too heavy.
- **Text-light `#9a9a9a`** — tertiary metadata, stat context lines; the lightest readable gray.
- **Card-bg `rgba(30,43,250,0.04)`** — cobalt at 4%, the universal card fill, barely lifting off the cream.
- **Accent-light `rgba(30,43,250,0.08)`** — tag pills, bar tracks, highlight callouts, cover-decoration panels. **Accent-medium** (15%) exists but is used sparingly.
- **Border `rgba(30,43,250,0.2)`** — cobalt at 20%, the universal soft border for cards, nav buttons, decorative circles, structural rules. Card borders are never opaque cobalt.
- **Positive `#059669` / Negative `#dc2626`** — subdued green/red used *only* as inline text color on directional change indicators (arrow + percentage, e.g. "+11 pts vs. prior quarter"). Never fills, borders, badges, or general emphasis.

## Typography

Two Google Fonts, non-overlapping roles; never substitute either (Arial/Helvetica/Roboto/Open Sans collapse the identity):

- **Space Grotesk** (300–700) — display, numerical, and chrome face: h1–h4 headings, every numerical callout, tag pills, CTAs, slide counter, agenda numbers, step circles, uppercase eyebrows. Slightly geometric with soft humanist warmth; reads modern for tech and trustworthy for finance.
- **Inter** — body face: paragraphs, list bodies, metric descriptions, detail-block body at weight 400; metric/stat/bar labels at 500–600. Inter headlines read as a different brand; Space Grotesk body reads as a startup landing page.

Scale (source proportions; exact clamp tokens in the detail file): h1 44.8–67.2px/700 (cover/closing only), h2 28.8–41.6px/600 (the section headline on every content slide — the structural workhorse; default to it when unsure), h3 17.6–24px/500 (region/agenda-item titles), h4 eyebrow 13.6–16px/600, body 13.6–16.8px Inter 400 at line-height 1.6, metric value 35.2–48px/700 (step down to stat-num 25.6–33.6px in dashboard cells), blockquote 25.6–38.4px/500. Space Grotesk heading/numeral weight ladder is fixed: 500 (h3) → 600 (h2, eyebrow) → 700 (h1, numerals); don't use 800, and 400 appears only in the small meta token. Inter body paragraphs are 400 only (500–600 too assertive for body, 300 too thin and unused).

Signature treatments, non-optional whenever the element is used:

- Every h4 eyebrow: Space Grotesk 600, cobalt, **uppercase, 0.08em tracking**. Without that combination it is not an eyebrow, just a stray sans element.
- Every headline (h1–h3): near-black `#111111`, **−0.02em tracking**. Default-tracked Space Grotesk reads untreated.
- Every numerical callout (metric, stat, agenda number, bar percentage, even small labels like counters): Space Grotesk 600–700 in cobalt; step-circle numerals are the inverse, cream on solid cobalt. Numbers are the system's data voice; the face's character mimics tabular figures without a monospace.
- Every body paragraph: Inter 400, text-muted, line-height 1.6.
- Uppercase is reserved for eyebrows and the cite line under highlight blocks; never uppercase body text. No italic, no underline — emphasis comes only from weight within the ladder, color shifts (muted → text → cobalt), and uppercase + tracking on labels.

## Layout and Chrome

Slide padding (source proportions): 4vw horizontal, 3.5vw top, 8.5vh bottom — the extra bottom space clears the fixed chrome. Margin below the slide-header is 2.5vh.

Every content slide carries a **slide-header**: h4 eyebrow on the left, tag pill on the right, then the section h2, then the content region. This rhythm is the structural identity; don't omit it. Cover, quote, and closing slides skip the header for centered content.

Persistent chrome on every slide: slide counter bottom-left (Space Grotesk 12.8px/500, text-muted, `bottom: 2.5vh; left: 3vw`); two circular 44px nav buttons bottom-right (`bottom: 2.5vh; right: 3vw`, disabled at 30% opacity on first/last slide, hover inverts to cobalt fill with cream icon); a 3px cobalt progress bar at the bottom edge, width `(currentSlide + 1) / total * 100%`; and a "Use arrow keys to navigate" hint bottom-center in text-light.

Content grids repeat by volume, not by fixed vocabulary: 2×3 agenda grid, 3-column metric row, 3-column stats grid (two rows on dashboards), 1.05fr/1fr split-body, 4-step timeline row, 2-column detail grid. Gaps: 3.5rem between split columns, 2rem×3rem in two-column grids, 1.5rem in 3-column metric grids, 1.2rem between stat cells, 1rem between mini-stats.

## Depth, Shapes, and Components

Depth is **soft and tinted, never shadowed**: a card at 4% cobalt with a 1–1.5px cobalt-at-20% border and 10–14px radius sits above the cream with no offset. There are no `box-shadow` declarations on cards or content; the only shadow in the system is the CTA hover (`0 8px 24px rgba(30,43,250,0.25)`, lift −2px, 200ms). Don't crowd the canvas with hard-edged bordered elements.

Radius ladder: pill 100px (tag pills, CTAs — the chrome signature), card-lg 14px (metric cards), card-md 12px (stat cells, highlight blocks), card-sm 10px (detail blocks, mini-stats), bar 6px (tracks and fills), circle 50% (step circles, nav buttons, dots, decoration). No square corners anywhere except the progress bar.

Border weights: 1px soft (stat cells, mini-stats, detail blocks, agenda bottom rules, stat-context top dividers), 1.5px soft (metric cards, nav buttons), 2px soft (split-column divider), and the one opaque exception — 4px solid cobalt as the left rule of the split-highlight block, signaling a quoted callout.

Components (exact values in the detail file):

- **Tinted cards** — card-bg fill + soft border + radius: large (1.5px, 14px, padding 1.5rem 1.6rem) for primary/metric content; small (1px, 12px, 1.4rem 1.5rem) for stat cells; mini (1px, 10px, 0.9rem 1rem) for inline mini-stats; detail block (1px, 10px, 1rem 1.2rem) holding a small h3 + bulleted list. Never solid-colored, never outlined in full primary.
- **Tag pill** — accent-light fill, cobalt Space Grotesk 500 12px text, padding 0.35rem 0.9rem, 100px radius, top-right of the slide-header. Solid fills or borders break it.
- **CTA button** — solid cobalt pill, cream text, Space Grotesk 600 15.2px, padding 0.9rem 2.2rem, 100px radius; used once per closing surface. No other CTA shape exists.
- **Accent line** — 60×4px cobalt rule, 2px radius, above cover titles and as eyebrow separator. **Accent dot** — 8px cobalt circle inline marker.
- **Bar chart** — 28px accent-light track, solid cobalt fill whose width carries the value, both 6px radius; fill animates 0 → value (0.8s) on slide entry.
- **Step circle** — 56px solid cobalt circle, cream numeral; sequential steps fade in opacity 1.0 → 0.85 → 0.7 → 0.55 to suggest fade-into-future.
- **Insight list** — CSS-counter decimal-leading-zero prefixes ("01", "02") in cobalt Space Grotesk 600 12.5px, absolute left, item padding-left 2.6rem.
- **Split-highlight block** — accent-light fill, 4px cobalt left rule, 12px radius, padding 1.3rem 1.5rem, Space Grotesk 500 pull-quote text with an uppercase cite line below.
- **Metric change chip** — inline arrow + percentage in positive/negative color, no fill or border.
- **Quote mark** — oversized 128px Space Grotesk 700 cobalt glyph at 15% opacity above a blockquote.
- **Atmospheric decoration, cover/quote/closing only** — diagonal accent-light panel filling the right ~35% of covers (`clip-path: polygon(30% 0, 100% 0, 100% 100%, 0% 100%)`), 3×3 grid of 6px cobalt dots at 12px gap and 25% opacity, and two concentric closing circles (500px outer, 360px inner, 1px soft border, opacity 0.3–0.4). Decoration softens open space; it is never structural and never appears on content slides.

## Building a New Slide

1. Start on the cream ground; add the slide-header (eyebrow left, tag pill right) and an h2 in near-black Space Grotesk 600, −0.02em.
2. Put content in tinted cards or a grid sized to the volume; numerals in cobalt Space Grotesk 600–700, body in muted Inter.
3. Any accent line, divider, or rule is cobalt — solid for the primary rule, 20% opacity for borders.
4. Charts are cobalt fills on accent-light tracks; steps are fading cobalt circles; the CTA, if any, is the solid cobalt pill.
5. Sparse surface: add substance, not color, borders, or shadows.

For Chinese/CJK decks, presenter/print behavior, and known limitations, open the detail files below — CJK replaces the font pairing and drops uppercase/tracking on eyebrows, and the source responsive behavior is overridden by the fixed-stage policy above.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/blue-professional-tokens.md` — exact YAML tokens (all 25 typography tokens, spacing, radii, 20 components), the typography-scale table with each token's use, and the padding/gap table. Open with `muse.read` before writing CSS or when an exact clamp/padding/component value is needed.
- `~/workspace/custom-skills/frontend-slides/blue-professional-cjk.md` — Chinese pairing (Noto Sans SC / Noto Serif SC), CDN loading, universal CJK adjustments, aesthetic compensation for the weakened eyebrow, and known CJK gaps. Open with `muse.read` whenever the deck contains Chinese or other CJK content.
- `~/workspace/custom-skills/frontend-slides/blue-professional-source-behavior.md` — source responsive scaling, low-height tightening, presenter keys/swipe/transitions, print behavior, interactive states, and known gaps (font loading, animation replay, clip-path, arrow glyphs, fixed-size circles). Open with `muse.read` when implementing controls/transitions/export or checking a limitation.
