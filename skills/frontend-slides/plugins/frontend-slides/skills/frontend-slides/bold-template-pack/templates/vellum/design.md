---
version: alpha
name: Vellum
description: Essay-pinned-to-a-wall presentation system — one deep periwinkle field (#2A3870), warm chartreuse-yellow type (#E8D85C) centered on it, italic Cormorant Garamond headlines, DM Sans body, Courier Prime pin-note in the bottom-left of every slide. Gallery wall meets archive folder; quiet, monochromatic, zero motion.
colors:
  navy: "#2A3870"
  navy-alt: "#343F80"
  navy-deep: "#1F2858"
  navy-mid: "#34407A"
  yellow: "#E8D85C"
  yellow-2: "rgba(232,216,92,0.62)"
  yellow-3: "rgba(232,216,92,0.32)"
  emphasis-yellow: "#F5E168"
  teal: "#3A7878"
  border: "rgba(232,216,92,0.20)"
color-aliases: {c-bg: navy, c-bg-alt: navy-alt, c-bg-light: navy, c-fg: yellow, c-fg-2: yellow-2, c-fg-3: yellow-3, c-fg-light: yellow, c-emphasis: emphasis-yellow, c-accent: teal, c-border: border}
canvas: {width: 1920px, height: 1080px}
spacing: {pad-x: 6vw, pad-y: 6vh, gap-lg: 5vh, gap-md: 3vh, gap-sm: 1.5vh}
---

# Vellum

A monochromatic essay-on-a-wall system: every slide is the same deep periwinkle navy field with warm chartreuse-yellow type floating centered on it, plus one small typed annotation pinned in the bottom-left corner. There is no alternate surface, no light/dark theme, no second background color, and no motion. Exact verbatim token definitions live in the detail files at the end; this document carries every value needed to build with the system.

Density is sparse and centered. A statement slide is one short headline; a cover is a kicker, a display title, a lead sentence, and the pin-note; a list slide is four numbered rules in a 60% column. Content containers run 55–80% of canvas width, but filled content rarely exceeds 70% of width or 60% of height. The empty navy around it is structural — it is the wall, not negative space. The system reads as broken when crowded: if a slide feels crowded, remove content rather than shrinking text or tightening padding.

## Fixed-Stage Policy (frontend-slides)

Generate the deck as a **fixed 1920×1080 stage** that scales uniformly to the viewport. Preserve the 16:9 canvas on every screen, phones included; letterbox or pillarbox, never reflow slide content for mobile. This overrides any viewport-fluid behavior (`100vw`, `100vh`, `vw`, `vh`, `clamp()`) in the source template — treat those values, including the type and spacing sizes below, as proportions to translate into 1920×1080 coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify screenshots for text overflow and panel overlap.

## Palette and Defaults

One field, two accents. There is no semantic color mapping — teal is not "warning," yellow is not "highlight"; yellow is the type, teal is the annotation voice, emphasis-yellow is the emphasis flag.

| Token | Value | Role |
|---|---|---|
| `navy` | #2A3870 | The single surface, every slide. Deep periwinkle, warmer than midnight, cooler than ultramarine |
| `navy-alt` | #343F80 | Slightly lifted navy for adjacent-surface differentiation; rarely used |
| `navy-deep` | #1F2858 | Compare layout, left panel only |
| `navy-mid` | #34407A | Compare layout, right panel only |
| `yellow` | #E8D85C | Primary text; warm, slightly green-biased chartreuse |
| `yellow-2` | rgba(232,216,92,0.62) | Secondary text: lead paragraphs, descriptions |
| `yellow-3` | rgba(232,216,92,0.32) | Tertiary text: muted captions, chart axis labels, default chart bars |
| `emphasis-yellow` | #F5E168 | Brighter yellow, only for `<em>` inside headlines and small accent text |
| `teal` | #3A7878 | Dusty teal, only for: large quote-mark glyph, pin-note text, kickers, 28px accent rule, numbered-list counters |
| `border` | rgba(232,216,92,0.20) | Hairline borders: chrome bars, stat dividers, image placeholders |

Defaults: surface `navy`; primary text `yellow`, secondary `yellow-2`, tertiary `yellow-3`; headline `<em>` in `emphasis-yellow` (rendered roman — see Signature Treatments); kicker, pin-note, and accent rule in `teal`; large-graphic accent (quote mark) in `teal`; borders 1px `border` hairlines only. The three yellow opacity tiers provide all text hierarchy; no other colors are introduced.

## Typography: Three Voices

Three families, fixed rails. Crossing them (italic serif body, sans headlines) breaks the gallery-wall register, and no fourth face may be added.

- **Cormorant Garamond italic** — every headline (display through h3), every numeral (stat-value), quote-text, and the quote-mark glyph. Italic is the default presentation, not an emphasis variant; weight 400 except h3 at 500. Stack: `Cormorant Garamond, Noto Serif SC, Georgia, serif`.
- **DM Sans** — body, lead, bullet body text. It recedes; it is the substance, not the voice. Stack: `DM Sans, Noto Sans SC, system-ui, sans-serif`.
- **Courier Prime** — chrome labels, slide counters, the pin-note, list counter markers, stat labels, bar values. The typed-annotation voice. Stack: `Courier Prime, Courier New, monospace`.

| Token | Size | Face / weight / style | Line-height | Use |
|---|---|---|---|---|
| `display` | 11vw | Cormorant 400 italic, −0.01em | 0.92 | Cover hero |
| `h1` | 7vw | Cormorant 400 italic, −0.01em | 0.95 | Chapter / statement headline |
| `quote-mark` | 7vw | Cormorant 400 italic, teal | 0.6 | Decorative opening quote glyph |
| `stat-value` | 5.5vw | Cormorant 400 italic, −0.02em | 1 | Large stat numeral |
| `h2` | 4vw | Cormorant 400 italic | 1.05 | Primary slide headline (default) |
| `quote-text` | 3.2vw | Cormorant 400 italic | 1.25 | Pull-quote body |
| `h3` | 2.4vw | Cormorant 500 italic | 1.15 | Sub-headline, compare panel title |
| `lead` | 1.5vw | DM Sans 400 | 1.6 | Lead paragraph, intro, list body |
| `pin-note` | 1.15vw | Courier Prime 500, teal, 0.01em | 1.5 | Pin-annotation text |
| `bar-val` | 1.1vw | Courier Prime 400 | 1 | Chart bar value |
| `body` | 1.05vw | DM Sans 400 | 1.65 | Default body paragraph |
| `caption` | 0.85vw | DM Sans 400 | 1.5 | Caption, secondary text |
| `label` | 0.72vw | Courier Prime 400, 0.06em | — | Chrome label, counter, kicker, stat label |

Defaults: primary headline `h2`, chapter/statement `h1`, cover `display`, body `body`, lead `lead`, chrome/kicker `label`, pin-note `pin-note`, numeral `stat-value`; headline color `yellow`. When unsure between sizes, lean larger — the headline often is the slide. Line-height is tight at display scale and opens to 1.5–1.65 on body; tracking is slightly negative on display, near-neutral elsewhere. No bold and no underline in body; emphasis anywhere uses the roman-in-emphasis-yellow pattern below. Italic serif is for display scale only — small text stays upright sans.

### Signature Treatments

Non-optional whenever the element type is used:

- **Every headline is italic Cormorant Garamond 400** (h3: 500, still italic). Roman serif at display scale exists only as `<em>` emphasis.
- **`<em>` inside an italic headline (`display`, `h1`, `h2`) renders upright roman Cormorant at weight 600 in `emphasis-yellow`.** Italic is the default, so roman is the emphasis — the inverse of the usual convention, and non-negotiable.
- **Every slide carries a pin-annotation in the bottom-left corner** — 1–3 Courier Prime lines in `teal` (typically a counter like "03 / 09" plus one or two short typed phrases), absolute at `bottom: ~0.9 * pad-y`, `left: pad-x`, max-width 22vw, lines stacked with 0.3vh gap. A slide without it reads as a different system.
- **Pin-note type is Courier Prime 500 in `teal`**, letter-spacing 0.01em. Any other face or color breaks the annotation register.
- **Kickers are Courier Prime at label size in `teal`** (0.1em tracking as a kicker; the label token itself is 0.06em), sitting above a headline. Sans, italic, or yellow kickers break the convention.
- **The large quote-mark glyph is `teal`, never yellow** — the only large-scale teal element; everywhere else teal is small text.
- **Lists are numbered with Courier Prime counters in `teal`** — never bullet dots, never em-dashes.
- **Content is centered** on every layout (`text-align: center`, flex items aligned center). Left-aligned headlines break the pinned-essay register.

## Layout, Chrome, Depth, Shapes

Padding `pad-x` 6vw / `pad-y` 6vh; gaps `gap-lg` 5vh (major sections), `gap-md` 3vh (related), `gap-sm` 1.5vh (tight). Quote slides use 1.2× pad-y and 1.4× pad-x. Compare layouts override slide padding to 0; each panel carries its own internal padding.

Standard slides carry chrome and foot bars (mono label left, counter right, 1px hairline beneath/above; `gap-sm` padding, `gap-md` margin). Cover, statement, quote, and end slides are chromeless — most of the deck floats without structural framing. The pin-annotation is present regardless. Cover/statement/quote/end center on both axes; list, stats, and chart use a centered 60–80% container; compare splits into two equal panels with content vertically centered.

Completely flat: no drop shadows, no gradients, no elevation. Differentiation comes only from navy-family color shifts (compare panels), 1px hairlines at 20% yellow, and the yellow opacity tiers. Zero motion — slide transitions and entrance animations are 0 duration; slides are read like folio pages, one at a time, with instant cuts.

Radius is 0 on everything in slide content (cards, panels, stat tiles, image placeholders, compare panels are strict rectangles); the only circles are deck-stage navigation dots. Every border is 1px: solid `border` (chrome/foot bars, stat dividers, chart baselines), dashed `border` (image placeholder — the dash marks "this is a slot"), or solid rgba(232,216,92,0.18) (compare panel divider; the compare-panel token names this edge `border`). No heavier borders exist.

## Components

- **Pin-annotation** — the signature; see Signature Treatments.
- **Kicker + 28px rule** — teal Courier label above a headline; a 28px × 1px teal bar as kicker separator or chapter accent.
- **Numbered list** — CSS counters (`counter-reset/increment: list-counter`) rendered in Courier Prime label size in `teal`, 2em number column, 0.5em gap to DM Sans lead body text.
- **Pin-stat** — centered column: italic serif numeral (`stat-value`, `yellow`) above a 0.85vw mono caption in `yellow-2`, padding `gap-md`. In a row, stats are separated by single 1px hairlines; the last drops its border.
- **Compare panel pair** — fills the slide. Left `navy-deep`, right `navy-mid` with 1px left border. Each panel: small mono compare-label in `yellow-2`, italic h3, italic lead, numbered list.
- **Chart** — flat vertical bars in `yellow-3` by default, `yellow` for the highlighted bar; values in Courier Prime `bar-val`; 1px `border` baseline.
- **Image placeholder** — 1px-dashed `border` rectangle, faint navy interior `rgba(42,56,112,0.12)`, centered Courier Prime mono label, minimum 28vh height.
- **Quote** — 7vw teal italic quote-mark glyph centered above a centered `quote-text` pull-quote.

## Do / Don't

- Do fill every slide with `navy`; set every headline italic Cormorant 400 (h3: 500) in `yellow`; put the teal Courier pin-annotation bottom-left on every slide; render headline `<em>` as roman 600 in `emphasis-yellow`; reserve teal for quote mark, pin-note, kickers, 28px rule, and list counters; center everything; use Courier Prime for all chrome, counters, pin-notes, list markers, and bar values; number lists with teal mono counters; leave generous empty field; pad 6vw/6vh (1.2–1.4× on quote slides); use 1px hairlines for any chart, table, or data display.
- Don't introduce a second background or hue (compare's two near-identical navies are the limit); don't set headlines upright roman; don't add shadows, rounded corners, or gradients; don't color the quote mark or kickers yellow; don't use bullet dots or em-dashes; don't animate anything; don't omit the pin-annotation; don't add a fourth typeface; don't set small text in italic serif; don't crowd slides edge-to-edge.

