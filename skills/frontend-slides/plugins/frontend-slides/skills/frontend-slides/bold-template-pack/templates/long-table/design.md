---
version: alpha
name: Long Table
description: "A warm, single-ink editorial system in the register of a supper-club poster, a small-batch zine, or a Risograph-printed program. One ink — warm rust terracotta #B53D2A — on buttery cream paper #FAF1E2, with a subtle 4px radial-dot texture. Bricolage Grotesque 700–800 uppercase display; Fraunces 400–600 italic-default body and metadata. Pill buttons, outlined edition badges, italic edition numerals, dashed/solid 1.5px borders."
colors:
  paper: "#FAF1E2"
  paper-d: "#F2E5CF"
  paper-vd: "#E8D7B6"
  ink: "#B53D2A"
  ink-dp: "#8E2D1F"
  rule: "#B53D2A"
  ink-32: "rgba(181, 61, 42, 0.32)"
  ink-78: "rgba(181, 61, 42, 0.78)"
  ink-50: "rgba(181, 61, 42, 0.5)"
---

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; it may letterbox or pillarbox, but it must not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. The original template was viewport-fluid (`100vw`/`100vh`/`vw`/`vh`/`clamp()`); treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

Exact type, spacing, and component tokens are in the detail file listed at the end; open it before writing CSS.

## Overview

Long Table is a **single-ink editorial system** — supper-club poster, Risograph zine, small-press dinner program. Every visible mark (headline, paragraph, border, rule, pill, page number) is one warm rust terracotta ink (`#B53D2A`) on buttery cream paper (`#FAF1E2`), like one-color screen printing or letterpress where each extra color is a separate pass. The only chromatic variation is opacity: 100% for primary marks, 78% for de-emphasized metadata, 32% for internal dividers, 10% for the paper-texture dots. Adding any second hue (navy, green, yellow) shatters the printed-program register; there is no accent color to reach for.

A **paper-texture overlay** sits on every slide: a 4px-tile radial-dot pattern (0.5px dots in 50%-opacity ink at 10% overall opacity) via `.stage::before`, pointer-events disabled. Invisible at conversational distance, visible up close, it gives the cream its printed-paper grain. It is essential, not optional decoration; flat `#FAF1E2` without it reads as digital.

Depth is **flat and printed**: no shadows, gradients, blur, glow, or filled shapes. Elevation comes only from 1.5px solid ink borders, 1px solid/dashed internal dividers at 32% opacity, the texture, and text opacity layering.

**Density: rich-but-curated.** One major Bricolage display moment anchored by 2–4 supporting groups (cards, pills, ledger rows, info pairs) per slide — e.g. a cover with hero title, tagline, action pills, stats, and a big edition numeral; an index with topbar headline plus three rich cards; a menu with five course rows. A lone headline reads as missing its program; eight competing blocks read as broken.

## Colors

- **Paper** `#FAF1E2` — the default slide background; warm buttery cream, not white, not beige.
- **Paper dark** `#F2E5CF` — secondary tonal surface, used sparingly. **Paper very dark** `#E8D7B6` — accent surface, reserved.
- **Ink** `#B53D2A` — every text run, border, rule, pill outline, page number. `rule` is an alias for the same hex. **Ink deep** `#8E2D1F` — deeper rust, reserved for emphasis, used sparingly.
- **Ink @ 78%** — de-emphasized metadata that should recede (pairing notes, meta-tags under quotes).
- **Ink @ 50%** — inside the paper-texture radial-dot gradient only.
- **Ink @ 32%** — 1px solid and dashed internal dividers in cards, between ledger and course rows.

Defaults: background paper; text, headline, body, and structural borders ink; page number full ink, nav-hint ink at 45% opacity. If a moment must stand out, scale up the type or use the jumbo numeral — never add a color. Emphasis mechanisms are only scale, Fraunces weight 400→600, italic↔roman switch, and opacity 100%→78%. No underline, no color emphasis.

## Typography

Two Google Fonts, both with optical-size axes (critical: small sizes get sturdier strokes, large sizes finer detail; fallbacks without `opsz` flatten both extremes):

- **Bricolage Grotesque** (`opsz` 12..96; loaded 400/600/700/800, **only 700 and 800 used**) — every display moment, always **uppercase with negative letter-spacing** (-0.005em to -0.012em): covers, headlines, card titles, course names, quote bodies, info values, who-tags, tracked edition labels. Weight 800 is the default; 700 is for quote body, course names, info values, who-tags, and tracked edition labels. Sentence-case Bricolage does not exist here; changing any of weight/uppercase/tracking reads as a different system.
- **Fraunces** (`opsz` 9..144, roman and italic, weights 400/500/600 loaded; 400 is the working weight, 600 the in-body bold in either style) — every body and metadata moment, **italic by default** at weight 400: paragraphs, ledes, taglines, pills, page numbers, edition labels. Roman is the exception, only for info-keys (tracked uppercase, where italic tracking feels out of place — though the `info-key` token itself specifies italic; see the source-behavior detail file) and card description bodies (more readable at small size). Bold inside body is Fraunces 600, never 700/800. Keep body paragraphs short and lyrical — italic is the body voice, with no clean fallback for long technical text or code.

