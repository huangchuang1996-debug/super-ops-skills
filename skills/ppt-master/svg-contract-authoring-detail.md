# SVG Contract Detail — Inline Properties, Markers, Clipping, Use, Geometry, Canvas (§1–§1.3, §2.1–§4)

Detail for [`scripts/docs/svg-contract.md`](scripts/docs/svg-contract.md) §1–§1.3 and §2.1–§4: registered inline `style` properties and text grammar, line-end marker contract, image clipping mapping, static `<use>` rules and limits, literal/inline geometry grammar, group opacity, and canvas/packaging/root-group bounds boundaries. Open when an exact table, threshold, or rejection boundary in these areas matters; the main contract keeps the summary rule for each section.

## §1 Inline properties and text grammar

**Registered inline `style` properties** (names only; values follow the
element contract):

| Property family | Allowed inline `style` properties |
|---|---|
| Paint and line | `fill`, `stroke`, `stroke-width`, `stroke-dasharray`, `stroke-linecap`, `stroke-linejoin`, `fill-opacity`, `stroke-opacity`, `vector-effect` |
| Text | `font-family`, `font-size`, `font-weight`, `font-style`, `text-anchor`, `letter-spacing`, `text-decoration` |
| Alpha and definition paint | `opacity`, `stop-color`, `stop-opacity`, `flood-color`, `flood-opacity` |
| Literal geometry | The element-specific properties in §2.1 |
| Preview-only | `shape-rendering`; it does not change native geometry |

Conditional properties with a required XML form stay out of inline style:
`filter="url(#id)"`, `clip-path="url(#id)"`, `marker-start` / `marker-end`,
and `baseline-shift="super|sub"` on `<tspan>` are direct attributes.
`!important`, unknown CSS properties, blend modes, isolation, and backdrop
filters fail quality check.

**Text value grammar**: ordinary generated text uses a non-empty
`font-family`, a finite positive unitless-px `font-size`, `font-weight` of
`normal` / `bold` / an integer hundred from `100` through `900`, `font-style`
of `normal` / `italic`, and `text-anchor` of `start` / `middle` / `end`.
Inheritable text declarations belong only on `<svg>`, `<g>`, `<text>`, or
`<tspan>`; `text-anchor` is invalid on `<tspan>`. Unknown or unmapped
declarations fail checker preflight and native export. The full property
table, compatible spellings, and rejection boundaries are in §6.7 of
[`svg-contract-geometry-text-detail.md`](svg-contract-geometry-text-detail.md);
tracking, underline/strike, text outline/alpha, gradient text, and text filter
effects follow [`references/svg-effects.md`](references/svg-effects.md) §6.7.

**Compact inherited authoring**: `--canonical-authoring` reports drift from
the compact form (common typography on `<svg>`, shared paint on the nearest
meaningful `<g>`, explicit child overrides) as an advisory warning;
`compact_svg_styles.py --inplace` applies the same normalization on request to
authored project pages, never to structured template rosters.

DrawingML has no arbitrary per-pixel alpha-compositing path. A registered
single-image text picture/texture fill follows §6.3 of
[`svg-contract-effects-detail.md`](svg-contract-effects-detail.md); arbitrary text-knockout
composites, multi-layer image text, and arbitrary alpha composites remain
bake-required before SVG export.

## §1.1 Line-end markers

`marker-start` and `marker-end` are supported on `<line>` and `<path>` only
when the referenced marker fits this native-arrow contract:

- Reference: exact local `url(#id)` to a `<marker>` in `<defs>`.
  `orient="auto"` or `orient="auto-start-reverse"`; the latter reverses
  `marker-start` while behaving like `auto` at `marker-end`.
- Shape: one direct shape for a DrawingML line end — `triangle` (3-vertex
  `<polygon>` / closed path), `stealth` (simple concave 4-vertex), `arrow`
  (open 3-vertex path), `diamond` (simple convex 4-vertex), or `oval` (one
  `<circle>` / `<ellipse>`). Prefer `<polygon>` for the closed forms; the
  open arrow requires `<path>`. Four-vertex shapes must be simple and
  non-degenerate: convex maps to diamond, concave to stealth.
- Path grammar: one explicit `M`/`L` command per vertex. Triangle, stealth,
  and diamond paths end in `Z`; arrow paths stay open after the third vertex.
  No `H`, `V`, curves, or implicit multi-point `L` inside a marker path.
- Color parity: triangle, stealth, diamond, and oval use a fill matching the
  parent line stroke; the open arrow uses `fill="none"` and a stroke matching
  the parent line stroke. DrawingML line ends inherit the line color.