## CJK & International Content

Strategy C (literary): keep the Latin face for English glyphs and let the CJK fallback enter only for Chinese characters, via stacked `font-family`. Replacing Cormorant italic wholesale strips the system's identity; Latin in Cormorant italic beside Chinese in LXGW WenKai preserves both registers. Full pairing table, CSS stacks, loading markup, and gaps are in the CJK detail file.

Pairing: headlines, quote-text, and stat-value take **霞鹜文楷 LXGW WenKai (TC)** 400 — its hand-written kaiti warmth is the closest CJK analogue to Cormorant italic's personal register, and at display size in chartreuse on periwinkle it reads as handwritten text on a gallery wall. Body and lead switch from sans to **思源宋体 Noto Serif SC** 400 to keep the literary register (DM Sans beside kaiti reads as a textbook). Pin-notes, kickers, chrome, and counters stay Courier Prime with Noto Sans Mono CJK SC fallback, teal preserved; keeping pin-notes in Latin (dates, counters, studio names) even on Chinese decks is conventional gallery practice and preferred. Chinese quotes use `「…」` / `『…』`; the teal quote moment becomes a full-width `「` at the same size.

Universal adjustments: body line-height 1.75–1.85, display 1.15–1.25; letter-spacing 0 on CJK (negative Latin tracking causes overlap); no uppercase on CJK (Latin is sentence case throughout too); full-width punctuation `，。：；！？`; no terminal `。` on display headlines; pangu spacing between CJK and Latin/numerals (`使用 Claude`, `2024 年`); one font per sentence — never mix WenKai and Noto Serif SC in one line.