The signature hero is a **massive italic Fraunces edition numeral, up to 480px**, on cover-class slides — a typographic centerpiece filling the cover/featured slide's right half in place of illustration, paired with a small tracked Bricolage label beneath and an italic Fraunces meta line.

Size ladder (maxima; exact clamps in the tokens detail file — do not invent new sizes): jumbo numeral 480, cover title 180, section/manifesto display 160, featured-edition headline-xl 140, routine topbar headline **120 (the default headline)**, menu/programme headline-md 100, quote 96 at weight 700, card title 44, course name and info value 28 at weight 700, edition label 30 italic, lede 28 italic, tagline 26 italic, body paragraph **22 italic (the default body)**, stats 22 italic, pill text 20 italic, tracked edition label and who-tag 18, card body 17 roman, meta-tag / info-key / page number 16, nav-hint 13.

## Layout and Chrome

Padding and gaps use the spacing tokens in the detail file: horizontal padding default / wide (featured, calendar) / narrow (menu, quote — forces a column); top padding lower on covers to give the title room; bottom padding leaves room for page-number chrome. Translate these proportions to the 1920×1080 stage.

Every slide carries an **italic Fraunces page number at the bottom-right** — the system's spine; without it slides feel unanchored. A faint italic **nav-hint** (e.g. `← → to navigate`, 45% opacity) sits at the bottom-left of the viewport.

Slides with a **topbar** (index, calendar) put a Bricolage headline on the left and a small italic Fraunces label-tag on the right, separated below by a 1.5px solid ink rule — the universal section opener.

Border-radius is only **999px** (pills), **50%** (edition badges), or **0** (cards, rect-tags, info-cards, rows, dividers). No medium radii (4/8/12px).

Borders: **1.5px solid ink** for all structure (cards, pills, badges, rect-tags, topbar dividers, who-row top borders, info-card outlines); **1px solid ink-32** for internal dividers above content and between ledger/course rows; **1px dashed ink-32** below card content and between info-rows. Never thicker than 1.5px, never dotted (dots belong to the texture). The solid-above / dashed-below pairing is the card-rhythm device.

## Components

All shapes are single-weight ink outlines with no fill. Exact paddings, placements, and grids are in the tokens detail file.

- **Pill** — fully rounded (999px) outlined button holding short italic Fraunces text; the CTA/action element. Pills cluster in action rows, separated by a **pill divider** (`·` or `/`, italic, 70% opacity).
- **Rect-tag** — the pill's sharp-cornered cousin for category/status/metadata chips. Pill for actions, rect for metadata; do not conflate them.
- **Edition badge** — ~38px circular outline holding one italic Fraunces digit, **always paired with an italic "EDITION N." label** as one unit; either alone reads as broken, and the label is never non-Fraunces.
- **Outlined card** — primary content card: card-top metadata row, 1px solid ink-32 divider, Bricolage card title, Fraunces (roman) description, then a meta-row separated above by a 1px dashed ink-32 divider.
- **Info-card** — wider outlined panel of key/value info-rows (tracked uppercase key, Bricolage 700 uppercase value) separated by 1px dashed ink-32 dividers.
- **Ledger row** — calendar/schedule/index pattern: multi-column grid (typical 80px / 130px / 1.6fr / 0.9fr / auto), 1px solid ink-32 border-bottom, cells are tags, labels, or pills; reads as a guestbook or reservation log.
- **Course row** — menu/programme pattern: 64px / 1fr / auto grid, 1px solid ink-32 border-bottom, holding a Fraunces num-tag, Bricolage name plus Fraunces description, and a Fraunces pairing tag.

## CJK Content

For Chinese decks use **Strategy A: all 思源宋体 Noto Serif SC** across every role, replacing both Latin faces — identity here is carried by the single ink, outlined shapes, and paper texture, not the Latin faces. Bricolage roles take weight 700, Fraunces roles weight 400 upright (Chinese has no italic; slanted Han glyphs read as broken, so the italic-default warmth is lost and the ink/texture must carry it). The hero numeral becomes a Chinese ordinal or season character (「三」「春」) at weight 400, and the edition marker becomes 「第三期」or 「第 03 期」. Full pairing table, font stacks, loading link, and universal CJK adjustments are in the CJK detail file; open it before any Chinese deck.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/long-table-tokens.md` — exact frontmatter tokens (all color, typography clamp, spacing, canvas, and component specs), the full 23-token type scale table, and the padding/gap scale with uses. Open with `muse.read` before writing CSS for this template.
- `~/workspace/custom-skills/frontend-slides/long-table-cjk.md` — full CJK pairing table, Strategy A font stacks, font-loading link, universal CJK adjustments, aesthetic notes, and the known italic-Mincho gap. Open with `muse.read` before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/long-table-source-behavior.md` — original viewport-fluid responsive behavior (superseded by the fixed-stage policy), presenter behavior, print/export notes, and known gaps (font loading/offline fallback, `opsz` dependence, texture artifacts, empty CSS rule blocks, unused loaded weights, jumbo-numeral glyph checks). Open with `muse.read` when preserving presenter behavior, exporting, or diagnosing a limitation.
