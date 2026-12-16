# SVG Pipeline — Text Measurement and Chart Verification (detail)

Detail for [`scripts/docs/svg-pipeline.md`](scripts/docs/svg-pipeline.md). Open when measuring/wrapping/calibrating text or verifying chart geometry.

## Measuring, wrapping, and calibrating text before authoring

Ordinary generated text frames preserve the SVG's first-line baseline using
`svg_to_pptx/drawingml/text_baseline.py` and the bundled `font_metrics.json`.
The metric table records numeric OpenType fields and source-font versions;
export never reads installed fonts. The selected style uses `typo` metrics
when `USE_TYPO_METRICS` is set, otherwise `win` metrics. Missing italic styles
keep the matching bold face when present, then fall back to regular metrics;
missing faces use an ascent ratio of 0.8. Font aliases resolve through the
same mapping as emitted text runs.

The first visual line combines the largest size-adjusted ascent and descent
of its active Latin/CJK faces. Default spacing uses a 1.2-times-font-size
line height; explicit `spcPts` spacing has a separate first-baseline model,
including its transition at the natural line height. The renderer rounds
explicit spacing and the final offset to whole points; the authored `spcPts`
value stays intact. Preserved line breaks carry the preceding run's font
properties so presentation defaults do not change line metrics. This behavior
was measured in PowerPoint for Mac 16.113.2; other renderers and font versions
can differ. SVG glyph bounds and checker measurements are not PPT frame offsets.

Ordinary horizontal PPTX text imports use the same baseline model with font
roles resolved from the source DrawingML, including theme fonts, and carry
`data-pptx-text-baseline="metrics-v1"` on the SVG text element.
Fixed line advances remain absolute; percentage spacing scales the natural
line height, with 100% equivalent to the default spacing. Baseline coordinates
retain enough precision to avoid accumulating inset drift on repeated edits.
The marker survives line splitting and semantic-shape projection. When marked text is
rebuilt inside an exact `data-pptx-frame`, export subtracts the shared baseline
offset from the SVG y coordinate before reconstructing the top inset. Unmarked
exact-frame text retains the earlier `0.85 * font-size` convention, so existing
round-trip workspaces do not require migration. Unchanged source text bodies
still restore their original XML. Native math, baseline-shifted runs, and
vertical text retain their separate positioning models.

