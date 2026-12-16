---
version: alpha
name: Retro Windows
description: A Windows 95 / 98 desktop-OS aesthetic rendered as a presentation system. Every slide is a window — beveled chrome, navy gradient title bar, MS Sans Serif body type, chart areas, group boxes, and panels arranged as 1995 software UI. Palette is the original Win9x system colors with retro accents (DOS green, brick red, mustard yellow, teal cyan) for status text and chart data. Press Start 2P and VT323 appear sparingly for nostalgic punctuation. Half playful nostalgia, half functional dashboard — a deck that reads as software running on a CRT monitor.
---

## Frontend Slides Fixed-Stage Policy

When used by the `frontend-slides` skill, generate the deck as a **fixed 1920×1080 stage** scaling uniformly to the viewport. Preserve 16:9 on every screen including phones; letterbox or pillarbox, never reflow slide content for mobile.

This overrides any source-template responsive behavior. Original viewport-fluid values (`100vw`, `100vh`, `vw`, `vh`, `clamp()`, max-width 1200px windows, the 900px media query) are source history and design proportions to translate into 1920×1080 stage coordinates, not live responsive rules. Use `deck-stage.js` or an equivalent inline scaler: render each slide at 1920×1080, scale the whole stage with one transform, and verify screenshots for text overflow and panel overlap.

## Overview

Every slide is a `win-window`: beveled chrome, navy-gradient title bar, three buttons (`_`, `[]`, `X`) top-right, and a body of application-style content. There are no modern slide titles — only window titles styled as uppercase filenames (`README.DOC`, `DATAVIEW.CSV`, `METRICS.LOG`, `AGENDA.TXT`, `EXPLORER.EXE`, `FEATURES.INI`, `TIMELINE.PRJ`, `PRESENTATION.EXE`).

**Density is high.** Win9x UIs packed every pixel: group boxes full of controls, status bars with multiple readouts, tightly composed dialogs. A slide with one centered headline and empty space reads as broken. Pack the window body with stacked panels, group boxes, tables, charts, button strips, and a status footer — each slide should feel like an application screen with several regions working at once. The CRT scanline texture only reads over dense content.

Depth is **bevel illusion only**: raised = highlight top-left, shadow bottom-right; sunken = the inverse. No blurred drop-shadows anywhere.

## Colors

| Token | Hex | Role |
|---|---|---|
| `bg-light` | #d4d0c8 | Button-face chrome: windows, panels, group boxes, buttons (default non-content fill) |
| `bg-gray` | #c0c0c0 | Table headers, scrollbar track, inactive nav dots, chart gridlines |
| `bg-dark` | #808080 | Desktop behind windows; inactive title-bar start |
| `white` | #ffffff | Content fill: sunken panels, inputs, table cells, progress wells; title-bar text. White = content, gray = chrome |
| `black` | #000000 | Deepest bevel shadow; raised border right/bottom |
| `text-dark` | #222222 | Default body text (not pure black) |
| `text-gray` | #555555 | Secondary text, captions, status hints |
| `blue-navy` | #000080 | Primary: title-bar start, headlines, chart bars, progress fill, active nav dot, list chevrons |
| `blue-bright` | #0000a0 | Title-bar gradient end; second chart variant |
| `blue-light` | #1084d0 | Tertiary chart variant |
| `green-retro` | #008000 | OK / success / live / growth (`READY`, `LIVE`, `Approved`) |
| `red-retro` | #800000 | Errors, hard warnings |
| `yellow-retro` | #808000 | Moderate risk, warning chart segments |
| `cyan-retro` | #008080 | Tertiary chart segments, secondary status |

Aliases: `btn-face`=bg-light, `btn-highlight`=white, `btn-shadow`=#404040, `btn-dark-shadow`=black.