Other marker shapes have no native mapping and block export instead of being
silently dropped. Marker type is `Native-normalized`; size is `Approximate`
(`sm` / `med` / `lg`). PPTX import compatibility, tolerant recovery,
strict-mode rejection, and diagnostics are indexed in
[`conversion.md`](scripts/docs/conversion.md#import-compatibility-and-recovery-boundary).

## §1.2 Image clipping

`clip-path` maps natively only on SVG `<image>` (including an exact crop
wrapper's inner image). Legacy imported crops may retain an outer-wrapper
clip as compatible input.

- The `<clipPath>` is SVG-namespace, inside `<defs>`, looked up by one exact
  local id; missing, duplicate, foreign-namespace, or malformed references
  fail. It contains exactly one direct supported shape child; multiple shapes
  are not composited.
- Shape is `<circle>`, `<ellipse>`, `<rect>` (optional rx/ry), `<path>`, or
  `<polygon>`. No `clip-rule` or `fill-rule`, direct or in inline `style`.
  Use on shapes, groups, text, or generalized nested SVG targets is forbidden.
- `<circle>` / `<ellipse>` → full-frame `<a:prstGeom prst="ellipse"/>`; the
  child must exactly cover the image frame. A `userSpaceOnUse` circle
  requires a square physical frame; a normalized `objectBoundingBox` circle
  may fill any frame.
- `<rect>` → plain full-frame rect is a compatible no-op; rounded form maps
  to full-frame `<a:prstGeom prst="roundRect"/>` with one physical radius
  adjustment. The rect must exactly cover the image frame and cannot express
  non-uniform physical corner radii.
- `<path>` / `<polygon>` → `<a:custGeom>` with coordinates mapped into the
  image frame.

A contour that depends on even-odd or another explicit winding rule is
outside this mapping and must be rebuilt as one unambiguous visible contour
or pre-rendered.

## §1.3 Static same-document `<use>`

Static local reuse is compile-time authoring shorthand. `finalize_svg.py` and
native export replace each qualifying instance with cloned primitive content;
PPTX-to-SVG import emits the resulting primitives and does **not** reconstruct
the original `<use>` / `<symbol>` structure.

- Reference: SVG 2 `href="#id"`. Legacy `xlink:href="#id"` remains
  read-compatible and Live Preview normalizes it to `href`; if both exist,
  their values MUST match. Author exact `href="#id"` and `url(#id)` fragments
  internally; the expander also reads legacy `xlink:href` and rewrites all
  instance-local cloned IDs.
- Target: one of `<symbol>`, `<g>`, `<use>`, `<rect>`, `<circle>`,
  `<ellipse>`, `<line>`, `<path>`, `<polygon>`, `<polyline>`, `<text>`, or
  `<image>`. Nested local `<use>` is recursively expanded.
- Instance: `<use x>` / `<use y>` finite unitless (explicit `px`
  read-compatible), omitted defaults to `0`. A referenced `<symbol>` MUST
  have a finite four-number `viewBox` with positive width/height, and its
  `<use>` MUST have positive finite unitless `width` and `height` (`px`
  read-compatible). Symbol artwork MUST stay inside its `viewBox`; expansion
  does not reproduce symbol overflow clipping.
- Aspect ratio: default/aligned `meet` values and plain
  `preserveAspectRatio="none"` are supported. `slice`, `refX`, and `refY` are
  forbidden.
- Structural metadata: neither the instance nor its referenced subtree may
  carry `data-pptx-layer*`, chart/table replacement metadata
  (`data-pptx-replace-with`, `data-pptx-replacement-*`,
  `data-pptx-import-source`, `data-pptx-fallback-*`), or
  `data-pptx-placeholder*`. Author those objects directly instead.
- Safety limits: a reachable reference chain may contain at most 64
  instances, and one SVG may expand at most 10,000 local `<use>` instances.

**Forbidden — unsafe local references**: external/file/data URLs, missing
targets, conflicting `href` / `xlink:href`, unsupported target elements,
circular reference chains; duplicate IDs on the referenced target, the `<use>`
instance, or anywhere in the reused subtree; quoted/whitespace CSS fragment
variants such as `url('#id')`.

## §2.1 Literal geometry lengths and inline geometry

**Direct geometry length grammar**: generated SVG writes the following XML
geometry values and `stroke-width` as finite unitless ordinary decimals in the
page `viewBox` coordinate space. The explicit `px` suffix is read-compatible
and receives a recommendation warning. No other unit is registered here.

| Element / surface | Direct length attributes |
|---|---|
| `<svg>`, `<rect>`, `<image>`, `<use>` | `x`, `y`, `width`, `height`; `<rect>` also `rx`, `ry` |
| `<circle>` | `cx`, `cy`, `r` |
| `<ellipse>` | `cx`, `cy`, `rx`, `ry` |
| `<line>` | `x1`, `y1`, `x2`, `y2` |
| `<text>` / positional `<tspan>` | `x`, `y`; `<tspan>` also `dx`, `dy` |
| Any supported painted element | `stroke-width` |

`width`, `height`, `r`, `rx`, `ry`, and `stroke-width` must be non-negative;
the stricter positive `<use>` symbol-viewport rule remains in §1.3. `pt`,
`pc` / `pica`, `in`, `cm`, `mm`, `q`, `em`, `rem`, percentages, unknown units,
non-finite values, expressions, scientific notation, leading plus signs, and
trailing decimal points are invalid here even when generic SVG/CSS defines
them. A missing attribute may use its documented SVG/project default; an
explicitly supplied invalid value never falls back to that default.

**Inline geometry in `style`**: `<rect>` (`x y width height rx ry`), `<circle>`
(`cx cy r`), `<ellipse>` (`cx cy rx ry`), `<image>`, `<svg>`, and `<use>`
(`x y width height`) may carry those properties in the same element's
`style="..."`. The pipeline materializes them as XML geometry attributes
before post-processing and native conversion; an inline declaration overrides
an existing same-name XML attribute. Every non-zero inline value is one finite
`px` literal (`120px`, `-8.5px`); exact zero may be unitless. `width`,
`height`, `rx`, `ry`, and `r` must be non-negative. Percentages, `auto`,
`calc()`, `var()`, `!important`, `inherit`, and every other unit are
forbidden. Line endpoints, text positions, path data, and polygon/polyline
points remain XML attributes.

`<style>`, `class`, selector rules, external stylesheets, and imported styles
remain forbidden; PPT Master does not compute CSS cascade or custom
properties. Root canvas authority remains the `viewBox`, regardless of root
`<svg>` compatibility width/height. Implementation:
[`utils.py`](scripts/svg_to_pptx/drawingml/utils.py).

## §2.2 Group opacity

DrawingML has no isolated group-alpha model. The converter accepts
`<g opacity="...">` and inline group `opacity` by multiplying group alpha into
descendants. That path is `Approximate`; nested group/child alpha multiplies,
and `--native-charts-and-tables` rejects transparent native table/chart
markers. The quality checker reports a non-blocking fidelity warning. New
`svg_output/` puts alpha on the affected descendant paint, text run, picture,
or supported effect instead.

## §4 Canvas and packaging boundaries

**Canvas authority**: `viewBox="0 0 W H"` with positive integer pixels.
Numerically equivalent spellings and positive fractional imported dimensions
remain compatible; export quantizes once at `1 SVG px = 9,525 EMU`.
Invalid/non-finite values, non-zero origin, non-positive size, or unsupported
PowerPoint dimensions are errors. Optional root `width`/`height` do not
override `viewBox`. Root `<svg>` transform is forbidden; nested crop and
`<symbol viewBox>` keep their own contracts.

**Native PowerPoint background promotion**: outside structured mode, the first
eligible visual layer may be a direct full-canvas `<rect>` or one inside a
simple single-child group. Its fill must have a registered native mapping
(solid, linear/radial gradient, or preset pattern), with no transform, filter,
clip, rounding, or visible stroke. Export writes the fill as Slide `p:bg`;
image elements remain pictures. A rebuilt round-trip slide keeps its source
`p:bg`, so a new full-canvas `<rect>` there stays a shape at its SVG paint
position. Structured routes use the narrower explicit solid-background
ownership contract in
[`pptx-structure-interface.md`](references/pptx-structure-interface.md).

**Flat packaging**: `pptx_structure.mode: flat` keeps represented objects
Slide-local; export emits one clean Master plus Blank Layout, removes stock
content placeholders/Layout inventory, and retains the standard
date/footer/slide-number hooks. Without a Layout/Deck owner, Quick uses the
same ownership with converter-default theme scaffolding. Reusable Layouts are
mapped through `page_layouts` / `page_pptx_layouts` in Default and inferred
from the complete structured SVG roster in Quick; ownership is never inferred
from repeated Slide-local geometry.

**Root-group bounds checks**: every visible direct root `<g>` except a compact
helper-authored preset atom declares root-coordinate
`data-pptx-bounds="x y width height"`. The checker fails ordinary root-group
overlap exceeding `1px` on both axes (structured slots, structural-role groups,
and off-canvas Morph staging groups are exempt; structured Slide-local groups
are not). It compares each subcanvas with the root `viewBox`, and estimable
descendant text — including both multiline `<tspan>` forms — with the
subcanvas using the shared per-run width estimate, inline-formula height
envelope, and DrawingML wrapping headroom; it separately compares estimable
visible text with the root `viewBox` before that headroom. Per side, overflow
through `1px` is ignored; module-boundary overflow warns through `5%` and
fails above `5%`, while any larger root-`viewBox` text overflow fails. Bounds
do not clip or reflow; unestimable visible text receives an advisory warning.
Only a wholly off-canvas direct-root Morph endpoint may set
`data-pptx-morph-staging="true"`; its own module bounds still apply, retained
Morph uses an explicit pair, and the marker never excuses partial page
overflow. Primitive fallback (a root with no top-level `<g>` at all) is capped
at 8 visible primitives.
