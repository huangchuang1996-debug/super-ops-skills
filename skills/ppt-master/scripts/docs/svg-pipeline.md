# SVG Pipeline Tools

> **Maintenance boundary**: post-processing modules serve both the on-disk
> `svg_final/` preview and in-memory native PPTX conversion. Check both
> consumers before changing or removing a step.

The normal release contract has one PPTX path: `svg_output/` → the project
SVG-to-DrawingML converter → native PPTX. An explicit dangerous compatibility
path may apply supported in-memory normalizations to `svg_output/` or a `-s`
directory, then enter the same strict converter. No SVG-image PPTX output;
manual Convert-to-Shape is unsupported. Each `svg_output/` file is the complete visible page source;
finalize/export never overlay content missing from the SVG.

## Recommended Pipeline

One step at a time; wait for success before the next. Gates:
[`generate-pptx.md`](../../workflows/generate-pptx.md) Step 7.

When the effective Speaker Notes outcome in `design_spec.md §I` is enabled:

```bash
python3 scripts/total_md_split.py <project_path>
python3 scripts/finalize_svg.py <project_path>
python3 scripts/svg_to_pptx.py <project_path>
```

Notes disabled: skip `total_md_split.py`, export with `--no-notes` so stale
`notes/` files are not embedded.

## `finalize_svg.py`

Preferred SVG cleanup entry point. Aggregates `embed_icons.py`, same-document
`<use>` expansion, `align_embed_images.py` (`crop-images`/`fix-aspect`/
`embed-images` aliases), and `flatten_tspan.py`. EMF/WMF stay external, never
embedded/rasterized. `svg_final/` is a self-contained Step 7.2 preview (open
directly or insert as an SVG picture); the exporter reads `svg_output/` and
never requires it. Quick-generate skips finalize.

## `svg_to_pptx.py`

Native editable PPTX from project SVGs; EMF/WMF embed as native
`image/x-emf`/`image/x-wmf` at full fidelity. Needs `pip install python-pptx`.

```bash
python3 scripts/svg_to_pptx.py <project_path>
python3 scripts/svg_to_pptx.py <project_path> --image-sizing display --image-scale 2 --image-quality 85  # compact images
python3 scripts/svg_to_pptx.py <project_path> --no-image-optimize   # original image bytes
python3 scripts/svg_to_pptx.py <project_path> --native-charts-and-tables
python3 scripts/svg_to_pptx.py <project_path> --pptx-structure structured  # template override
python3 scripts/svg_to_pptx.py <project_path> --pptx-structure flat        # free-design override
python3 scripts/svg_to_pptx.py <template_import_output> -s svg-flat   # visual diagnostic only
python3 scripts/svg_to_pptx.py <pptx_import_output> --roundtrip      # authoring-svg-flat/ round-trip
python3 scripts/svg_to_pptx.py <project_path> --enable-dangerous-nonconforming-svg-export
python3 scripts/svg_to_pptx.py <project_path> -s final  # diagnostic only, never a release export
python3 scripts/svg_to_pptx.py <project_path> --no-notes
python3 scripts/svg_to_pptx.py <project_path> -t none
python3 scripts/svg_to_pptx.py <project_path> --auto-advance 3
python3 scripts/svg_to_pptx.py <project_path> --animation mixed --animation-duration 0.8
python3 scripts/svg_to_pptx.py <project_path> --reflow-text   # opt-in rewrap; --no-merge = frame per line
python3 scripts/svg_to_pptx.py <project_path> --recorded-narration audio [--animation-config animations.json] [--no-animations]
```

- **Outputs (no `-o`)**: `exports/<project>_<timestamp>.pptx`,
  `validation/<project>_<timestamp>.report.json`, `backup/<timestamp>/svg_output/`.
  `exports/` holds only final PPTX; reports belong in `validation/`. Explicit
  `-o` or a custom `-s` (except `-s output`) skips `backup/`.
