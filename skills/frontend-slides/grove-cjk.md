# Grove — CJK and International Content

Detail file for `bold-template-pack/templates/grove/design.md`. Open before any Chinese/CJK deck in this template. The source deck is bilingually structured (Noto Serif SC / Noto Sans SC fallbacks) but contains no actual Chinese content; the pairing below is the recommended CJK layer on top of it.

## Recommended Chinese pairing

| Role | Chinese face | Weight | Why |
|---|---|---|---|
| Display / h1 / h2 / h3 (Playfair roles, 2–10vw) | 霞鹜文楷 LXGW WenKai | 400 | Literary, hand-set warmth mirroring Playfair Display at weight 400 — never bold, exactly the Grove rule |
| Quote text / mark (8vw mark, 3.2vw text) | 霞鹜文楷 LXGW WenKai | 400 | The same literary warmth carries the quote moment; Chinese has no italic, so the face does the expressive work |
| Stat figure (4.5vw, coral) | 霞鹜文楷 LXGW WenKai | 400 | Keeps stat figures in the Playfair register; coral carries the accent |
| Watermark numeral (18vw) | 霞鹜文楷 LXGW WenKai | 400 | Works at this scale with LXGW WenKai's open letterforms |
| Body / lede (Jost roles, 1.05–1.45vw) | 思源宋体 Noto Serif SC | 300–400 | Mincho body voice — calm, literary, sits back like Jost weight 300 |
| Label / kicker / chapter-num (JetBrains Mono roles) | 思源等宽 Noto Sans Mono CJK SC | 300–400 | Preserves the typewriter-chrome quality for kickers and footlines |

## Mixed-content strategy

Use **Strategy C** — keep Playfair Display as the Latin serif and let CJK glyphs fall through to LXGW WenKai. Playfair at weight 400 (never bold) is the system's most important typographic commitment; replacing it wholesale with a CJK serif would break the monograph / boutique-brand-book register. Add LXGW WenKai as the preferred CJK display face ahead of Noto Serif SC:

```css
/* Playfair roles (display, h1, h2, h3, quote, stat, watermark) */
font-family: 'Playfair Display', 'LXGW WenKai TC', 'Noto Serif SC', Georgia, serif;
/* Jost roles (lead, body, caption) */
font-family: 'Jost', 'Noto Serif SC', system-ui, sans-serif;
/* JetBrains Mono roles (label, kicker, chapter-num, stat-label) */
font-family: 'JetBrains Mono', 'Noto Sans Mono CJK SC', monospace;
```

Note the Jost stack: the source lists `'Noto Sans SC'`, but for Grove's literary register swap to `'Noto Serif SC'` — the Mincho body voice is closer to Jost 300's "good paper" feel than the Hei sans face. Avoid Chinese body in Noto Sans SC; the geometric sans tips the system from "good paper" to "modern app."

Baseline mismatch at display sizes (5.5–10vw) is mild — LXGW WenKai and Playfair Display sit at similar optical baselines, so mixed-script headlines like `A Quiet 山林` read cleanly. The `<em>` italic-coral accent is the delicate piece (see Known CJK gap).

## Loading

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=LXGW+WenKai+TC&family=Noto+Serif+SC:wght@300;400;500&family=Noto+Sans+Mono+CJK+SC:wght@300;400&display=swap" rel="stylesheet">
```

LXGW WenKai TC is the version hosted on Google Fonts and covers both traditional and simplified glyphs.

## Universal CJK adjustments

Apply to every CJK block, regardless of size or role:

- **Loosen line-height by 0.05–0.08.** Full-width CJK glyphs carry more visual weight than Latin; Latin-tuned line-heights (1.0–1.1 display, 1.65–1.75 body) read cramped in Chinese. Bump display to 1.15–1.25, body to 1.7–1.85.
- **Remove negative letter-spacing on CJK headlines.** Playfair's -0.01em to -0.03em tracking collides Chinese glyphs. Set `letter-spacing: 0`, or a tiny positive `0.02em` if the headline feels packed.
- **Never `text-transform: uppercase` on CJK text.** It does nothing on Han glyphs but silently breaks mixed-script lines where the JetBrains Mono portion was meant to be capitalized.
- **Use Chinese full-width punctuation** (`，。：；！？「」『』（）`) inside Chinese sentences, not Latin equivalents. Mixing punctuation systems in one sentence reads as a typesetting error.
- **No period (。) at the end of CJK headlines.** Body paragraphs keep their 。
- **Pangu spacing (盘古之白)** between CJK and adjacent Latin/digits: `2026 年 5 月`, not `2026年5月`. Type the spaces or use a `pangu.js`-style auto-spacer.
- **One font per sentence.** Don't switch between LXGW WenKai and Noto Serif SC mid-sentence; pick the face matching the role and commit for the whole run.

## Aesthetic notes

The em-dash bullet works in Chinese without modification — same Unicode glyph (—), reading as a deliberate mark before a Chinese list item. Keep the bullet column in Noto Sans Mono CJK SC weight 300 coral, mirroring the Latin pattern (coral em-dash in JetBrains Mono).

The watermark numeral (18vw, 6% opacity) is particularly effective in Chinese: render a Chinese ordinal character (e.g. 「三」or「五」) instead of a Western digit. At 6% opacity it reads as faint texture, and the Han glyph's denser weight balances the slide better than a thin Western numeral.

## Known CJK gap: the `<em>` accent

The signature `<em>` italic-coral treatment is the hardest piece to translate: **Chinese has no italic** — slanted Han glyphs read as broken, not emphasis. Grove's CSS sets only the coral color on headline `<em>`; the italic comes from the browser's default `<em>` styling. In Chinese the slant does nothing, so emphasis collapses to coral text inside the headline — still a deliberate accent, but one of the two emphasis dimensions (color + slant) is lost.

Two options: (1) accept color-only emphasis and let coral carry the weight — sufficient for many Grove decks; or (2) switch the `<em>` portion to a different face inside Chinese headlines, e.g. **站酷小薇体 (ZCOOL XiaoWei)**, for face-based contrast approximating Latin italic:

```css
.h1 em, .h2 em, .h3 em, .quote-text em {
  color: var(--c-accent);
  font-family: 'Playfair Display', 'ZCOOL XiaoWei', 'LXGW WenKai TC', serif;
  font-style: italic; /* Latin renders italic; CJK ignores */
}
```

Test per deck.
