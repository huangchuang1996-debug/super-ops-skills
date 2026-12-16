# Floorcraft rendered patterns

Full entries for the 11 FC-RENDER rules indexed in `catalog/patterns.md`.

## FC-RENDER-01

**Tier.** floor. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** Computed text color against the painted background is under 4.5:1, or 3:1 for large text.

**Why.** Source color pairs lie once opacity, overlays, and inherited backgrounds stack. Only the render shows what a person sees.

**Fix.** Darken the text token or lighten the surface until the ratio passes. Fix the token, not the one element.

Bad:

```
<p style="color:#bbb;background:#fff">Overdue</p>
```

Good:

```
<p style="color:#4a4a4a;background:#fff">Overdue</p>
```

## FC-RENDER-02

**Tier.** floor. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** Tabbing to a control changes no outline, shadow, border, background, or text decoration.

**Why.** A person on a keyboard cannot tell where they are. outline: none with no replacement is the usual cause.

**Fix.** Style :focus-visible with a 2px outline in an accent token and a small offset. Never remove the outline without a replacement.

Bad:

```
button { outline: none; }
```

Good:

```
button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
```

## FC-RENDER-03

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** The document is wider than the viewport, so a horizontal scrollbar appears.

**Why.** Sideways scroll on a phone hides content and breaks the swipe. One wide child is usually the cause.

**Fix.** Find the widest element in the detail. Let it wrap, give it max-width: 100%, or put it in its own scroll container.

Bad:

```
<div style="width:1600px">Wide content</div>
```

Good:

```
<div style="max-width:100%;overflow-x:auto">Wide content</div>
```

## FC-RENDER-04

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** Text is cut off by overflow: hidden with no ellipsis, spills past its box or the card that holds it, sits under a neighboring element, or draws over other text.

**Why.** Clipped values read as different values. Overlapping labels are unreadable. A row wider than its card loses its last characters under the next card at phone width.

**Fix.** Let the box grow, wrap the text, or truncate with an ellipsis and expose the full value in a title or tooltip. In a grid, size tracks with minmax(0, 1fr) and let rows wrap.

Bad:

```
<div style="width:120px;overflow:hidden;white-space:nowrap">Quarterly revenue summary</div>
```

Good:

```
<div style="width:120px;overflow:hidden;white-space:nowrap;text-overflow:ellipsis" title="Quarterly revenue summary">Quarterly revenue summary</div>
```

## FC-RENDER-05

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** A button, link, or control renders smaller than 24px in a direction, and a 24px circle centered on it overlaps another target.

**Why.** Small targets that crowd each other cause missed and wrong taps, with a mouse as well as a finger. WCAG 2.2 sets 24px, or enough spacing, as the AA minimum at every screen size.

**Fix.** Raise the hit area to at least 24px with padding or min-height, so the icon can stay small. Or space the targets so a 24px circle around each touches no other. 44px is the stricter optional target.

Bad:

```
<button style="width:16px;height:16px">x</button><button style="width:16px;height:16px">y</button>
```

Good:

```
<button style="min-width:24px;min-height:24px;padding:4px">x</button>
```

## FC-RENDER-06

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** With reduced motion emulated, a CSS or script animation is still playing after the page settles.

**Why.** Motion triggers vestibular symptoms for some people. The setting exists so they can turn it off.

**Fix.** Wrap animations in a prefers-reduced-motion: no-preference query, or set animation: none under reduce.

Bad:

```
.spin { animation: spin 1s linear infinite; }
```

Good:

```
@media (prefers-reduced-motion: no-preference) { .spin { animation: spin 1s linear infinite; } }
```

## FC-RENDER-07

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** console.error output or a page error during load.

**Why.** A console error on first load is a broken request, a missing asset, or a script that died halfway.

**Fix.** Open the console text in the detail, fix the failing request or script, and reload clean.

Bad:

```
<script>console.error("missing config")</script>
```

Good:

```
<script>console.log("ready")</script>
```

## FC-RENDER-08

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** An axe-core rule other than color contrast fails, such as a missing page language, image alt, or form label.

**Why.** These are the automated failures assistive tech trips on first. The detail names the axe rule.

**Fix.** Follow the axe rule named in the detail. Most are one attribute or one label.

Bad:

```
<html><img src="chart.png">
```

Good:

```
<html lang="en"><img src="chart.png" alt="Revenue by month">
```

## FC-RENDER-09

**Tier.** floor. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** Rendered text shows a value the code never filled in, such as a cell that reads undefined or a heading with {{name}} in it.

**Why.** The person reads a bug as data. It means the field name, the fetch, or the formatter is wrong, and every screenshot of it looks broken.

**Fix.** Find the binding in the detail. Fix the field name or the formatter, and render a stated empty value, such as Not shipped, when the data is missing.

Bad:

```
<td>{row.shipDate}</td>
```

Good:

```
<td>{row.shippedAt ? dateFmt.format(new Date(row.shippedAt)) : "Not shipped"}</td>
```

## FC-RENDER-10

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** A button or link is visible, but a sticky bar, an overlay, or a sibling sits on top of most of it.

**Why.** The person clicks the control and hits whatever is on top. It looks like a dead button.

**Fix.** Find the covering element in the detail. Fix its z-index, its size, or pointer-events, or move the control out from under it.

Bad:

```
<header style="position:sticky;top:0;height:64px"></header><button style="margin-top:-40px">Save</button>
```

Good:

```
<header style="position:sticky;top:0;height:64px"></header><button>Save</button>
```

## FC-RENDER-11

**Tier.** reflex. **Surfaces.** admin, product, marketing. **Check.** render.

**Tell.** The first family in font-family is a name, not a system keyword, and the browser drew the text in some other face because the font is not installed and was never loaded.

**Why.** Every screenshot and every user without that font sees the fallback. The type choices in the design never reach the screen, and nothing reports it.

**Fix.** Load the face with the framework's font loader, a self-hosted file under @font-face, or an imported font package. Or start the stack with a system keyword such as system-ui when the system face is the choice.

Bad:

```
body { font-family: "Atkinson Hyperlegible", sans-serif; }
```

Good:

```
@font-face { font-family: "Atkinson Hyperlegible"; src: url("/fonts/atkinson-hyperlegible.woff2") format("woff2"); font-display: swap; } body { font-family: "Atkinson Hyperlegible", sans-serif; }
```
