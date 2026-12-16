---
version: alpha
name: Scatterbrain
description: "Post-it-note-and-cork-board system: every content block is a pastel sticky note on cork, desk-paper, or warm-gradient texture, pinned with thumbtacks and masking tape, doodled in the corners. Shrikhand display, Zilla Slab body, Caveat hand-script."
colors:
  yellow: "#ffe066"
  yellow-deep: "#ffd43b"
  blue: "#a5d8ff"
  blue-deep: "#74c0fc"
  pink: "#ffc9c9"
  pink-deep: "#ff9f9f"
  green: "#b2f2bb"
  green-deep: "#8ce99a"
  orange: "#ffcc80"
  purple: "#d0bfff"
  cream: "#faf8f3"
  paper: "#f7f5f0"
  ink: "#2d2a26"
  ink-light: "#5c5750"
  shadow: "rgba(45, 42, 38, 0.15)"
  shadow-deep: "rgba(45, 42, 38, 0.25)"
canvas: {width: 1920px, height: 1080px}
spacing:
  slide-pad: 3rem
  post-it-pad-lg: "3rem 4rem"
  post-it-pad-statement: "3.5rem 4rem"
  post-it-pad-md: "2.5rem"
  post-it-pad-sm: "1.5rem"
  gap-lg: "3rem"
  gap-md: "2.5rem"
  gap-sm: "2rem"
---

# Scatterbrain

A Post-it-note-and-cork-board presentation system: the deck is a creative-workshop wall, brainstorming board, or thinker's desk, and every content block is a colored sticky note pinned across a textured surface with thumbtacks, masking tape, and corner doodles. The effect is warmth, play, and tactile creative-process energy — in-progress thinking, not polished conclusions. Exact verbatim token definitions live in the detail files at the end; this document carries every value needed to build with the system.

## Fixed-Stage Policy (frontend-slides)

Generate the deck as a **fixed 1920×1080 stage** that scales uniformly to the viewport. Preserve the 16:9 canvas on every screen, phones included; letterbox or pillarbox, never reflow slide content for mobile. This overrides the source template's viewport-fluid behavior (`100vw`, `100vh`, `vw`, `vh`, `clamp()`, a 900px single-column reflow) — treat those values as proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify screenshots for text overflow and panel overlap. Source navigation/print behavior is recorded in the detail file.

## Palette and Defaults

Seven sticky-note colors, categorical only — yellow is not "warning," green is not "success"; the choice signals which note in the cluster this is. Cycle through them in multi-card grids (never one color across all cards) and pair gradient-filled notes with flat-filled ones for textural variation. The pastels are pale enough that ink text stays legible on every color without inversion.

| Note | Fill | Role |
|---|---|---|
| Yellow | linear-gradient 135deg, #ffe066 → #ffd43b | Default sticky, most common |
| Blue | 135deg, #a5d8ff → #74c0fc | Secondary |
| Pink | 135deg, #ffc9c9 → #ff9f9f | Warm accent |
| Green | 135deg, #b2f2bb → #8ce99a | Cool accent |
| Orange | #ffcc80 flat, no gradient | Tertiary accent |
| Purple | #d0bfff flat, no gradient | Tertiary accent |
| White | #fff + 2px solid ink border | Plain/neutral note (timelines, comparisons); borderless white disappears into cream/paper |

Surfaces and ink: `cream` #faf8f3 (lightest paper, inside paper/warm backgrounds), `paper` #f7f5f0 (page color behind slides; text color on ink surfaces), `ink` #2d2a26 (soft warm charcoal — all headlines, body emphasis, borders, doodle strokes; never pure black), `ink-light` #5c5750 (paragraph body, captions, de-emphasized text; list items and emphasized body take full ink). Shadows: `shadow` rgba(45,42,38,0.15), `shadow-deep` rgba(45,42,38,0.25). Most sticky notes have no border — the fill defines them; borders are always ink, never colored.