Defaults: desktop `bg-dark`, window body `bg-light`; headlines navy (black headlines read wrong-era); body `text-dark`; captions `text-gray` 12px; chart order navy → blue-bright → blue-light, then green/cyan/yellow for categorical segments; progress fill solid navy, no gradient; active title bar navy→blue-bright with white text, inactive #808080→#a0a0a0; dark text on sunken white.

Accent hues are status signals with fixed meanings, not paint: never green for decoration, never red for non-warnings. No modern saturated hues (purples, oranges, magentas).

## Typography

Three faces, distinct roles:

- **MS Sans Serif, Segoe UI, Tahoma, Geneva, Verdana, sans-serif** — nearly all text. The system-font stack is the aesthetic; never substitute a custom display sans. (macOS lands on Geneva/Verdana, Windows on Segoe UI/MS Sans Serif, Linux on a sans-serif fallback.)
- **Press Start 2P** — 8-bit pixel display, sparingly: splash titles, closing send-off. Always navy, centered, once or twice per deck. Illegible as body text.
- **VT323** — CRT terminal monospace: bottom nav hint, terminal-output regions, marquee. Optional; the deck works without it. Overproduced as headlines.

No italic, no decorative underline (links may underline). Emphasis = weight 400→700 plus color switch (navy, green, red).

| Token | Size/weight | Use |
|---|---|---|
| `text-xl` | 32px / 700 (1.2) | Hero headline in window body |
| `metric-xl` | 30px / 700 navy (1.1) | KPI hero number |
| `text-lg` | 22px / 700 navy (1.3) | Default primary headline / section heading |
| `text-md` | 18px / 400 | Prose paragraphs (line-height 1.6) |
| `body` | 16px / 400 | Default working body (1.5) |
| `text-sm` | 14px / 400 | Captions, list items, buttons, table cells (1.5) |
| `title-bar` | 14px / 700 (1.0), letter-spacing 0.5px | Title-bar filename, uppercase, white |
| `group-box-title` | 13px / 700 (1.0) | Notched group-box label |
| `text-xs` | 12px / 400 | Fine print, status hints, slide counter (1.4) |
| `pixel-display` | 20–24px Press Start 2P | Splash/closing title (line-height 1.8) |
| `terminal` | 22px VT323 | Terminal body / marquee (1.2) |
| `nav-hint` | 16px VT323 (1.0) | Bottom keyboard hint |

Fixed integer pixel sizes only (12, 13, 14, 16, 18, 22, 30, 32); no `rem`/`em`/`clamp` for body type — sub-pixel sizing breaks the 96-DPI OS illusion. With stacked windows/panels, the primary message goes in the first window's body at `text-lg` navy 700; go larger only for an explicit hero/splash.

Non-optional whenever the element appears: uppercase filename title bars; the `_ [] X` cluster; the 18px `win-icon` lockup (white square, 1px black border, single navy letter mnemonic — P, A, R, D, F, G, M, E, T — at 11px/700); beveled window chrome; navy 700 body headlines; status words at weight 700 in their status color; group-box titles in a background-painted notch masking the border (never let the border run through the title).

## Layout and Spacing

Window anatomy, stacked vertically: title bar (padding 4px 8px; left icon+filename, right three buttons) → body (padding 20px 24px 24px) → optional status strip (`panel-raised`/`panel-sunken` with source, last updated, count, status badge; separate 3–4 data points with `•`). Multiple windows per slide (timeline quarters, comparisons): only one active navy title bar, the rest inactive gray.

Spacing: slide padding 24px 32px 44px 32px (extra bottom clears nav chrome); panel-raised 16px; group-box 20px 18px 16px 18px (extra top clears notched title); panel-sunken 12px; gaps 6 / 10 / 16 / 24px.

Persistent chrome outside slides: nav dots bottom-center (one per slide, clickable); slide counter bottom-right (sunken chip, `N / TOTAL`, 12px); nav hint bottom-left (VT323 16px, `<-- ARROW KEYS to navigate -->`). CRT overlay above everything (see Depth, Shapes, Borders).