`text_measure.py` imports the same single-line DrawingML width estimator used by
the SVG quality checker.
Use Arial, Times New Roman, Georgia, Verdana, Calibri, Cambria, Trebuchet MS, or
Garamond for bundled per-glyph advance measurements from
`svg_to_pptx/drawingml/font_advances.json` in regular, bold, italic, and
bold-italic styles; Tahoma and Segoe UI carry regular and bold only (Segoe UI is
measured from Selawik, Microsoft's OFL metric-compatible replacement). Expect a
missing style or another family to keep the class-average estimate, with the
existing fixed advances for monospaced faces.

- `measure` prints one `width<TAB>text` line per input, or a JSON array with
  `--json`.
- `wrap` prints greedy word- or CJK-cluster-wrapped SVG text content; a CJK
  line breaks after clause punctuation (`，。；：`) when that keeps at least
  three quarters of the greedy line, otherwise at the greedy limit. `--y`
  includes the outer `<text>` element, and `--json` prints line metrics.
- `box` prints a `data-pptx-bounds` attribute plus numeric `top` and `bottom`, or
  a JSON bounds object with `--json`.
- `calibrate` measures fixed CJK and Latin samples for every typography role
  from `spec_lock.md` or repeatable `--role NAME:FAMILY:SIZE[:bold]` overrides, writes
  `validation/text_calibration.json`, and prints a compact table or JSON.
  Incremental `--role` calls retain other saved roles with their weights, rates,
  and script samples; unmeasured script cells display `-`. The
  estimator is additive across scripts, so a line mixing CJK with Latin words
  or digits is estimated as (CJK chars ÷ CJK rate + other chars ÷ Latin rate)
  × 100; spaces and ASCII punctuation count as Latin, fullwidth punctuation as
  CJK, digits use the DIGITS rate.
  The rates are sample averages taken with the checker's own estimator
  (headroom included), while the checker measures each real line glyph by
  glyph: capital-heavy words, digits, and wide letters run wider than the Latin
  rate, so the table also prints CAPS and DIGITS rates, and a zone should stay
  about 5% below its bounds width. The rates ignore `letter-spacing`, so a
  tracked role or a display-size line is sized per string with `measure
  --letter-spacing`. `--outline` adds the longest §IX planned
  line per role — the planned wording only; a line rewritten while authoring
  is re-estimated with the rates. Quick projects have no Design Spec, so
  the column stays empty there and the table says so. The checker's overflow
  diagnostic prints that line's average px per character, which is not a
  reusable rate. A lock role without its own
  `<role>_family` resolves to `title_family` when the role name contains
  `title` or `numeral`, otherwise to `body_family`. In `--outline`, a Content
  value joined by spaced `·`, `•`, `|`, `/` separators or by semicolons counts
  each block as its own line.

```bash
python3 scripts/text_measure.py measure "Editable DrawingML text" --size 22
python3 scripts/text_measure.py measure --size 22 -- "34.5%" "-1.3%"   # values that start with "-" go after --; a paragraph over 255 characters goes through --stdin
python3 scripts/text_measure.py wrap "Editable DrawingML text stays measurable" --size 22 --max-width 240 --x 96 --dy 30 --y 140
python3 scripts/text_measure.py box "First line" "Second line" --x 96 --y 140 --size 22 --lines 2 --dy 30
python3 scripts/text_measure.py calibrate projects/example --outline
```


## `svg_position_calculator.py`

Analyze and review supported chart coordinates after SVG generation.

Numeric parameters and data values must be finite; NaN and either Infinity sign exit non-zero with the offending parameter or data point identified.

Use this after `svg_quality_checker.py` passes, and only for chart types supported by this script: `bar`, `pie` / `donut`, `radar`, `line` / `area` / `scatter`, and `grid`. Area charts do not have a separate calculator mode: use `calc line` for the upper boundary points, then close the filled region to the plot area's bottom baseline (`y_max`) in the SVG.

### Calculate expected coordinates

```bash
python3 scripts/svg_position_calculator.py calc bar --data "A:185,B:142" --area "130,155,1200,480" --bar-width 120
python3 scripts/svg_position_calculator.py calc bar --data "A:185,B:142" --area "130,155,1200,480" --gap-width 150   # native-ready: equal category slots, bar width = slot / (1 + gap_width/100)
python3 scripts/svg_position_calculator.py calc line --data "0:50,10:80,20:120" --area "120,120,1200,600" --y-range "0,150"
python3 scripts/svg_position_calculator.py calc pie --data "A:35,B:25,C:20" --center "420,400" --radius 200
python3 scripts/svg_position_calculator.py calc grid --rows 2 --cols 3 --area "50,150,1230,670"
```

For an area chart, use the line output as the top boundary:

```svg
M first_x,first_y ... L last_x,last_y L last_x,y_max L first_x,y_max Z
```

Manually compare the calculator output with the coordinates already present in the generated SVG. If coordinates differ, update the SVG from the `calc` output, rerun `svg_quality_checker.py`, then repeat the coordinate review. The tool intentionally does not rewrite SVG files automatically.

### Analyze (inspect existing SVG)

```bash
python3 scripts/svg_position_calculator.py analyze <svg_file>
```

Use this after SVG generation to inspect existing SVG geometry when manual comparison needs more context.

### Verification recipes

Used by the [`verify-charts`](workflows/stages/verify-charts.md) stage for chart objects whose geometry reduces to repeated direct calculations (`decomposable-calc` / `partial-calc`), a closed formula (`formula-verify`), or inspection only (`manual-verify`). Every recipe produces one receipt line; a page that cannot be reduced cleanly is marked `manual-verify` with the reason, never dropped.

**Stacked bar** — for N stacked series on the same categories, run `calc bar` N times. Pass each segment's height as the data value and shift `--area`'s `y_max` down by the sum of all lower segments for that category; compare each segment's `(x, y, width, height)`.

```bash
# two-series stack at "Q1" with bottom=30, top=20, plot y from 100 to 500
python3 scripts/svg_position_calculator.py calc bar --data "Q1:30,Q2:..." --area "x_min,100,x_max,500" --bar-width 80 --value-range=0,axis_max
python3 scripts/svg_position_calculator.py calc bar --data "Q1:20,Q2:..." --area "x_min,100,x_max,<500 - bottom_height_px>" --bar-width 80 --value-range=0,axis_max
```

**Stacked area** — run `calc line` N times on cumulative y-values (series 1 raw; series 2 = s1+s2; …); each call yields one band's top boundary, and each band's path closes to the previous band's top, not `y_max`. Negative segments or percent-stacked totals other than 100 are `manual-verify`.

**Dumbbell** — the two endpoints are points, not bar ends (`calc bar --horizontal` anchors at `x_min`). Number categories `0.5, 1.5, …, N-0.5` with `--y-range=0,N` (swap axes for vertical dumbbells), set `--x-range` from ticks, run `calc line` once per endpoint series with identical `--area` / ranges; each `(SVG_X, SVG_Y)` is the endpoint circle's `(cx, cy)`, and the connector is `x1=cx_left, x2=cx_right, y1=y2=cy`.

```bash
python3 scripts/svg_position_calculator.py calc line --data "42:0.5,55:1.5,37:2.5" --area "100,100,700,460" --x-range=0,100 --y-range=0,3
python3 scripts/svg_position_calculator.py calc line --data "68:0.5,71:1.5,49:2.5" --area "100,100,700,460" --x-range=0,100 --y-range=0,3
```

**Pareto** — `calc bar` on the descending values with the bar-axis range; precompute cumulative percentages; `calc line` on `0.5:cum1,…,N-0.5:cumN` with `--x-range=0,N`, the right-side percentage axis as `--y-range` (usually `0,100`), and the same `--area` (the `n - 0.5` offset centers each point on its bar). Compare bars, line, and markers separately.

**Dual-axis line** — read each Y-axis tick range independently; run `calc line` once per series with its own `--y-range` and a shared `--x-range` / area; never apply the left scale to the right series.

**Bullet** — bands overlap in one y row, so run `calc bar --horizontal` once per band with a single data point: `--data "<band>:<right_edge_value>" --area "<x_min>,<band_y>,<x_max>,<band_y+band_height>" --bar-width <band_height>` (widest band's right edge = axis max). Run once more for the actual bar with its inset area; the target marker is a `<line>` at `x = x_min + target/axis_max × area_width`.

**Butterfly** — read the value range and center-line `cx`; run `calc bar --horizontal` once per side with `x_min = cx`, `x_max = cx + side_width`; right bars map directly, left bars mirror as `x = cx - width`; verify both sides share `y + height/2` per category.

**Grouped bar** — with N series and group width `W`, each series bar is `W/N` wide at offset `(i - 1) × W/N`; run `calc bar` once per series with the same `--area` / `--value-range` and `--bar-width` set to the inner width; the per-category center is the group center, so `x = group_center - W/2 + (i-1) × W/N`.

**Box plot** — five y-values per category on one axis. Run `calc bar` once treating the box (Q3 − Q1) as a synthetic segment with `y_max` shifted to the Q1 baseline; median and whisker y = `y_axis_top + (axis_max - value) × pixels_per_unit`.

**Gantt** — pixels-per-unit from the header tick positions `(x_unit_n - x_unit_1) / (n - 1)`; run `calc line` over `start_index:row_y` and again over `end_index:row_y` — the two `SVG_X` values are `x` and `x + width`; row y is read directly. A qualitative stage/lane plan not derived from dates is not a chart and never enters verification.

**Waterfall** — compute running totals (`cum[i] = cum[i-1] ± delta[i]`, reset for totals); build `top[i] = max(cum_before, cum_after)` and `bot[i] = min(...)`; run `calc bar` twice with identical parameters — the `top` run's `Y` is `y`, `height = bot.Y - top.Y`; connectors run from `(x + width, Y_i)` to `(x_next, Y_{i+1})` at the shared cumulative value; total bars use `bot = 0`.

**Bubble / plotted 2×2 matrix** — `calc line` verifies `cx/cy` from x/y values and ticks. For `matrix_2x2`, the axis midpoint must match the quadrant split; Low/High-only axes need an explicit numeric mapping from the active §IX decision or an SVG comment, otherwise record `xy=manual (scale missing)`. Verify radius only when a size scale is declared (`radius = sqrt(value) * k` or min/max mapping) — `spec_lock.md` is not a size-scale authority; otherwise record `radius=manual (scale missing)` and inspect ordering by hand.

**Bar-of-pie / pie-of-pie** — replace the expanded tail with one aggregate value and `calc pie` the main pie; `pie_of_pie` runs `calc pie` again on the tail at the secondary center/radius, `bar_of_pie` verifies each detail height as `tail_value / sum(tail) × detail_height` with no gaps or overlap; the aggregate slice equals the sum of expanded values and connectors touch both plot regions.

**Stock** — `calc line` for open, high, low, close on the shared price axis; the wick spans `high_y..low_y`, the body `min(open_y, close_y)..max(...)`; body color follows `close >= open` and stays inside its wick.

**Formula-verify** (no calc call): progress bar `fill_width = value / max × track_width`; gauge `needle_angle = start_angle + value / max × sweep_angle`, compared against `transform="rotate(α …)"` or the endpoint `(cx + L·cos α, cy + L·sin α)`; funnel `top_width = prev.bottom_width`, `bottom_width = top_width × next_value / curr_value`, inset `(top_width - bottom_width) / 2`, first top width from the outer frame; sunburst arc length `node_value / root_total × 2πr` per ring with offsets from cumulative siblings plus any declared gap, children inside the parent span, siblings summing to the parent. The receipt quotes the formula and result (`formula=0.92×700=644px`).

**Manual-verify**: sankey — link widths proportional to flow, node totals in = out; heatmap — grid positions are fixed, verify each cell's color falls in the bin matching its value and extremes use the legend's high/low colors; treemap — `width × height ≈ total_area × value / sum(values)` for top-level cells, nested cells summing to the parent; word cloud — font sizes monotonic with declared weights or bins, then inspect bounds for overlap and clipping; position is layout-driven.

