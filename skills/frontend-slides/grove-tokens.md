# Grove — Exact Tokens and Component Specs

Detail file for `bold-template-pack/templates/grove/design.md`. Open before writing CSS for this template. Sizes below are source proportions: under the fixed-stage policy in the main document, translate `vw`/`vh` values into 1920×1080 stage coordinates (1vw = 19.2px, 1vh = 10.8px) rather than using them as live responsive rules.

## Colors

| Token | Value | Role |
|---|---|---|
| `bg` | `#192b1b` | Deep forest green; default dark canvas |
| `bg-alt` | `#1e3221` | Lighter forest; secondary dark surface, image-placeholder fill on dark |
| `bg-light` | `#e8e4d6` | Warm parchment; light-slide surface |
| `bg-light-alt` | `#dedad0` | Cooler parchment; secondary light surface, tonal separation |
| `fg` | `#d4cfbf` | Warm cream primary text on dark (never pure white) |
| `fg-2` | `rgba(212, 207, 191, 0.6)` | Muted text on dark: ledes, captions, supporting copy |
| `fg-3` | `rgba(212, 207, 191, 0.32)` | Tertiary/hint text on dark: placeholder captions, faintest metadata |
| `fg-light` | `#192b1b` | Primary text on light; shares its hex with `bg` — the green is both dark surface and text-on-light (the surface–text inversion device) |
| `fg-light-2` | `rgba(25, 43, 27, 0.58)` | Muted text on light |
| `fg-light-3` | `rgba(25, 43, 27, 0.33)` | Tertiary text on light |
| `accent` | `#c8524a` | Terracotta coral; the single accent |
| `border` | `rgba(212, 207, 191, 0.12)` | 1px hairline on dark |
| `border-light` | `rgba(25, 43, 27, 0.14)` | 1px hairline on light |
| `watermark-dark` | `rgba(212, 207, 191, 0.06)` | Watermark numeral on dark |
| `watermark-light` | `rgba(25, 43, 27, 0.06)` | Watermark numeral on light |

## Typography

Font stacks (source): Playfair roles `'Playfair Display', 'Noto Serif SC', Georgia, serif`; Jost roles `'Jost', 'Noto Sans SC', system-ui, sans-serif` (for CJK decks swap the Jost fallback to `'Noto Serif SC'` — see `grove-cjk.md`); mono roles `'JetBrains Mono', monospace`.

Loaded vs used weights: Playfair Display 400 and 500 loaded (italic and roman), only 400 used, 700 explicitly not permitted. Jost 200/300/400/500 loaded, only 300 used. JetBrains Mono 300 and 400 loaded, only 300 used. Noto Serif SC / Noto Sans SC 300–500 as Chinese fallbacks.

| Token | Size | Weight | Line-height | Tracking / style | Use |
|---|---|---|---|---|---|
| `grove-num` | 18vw | Playfair 400 | 1 | -0.03em | Watermark ordinal, 6% opacity, absolute bottom-right |
| `display` | 10vw | Playfair 400 | 1 | -0.01em | Cover hero title |
| `quote-mark` | 8vw | Playfair 400 | 0.6 | — | Opening quotation glyph, coral |
| `h1` | 5.5vw | Playfair 400 | 1.1 | — | Chapter title, statement headline |
| `h1-statement` | `min(4.5vw, 7.5vh, 88px)` | Playfair 400 | 1.15 | — | Statement moments; cap prevents overflow on short viewports |
| `stat-value` | 4.5vw | Playfair 400, coral | 1 | -0.02em | Stat-card figure |
| `h2` | 3.2vw | Playfair 400 | 1.2 | — | Routine slide headline (default) |
| `quote-text` | 3.2vw | Playfair 400 | 1.35 | -0.01em, italic | Quote body, always italic |
| `h3` | 2vw | Playfair 400 | 1.3 | — | Sub-headline, compare-panel title |
| `lead` | 1.45vw | Jost 300 | 1.65 | — | Lead paragraph |
| `body-list-emph` | `max(1.4vw, 17px)` | Jost 300 | 1.6 | — | List-slide body/bullets, emphasized for legibility |
| `body` | 1.05vw | Jost 300 | 1.75 | — | Standard body paragraph (default) |
| `caption` | 0.82vw | Jost 300 | 1.55 | — | Captions, footnotes, chart sources |
| `label` | 0.7vw | JetBrains Mono 300 | — | 0.12em | Chrome label, mono metadata |
| `kicker` | 0.7vw | JetBrains Mono 300 | — | 0.14em, uppercase, coral | Eyebrow above a headline |
| `chapter-num` | 0.7vw | JetBrains Mono 300 | — | 0.2em, uppercase, coral | Chapter ordinal label |
| `stat-label` | 0.7vw | JetBrains Mono 300 | — | 0.12em, uppercase | Label beneath a stat figure |

