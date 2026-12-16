---
version: alpha
name: Sakura Chroma
description: Cassette-package editorial system on warm cream paper with a six-color primary palette and warm-brown ink — Big Shoulders Display 900 display, Albert Sans body, JetBrains Mono tabular/tag content, Noto Sans JP accents; petal-cluster blobs, diagonal multi-color ribbon bands, 32-point starburst seals, red rectangular stamps, tracked uppercase micro-labels. Hand-curated industrial editorial, warm but disciplined, playful but tightly typeset.
---

# Sakura Chroma

## Frontend Slides Fixed-Stage Policy

When this design system is used by the `frontend-slides` skill, generate the final deck as a **fixed 1920×1080 stage** that scales uniformly to the browser viewport. Preserve a 16:9 slide canvas on every screen, including phones; letterbox or pillarbox, but do not reflow slide content for mobile.

This policy outranks any source-template responsive behavior. If a detail file describes the original template as viewport-fluid (`100vw`, `100vh`, `vw`, `vh`, `clamp()`), treat those values as design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline stage scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify rendered screenshots for text overflow and panel overlap.

## Identity

Every slide is a printed product page from a small 1970s Japanese audio-products catalogue / lo-fi product zine, with the cassette as visual metaphor: petal-cluster blob marks, diagonal multi-color ribbon bands, 32-point starburst seals, red rectangular stamps, mono spec rows, color-coded chips, equalizer bar charts, spec checklists.

Density is **medium-high** — a packed catalogue page where every region does concurrent work (topbar title + meta-label, primary visual + secondary panels, a chip/stamp/seal as punctuation; 4-card product grids, 7+-row ledgers, hero stat + equalizer dashboards, cover stacking lockup + petals + ribbons + hero numeral + checklist + footer). A single centered headline is a deliberate manifesto exception, not the norm.

## Colors

- **Paper `#F1E6CB`** — warm cream canvas, default surface for every slide. **Paper Dark `#E5D6B0`** — darker tonal sibling for layered/half-region surfaces sitting beneath another paper region.
- **Ink `#3A2516`** (alias `line`) — deep warm brown, the structural color: all text, borders, dividers, hard-shadow color, seal fills, topbar rules. Never pure black.
- **Red `#E5392A`** — primary emphasis: inline `em` in display headlines, red stamps, first card topstrip, hero numerals.
- **Pink `#E54489`** — cover lockup-bar background, ribbon, second card topstrip, chips.
- **Orange `#F09131`** — petal, ribbon, third card topstrip, chips.
- **Yellow `#F0BC2A`** — petal, ribbon; categorical accent.
- **Green `#3D9F47`** — petal, ribbon, chips, equalizer bars.
- **Blue `#3F8BC4`** — petal, ribbon, fourth card topstrip, chips, second hero statistic paired with red, and `em` color on quote spreads where red is overloaded.

Defaults: headlines, body, borders, and mono text are ink (mono key labels may use `opacity: 0.7`); red appears inside an ink headline only as `em` emphasis; hero numerals are red (pair blue for a second); stamps are red with cream text; seals are ink with cream text; text on any primary-color or ink surface is cream paper — the only inversion. Chip order: red → pink → orange → blue → green. The six colors have no fixed semantics (red ≠ danger, green ≠ success) except red's attention register; never introduce a seventh color, and never use a colored border — borders are always ink.

## Typography

Four Google Fonts, each locked to its role — never substitute, never cross roles:

- **Big Shoulders Display** (display, 900; 700 only for ledger row titles) — condensed industrial sans for every display moment: hero numerals, statements, lockups, card names, section titles, seal/stamp text. Always negative letter-spacing (-0.012em to -0.025em); default tracking reads untreated. Never body paragraphs.
- **Albert Sans** (body, 400/500; 600–700 emphasis; 700 micro-labels) — clean humanist sans for paragraphs, descriptions, tracked-caps labels. Never display moments.
- **JetBrains Mono** (data, 400/500) — spec rows, dates, chips, page numbers, equalizer ticks, meta tags: anything that reads as data, not editorial. A spec row in Albert Sans reads as a sentence.
- **Noto Sans JP** (accent, 500/700) — sparing Japanese characters (限定版) for the Matsumoto-workshop register; drop the import if a deck has no Japanese content.