- **Quality gate**: default and `--quick-generate` export fingerprint the exact
  SVG source and refuse a missing/blocking/non-final/stale/unverifiable final
  report before creating a PPTX; no report exits nonzero as `not-provided` —
  run the final checker first. Non-`output` `--source` and dangerous
  compatibility export stay outside the gate; the latter auto-writes a trace,
  marks postflight `passed-with-warnings`, and never claims the authoring gate
  passed. Success prints a compact `[POSTFLIGHT]` receipt plus `[PPTX]` /
  `[REPORT]` paths — use it instead of loading validation JSON (`--quiet`
  suppresses it).
- **Strictness**: an unrepresentable visual element fails export naming file,
  tag, and position; nothing is silently dropped. Dangerous compatibility
  applies the `svg_compatibility.py` registry first, forces flat, restores no
  imported object, and cannot combine with `--roundtrip`/`--quick-generate`.
- **Structure**: default reads `pptx_structure.mode` from `spec_lock.md`
  (legacy lock without it warns once, uses `flat`; missing lock or `structured`
  without a current contract blocks). `flat` = free-design/brand-only/style
  reuse, one project Master + Blank Layout. `structured` only for
  `template_reuse_scope: mirror|layout` with registered Masters/Layouts and one
  layout assignment per page. Legacy structure contracts are rejected toward
  [`create-template`](../../workflows/create-template.md); never upgrade in place.
- **Bounds**: every visible direct root `<g>` except a compact preset atom
  needs root-coordinate `data-pptx-bounds`; missing bounds fails final/template
  pages. Tolerances and slot rules are in the export detail.
- **Naming/language/fonts**: `data-pptx-shape-name`, else `id`, else
  `Group N`/`TextBox N` (`!!` wins). Deck language tags defaults/docProps
  (RTL/per-run rules in detail). Fonts never embed.
- **Images/media**: default `--image-sizing cap` preserves bytes unless resize/
  EXIF normalization is needed. Media names are content hashes;
  `[Content_Types].xml` follows actual extensions. Publication is atomic via a
  temporary file; failure never replaces the main output.
- **Text/notes**: default keeps authored breaks, wrapping disabled;
  `--reflow-text` rewraps body copy, `--no-merge` frames each line. Notes on by
  default in Generate, off in Quick (`--with-notes`).
- **Quick-generate**: skips Strategist/Confirm UI/`design_spec.md`/`spec_lock.md`,
  not required resources; run its lockless final checker, then export with
  `--quick-generate`. Canvas and one structure mode are inferred; mixed/partial
  rosters fail closed.
- **Formulas**: block/inline markers from
  [`native-formula.md`](../../references/native-formula.md) always export
  editable PowerPoint 2010+ Office Math (`a14`) with an SVG-preview fallback and
  no formula media, independent of `--native-charts-and-tables`. Compile-check
  LaTeX before authoring via `formula_compiler.compile_latex_to_omml`.
- **Narration/animation**: opt-in via
  [`generate-audio`](../../workflows/stages/generate-audio.md);
  `--recorded-narration audio` needs per-slide audio + `ffprobe`, rejects
  `on-click`, outputs `..._narrated.pptx`. `-t` transitions, `-a` animation
  (default `none`), strict `animations.json` overrides
  ([`pptx-animations.md`](./pptx-animations.md)); timing rules in export detail.
- **Round-trip**: `--roundtrip` accepts only `authoring-svg-flat/` plus importer
  contracts; unchanged pages/resources pass byte-for-byte, changed pages and
  their referencers rebuild. See `svg_authoring_view.py` below.

### Structured export mechanics

Behind [`pptx-structure-interface.md`](../../references/pptx-structure-interface.md)
§2: Master text-style derivation, Layout defaults, placeholder identity,
carriers, visibility attributes, static consistency/paint order, and the
read-back gate (mismatch aborts publication). Full rules: export detail.

### Native formula compiler