## Spacing, motion, canvas

- Spacing: `pad-x` 8vw, `pad-y` 6.5vh; quote slides `pad-quote-x: calc(8vw * 1.1)` (8.8vw), `pad-quote-y: calc(6.5vh * 1.2)` (7.8vh); `gap-lg` 4.5vh (major sections), `gap-md` 2.8vh (related elements), `gap-sm` 1.4vh (tightly coupled); `rule-short` 36px.
- Motion: slide transition `cubic-bezier(0.77, 0, 0.175, 1)` at 0.9s; element entrances `cubic-bezier(0.16, 1, 0.3, 1)` at 0.7s; stagger delays 0 / 0.08s / 0.18s / 0.3s / 0.44s / 0.6s / 0.78s (`[data-delay]` 0–6).
- Source canvas: 100vw × 100vh per slide (superseded for generation by the fixed 1920×1080 stage; see main document and `grove-source-behavior.md`).

## Components

- **slide-chrome** — thin top bar: flex space-between row of mono labels (`label` type), 1px hairline below (`border` on dark, `border-light` on light). Pads `gap-sm` above the rule, then `gap-md` below before content starts.
- **slide-foot** — matching bottom bar: section name and `NN / TT` counter, 1px hairline border-top. Chrome and foot frame every content slide; cover, chapter, quote, and end slides hide both.
- **grove-num** — massive Playfair digit as background texture: 18vw, `watermark-dark` on dark / `watermark-light` on light (6% opacity), absolute at `right: pad-x; bottom: -0.15em`, `pointer-events: none`. Chapter/section/statement slides.
- **grove-stat** — stat card with no background fill: Playfair coral value at 4.5vw, mono uppercase `stat-label` beneath, 1px border-bottom hairline. Defined by the rule and type ratio alone.
- **bullet-list** — two-column grid (`2em / 1fr`); bullet is a coral em-dash glyph (`—`) in JetBrains Mono, not a CSS bullet.
- **rule-coral** — 36px × 1px terracotta coral rule; the beat between a kicker and the headline below it. Once per slide; do not stack.
- **rule-full** — full-width 1px hairline (`border` on dark, `border-light` on light); section divider inside a slide.
- **kicker** — mono uppercase eyebrow in coral (`kicker` type) above an h1/h2, paired with the coral rule below it.
- **chapter-num** — mono uppercase ordinal in coral (`chapter-num` type), `margin-bottom: gap-md`, above the chapter title.
- **quote-mark** — massive Playfair opening-quote glyph, 8vw, coral, above the italic quote body.
- **img-placeholder** — image-region marker in place of `<img>` until a real image exists: solid `bg-alt` fill on dark / `border-light` on light, mono caption (e.g. `[ image ]`) in `fg-3` on dark / `fg-light-3` on light, `label` type, `min-height: 30vh`.
- **nav-dots** — fixed, `bottom: 24px`, horizontally centered; 5px dots (50% radius, the system's only round shape), `rgba(255,255,255,0.22)` inactive, `rgba(255,255,255,0.8)` and `scale(1.4)` active. The fixed counter (`#slide-counter`) is intentionally disabled — the slide-foot already shows `NN / TT`.