Presenter: ArrowRight/Down/Space advance, ArrowLeft/Up reverse, Home/End jump; no touch swipe by default. No print stylesheet — printing renders the active slide only.

## Depth, Shapes, Borders

- **Raised**: 2px solid white top/left + 2px solid black right/bottom, plus `inset 1px 1px 0 white, inset -1px -1px 0 #404040`. Windows, raised panels, buttons, nav dots.
- **Sunken**: 2px solid #404040 top/left + 2px solid white right/bottom. Group boxes, sunken panels, inputs, progress tracks, checkboxes.
- **Pressed** button inverts its bevel. No hover states — the era predates them; bevel inversion is the only state change.
- **No rounded corners anywhere** (radius 0; tiny round details inside chart canvases excepted). **No blurred `box-shadow`/`drop-shadow`/rgba shadow tints.**
- Border weights: 2px bevel (universal), 1px thin (table cells, win-icon, hr lines), `1px inset` (marquee). Borders are never colored — only white+black or #404040+white.
- White-vs-gray contrast is the second depth cue: white wells project as data, gray recedes as structure.
- **CRT overlay** (keep on every slide): fixed full-viewport, `repeating-linear-gradient(0deg, rgba(0,0,0,0.03) 0 1px, transparent 1px 3px)`, z-index 9999, pointer-events none. It is the CRT texture tying the deck together; consider toggling off only for actual projection, where it can read as noise.

## Components

Exact token/component spec: see Detail Files. Working summary:

- **win-window** — `bg-light`, raised bevel; the framing primitive, at least one per slide.
- **win-titlebar** — navy→blue-bright gradient, white 14px/700, padding 4px 8px; inactive variant gray gradient. Buttons decorative but always present.
- **win-btn** — 20×18px raised mini button (`_`, `[]`, `X`); active inverts bevel.
- **btn-retro** — raised gray command button, padding 6px 24px, 14px/400; clusters like OK/Cancel/Help, Export/Print.
- **group-box** — sunken container, `bg-light`, padding 20px 18px 16px 18px; title absolute top -10px left 12px, `bg-light` background, padding 0 8px, 13px/700 (fieldset/legend pattern). Clusters related controls/content.
- **panel-raised** — raised gray, 16px padding; tool palettes, button strips, status footers, chart host.
- **panel-sunken** — sunken white well, 12px padding; inputs, KPI/status readouts, read-only data.
- **progress-bar** — sunken white well, 100% × 24px (16px inside a feature card), 2px padding, solid navy fill div; width = value, no animation beyond width transition.
- **retro-list** — no list-style; navy `>` chevron via `::before` on each item. Never native bullets.
- **retro-check** — 16px sunken white square, literal lowercase `x` when checked; bevel inverted vs buttons. Never native form controls.
- **retro-table** — 14px, border-collapse; `bg-gray` headers with 1px #404040 borders, white cells with 1px `bg-gray` borders, #f0f0f0 zebra rows, cell padding 6px 10px.
- **marquee** — sunken white well, `1px inset` bg-gray border, padding 3px 0, text translating 100%→-100% over 14s linear infinite, no pause-on-hover; splash/closing slides.
- **tree-item** — Explorer tree: `+`/`-` expand marker, 📁/📄 glyph, label; 14px, 24px indent per level.
- **KPI tile** — square group-box variant: title (`Revenue`, `Customers`, `Retention`, `NPS Score`), 30px navy metric, green delta (`▲ +18.3%`), 12px gray context (`vs previous quarter`); 4-up rows.
- **nav-dot** — 12px beveled square, `bg-gray` inactive; active navy fill with 4px white center square.
- **Separators** — vertical: 2px #404040 + 1px white left border, margin 0 12px. `hr-retro`: 1px #404040 top + 1px white bottom, margin 14px 0.
- **scrollbar** — 16px, flat `bg-gray` track, raised-bevel gray thumb (webkit).
- **Hourglass/sleep glyph** — single ⌛ or 💤 at 40–52px on splash/closing as an OS-feel cue.
- **Charts** — Chart.js (4.4.7, CDN) canvas inside `panel-raised`, rendered lazily when the slide activates; colors navy ladder then green/cyan/yellow; axis labels MS Sans Serif 11–12px `text-dark`; gridlines 1px `bg-gray`.