No italic, no underline. Emphasis is inline `<em>` color shift (red default, blue on quote spreads), Albert weight 400 → 700, or a face switch. Every micro-label is uppercase with tracking (0.16em standard, 0.18em/0.2em eyebrows, 0.32em loosest manifesto kicker); stamp text is uppercase Big Shoulders 900 at +0.02em. Line-height: display 0.84–0.94, body 1.4–1.5, micro/mono 1.0–1.3 — inverting these breaks the rhythm. A slide using display + body + mono together reads catalogue-correct; one face alone reads flat.

Scale (source `clamp()` proportions; exact tokens in the detail file): disp-hero 120–280px (cover hero numeral), disp-title 80–180px (colophon/closing), disp-statement 70–168px (manifesto), disp-lockup 56–130px (cover brand lockup bar), disp-quote-lg 56–130px (large pulled quote), disp-section 52–100px (section topbar — default headline; choose disp-statement instead only for a single centered statement), disp-quote 48–110px (standard pulled quote), disp-brand 32–56px (brand sub-mark/wordmark), disp-card-name 28–48px, num-hero 110–240px (primary statistic, red; sub-unit inline at ~34% size in ink), num-md 70–150px (secondary statistic), ttl-row 22–30px at 700; body-emphasis 15–20px/600 (lead paragraph), body 14–17px, body-md 14–15px (cards), micro-spec 14–20px/700 at 0.04em (spec-checklist labels), micro/micro-lg/micro-xl 12–14px/700; mono-md 14–16px (tabular date/value), mono-tag 12–14px (chips), mono 11–12px (spec rows, page numbers, eq ticks); stamp-text 20–28px, seal-text 22–38px; jp inherits size at 500.

## Layout and Persistent Chrome

Most content slides use a frame inset from the edges (36–72px top/left/right, 72–110px bottom to clear the page number) holding a **topbar** — display-section title left, tracked-caps meta-label right, aligned-end, over a 1.5px ink rule — above the body. Cover, manifesto, and quote spreads break the frame and layer petals, ribbons, hero numerals, and lockups freely. Source spacing proportions: topbar gap 12–22px, grid gap 16–26px, column gap 28–56px, card padding 14–20px × 16–24px, page-number inset 20–36px / 24–44px.

Two chrome elements: a **page number** on every content slide (part of the slide, not a global overlay) — JetBrains Mono 11–13px, `NN / TT`, bottom-right, non-optional — and a global **nav hint** at fixed bottom-left, JetBrains Mono 10–12px `← / → · space` at 0.36 opacity.

## Depth, Shapes, and Borders

Depth is color-block layering (ribbons behind numerals, petals behind lockups, topstrip tabs on cards, stamps over ribbons), paper grain, and one hard shadow — never blurred shadows, `drop-shadow`, or rgba shadow tints. The only shadow is `8px 8px 0 ink` (zero blur), reserved for the quote callout (qbody-box) and other paper-on-ribbons elements that earn the lift; most cards are defined by their 1.5px ink border alone.

Every slide carries the **paper-grain texture**: a 4px-period halftone-dot radial-gradient (`rgba(58,37,22,0.55)` 1px dot) at 16% opacity over the stage. Required — removing it makes the deck a flat web template.

Border radius is 0 everywhere except perfect-circle petals (50%) and the starburst seal (polygon clip-path). Border weights, always ink: 1.5px standard (cards, topbar/ledger-header rules, qbody-box, cover rules), 2px spec-checklist checkboxes, 1px equalizer separator, 1px `rgba(58,37,22,0.22)` hairline ledger dividers and equalizer off-segment borders, 1px dashed rule between a card's description and its spec rows.

## Components in Brief

Exact component tokens are in the tokens detail file.

