# SVG Compatibility Contract Reference

The closed grammar `svg_quality_checker.py` and the `svg_to_pptx.py` exporter
preflight enforce on generated SVG. The canonical authoring form lives in
[`shared-standards-core.md`](../../references/shared-standards-core.md) and
[`svg-effects.md`](../../references/svg-effects.md); this reference and its
detail files hold the mapping tables, accepted-but-warned spellings, rejection
boundaries, and import-side behavior. Enforcement is shared — the checker imports the same
validators as the exporter (`svg_to_pptx/drawingml/utils.py`, `converter.py`,
`text_properties.py`) — so a failing check is the boundary export would reject.
Section numbers mirror `shared-standards-core.md` (`§1.x`, `§2.x`) and
`svg-effects.md` (`§6.x`). Full tables live in the detail files at the end;
each section below keeps the rule and points to its detail.

## §1 Inline properties and text grammar

Registered inline `style` properties are only: paint/line (`fill`, `stroke`,
`stroke-width`, `stroke-dasharray`, `stroke-linecap`, `stroke-linejoin`,
`fill-opacity`, `stroke-opacity`, `vector-effect`), text (`font-family`,
`font-size`, `font-weight`, `font-style`, `text-anchor`, `letter-spacing`,
`text-decoration`), alpha/definition paint (`opacity`, `stop-color`,
`stop-opacity`, `flood-color`, `flood-opacity`), literal geometry (§2.1), and
preview-only `shape-rendering`. `filter="url(#id)"`, `clip-path="url(#id)"`,
`marker-start`/`marker-end`, and `baseline-shift="super|sub"` on `<tspan>` are
direct attributes, never inline. `!important`, unknown CSS properties, blend
modes, isolation, and backdrop filters fail.

Text uses a non-empty `font-family`, finite positive unitless-px `font-size`,
`font-weight` `normal`/`bold`/integer hundred `100`–`900`, `font-style`
`normal`/`italic`, and `text-anchor` `start`/`middle`/`end`. Inheritable text
declarations belong only on `<svg>`, `<g>`, `<text>`, `<tspan>`; `text-anchor`
is invalid on `<tspan>`; unknown/unmapped declarations fail preflight and
export. `--canonical-authoring` warns (advisory) on drift from compact
inherited authoring; `compact_svg_styles.py --inplace` normalizes authored
pages on request, never template rosters. DrawingML has no arbitrary
per-pixel alpha compositing: registered single-image text picture fill is
§6.3; knockout/multi-layer/alpha composites are bake-required.
Detail: authoring file §1; full text table in geometry/text file §6.7.

## §1.1 Line-end markers