## CJK Content (summary)

Pair every Latin system role with one CJK family, **Noto Sans SC** (700 for title-bar/headline/metric/section, 400 for body/caption/list/table), appended to the stack: `'MS Sans Serif', 'Segoe UI', Tahoma, Geneva, Verdana, 'Noto Sans SC', sans-serif`. A Win9x localization used a single system CJK face, not a display+body pairing. Press Start 2P and VT323 are Latin-only — never substitute a pixel-style Chinese font; for a Chinese display moment use large Noto Sans SC and let the pixel character go, reserving the accent fonts for Latin moments (`LOADING...`, footer hints).

Adjustments: body line-height 1.75–1.85, display 1.15–1.25; letter-spacing 0 on CJK (drop title-bar 0.5px); no uppercase transform on CJK; full-width punctuation; no period on display headlines; pangu spacing (`使用 Claude`); one font per sentence. Title bars: keep Latin filenames (`METRICS.LOG`, most authentic) or Chinese descriptor + Latin extension (`季度指标.LOG`, more readable). Status badges translate short （就绪 / 在线 / 通过 / 警告） at 700 in the status color. Group-box notches and the CRT overlay work identically in Chinese. Chart/chip text: Noto Sans SC 400 at 11–12px. Full guidance and font-loading snippet: see Detail Files.

## Building a Slide (checklist)

1. Wrap in `win-window`: navy title bar, `win-icon` letter, uppercase filename (`.EXE .DOC .LOG .TXT .CSV .INI .PRJ .BMP`), `_ [] X` cluster.
2. Content regions: `group-box` for clustered items, `panel-raised` for tool strips/dashboards/chart hosts, `panel-sunken` for white-well displays.
3. Headline `text-lg` navy 700; hero `text-xl` or Press Start 2P 20–24px.
4. Metric tiles: group-box + `metric-xl` navy + green delta + 12px gray context.
5. Charts: Chart.js, navy ladder first, status colors for categories, canvas in `panel-raised`.
6. Lists `>` chevron, checkboxes literal `x`, trees 📁/📄 — never native controls.
7. Buttons `btn-retro` in clusters; status badges 700 in semantic color, never decorative.
8. Status footer strip with 3–4 `•`-separated data points.
9. Fill the slide densely; spareness breaks the aesthetic.

Don't: round corners; blur shadows; add modern brand colors or colored borders; use `rem`/`em`/`clamp` body sizes; set body text in Press Start 2P/VT323; title-case window names; omit the button cluster; add hover states; compose sparse slides.

## Known Gaps

Press Start 2P/VT323 (Google Fonts) and Chart.js 4.4.7 load from CDNs: the deck stays coherent if the fonts fail, but charts render as empty canvases if Chart.js does. Full gap list (bevel rendering at extreme zoom/DPI, no hover by design, glyph metrics, marquee reduced-motion, inline-SVG noise variance): see Detail Files.

## Detail Files

- `~/workspace/custom-skills/frontend-slides/retro-windows-tokens-and-components.md` — exact frontmatter: all color/typography/spacing tokens and per-component specs. Open with `muse.read` when implementing CSS and exact values or component dimensions are needed.
- `~/workspace/custom-skills/frontend-slides/retro-windows-cjk.md` — full CJK guidance: pairing table, single-family strategy, font-loading snippet, title-bar options, known CJK gap. Open when a deck contains Chinese/CJK content.
- `~/workspace/custom-skills/frontend-slides/retro-windows-source-behavior.md` — source template's responsive/scaling behavior (superseded by the fixed-stage policy above), presenter/print/chart behavior, and full known-gaps list. Open for source behavior or gap details.