**Backgrounds — pick one per slide and vary across the deck** so it never reads monotonous, and never let notes float on plain white:
- `bg-cork` — warm tan/brown radial + linear gradients with an SVG plus-sign pattern at 15% opacity. "Wall of pinned notes"; the tactile default.
- `bg-paper` — cream linear gradient with a faint 40px grid at 8% opacity (graph/notebook paper). "Notes on a desk"; focused content.
- `bg-warm` — cream base with soft yellow/blue/pink radial glows (morning light). Hero and atmospheric slides.

A fixed full-stage SVG fractal-noise **grain overlay** (256×256 tile, 4% opacity, z-index 9999) sits above all content on every slide. It is the texture that ties the deck to its paper register — non-optional.

## Typography: Three Voices

Three Google Fonts, locked roles. Sizes below are source proportions to translate into 1920×1080 stage coordinates (see Fixed-Stage Policy). A slide using one face reads monotonous; all three together read workshop-correct. Substituting any face loses the voice.

- **Shrikhand** (400, its only weight) — chunky decorative display serif, hand-lettered marker-pen feel. Every headline, statement, title, feature-icon glyph, stat value, versus-circle text, oversized callout. Even small 1.3rem card titles.
- **Zilla Slab** (300–700) — friendly slab serif. Body paragraphs and list items at 400, light captions at 300, emphasis at 500–700. Italic (300/400) exists but is rare; emphasis comes from weight or face switching. No underline.
- **Caveat** (400–700) — casual cursive. Personal notes, side annotations, decorative quips ("Jot it down before you forget!", ":)"), stat-divider observations, closing sign-offs, and label-script eyebrows.

| Token | Size | Face/weight | Line-height | Use |
|---|---|---|---|---|
| `display-hero` | clamp(2.5rem, 5vw, 4.5rem) | Shrikhand 400 | 1.1 | Cover/closing oversized headline |
| `statement` | clamp(2rem, 4vw, 3.5rem) | Shrikhand 400 | 1.1 | Centered statement, pulled quote |
| `headline` | clamp(1.8rem, 3.5vw, 3rem) | Shrikhand 400 | 1.1 | Primary slide/section headline (default in a post-it) |
| `title` | clamp(1.3rem, 2.5vw, 1.8rem) | Shrikhand 400 | 1.1 | Card/sub-region title |
| `stat-value` | 1.8rem | Shrikhand 400 | 1.1 | Number in a stat row |
| `caption-subtitle` | 1.3rem | Zilla Slab 400 | 1.6 | Subtitle below a hero headline |
| `body` | clamp(1rem, 1.5vw, 1.25rem) | Zilla Slab 400 | 1.7 | Paragraph body |
| `list-item` | 1.1rem | Zilla Slab 400 | 1.6 | Bulleted/check-marked/compare list row |
| `handwritten-lg` | clamp(1.4rem, 2.5vw, 2rem) | Caveat 600 | 1.3 | Larger handwritten subtitle |
| `handwritten` | clamp(1.2rem, 2vw, 1.6rem) | Caveat 400 | 1.4 | Quip, personal/side note |
| `handwritten-sm` | clamp(1.2rem, 1.5vw, 1.4rem) | Caveat 500 | 1.3 | Small accent label |
| `label-script` | 0.9rem | Caveat 400 | 1.2 | Eyebrow: uppercase, 0.15em tracking |

Display letter-spacing is 0.02em; body has none; only `label-script` carries 0.15em uppercase tracking — that tracking is what turns Caveat from body cursive into a categorical label, and it is non-optional for eyebrows. Between `headline` and `title` for a card's main text: `headline` if the card dominates the slide, `title` if it is one of several smaller cards. Never Zilla Slab for headlines or Shrikhand for body.

## Layout and Density

**Density is medium:** 1–4 sticky notes plus 1–2 accent decorations (floating side-notes, doodles) per slide. One large centered note is a manifesto moment; three feature cards are a layout slide; a main note with 2–4 small floating accents is a hero spread. Crowding or overlapping notes collapses the playful energy into chaos — keep enough negative space to read each note.