The italic-to-roman `<em>` mechanism has no CJK equivalent (WenKai has one weight, no italic axis): substitute **Noto Serif SC 700 in `emphasis-yellow`**. Numbered lists keep Courier Prime `01.` `02.` numerals, not `一、`, to preserve the typed-annotation register. Watch baseline mismatch in mixed Latin/CJK display lines — Cormorant italic's optical center sits below WenKai's, so Chinese floats high; mitigations (palt, `span lang="zh"` vertical-align −0.05em) are in the detail file. Pure-CJK headlines have no such issue.

## Known Gaps

- The three families load from Google Fonts. Fallbacks are Georgia (italic serif), system-ui (sans), Courier New (mono); without Cormorant italic the system loses much of its character, though Georgia italic substitutes acceptably.
- Noto Serif SC has no true italic, so Chinese in the default stacks falls back upright and loses the italic moment; the LXGW WenKai pairing above is the intended remedy, and even it sacrifices italic for handwritten warmth. WenKai is single-weight, so h3 hierarchy in CJK comes from size alone (or Noto Serif SC 500 as h3 alternate). LXGW WenKai TC may render a few glyphs in Traditional forms (e.g. 設 for 设); for pure Simplified decks, make Noto Serif SC primary and reserve WenKai for cover/chapter accents.
- The `.light` class is preserved for backwards compatibility but renders identically to `.dark`; the light aliases (`--c-bg-light`, `--c-fg-light`) point at the dark tokens. There is no light theme, inversion, or "reset" slide — a deck needing one must accept the monochromatic limit or step outside the system.
- Animation infrastructure (`[data-anim]`, keyframes) exists but durations are 0, so it is a no-op; re-enabling motion means changing `--dur-slide` and `--dur-enter`.
- Pin-annotation sits at `bottom: calc(var(--pad-y) * 0.9)`, just inside the padding boundary; at very small viewports it may approach the slide edge.
- The compare split (two near-identical navies) may be hard to perceive on low-contrast displays or in heavy ambient light, and desaturated `teal` may read as muted blue rather than teal on some displays.
- No embedded print stylesheet in the source; static export depends on unwinding the deck container for sequential rendering.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/vellum-tokens.md` — verbatim YAML token definitions: every color, alias, typography, spacing, canvas, and component token with exact font stacks and fields. Open with `muse.read` when you need exact token fields rather than the condensed tables above.
- `~/workspace/custom-skills/frontend-slides/vellum-cjk.md` — full CJK treatment: pairing table, stacked font-family CSS, baseline-mismatch mitigations, Google Fonts loading markup, universal adjustments, aesthetic notes, known CJK gaps. Open with `muse.read` when building a Chinese or mixed-script deck.
- `~/workspace/custom-skills/frontend-slides/vellum-source-behavior.md` — original template's viewport-fluid canvas, scaling, presenter, and print behavior. Open with `muse.read` only for source history; the fixed-stage policy above overrides it.
