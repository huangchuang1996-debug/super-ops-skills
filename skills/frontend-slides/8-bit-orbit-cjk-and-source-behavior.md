# 8-Bit Orbit — CJK Content & Source-Template Behavior

Detail for `bold-template-pack/templates/8-bit-orbit/design.md`. Open when building Chinese/CJK decks in this system, or when you need the source template's original responsive, presenter, animation, or print behavior. Note: for `frontend-slides` generation the main file's fixed 1920×1080 stage policy overrides the source responsive behavior below — treat it as source history / proportions to translate, not live rules.

## CJK & international content

Swap the Latin stack for an equivalent Chinese pairing; all recommended Chinese fonts load via CDN, no install.

| Role | Latin (default) | Chinese counterpart |
|---|---|---|
| Display / hero / stat numerals | Tektur 700–900 | 思源黑体 Noto Sans SC 900 |
| Body / hero tagline / quote body | Chakra Petch 400–500 | 思源黑体 Noto Sans SC 400 |
| HUD labels / badges / chart values / counter | Space Mono 400–700 (uppercase + wide tracking) | 思源黑体 Noto Sans SC 500 (no transform, no tracking) |

**Mixed-content strategy A** — single CJK family with built-in Latin coverage: set every text element to `font-family: 'Noto Sans SC', sans-serif`. 思源黑体 Latin glyphs read cleanly beside Chinese, so `使用 Tektur 字体` renders in one face instead of switching mid-word. Collapsing the three Latin voices to one CJK face is the right tradeoff — none of Tektur/Chakra Petch/Space Mono has a credible Chinese counterpart — and hierarchy still works through weight (900/700/500/400) plus the signature shadow stacks.

Loading, in `<head>`:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700;900&display=swap" rel="stylesheet">
```

### Universal CJK adjustments

- **Line-height** +15–25% over Latin: body 1.75–1.85 (from 1.7–1.8), display 1.15–1.25 (from 1.05–1.15). Square, visually full CJK glyphs crowd vertically.
- **Letter-spacing 0** on every CJK run. Tektur's +0.04em and Space Mono's 0.1–0.3em look broken on evenly spaced square glyphs.
- **No `uppercase`** on Chinese text — CJK has no case; remove the transform Space Mono labels normally carry.
- **Full-width punctuation** （，。：；！？「」（））.
- **No trailing 。** on display headlines.
- **盘古之白**: ASCII space between Chinese and adjacent Latin/digits — `8 位赛博 / 1989 模式`, not `8位赛博/1989模式`.
- **One font per sentence**: let 思源黑体 handle mixed sentences; don't let the browser fall back to Tektur/Space Mono mid-sentence for ASCII.

### Aesthetic compensation

A CJK build cannot preserve the three-face contrast, so lean harder on the non-typographic signatures: the stacked text-shadow (yellow +4/+4, navy +8/+8) still works on 思源黑体 900 and carries the arcade voice when the face is generic. Keep every atmospheric overlay (scanlines, grain, CRT vignette, starfields, grid wallpaper) — they do more identity work in CJK than in Latin.

The label pill translates poorly (no wide tracking/uppercase). Render Chinese pills in 思源黑体 500, 0 tracking, no transform, slightly tighter 10–11px instead of 12px to keep the compact silhouette; the navy fill, neon text, and corner brackets carry recognition.

### Known CJK gaps

- **No CDN-loadable Chinese pixel font.** 思源黑体 900 gives heft but loses Tektur's pixel-grid signal; overlays and pixel-bevel shadows must carry the arcade voice alone.
- **No CDN Chinese monospace for HUD labels.** Space Mono's readout voice (monospace rhythm + uppercase + tracking) does not transfer; lean on navy fill + neon text + bracket framing.

## Source-template responsive behavior (superseded for generation)

The source is viewport-fluid: `vw/vh` sizing and `clamp()` ranges, no hard deck breakpoints; font sizes, padding, and gaps interpolate with viewport width. Hero 48→128px, stat numerals 32→56px, body 14.4→18.4px. The 4px pixel unit, 40px grid, 4px scanline stripe, and corner brackets are fixed and do not scale, so pixel chrome reads proportionally finer on larger viewports (intentional).

Component breakpoints: `max-width: 1024px` feature grid 4→2 columns and two-column splits stack; `900px` feature grid collapses further, hbar label column shrinks; `500px` feature grid single column, stats grid stacks.

Canvas: `100vw × 100vh` per slide, stacked vertically in a `slides-container`, navigated by `transform: translateY(...)`, one slide in view, 800ms `cubic-bezier(0.22, 1, 0.36, 1)`. Padding `3vh 4vw`; inner `slide-content` max-width 1200px centered, background fills the viewport.

## Presenter behavior

- Advance: `ArrowDown`, `ArrowRight`, `Space`. Reverse: `ArrowUp`, `ArrowLeft`. `Home` first, `End` last.
- Vertical touch swipe advances/reverses at a 50px threshold.
- Mouse wheel advances/reverses with an 800ms debounce lock.
- Transitions: 800ms `cubic-bezier(0.22, 1, 0.36, 1)` on translateY.

## Animation triggers

Chart bars and stat counters animate in on slide entry with `setTimeout` staggers (100–150ms between items); on exit they reset to 0 so re-entry replays. `prefers-reduced-motion` disables transitions and starfield/particle twinkle. Atmospheric overlays are not animated and stay on always.

## Print behavior

No `@media print` rule; screen-first, printing yields only the active slide. For static export, screenshot each slide — scanlines and grain are CSS-rendered, not assets, so they survive in screenshots.