`marker-start`/`marker-end` on `<line>`/`<path>` only, referencing one local
`<marker>` in `<defs>` by exact `url(#id)`, `orient="auto"` or
`"auto-start-reverse"` (reverses start). The marker holds one shape for a
DrawingML line end: `triangle` (3-vertex polygon/closed path), `stealth`
(simple concave 4-vertex), `arrow` (open 3-vertex path), `diamond` (simple
convex 4-vertex), or `oval` (`<circle>`/`<ellipse>`); prefer `<polygon>` for
closed forms. Marker paths use one explicit `M`/`L` per vertex, closed forms
end in `Z`, no `H`/`V`/curves/implicit multi-point `L`. Closed/oval fill
matches the parent stroke; the arrow is `fill="none"` with matching stroke.
Other marker shapes block export. Type `Native-normalized`, size
`Approximate` (`sm`/`med`/`lg`). Import/recovery/strict behavior:
[`conversion.md`](conversion.md#import-compatibility-and-recovery-boundary).
Detail: authoring file §1.1.

## §1.2 Image clipping

`clip-path` maps natively only on `<image>` (including an exact crop
wrapper's inner image; legacy outer-wrapper clips remain compatible). The
SVG-namespace `<clipPath>` in `<defs>` is looked up by one exact local id and
holds exactly one direct `<circle>`, `<ellipse>`, `<rect>` (optional rx/ry),
`<path>`, or `<polygon>`; no `clip-rule`/`fill-rule` anywhere; shapes, groups,
text, and nested targets are forbidden. Circle/ellipse and rect clips must
exactly cover the image frame and become preset picture geometry (`ellipse`,
or `roundRect` with one radius; plain rect is a no-op); path/polygon become
`<a:custGeom>` inside the frame. Even-odd-dependent contours must be rebuilt
as one unambiguous contour or pre-rendered. Detail: authoring file §1.2.

## §1.3 Static same-document `<use>`

Compile-time shorthand: `finalize_svg.py` and export clone the referenced
primitives into each instance; PPTX import never reconstructs `<use>`/`<symbol>`.
Author `href="#id"` (legacy `xlink:href` read-compatible; both present must
match) to a `<symbol>`, `<g>`, `<use>`, `<rect>`, `<circle>`, `<ellipse>`,
`<line>`, `<path>`, `<polygon>`, `<polyline>`, `<text>`, or `<image>`; nested
`<use>` expands recursively and cloned IDs are rewritten. `<use x/y>` are
finite unitless (`px` read-compatible), default `0`; a `<symbol>` needs a
finite positive `viewBox`, positive unitless instance `width`/`height`, and
artwork inside its `viewBox`. Default/aligned `meet` and plain
`preserveAspectRatio="none"` only — no `slice`/`refX`/`refY`. The instance and
subtree may carry no `data-pptx-layer*`, chart/table replacement, or
`data-pptx-placeholder*` metadata. Limits: chain ≤64 instances, ≤10,000
expansions per SVG. External/file/data URLs, missing or unsupported targets,
cycles, duplicate IDs, and quoted `url('#id')` are forbidden.
Detail: authoring file §1.3.

## §1.4 Imported native PowerPoint shapes

`pptx_to_svg.py` emits rendering-neutral metadata (`data-pptx-object`,
`-shape-id`/`-scope`, `-frame`, `-prst`, `-av-*`, `-part`, preview hashes,
connector endpoints, `p:style`/`p:txBody`/`a:custGeom` payloads, effect
diagnostics) for objects from `p:sp`, `p:cxnSp`, or `p:grpSp`. It applies only
to lossless import SVGs and unchanged imported objects remaining Slide-local
or in a slot during mirror materialization; ordinary authored SVG needs none
of it, and there is no source-payload opt-in marker. Never infer object kind
from path appearance; bounds never replace `data-pptx-frame`; a stale preview
hash or `effect-status="unsupported"` stops checker/export; unknown presets
and unsupported geometry never downgrade to `rect`; shear stops export.
Model-facing coordinates (authoring-IR frame, `data-pptx-bounds`,
translate/rotate-center/matrix `e f`) use at most two decimals; protected
values (path/points, crop ratios, gradient offsets, opacity, scale, canonical
preset and lossless frames) are never compacted. Full metadata table, compact
payload transport (`templates/native_payloads.json.gz`), representation split,
source refs, decoration extraction, source-proxy fallback, registry rules, and
fidelity boundary: import/native detail file §1.4.

## §1.5 Authored native PowerPoint presets — machine contract

Selection: [`native-shape-authoring.md`](../../references/native-shape-authoring.md).
The compact fragment `preset_shape_svg.py` prints carries
`data-pptx-authoring="preset"` once on the logical `<g>`, with
`data-pptx-object` (`shape`, or `connector` exactly for connector-family
presets; authored connectors require `fill="none"` plus a visible stroke and
export as unconnected `p:cxnSp`), `data-pptx-prst`, `data-pptx-frame`, and
`data-pptx-av-*` generated together once on the group — frame in exact
space-separated ordinary decimals, authoritative over visible bounds. Base
paint once on the group (visible stroke: explicit width); optional direct
`filter="url(#id)"` is shape-presets-only (§6.4); ordered direct `<path>`
children are registry layers only, labels outside; no carrier/wrapper/
fingerprint in canonical authoring. V1 paint: `none` or six-digit HEX,
optional channel opacity, width, cap, join; gradients/patterns stay ordinary
SVG. Checker and export rerender from preset + frame + adjustments + paint
and fail closed on drift — regenerate the whole fragment, never hand-edit
metadata or paths. Unchanged: `Native-stable` one `p:sp`/`p:cxnSp`, text
outside, no invented attachment/action/hyperlink
([`native-hyperlinks.md`](../../references/native-hyperlinks.md)).
Template-ownership, reusable-template boundary, validation, and legacy
compatibility: import/native detail file §1.5.

## §2.1 Literal geometry lengths and inline geometry

Direct geometry lengths (`x y width height rx ry` on svg/rect/image/use as
applicable, `cx cy r`, `cx cy rx ry`, `x1 y1 x2 y2`, text/tspan `x y dx dy`,
and `stroke-width`) are finite unitless ordinary decimals in `viewBox` space;
`px` is read-compatible and warns; every other unit, percentage, expression,
scientific notation, leading plus, or trailing decimal point is an error, and
an explicit invalid value never falls back to a default. Sizes/radii/
`stroke-width` are non-negative. The same geometry properties may instead
appear in the element's own `style` as finite `px` literals (zero may be
unitless) for rect/circle/ellipse/image/svg/use; they materialize as XML
attributes and override same-name attributes. Line endpoints, text positions,
path data, and points remain XML attributes. `<style>`, `class`, selectors,
and external/imported styles are forbidden — no cascade or custom properties.
`viewBox` is canvas authority regardless of root width/height.
Detail: authoring file §2.1.

## §2.2 Group opacity

No isolated group-alpha model: `<g opacity>` multiplies into descendants
(`Approximate`, nested alpha multiplies, checker warns non-blocking;
`--native-charts-and-tables` rejects transparent native markers). New
`svg_output/` puts alpha on the descendant paint, run, picture, or effect.

## §4 Canvas and packaging boundaries

`viewBox="0 0 W H"`, positive integer pixels (equivalent/fractional imported
spellings compatible; export quantizes once at `1 SVG px = 9,525 EMU`).
Non-zero origin, non-positive size, invalid/non-finite values, unsupported
PowerPoint dimensions, and root `<svg>` transform are errors; root
width/height never override `viewBox`. Outside structured mode, a first
eligible full-canvas `<rect>` (direct or in a simple single-child group) with
a registered fill and no transform/filter/clip/rounding/visible stroke
promotes to Slide `p:bg`; images stay pictures, and a round-trip slide keeps
its source `p:bg`. Structured routes use
[`pptx-structure-interface.md`](../../references/pptx-structure-interface.md).
`pptx_structure.mode: flat` keeps objects Slide-local with one clean Master
plus Blank Layout (date/footer/slide-number hooks retained); Layout ownership
comes from `page_layouts`/`page_pptx_layouts` (Default) or the structured
roster (Quick), never from repeated geometry. Every visible direct root `<g>`
except a compact preset atom declares `data-pptx-bounds`; ordinary root-group
overlap over `1px` on both axes fails (structured slots, structural-role, and
Morph-staging groups exempt), module text overflow warns through `5%` and
fails above it, larger root-`viewBox` text overflow fails, bounds never clip
or reflow, and primitive fallback (no top-level `<g>`) caps at 8 visible
primitives. Detail: authoring file §4.

# Part II — Effects and Geometry Grammar (`svg-effects.md` §6)

Mirrors [`svg-effects.md`](../../references/svg-effects.md); shared
implementation [`utils.py`](../svg_to_pptx/drawingml/utils.py) (§§6.2–6.8) and
[`paths.py`](../svg_to_pptx/drawingml/paths.py). Full tables and numeric
boundaries are in the two Part II detail files.

## §6.2 Color, alpha, and opacity

Canonical paint is uppercase `#RRGGBB`; alpha goes in channel opacity
(`fill-`/`stroke-`/`stop-`/`flood-opacity`, picture `opacity`), each
`Native-stable` (shadow alpha `Approximate`). Named colors, `rgb()`/`rgba()`,
`hsl()`/`hsla()`, `#RGB`/`#RGBA`/`#RRGGBBAA`, and legacy bare hex are
compatible; alpha-bearing spellings are `Native-normalized` with a
recommendation warning. Empty/malformed/unrecognized paint errors — never
`noFill` or default black; `transparent` is no fill/line. Opacities are
finite unitless `0..1` (clamped finite accepted; stop/flood percentages
accepted, warned). Effective fill alpha = color alpha × group opacity ×
element opacity × fill-opacity. Import tolerates and records unsupported
paint in `conversion-report.json` unless `--strict`. Detail: effects §6.2.

## §6.3 Gradients and text picture fill

Gradients: direct `<linearGradient>`/`<radialGradient>` in `<defs>`, unique
id, exact `url(#id)`, ≥2 stops with explicit color and finite non-decreasing
offsets, `objectBoundingBox` only; no `href` inheritance, `gradientTransform`,
`spreadMethod`, external/quoted refs, or CSS gradients. Linear
`Native-normalized`, radial `Approximate` (focus kept, outer center/radius
normalize to `0.5`); coincident linear endpoints, out-of-circle radial focus,
and degenerate gradient strokes (zero intrinsic width/height) are invalid.
Shapes take gradient fill/stroke, line/polyline stroke only, text fill only,
image none. Text picture fill is only
`<pattern data-pptx-text-image-fill="stretch|tile">` with exactly one image,
applied by direct `fill="url(#id)"` on text/non-positional tspan.
Detail: effects §6.3.

## §6.4 Shadows and glow

Filters are native-effect metadata, not a pixel-filter surface: one
`<defs><filter>` by direct `filter="url(#id)"` (never inline style) on rect,
circle, polygon, image, path, text, one validated compact preset `<g>`, or an
exact outer `<g>` whose sole visual child is one clipped image. One filter =
one DrawingML effect (`Approximate`): non-zero offset → outer shadow, zero/no
offset → glow. Generated form is `feDropShadow` or the full blur + flood +
composite + merge graph, never bare blur (compatible input only); required
parameters are never defaulted. Other primitives, multiple effects, and
filters on tspan/ordinary `<g>` are forbidden. Detail: effects §6.4.

## §6.5 Image carriers and crop transport

Cover/crop: readable raster dimensions plus aligned `slice` (native
`srcRect`, `Native-stable`); aligned `meet` fits (`Native-normalized`);
`preserveAspectRatio="none"` stretches; `<image opacity>` fades; shaped
pictures use §1.2. Aspect grammar is closed: omit for `xMidYMid meet`, `none`
alone, or one of nine alignments plus explicit `meet`/`slice`. A non-trivial
clip disables `meet` fit; never combine `filter` and `clip-path` on one image
(clipped: clip on image, filter on exact outer `<g>`). Every image needs
explicit positive width/height and one decodable source (PNG, JPEG, GIF,
WebP, BMP, TIFF, SVG, EMF, WMF); missing/corrupt/mislabeled sources error,
never zero-byte media. Nested `<svg>` is exact crop transport only.
Detail: effects §6.5.

## §6.6 Lines, dashes, caps, joins, markers

Solid stroke/width/alpha: `Native-stable`. Preset dashes (`4,4`/`6,3`→`dash`,
`2,2`→`sysDot`, `8,4`→`lgDash`, `8,4,2,4`→`lgDashDot`) and canonical custom
dash (exactly two positive finite unitless decimals, scaled by stroke width)
are `Native-normalized`; longer lists reduce to the first pair with a
recommendation. Cap `butt`/`round`/`square`, join `miter`/`round`/`bevel`:
`Native-stable`. `vector-effect`: exactly `none`/`non-scaling-stroke`.
`stroke-dashoffset`: no general mapping, §6.10 only. Unknown units, one-value
arrays, zero/negative dash entries error. Detail: geometry/text §6.6.

## §6.7 Text property grammar

Canonical values in §1; compatible spellings (`medium`→500, `semibold`→600,
reversed decoration order, `letter-spacing` px/pt/em, physical `font-size`
units) normalize, warned where noted. Weight `normal`/`100..500` regular,
`bold`/`600..900` `b="1"`; `italic` `i="1"`, oblique invalid; `text-anchor`
maps to paragraph alignment, invalid on tspan; `baseline-shift` exact direct
`super`/`sub` on tspan only. Negative `letter-spacing` must leave every output
run positive estimated advance and its frame positive extent — checker and
converter reject without clamping; splitting runs does not evade it.
Unregistered `font-*`/`text-*` properties error. `xml:space`
`default`/`preserve` (direct on text/tspan) follows Chromium/SVG2 whitespace;
source line breaks never create paragraphs. Detail: geometry/text §6.7.

## §6.8 Closed transform grammar

Only lowercase `translate`/`scale`/`rotate`/`matrix`, exact finite unitless
counts (1/2, 1/2, 1/3, 6), whitespace-or-one-comma separators; units, unknown
functions, malformed separators fail. Text and text-containing groups:
translate-only or one rotate. Scale/mirror/matrix: geometry/image (or
geometry/image-only group/use) with finite non-zero orthogonal axes.
`skewX`/`skewY`, zero axes, and shear — including cumulative across ancestors —
are forbidden. Chart/table markers: translate/scale only. Source order is
back-to-front z-order (`Native-stable`). Detail: geometry/text §6.8.

## §6.9 Freeform grammar and rounded rectangles

`M/L/H/V` → absolute `M/L`, `S/Q/T` → explicit cubic, `A` → cubic segments
≤90° (`Approximate`); rest `Native-normalized`. Path/points: finite unitless
ordinary decimals (scientific/leading-plus/trailing-dot read-compatible,
warned); export consumes the whole attribute, never fragments. Path starts
`M`/`m`; arc flags exactly `0`/`1`; polygon ≥3 pairs, polyline ≥2; non-zero
bounds; do not rely on `fill-rule="evenodd"`. Rounded rect with
`0 < rx == ry <= min(width,height)/2` is `Native-stable` `roundRect`; unequal
radii normalize or become cubic custom geometry at the 0.5px boundary.
Detail: geometry/text §6.9.

## §6.10 Thick-circle shorthand

`Approximate`, non-position-sensitive only: one `fill="none"` circle per
segment, exactly two non-preset dash values, direct `stroke-dashoffset`,
`0 < stroke-width < 2r`, `stroke-width/r >= 0.15`, `dash + gap >= 2πr - 1`.
Native uses only the first dash; its start is 90° counterclockwise from the
SVG preview — use explicit arcs when start angle, cap, or radial precision
matters. Thin §6.6-dashed circles stay `Native-normalized` ellipse lines.
Detail: geometry/text §6.10.

## Detail Files

- [`svg-contract-authoring-detail.md`](../../svg-contract-authoring-detail.md)
  — full §1 inline-property/text tables, §1.1 marker, §1.2 clipping, §1.3
  `<use>`, §2.1 geometry, §2.2 group-opacity, and §4 canvas/packaging/bounds
  contracts. Open with `muse.read` for exact tables, thresholds, or rejection
  boundaries in authored SVG.
- [`svg-contract-import-native-detail.md`](../../svg-contract-import-native-detail.md)
  — full §1.4 imported-shape metadata, payload transport, representation
  split, precision, proxy/extraction, registry rules, and §1.5 authored-preset
  machine contract. Open with `muse.read` for PPTX import, mirror, round-trip,
  or helper-generated preset work.
- [`svg-contract-effects-detail.md`](../../svg-contract-effects-detail.md)
  — full §6.2 color/alpha, §6.3 gradients/text picture fill, §6.4
  shadow/glow filter grammar and numeric limits, §6.5 image/crop transport.
  Open with `muse.read` for exact boundaries or warned spellings there.
- [`svg-contract-geometry-text-detail.md`](../../svg-contract-geometry-text-detail.md)
  — full §6.6 dash grammar, §6.7 text table/tracking/whitespace/bullets, §6.8
  transforms, §6.9 freeform/rounded rect, §6.10 thick circle. Open with
  `muse.read` for exact boundaries or warned spellings there.
