---
version: alpha
name: Grove
description: "A quiet, editorial-serif presentation system in the register of a well-bound monograph or boutique brand book. Playfair Display at weight 400 (never bold) carries every headline, italicized in terracotta coral for accent emphasis as the signature move. Jost weight 300 carries every paragraph as the 'good paper' body face. JetBrains Mono at weight 300 holds labels, kickers, and the thin chrome bars. The palette pairs a deep forest green canvas (#192b1b) with warm cream text (#d4cfbf) and a single terracotta coral accent (#c8524a). Generous negative space, hairline 1px borders, and a near-invisible serif watermark numeral give it the calm authority of a literary journal."
colors:
  bg: "#192b1b"
  bg-alt: "#1e3221"
  bg-light: "#e8e4d6"
  bg-light-alt: "#dedad0"
  fg: "#d4cfbf"
  fg-2: "rgba(212, 207, 191, 0.6)"
  fg-3: "rgba(212, 207, 191, 0.32)"
  fg-light: "#192b1b"
  fg-light-2: "rgba(25, 43, 27, 0.58)"
  fg-light-3: "rgba(25, 43, 27, 0.33)"
  accent: "#c8524a"
  border: "rgba(212, 207, 191, 0.12)"
  border-light: "rgba(25, 43, 27, 0.14)"
  watermark-dark: "rgba(212, 207, 191, 0.06)"
  watermark-light: "rgba(25, 43, 27, 0.06)"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates (1vw = 19.2px, 1vh = 10.8px), not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact typography, spacing, motion, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Grove is a **quiet, editorial-serif system** — a literary monograph or boutique brand book. The premise is restraint: one focused content moment per slide, surrounded by deep negative space, framed by thin 1px chrome bars at top and bottom, with a small library of compositional beats (coral kicker, 36px coral rule, italic-coral emphasis, em-dash bullet, near-invisible watermark numeral).

**Density: sparse and breathing.** One headline, one supporting paragraph, three stats in a row, two columns of text-and-image. Padding is generous by design (8vw horizontal, 6.5vh vertical in source proportions). Six elements crowd the canvas and break the system; one headline, one lede, and one accent rule read as authoritative. Reach for fewer, larger elements — if a slide feels full, remove a supporting element rather than shrinking type. The system rewards silence around the type.

Depth is **flat and air-based**: no drop shadows, gradients, blur, or glow, and zero border-radius except the 5px nav-dots. The only depth devices are 1px hairline borders, the three-step text-opacity ladder (primary / muted / hint), and the watermark numeral at 6% opacity. It reads as printed ink on linen paper, not a digital surface.

Motion is part of the identity: slide transitions use a sharp `cubic-bezier(0.77, 0, 0.175, 1)` pan at 0.9s; elements enter staggered via `[data-anim]` + `[data-delay]` (fade-up / fade-in / reveal-right / reveal-left / scale-in) on a springy `cubic-bezier(0.16, 1, 0.3, 1)` curve at 0.7s. New content uses that attribute stack, never custom transitions or appearing without entrance.

## Colors

A tight two-surface system with one accent. No fourth color — a navy, a yellow, a second accent breaks the editorial restraint.

- **BG / Deep Forest `#192b1b`** — default dark canvas. **BG Alt `#1e3221`** — lighter forest for secondary dark surfaces and the image-placeholder fill on dark.
- **BG Light / Parchment `#e8e4d6`** — light-slide surface, good paper stock rather than digital white. **BG Light Alt `#dedad0`** — cooler parchment for tonal separation between adjacent light regions. Reach for parchment when content wants a literal "page" feel: quote slides, lighter chapters, contrast moments.
- **FG / Warm Cream `#d4cfbf`** — primary text on dark, never pure white; the off-white temperature is the printed-ink feel. `fg-2` (60% cream) is muted text for ledes, captions, supporting copy (`.muted` utility); `fg-3` (32%) is near-invisible hint text for placeholder captions and faintest metadata.
- **FG Light `#192b1b`** — primary text on light, **the same hex as `bg`**: the forest green is both dark canvas and text-on-light, the system's surface–text inversion device. `fg-light-2` (58%) muted, `fg-light-3` (33%) tertiary on light.
- **Accent / Terracotta Coral `#c8524a`** — the single warm note, used only in small deliberate places: italic `<em>` emphasis inside headlines, kicker and chapter-ordinal text, the 36px rule under a kicker, em-dash bullets, stat figures, the opening quote mark. Never a surface fill, never body paragraphs.
- **Borders** — `border` (12% cream) hairlines on dark, `border-light` (14% forest) on light, always 1px solid. Never thicker, dashed, or dotted.