Patterns: centered single card (statement, closing, RSVP-style); 2- or 3-column grid of notes with small rotations; chart + legend (white chart card beside a colored legend note); image + text (polaroid photo-frame beside a text-note cluster); free cluster (hero note, 2–4 accents at varied rotations/positions); timeline rows (node + dashed connector + content card, direction alternating); compare (two notes, ink versus-circle centered between). Slide padding 3rem; post-it padding 3rem 4rem (hero/title), 3.5rem 4rem (statement), 2.5rem (standard), 1.5rem (small accent), 2rem generic base; gaps 3rem / 2.5rem (feature grid) / 2rem (timeline rows). No persistent chrome — no progress bar, slide counter, or nav hint; the custom cursor is the only persistent signal.

## Components, Depth, Shapes

**Depth is soft shadow + rotation + tactile layering.** Every post-it carries `box-shadow: 2px 3px 15px shadow, 0 1px 3px shadow-deep` — the blurred outer shadow lifts the note off the surface, the tight inner one is the contact shadow. Photo-frames and chart/diagram canvases carry the outer shadow alone (`2px 3px 15px shadow`). This is the one system in the library that embraces blurred shadows; the pinned-paper metaphor depends on it. Every post-it also carries a small **rotation**: ±1–3° for hero/statement/feature notes, ±5–15° for accent/floating/closing-cluster notes, alternating direction across adjacent notes so the cluster reads hand-placed, not grid-snapped. Never beyond ±15° (wonky), never all one direction (tilted canvas).

**Post-it** — one of the seven fills above, padding from the scale, soft shadow, rotation, usually a pin, sometimes tape. Radius 0; all surfaces (post-its, chart/photo/diagram cards, compare cards) are strict rectangles. Circles are reserved for feature icons, the versus marker, and pins; chart bars get a 3px SVG corner radius.