- **Petal cluster** — 4–5 overlapping perfect circles (never ellipses), absolutely positioned by percentage in a bounded container, colors mixed across the palette, never all one color. Brand-mark anchor in corners, quote ornament. The signature decorative element; a single petal is its atomic unit.
- **Ribbon band** — 5 stacked solid bars (pink, orange, yellow, green, blue), each 160% wide at its own top offset, rotated -22° or +22°, anchored to one edge and bleeding off the opposite. Atmospheric layering for cover, closing, and stripe spreads only — not a routine slide element.
- **Rosette seal** — 32-point starburst clip-path (never 8/16-point; reuse the same polygon everywhere), ink fill, cream Big Shoulders 900 glyph of 1–4 characters ("26", "VOL 26", abbreviation). Authority mark for covers/colophons; reserve it and the stamp for authority moments — overuse degrades both.
- **Red stamp** — red rectangle, cream uppercase text, optional -3° rotation; status badges (COMPLETE, AS SEEN ON, LIMITED) and product callouts.
- **Product card** — 1.5px ink border, colored topstrip (18–32px Pantone-style tab; red/pink/orange/blue variants), stacked body: card name → Albert description + extras → dashed rule → mono spec rows. The catalogue grid's primary unit.
- **Spec checklist** — rows of 14–20px ink-bordered square boxes (checked = ink fill with cream `×`, not a checkmark) plus tracked-caps labels (COLOR, LO-FI, STEREO, LP); also in the cover footer.
- **Ledger row** — 5 columns (date mono | title Big Shoulders 700 | edition Albert | chip | nr square indicator); 1.5px ink header rule, hairline body dividers. **Chips** are mono uppercase cream text on a palette background.
- **Equalizer chart** — 8 columns × 6 stacked tiles, `column-reverse` so on-segments (one palette color per column) stack from the bottom like a VU meter; off-segments are translucent ink tint. Preserve the column-reverse behavior when editing.
- **Qbody-box** — paper quote container, 1.5px ink border, 8px hard ink shadow, sitting on diagonal ribbons.
- **Brand lockup** — Big Shoulders 900 wordmark over Albert Sans 600 sub-mark, positioned absolutely near the cover petals.

## CJK Content

Pair display with **站酷小薇体 ZCOOL XiaoWei** (single weight) and body/micro/mono-CJK with **霞鹜文楷 LXGW WenKai**; Noto Sans JP accents stay, but on a Chinese-primary deck render those characters in WenKai so they read as Chinese, not a Japanese loan. Drop all tracking to 0 on CJK (negative display tracking and tracked-caps micro-labels have no CJK equivalent; keep Latin tracking in mixed labels), no uppercase, body line-height 1.75–1.85, display 1.15–1.25, full-width punctuation, no period on display headlines, 盘古之白 spacing, one font per sentence. `em` color shifts and all decorative motifs work unchanged; a single Chinese character (限, 新, 季) in the seal reads as a maker's mark. Spec rows stay mixed: Latin values in mono, Chinese descriptors in WenKai inline. XiaoWei has no 900 weight, so reserve CJK display for cover/quote elegance and keep hero numerals as Latin figures in Big Shoulders 900. Loading snippets and full rationale are in the CJK detail file.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/sakura-chroma-tokens.md` — exact frontmatter token YAML (colors, typography `clamp()` values, spacing, component specs), type scale, and padding scale. Open with `muse.read` when implementing CSS and exact values are needed. Note: its verbatim description says "12-point" seals; 32-point is correct.
- `~/workspace/custom-skills/frontend-slides/sakura-chroma-cjk.md` — full CJK pairing table, mixed-content strategy, font loading URLs and stacks, universal adjustments, aesthetic notes, and the single-weight gap. Open before any Chinese/CJK deck.
- `~/workspace/custom-skills/frontend-slides/sakura-chroma-source-behavior.md` — original viewport-fluid canvas/responsive scaling, presenter keys and swipe, print behavior (none defined), and known gaps (font loading/self-hosting, fixed 4px grain, hardcoded seal polygon, ribbon coverage on tall viewports, equalizer fragility, hero-stat sub-units, unused Noto Sans JP, faint nav hint). Open when preserving presenter behavior, exporting, or diagnosing a limitation; the fixed-stage policy above supersedes its fluid behavior for generation.