Behind [`native-formula.md`](../../references/native-formula.md) §3: every
explicitly named Microsoft 365 LaTeX/mhchem input (pinned versions in export
detail); closed tables in `formula_profile.py` are the vocabulary; unknown/
unsupported input fails closed. Normalization/compatibility: export detail and
[`conversion.md`](conversion.md#native-formula-reverse-import).

## `svg_quality_checker.py`

Validate SVG compliance: `viewBox`, banned elements, paint compatibility
(unsupported errors; `rgba()`-style spellings get non-blocking `#RRGGBB`+alpha
recommendations), line breaks, Master/Layout/slot structure, duplicate empty
Layout contracts. Warnings are advisory and never affect exit status; only
errors block.

```bash
python3 scripts/svg_quality_checker.py projects/project/svg_output/01_cover.svg
python3 scripts/svg_quality_checker.py projects/project/svg_output
python3 scripts/svg_quality_checker.py projects/project --stage final --json
python3 scripts/svg_quality_checker.py projects/project --canonical-authoring --stage final --json
python3 scripts/svg_quality_checker.py projects/project --format ppt169
python3 scripts/svg_quality_checker.py --all projects
python3 scripts/svg_quality_checker.py projects/project --export
python3 scripts/svg_quality_checker.py path/to/template/templates --template-mode
```

`early` = mid-roster gate (partial roster allowed), `first-page` = first SVG
only, `final` = complete project. `--json` final writes
`validation/svg_quality_report.json`; early/first-page write their own reports
so they cannot overwrite the release gate (or pass `--json-output`). Reports separate `blocking` /
`introduced` / `inherited` / `source-import` and fingerprint checked SVGs. On
success use exit status + terminal summary, not the full JSON. Template mode
accepts compact canonical preset groups, validated against the locked registry.

## Measuring, wrapping, and calibrating text before authoring

`text_measure.py` shares the checker's single-line DrawingML width estimator.
Bundled per-glyph advances: Arial, Times New Roman, Georgia, Verdana, Calibri,
Cambria, Trebuchet MS, Garamond (4 styles); Tahoma/Segoe UI (regular/bold).
Others keep class-average estimates. `measure` prints `width<TAB>text` (or
`--json`; leading-`-` values after `--`, >255 chars via `--stdin`); `wrap`
greedily wraps words/CJK clusters (`--y` adds the `<text>` element); `box`
prints `data-pptx-bounds` + `top`/`bottom`; `calibrate` writes per-role rates
to `validation/text_calibration.json` (`--role NAME:FAMILY:SIZE[:bold]`,
`--outline` adds longest §IX lines). Keep zones ~5% below bounds width; size
tracked/display lines with `measure --letter-spacing`. Baseline/metric model:
text-and-chart detail.

```bash
python3 scripts/text_measure.py measure "Editable DrawingML text" --size 22
python3 scripts/text_measure.py wrap "Editable DrawingML text stays measurable" --size 22 --max-width 240 --x 96 --dy 30 --y 140
python3 scripts/text_measure.py box "First line" "Second line" --x 96 --y 140 --size 22 --lines 2 --dy 30
python3 scripts/text_measure.py calibrate projects/example --outline
```

## `svg_position_calculator.py`

Review chart coordinates after generation and after the checker passes; only
`bar`, `pie`/`donut`, `radar`, `line`/`area`/`scatter`, `grid`. Non-finite
numbers exit non-zero naming the offender. Area = `calc line` top boundary
closed to `y_max`. Never rewrites SVG: compare by hand, fix, rerun checker.

```bash
python3 scripts/svg_position_calculator.py calc bar --data "A:185,B:142" --area "130,155,1200,480" --bar-width 120
python3 scripts/svg_position_calculator.py calc line --data "0:50,10:80,20:120" --area "120,120,1200,600" --y-range "0,150"
python3 scripts/svg_position_calculator.py calc pie --data "A:35,B:25,C:20" --center "420,400" --radius 200
python3 scripts/svg_position_calculator.py calc grid --rows 2 --cols 3 --area "50,150,1230,670"
python3 scripts/svg_position_calculator.py analyze <svg_file>
```

### Verification recipes

For [`verify-charts`](../../workflows/stages/verify-charts.md): one receipt
line per recipe; irreducible pages are `manual-verify` with reason, never
dropped. Stacked/grouped bar, stacked area, dumbbell, pareto, dual-axis,
bullet, butterfly, box plot, gantt, waterfall, bubble/matrix, pie-of-pie,
stock, formula-verify, and manual-verify recipes: text-and-chart detail.

## `visual_review.py`

Render-and-validate only for [`visual-review`](../../workflows/stages/visual-review.md);
never edits SVGs or reads the rubric.

```bash
python3 scripts/visual_review.py <project_path> [--pages <token> ...] [--server-url http://127.0.0.1:<P>]
```

Needs playwright+chromium and a live-preview server for the same project
(port discovered from `<project>/live_preview/lock.json`; `/api/health` must
match the project). PNG matches the preview browser; `viewBox` is canvas truth;
records carry `view_box`, `width`/`height`, `png_width`/`png_height`;
`"all_background": true` = blank. Renders serialize on
`<project>/.preview/.render.lock`, so concurrent invocation is safe. Exits: `0` ok, `2` server unreachable/wrong
project, `3` playwright/chromium unavailable, `4` page render failure.

## `total_md_split.py`

Split `total.md` into per-slide note files. Each section begins with `# `,
heading text matches the SVG filename, and sections are separated by `---`.

```bash
python3 scripts/total_md_split.py <project_path> [-o <output_directory>] [-q]
```

## `svg_authoring_view.py`

Lightweight editable authoring IR bundle from imported SVG(s). Non-destructive; refuses existing output unless
`--force`; never writes back to the source. Output holds editable SVGs,
model-readable `authoring_summary.json`, and tool-only
`authoring_manifest.json` (models do not read the manifest).

```bash
python3 scripts/svg_authoring_view.py <svg-file-or-directory> -o <output-dir> --projection-kind layered
python3 scripts/svg_authoring_view.py <authoring-dir> --refresh-summary
python3 scripts/svg_authoring_view.py <authoring-dir> --adopt-object <from.svg>:<element-id> --into <target.svg>
```

Shapes/tables project to visible carriers + structured payloads; duplicate
geometry/import-only payloads drop; visible content, ids, Master/Layout
markers, and `data-pptx-source-ref` stay. Decorations may move to
`icons/imported/*.svg` (read only when editing one). Unsupported frames
(SmartArt/OLE) become atomic proxies: leave to restore, remove a Slide-local
one to delete, never edit proxy/preview/inherited refs. Layered bundle =
template source; imported SVG = immutable backing; `authoring-svg-flat/` =
round-trip source. Separate from preset authoring
([`shared-standards-core.md`](../../references/shared-standards-core.md) §1.5).

Before round-trip export run
`svg_quality_checker.py <workspace> --roundtrip --json`: it gates horizontal
text capacity for new/changed text only and fingerprints the SVGs plus
`page_plan.json` (later edits → `quality_gate=stale`; no report →
`not-provided`, export still allowed). `--roundtrip --no-notes` removes all
notes parts. Export refuses to replace `sources/source.pptx` or the recorded
original. Projection, `txBody` restoration, connector, chart, and keying rules:
authoring-roundtrip detail.

### Round-trip deck page plans

Optional root `page_plan.json` (schema `ppt-master.roundtrip-page-plan.v1`);
without it, identity roster. `pages` is the full output order — select, reorder,
repeat, or omit source slides. Each entry: one-based `source_slide` plus an
`svg` directly inside `authoring-svg-flat/` (default canonical name), unique per
entry; copy a page under a new name for independent edits. Every extra authoring
SVG must appear in the plan. `--adopt-object` moves objects between pages
(proxies refused). Link/clone/sidecar/receipt rules: authoring-roundtrip detail.

## Authoring and template tools

Full contracts: authoring-roundtrip detail.

- **`compact_svg_coordinates.py`** — compact model-facing page coordinates;
  dry-run JSON by default, `--inplace` replaces changed legacy files,
  `--keep-native-frames` preserves preset/native frames. Never rounds geometry,
  crop/`viewBox` ratios, gradient offsets, opacity, scale, angles, or matrix
  `a/b/c/d`. Migration/diagnostic only.
- **`compact_svg_styles.py`** — migrate to shared root/group defaults plus local
  overrides; dry-run by default, `--inplace` atomic. Most common resolvable
  `font-family` becomes the root declaration; parent-repeating declarations are
  removed; no other default is invented. Standard workflows only report via
  checker `--canonical-authoring` advisories; structured rosters stay explicit.
- **`extract_svg_assets.py`** — factor large vector subtrees into
  `<use data-icon>` references. Importers invoke it automatically; CLI is for
  external/legacy input. `icons/imported/` is decoration-only and fails closed
  on semantic markers. Readability only: assets re-inline, PPTX keeps native shapes.
- **`stamp_native_fallbacks.py`** — after updating an SVG-first Chart/Table
  fallback + JSON together, `--write` binds `data-pptx-fallback-sha256`
  (omit `--write` to preview; JSON-first markers skipped). Detects later edits;
  not an equivalence proof.
- **`extract_svg_pictures.py`** — explicit `create-template`
  (`standard`/`fidelity`) normalization of named `<g id>` groups into one
  `<image>`/`p:pic` each; bounds from `data-pptx-frame`, Playwright, or
  `--bounds`; scripts/`foreignObject`/animation/remote refs fail closed;
  semantic groups rejected. Unlike assets extraction, the picture stays a picture.

### `mirror_template_materialize.py`

Publish a Type A import workspace as a deterministic structured mirror from
the layered IR: `python3 scripts/mirror_template_materialize.py
<import_workspace> <template_workspace> [--kind deck|layout]`.
`authoring-svg/` is the sole visible source; everything validates before
writing and publication is atomic. Preserves Slide order and reachable
Master/Layout chains; writes a Design Spec skeleton with TODO prose to finish
before registration. Type A mirror only. See
[`template-tools.md`](template-tools.md#mirror-publication).

## Shape Boolean maintenance smoke

After changing `shape_boolean_svg.py`, preset geometry, path conversion, or
custom-geometry import/export, run the inline smoke in the maintenance detail
from the repo root (gitignored `projects/_smoke_*` only; never a test file).
Seven negatives must fail with expected errors; the PPTX must show real
Subtract holes and separately selectable Fragment siblings in PowerPoint.

## Advanced Standalone Tools

Single-file diagnostics; normal runs use `finalize_svg.py`.
`flatten_tspan.py` splits positioned rows (later rows get `-line-N` ids; inline
`dx` exports as an NBSP spacing run; small `dy` still starts a row — use
`baseline-shift` inline). `align_embed_images.py` inspects `slice`/`meet` +
Base64 embedding. `embed_icons.py` inlines exact project-local
`<use data-icon="library/name">` files, preserving placeholder attributes with
per-instance id prefixes; bare/aliased/unsynced refs fail. Full contracts:
`../../svg-pipeline-maintenance-detail.md`.

## SVG Compatibility Contract

Always-on contract: [`shared-standards-core.md`](../../references/shared-standards-core.md)
plus conditionally loaded modules. Closed grammar, warned spellings, rejection
boundaries, imported metadata, and `stroke-dasharray` approximation (§6.6):
[`svg-contract.md`](svg-contract.md). Not repeated here. Checker validates
before finalize; export fails on unsupported visuals rather than dropping them.

## Detail Files

- [`../../svg-pipeline-authoring-roundtrip-detail.md`](../../svg-pipeline-authoring-roundtrip-detail.md)
  — projection, proxies, `txBody` restore, page plans, round-trip gate,
  compact/extract/stamp/mirror/picture contracts. Open for imported-deck or
  template work.
- [`../../svg-pipeline-export-detail.md`](../../svg-pipeline-export-detail.md)
  — full export behavior, bounds/structure, narration/animation, structured
  mechanics, formula compiler. Open for non-default export.
- [`../../svg-pipeline-text-and-chart-detail.md`](../../svg-pipeline-text-and-chart-detail.md)
  — text baseline/metrics, calibration arithmetic, chart verification recipes.
  Open when sizing text or verifying chart geometry.
- [`../../svg-pipeline-maintenance-detail.md`](../../svg-pipeline-maintenance-detail.md)
  — Shape Boolean smoke script; standalone finalize-tool contracts. Open after
  shape/preset/path changes or for single-file diagnostics.