Defaults: headline and body take the surface's primary text color — headlines are never coral except the italic `<em>` inside them. The short 36px rule under a kicker is coral; full-width section dividers use the hairline border color instead.

## Typography

Three Latin faces, each in exactly one used weight, plus Noto fallbacks for Chinese. There is no weight ladder; switching any weight breaks the register, and no other Latin typeface joins the stack (CJK decks use the pairing in the summary below).

- **Playfair Display 400** — every headline, quote, stat figure, watermark numeral. **Bold serif is not permitted**; this is the system's most important typographic commitment. (Weight 500 is loaded but reserved/unused; 700 does not exist here.)
- **Jost 300** — every paragraph and bullet body. The light weight is the "good paper" voice that lets the serif lead. (200/400/500 loaded, unused.)
- **JetBrains Mono 300** — every label, kicker, footline, counter, stat caption. Always uppercase, always at least 0.12em letter-spacing; sentence-case or untracked mono reads as code, not chrome. (400 loaded, unused.)
- **Noto Serif SC / Noto Sans SC 300–500** — Chinese fallbacks in the source stacks; CJK decks use the refined pairing in the summary below.

Type scale (exact tokens, line-heights, and tracking in the detail file; sizes are source proportions per the fixed-stage policy):

| Token | Size | Face | Use |
|---|---|---|---|
| `grove-num` | 18vw | Playfair 400 | Watermark ordinal, 6% opacity, absolute bottom-right |
| `display` | 10vw | Playfair 400 | Cover hero title |
| `quote-mark` | 8vw | Playfair 400, coral | Opening quotation glyph |
| `h1` | 5.5vw | Playfair 400 | Chapter title, statement headline |
| `h1-statement` | `min(4.5vw, 7.5vh, 88px)` | Playfair 400 | Statement moments; cap prevents short-viewport overflow |
| `stat-value` | 4.5vw | Playfair 400, coral | Stat-card figure |
| `h2` | 3.2vw | Playfair 400 | Routine slide headline (default) |
| `quote-text` | 3.2vw | Playfair 400 italic | Quote body, always italic |
| `h3` | 2vw | Playfair 400 | Sub-headline, compare-panel title |
| `lead` | 1.45vw | Jost 300 | Lead paragraph |
| `body-list-emph` | `max(1.4vw, 17px)` | Jost 300 | List-slide body/bullets, emphasized for legibility |
| `body` | 1.05vw | Jost 300 | Standard paragraph (default) |
| `caption` | 0.82vw | Jost 300 | Captions, footnotes, chart sources |
| `label` / `kicker` / `chapter-num` / `stat-label` | 0.7vw | JetBrains Mono 300, uppercase | Chrome labels (0.12em), kicker (0.14em, coral), chapter ordinal (0.2em, coral), stat caption (0.12em) |

Pick headline sizes from the ladder (10 / 5.5 / 3.2 / 2vw); do not invent a new size. The default 1.05vw body is calibrated for projector viewing — when a slide's primary moment is a paragraph or bulleted list, bump to `body-list-emph`.

Signature treatments, non-optional for their element types:

- **`<em>` inside any Playfair headline or quote renders italic in coral** — the signature Grove accent, automatic via CSS. Emphasize by italicizing a word; never author manual color/italic styles.
- **Quote slides** carry the massive 8vw coral quote-mark above an always-italic quote body. Roman quote text, or a quote without the mark, is broken.
- **Bullets are coral em-dashes (`—`) in JetBrains Mono.** Never `•`, hyphens, or asterisks.
- Italics exist only as headline `<em>` and quote body. No italic body paragraphs, no underline; body emphasis is the `.accent` color utility, not italic or bold.

## Layout and Components

Every content slide carries the page frame: a **slide-chrome** top bar (flex space-between mono labels, 1px hairline below) and a **slide-foot** bottom bar (section name + `NN / TT` counter, hairline above). Cover, chapter, quote, and end slides hide both — those are the chromeless emotional moments. Omitting the frame on a content slide breaks the "reading a page" read. Spacing: 8vw / 6.5vh slide padding (quote slides slightly wider/taller, 8.8vw / 7.8vh), gaps 4.5 / 2.8 / 1.4vh for major / related / tight groupings.