**Pin** — 16px thumbtack via `::before`, top: -12px, centered, radial-gradient highlight at 30% 30% plus drop and inset shadows so it reads as a 3D bead. Red default (#ff6b6b → #c92a2a); variants blue (#4dabf7 → #1864ab), green (#69db7c → #2f9e44), gold (#ffd43b → #f59f00) to match the note beneath. Every post-it hosting a primary headline gets a pin — pinless reads floating and undefined.

**Tape** — 80×25px translucent white strip via `::after`, top: -15px, centered, rotate(-2deg), background rgba(255,255,255,0.4), 1px border rgba(255,255,255,0.3). Used sparingly; hero/statement/closing notes carry **both pin and tape** — the "officially posted" treatment.

**Feature icon** — 60px circle, 3px solid ink border, one Shrikhand character (A/B/C, 1/2/3, !/✓/✗) at 1.5rem, atop feature post-its as a category marker. The 3px border + Shrikhand glyph is the signature; don't vary it.

**Versus circle** — 60px ink-filled circle, paper-colored Shrikhand text at 1.2rem, shadow `0 2px 8px shadow-deep`, absolutely centered between two compare notes, reading as a 'vs' / 'and' connector.

**Photo frame** — polaroid: white card, 1rem padding around a 4:3 inner image, outer shadow alone, ±1–2° rotation.

**Chart / diagram canvas** — white card, 2.5rem padding, outer shadow alone, ~±1° rotation, hosting inline SVG (bar, donut, pie). Fills use the post-it palette (yellow, blue, pink, green); bar rects carry 2px ink stroke and 3px radius; axis labels Zilla Slab, value labels Caveat; diagram legend rows ink text.

**Stat row** — inside a stat post-it: Zilla Slab label + Shrikhand `stat-value`, padding 1rem 0, 1px dashed rgba(45,42,38,0.2) bottom divider. Compare-list rows use a 1px solid rgba(ink,0.1) divider. Other border weights: 2px ink (white note, chart rects), 3px ink (feature icon, doodles).

**Timeline** — each row: left post-it node with a Caveat phase-label caption, center dashed quadratic-bezier connector (60px tall, stroke-dasharray `8 4`, 0.3 opacity, triangle arrowhead; curve direction alternates row to row, concave up then down), right white-bordered content post-it. Even rows reverse via `flex-direction: row-reverse`.

**Doodle** — decorative SVG (circle, squiggle, triangle, line, X+ pair) placed absolutely in unoccupied corners, 3px ink stroke at 0.15 opacity, 0–2 per slide.

**Custom cursor** — 24×24 SVG thumbtack (red outer, white center, hotspot 12×12) replacing the browser cursor over slides.

## CJK & International Content

Pairing: display roles take **站酷快乐体 ZCOOL KuaiLe** (single weight; chunky, rounded, marker-pen — the closest match to Shrikhand's loud-friendly voice), body roles take **悠哉字体 Yozai** (warm rounded, note-like rather than typeset). Caveat has **no CJK substitute** — keep hand-script moments (quips, margin notes, label-script eyebrows) in Latin even on Chinese-primary slides; the Chinese-body-with-English-handwriting pattern reads as an authentic modern Chinese brainstorm, not a gap. Prefer Latin eyebrows (`CHAPTER ONE`) above Chinese headlines over a Yozai eyebrow, which loses the categorical-label affordance. Font-loading markup and full rationale are in the detail file.

```css
font-family: 'Shrikhand', 'ZCOOL KuaiLe', cursive;   /* display */
font-family: 'Zilla Slab', 'Yozai', serif;           /* body */
```

Universal adjustments: body line-height 1.75–1.85, display 1.15–1.25 (open ZCOOL KuaiLe display to 1.2–1.3 for its chunky strokes); letter-spacing 0 on CJK — drop Shrikhand's 0.02em, tracked Chinese display looks broken; no uppercase transform on CJK; full-width punctuation; no period on display headlines; pangu spacing (`使用 Claude`, not `使用Claude`); one font per sentence. A single Chinese character （新， 巧， 趣） in the feature-icon circle reads as a stamped category mark; versus circles take short words （对比， 与）; stat rows pair Yozai labels （用户数量， 转化率） with KuaiLe numerals. Pins, tape, shadows, rotations, cursor, doodles, and backgrounds are glyph-agnostic and transfer unchanged. Handwritten-style Chinese faces exist （悠果手写体， 站酷庆科黄油体） but none reads as Caveat's casual ballpoint voice — don't force one.

## Known Gaps

- Three Google Fonts (Shrikhand, Zilla Slab, Caveat); Shrikhand is single-weight, so heavier requests fall back. Self-host for production.
- The thumbtack cursor renders inconsistently across browsers (Safari/Firefox scale and hotspot differ from Chrome), is irrelevant on touch devices, and can be visually noisy over text-heavy slides — treat it as a deck-wide accent.
- Background textures are CSS gradients plus inline SVG data-URI patterns; tonal warmth varies slightly with screen color profiles.
- Pin (`::before`) and tape (`::after`) consume both pseudo-elements; any further decorative mark (corner curl, stain) needs a real child element.
- Soft shadows on every note add rendering overhead; 10+ post-its may lag on lower-end devices.
- Cursor, pins, and tape don't interact with screen readers as expected; keep decorative elements hidden from assistive tech.
- Inline SVG charts are hardcoded — no data-binding layer; new values mean recalculating paths and positions by hand.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/scatterbrain-tokens.md` — verbatim YAML token definitions for every color, typography, spacing, and component token. Open with `muse.read` when you need exact token fields rather than the condensed tables above.
- `~/workspace/custom-skills/frontend-slides/scatterbrain-cjk.md` — CJK pairing rationale and font-loading `<link>` markup. Open with `muse.read` when building a Chinese/CJK deck in this system.
- `~/workspace/custom-skills/frontend-slides/scatterbrain-source-behavior.md` — source template's viewport-fluid canvas, navigation, responsive, and print behavior, superseded by the fixed-stage policy. Open with `muse.read` only to understand or reproduce source behavior.