- **Kicker → coral rule → headline** is one compositional unit: mono uppercase coral eyebrow, the 36px × 1px coral rule beneath it, then the headline. Never a kicker without its rule; one coral rule per slide, never stacked. Chapter openers carry the coral chapter ordinal above the title.
- **Watermark numeral (`grove-num`)** — Playfair digit at 18vw, 6% opacity, absolute bottom-right (`right: 8vw; bottom: -0.15em`, pointer-events off) on chapter, section, and statement slides, anchoring the empty corner. Compositional texture, never UI or content.
- **Stat (`grove-stat`)** — no background fill: large Playfair coral value, mono uppercase label beneath, 1px hairline below. The rule and type ratio define the card.
- **Bullet list** — two-column grid (`2em / 1fr`), coral mono em-dash in the first column.
- **Full rule** — full-width 1px hairline divider between stacked sections inside a slide; the same hairline separates compare panels.
- **Image placeholder** — solid tonal fill (`bg-alt` on dark, `border-light` on light) with a faint mono caption, reserving the region until a real `<img>` replaces it (match the parent's flex behavior and background manually).
- **Nav dots** — fixed 5px circles at bottom center indicating position (22% white inactive, 80% and 1.4× scale active), click to jump. The fixed slide counter is disabled on purpose; the foot already shows `NN / TT`.

## Rules

- Playfair 400 for every serif moment, Jost 300 for every paragraph, JetBrains Mono 300 uppercase tracked for every label. No bold serif, no weight ladder, no extra Latin typeface.
- Coral only for: headline `<em>`, kicker/chapter text, the 36px rule, em-dash bullets, stat figures, quote mark. Never fills or body text.
- Flat always: no shadow, gradient, blur, glow, thick or dashed borders, or rounded corners (nav-dots excepted). Depth is hairlines, opacity, watermark.
- Default to the forest canvas; parchment for quotes and page-feel moments. Cream text on dark, forest text on light, muted steps for secondary copy.
- Frame every content slide with chrome and foot; keep cover/chapter/quote/end chromeless. Chapter and section openers carry the watermark numeral.
- Every new element gets `[data-anim]` + `[data-delay]` (0–6) staggered entrance. No custom transitions, no custom bullet styles, no invented headline sizes.
- When in doubt, add space rather than content.

## CJK Content (summary)

For Chinese or other CJK decks, open the CJK detail file before building. Pairing: **霞鹜文楷 LXGW WenKai 400** for every Playfair role (display, quote, stat, watermark — its hand-set warmth is the closest analog to Playfair 400), **思源宋体 Noto Serif SC 300–400** for Jost body roles (swap the source stack's Noto Sans SC to Noto Serif SC; sans body tips Grove from "good paper" to "modern app"), **思源等宽 Noto Sans Mono CJK SC 300–400** for mono chrome. Strategy C: Latin stays Playfair/Jost/JetBrains Mono, Hanzi fall through in the same `font-family` stack per role. Adjustments: line-height +0.05–0.08, letter-spacing 0 (or 0.02em) on Hanzi headlines, no `uppercase` on CJK, full-width Chinese punctuation, no terminal 。 on headlines, Pangu spacing between Hanzi and Latin/digits, one CJK family per sentence. The coral em-dash bullet works unchanged; the watermark is especially effective as a Chinese ordinal (「三」「五」). Known gap: Chinese has no italic, so headline `<em>` collapses to coral-only emphasis — accept it, or face-shift the `<em>` run to 站酷小薇体 ZCOOL XiaoWei for contrast; test per deck.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/grove-tokens.md` — exact tokens: all color values and roles, the full typography table (stacks, loaded-vs-used weights, line-heights, tracking), spacing/motion/canvas values, and the 12 component specs (chrome, foot, watermark, stat, bullet grid, rules, kicker, chapter-num, quote-mark, placeholder, nav-dots). Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/grove-cjk.md` — full CJK pairing table, Strategy C font stacks, Google Fonts loading link, universal CJK adjustments, aesthetic notes, and the `<em>` italic gap with the ZCOOL XiaoWei option. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/grove-source-behavior.md` — original viewport-fluid canvas and scaling (superseded by the fixed-stage policy), presenter keys and nav behavior, animation definitions, print/export limits, and known gaps (offline font fallback, browser-default `<em>` italic, disabled sidebar/counter, inert empty rules, placeholder replacement). Open with `muse.read` when implementing navigation or animation, exporting, or diagnosing a limitation.
