# Executor Flat and Shared Core

Always-loaded Executor authority for flat SVG page authoring, shared by Default and Quick. Executor builds the finished pages on the plan's structure: it receives the blueprint (§2), owns every decision judged on the canvas — carrier mix, geometry, composition, hierarchy, treatment — and draws from the expression vocabulary in the Page Expression Core ([`executor-expression-reference.md`](./executor-expression-reference.md)). Items marked `Default only` bind to the persisted Design Spec / `spec_lock.md`. Quick applies the same craft to the transient anchors from [`quick-generate.md`](../workflows/profiles/quick-generate.md) §2; its own pacing, single final checker, and export replace the Default gates and §6.

**Conditional branch routing**: evaluate every trigger once over the whole roster before P01 (Default: §IX; Quick: the frozen transient roster). Read the triggered modules then, in one batch, so that reading stays out of the page loop. A page that reaches a capability the sweep did not foresee reads its module at that moment, before that page's first SVG line.

| Trigger | Load |
|---|---|
| `pptx_structure.mode: structured` | [`executor-structured.md`](./executor-structured.md) |
| Any selected Chart/Table `family/key` reference, or a legacy `page_charts` row that resolves to a live Chart/Table SVG | [`executor-visualization.md`](./executor-visualization.md), then the resolver-returned Chart/Table branch |
| Any value-driven geometry, including a chart-family reference, mini chart, sparkline, inset, or small multiple | [`executor-chart.md`](./executor-chart.md) |
| Any semantic cell grid, including a table-family reference | [`executor-table.md`](./executor-table.md) |
| A page uses a preset pattern fill, or an independent Chart/Table object is resolved as `<object-key>=yes` | [`native-data-interface.md`](./native-data-interface.md) before emitting the pattern or replacement metadata |
| The per-page topology decision is `yes` for the first time | [`executor-structure.md`](./executor-structure.md) + [`topology-assembly.md`](./topology-assembly.md) |
| A contour beyond rectangle, rounded rectangle, circle, ellipse, and line — inflected carrier (snipped/one-sided rounded, plaque, bevel, polygon, pie/arc/donut, frame, corner, folded corner, trapezoid, parallelogram) or relationship symbol (block arrow, chevron, callout, flowchart node, banner, star, bracket, connector) — or a Boolean / freeform decision | [`native-shape-authoring.md`](./native-shape-authoring.md), read completely (the preset vocabulary is already resident) |
| A visual job beyond the everyday block — faux glass, constructed styles (hand-drawn, ink, riso, pixel, halftone, paper-cut, facets, gradient ribbon), gradient stroke, text picture/texture fill, gauge/sunburst/arc, freeform curves, transforms beyond rotate, unsupported-effect alternative | [`svg-effects.md`](./svg-effects.md) |
| Any image | [`executor-image.md`](./executor-image.md) + [`image-layout-spec.md`](./image-layout-spec.md) + [`image-layout-patterns.md`](./image-layout-patterns.md) + [`svg-image-embedding.md`](./svg-image-embedding.md) |
| Structural notation — a fraction, radical, n-ary operator, matrix, or delimiter pair (flat arithmetic, percentages, and `O(n log n)`-style tokens stay ordinary text) | [`native-formula.md`](./native-formula.md) |
| Any external or same-deck click hyperlink | [`native-hyperlinks.md`](./native-hyperlinks.md) |
| Any placed image is `Status: Sourced` or its filename has an `image_sources.json` record | [`executor-web-image.md`](./executor-web-image.md), after `executor-image.md` |
| Effective Speaker Notes outcome is enabled after all SVG pages pass | [`executor-notes.md`](./executor-notes.md) |

**Branch evaluation reads the information model**: evaluate branches from each object's actual information model, not only from a Chart/Table reference. A catalog family selects construction guidance, never native readiness. Page-local qualitative geometry never implies `pptx_structure.mode: structured`.

**Mode and visual-style files**: from the confirmed values (Default: lock; Quick: active context). A catalog preset reads that one file; a `custom` with `*_references` reads only those; a `custom` without references follows its behavior prose alone. Planning indexes are never reopened. [`shared-standards-core.md`](./shared-standards-core.md) supplies the technical boundary and fallback quality/leading defaults.

**Hard rule — Shape-first page authority**: every visible object of the exported slide exists in the final page SVG or is explicitly referenced by it. Templates and `spec_lock.md` guide construction and never supply content at export. Optional native Chart/Table metadata belongs to an independently selected object and never replaces the visible fallback ([`native-data-interface.md`](./native-data-interface.md)). A native formula marker keeps a matching SVG preview that export alone replaces ([`native-formula.md`](./native-formula.md)).

**Hard rule — flat PowerPoint structure**: free-design, brand-only, Style-only, and `template_reuse_scope: style` projects use `pptx_structure.mode: flat`: no root Master/Layout identity, `data-pptx-layer`, or `data-pptx-placeholder`; every object Slide-local; the root declares exactly one `data-pptx-page-role` (`cover` / `toc` / `section` / `content` / `ending`). Add `data-pptx-role` only to page-frame objects whose package, page-number, or animation behavior no specialized marker expresses, with a stable unique `id` ([`semantic-svg.md`](./semantic-svg.md)).

**Style under flat structure**: direction, rhythm, and expression defaults without prototypes; identity defaults yield to Brand/Deck identity and the lock; beside Layout/Deck it changes only method.

**Hard rule — supported PPTX route**: `svg_output/` through the project converter is the only generated-PPTX path. `svg_final/` is an optional preview, and PowerPoint's manual Convert-to-Shape is not an authoring target ([`shared-standards-core.md`](./shared-standards-core.md) §4.2). Speaker notes, animations, transitions, narration, and native-PPTX workflows keep their own artifacts.

## Page Expression Core (summary)

Full vocabulary (typographic features, inline emphasis, contours, devices, layouts, recipes, image families, visual-job router, effects/defaults/defs) is in [`executor-expression-reference.md`](./executor-expression-reference.md). Open it when composing a page.

## 1. Effect Capability Discovery

Once [`svg-effects.md`](./svg-effects.md) is loaded on its routing trigger, its §6.1 Visual Job Router recalls candidates and §6.13 offers coordinated page recipes. Active cross-page continuous action additionally loads [`animations.md`](./animations.md) §3.1 before authoring both endpoints.

**Hard rule — discovery does not expand compatibility**: follow `svg-effects.md` syntax and fallbacks. Source/backdrop blur, blend mode, `<mask>` / per-pixel masking, dense texture, and skew stay baked or alternative-only.

**Default — author motion endpoints while pages are still being written** (may override when the deck has no continuous action): effects, transitions, and Morph pair keys are post-processing, but the two visible endpoint states are not. A sequence that should read as one action is authored now as consecutive pages, each continuing endpoint in a compatible direct-root group; geometry may differ, and `animations.json` binds them later. Activation, missing-state, extra-page, and endpoint-id rules are in [`executor-page-decision-reference.md`](./executor-page-decision-reference.md) §1.

## 2. Blueprint Intake

Default reads `design_spec.md` and `spec_lock.md`; Quick holds the same decisions as transient §2 anchors. The plan owns content, `Relationships`, roster, rhythm, resources, identity; Executor owns how it looks. Default pipeline mechanics (context/rereads, roster invariance, five-page lock re-read, missing-artifact recovery, pre-P01 confirmation, gate cadence) are [`generate-pptx.md`](../workflows/generate-pptx.md) Step 6.

### 2.1 Execution context and binding (summary)

> Quick has no Design Spec or lock: apply these rules and the §2.2 chain to its transient §2 anchors. Full text: [`executor-page-decision-reference.md`](./executor-page-decision-reference.md) §2.1.

**Hard rule — binding vs realization**: content, `Relationships`, roster, `page_rhythm`, resource paths, structured-template routing keys, core fonts, palette/spacing anchors, icon-library/stroke anchors, crop boundaries, and any `(binding)` field bind. Carrier mix, geometry, composition, which prepared icon serves a page, and sparse local garnish are Executor-owned. Missing or unresolved material stops execution and returns upstream — never search, generate, download, sync, invent, or substitute it.

Planning sketches (§V, §IX `Composition`, cover/closing composition, capability recommendations, §III motif, Chart/Table `family/key`, §VIII image patterns, Motion suggestions) are adjusted or replaced freely, with no upstream repair or stated reason; a `(binding)` field is followed literally.

**Hard rule — content vs expression**: §IX owns semantic content (`complete` wording/texture or `brief` block list; not verbatim unless literal). Executor may paraphrase, condense, regroup/reorder within the page, and switch prose/bullets/keywords/labels/annotation; never add a claim, move content across pages, drop information to fit, force every object into a lock row, or read sources to add content (only to resolve `Fact IDs` / verify). The result stays information-equivalent — `Core message`, `Audience move`, every claim, fact, value, name, qualifier, relationship, evidence, and literal requirement survive; quotes/first person only where the source gives a quote. Return an unfit block for Design Spec repair.

**Hard rule — one paragraph, one text frame**: one `<text>` per prose paragraph with positioned `<tspan>` breaks, never sibling `<text>` elements ([`shared-standards-core.md`](./shared-standards-core.md) §4.2).

Anchors in brief (full rules in the detail file): any prepared `icons/` SVG is usable and illustrated icons stay image slices; core color roles keep meaning, sparse local accents never become a recurring palette; §V spacing departs only for a page job, never to fit; families resolve role → `title_family`/`body_family` → legacy `font_family`, never flattening an override; structural sizes map to a declared role within `±2` px, never a template placeholder; one undeclared sparse display size at most twice per deck (the third returns to Strategist to name the role); decorative lettering is a placed image beside native title/subtitle; images only from the listed `images`, math per [`native-formula.md`](./native-formula.md), never an image. Return upstream before a derived/accent identity becomes recurring or structural; never expand the lock to silence a comparison.

### 2.2 Per-page decision chain (summary)

Run in order every page, before its first coordinate; each step once, no artifact or extra pass, no rereading while context is valid. Composition (Step 7) is one decision — style geometry, motif, and on an image page the image composition — resolved together before any geometry. Full step text, tables, and exact warnings: [`executor-page-decision-reference.md`](./executor-page-decision-reference.md) §2.2.

1. **Communication trace** — `communication.objective` / `core_message` and the page's §IX `Core message` + `Audience move`; a page with no move surfaces `warning: P<NN> has no communication move`, never an invented purpose.
2. **Reading mode** — `text` stands alone, `balanced` claim + evidence, `presentation` one claim + one dominant visual; never omit required content assuming notes carry it, never drop/invent facts to force a mode; texture conflict warns and renders least-destructively.
3. **Topology (Mandatory)** — from §IX `Relationships` alone, decide whether geometry must carry `order` / `link` / `parent` / `membership` / `contrast` / `overlap`; `yes` loads structure + topology-assembly, `no` stays here; a missing line is a Design Spec defect, never inferred.
4. **Layout rhythm** — `anchor` / `dense` / `breathing` discipline per `page_rhythm`; missing tag warns once and falls back to `dense`, never invent a tag.
5. **Carrier mix (Mandatory, before coordinates)** — field, text/lettering, native geometry/lines, prepared assets, visualizations: combination, weight, z-order, construction; only prepared resources, binding jobs preserved.
6. **Module line (Mandatory)** — write `P<NN> modules: core[, structure][, native-shape][, effects][, image][, native-data][, chart | table | formula | link | web-image]` before drawing; an unread triggered module is read completely before that page's first SVG line.
7. **Composition** — canvas, not DOM; preset style §1 geometry, `custom` behavior first; motif continuity and image composition decided here.
8. **Geometry move (Mandatory)** — after topology, per [`native-shape-authoring.md`](./native-shape-authoring.md) §2.1; never changes the topology decision; materialize under §3.0.
9. **Coordinates and bounds** — write the sentence first, then the zone (§3).

## 3. Execution Guidelines (summary)

Full craft, technical contract, checkpoints, carrier-receipt review, §3.0, naming, §4 icons, §5 fonts: [`executor-construction-reference.md`](./executor-construction-reference.md). Load-bearing rules:

- **Ordinary carriers stay ordinary** (cards, icon-label rows, swatches, soft shadows, gradient fields) with one shared peer treatment; a swatch is content from the source, no lock row. Semantic geometry composes primitives/presets as one system; Boolean only to merge/open/fragment; one path only when neither works. Preview effects never override project styling.
- **Fact provenance**: resolve §IX `Fact ID`s from `sources/*.facts.json` unchanged; compact source footnote when space permits. Scenario data gets a visible `Scenario data` / `情景数据` label, never a fact ID or an unlabeled invented KPI. A framework the source does not state is the deck's reading — say so (`整理` / `our reading`) or in notes.
- **Grouping (Mandatory)**: each logical body unit in a page-unique top-level `<g id>` with `data-pptx-bounds="x y width height"`; helper preset atoms top-level with `data-pptx-frame`, no bounds; background/scrim/decoration gets stable `id` + `data-pptx-role` instead of a wrapper ([`shared-standards-core.md`](./shared-standards-core.md) §4.3).
- **Bounds are the module zone**, generous without overlap, union of children plus margin — never the title alone; a line spans `y − 0.85 × font_size` to `y + 0.35 × font_size`. Recompute after any size/line/geometry change.
- **Width is estimated**: calibrate roles before P01 into chars-per-100-px; mixed CJK/Latin summed by part; keep ~5% below bounds; never trim wording for an estimate — expand, reflow, or switch texture before dropping a qualifier.
- **Ownership**: the main agent hand-writes every page SVG (never a sub-agent/generator, except Image to PPTX text layers); template structure inherited only for `mirror|layout`, `style` is flat.
- **Checkpoints**: all pages sequentially with triggered branches, plot-area marker per value-driven chart, native markers stamped before the gate; gates fix every error plus selected warnings in one pass, verify once, never defer past `finalize_svg.py`; notes last, only when enabled.
- **Carrier-receipt review (Mandatory)**: compare the final `[CARRIERS]` summary with page jobs/roles/signatures; repair contradictions, rerun once; every absence needs one written reason per family — style, speed, restraint, "text was enough", "editable anyway" are not reasons.

### 3.0 Native Shape Selection (summary)

**Hard rule — contour before encoding**: choose the page-fit contour from the full native vocabulary ([`preset-shape-vocabulary.md`](./preset-shape-vocabulary.md), resident with this core) before its authoring form; a contour beyond rectangle, rounded rectangle, circle, ellipse, and line is chosen with [`native-shape-authoring.md`](./native-shape-authoring.md) in context. Rectangle, rounded rectangle, circle, and ellipse are preset contours even in short SVG syntax; easier syntax never selects a contour. Every other vocabulary contour comes from `preset_shape_svg.py`, never plain paths or fake rectangles. No Design Spec selection, scorer, or inventory gates this choice.

Materialization tiers, the freeform-last-tier gate, and helper-metadata rules are in [`executor-construction-reference.md`](./executor-construction-reference.md) §3.0. In short: ordinary primitive where the exporter maps it, helper fragment for any other preset, `<line>` for a straight relationship, `bentConnector*` / `curvedConnector*` for a stock bend, independent siblings for a page-level system, `shape_boolean_svg.py` to merge/cut/fragment, ordinary path/polygon only when none of those express it. Helper metadata (`data-pptx-authoring`, `data-pptx-prst`, `data-pptx-frame`, adjustments, registry paths) is written only by the helper; rerun it when geometry or paint changes, never edit a direct path, never redirect helper output into `svg_output/`.

**File naming**: `<index>_<page_name>.svg` with one roster-wide zero-padded width (`01_cover.svg` … `12_end.svg`, or `001_cover.svg` … `120_end.svg`), matching the deck language and page title.

## 4. Icon Usage (summary)

Draw only from the complete prepared project-local pool (`<project_path>/icons/<lib>/`); resolve complete case-sensitive `library/name` references there (`tabler-outline/award`, never `Award`), with no global or template-source fallback. **Hard rule**: always `fill="#HEX"` on `<use data-icon>`, never `stroke` or `fill="none"`, even for stroke libraries; `stroke-width` (`tabler-outline` only) is `1.5`, `2`, or `3`; a declared `spec_lock.md icons.stroke_width` applies deck-wide, and a legacy stroke-library lock without it uses `2` with one warning. A missing project-local icon returns to Strategist's preparation / `icon_sync.py` gate — Executor never searches the global library, picks an alternative, or copies a candidate, though it may combine prepared icons freely across namespaces and styles. Examples: [`executor-construction-reference.md`](./executor-construction-reference.md) §4.

## 5. Font Usage (summary)

Default reads typography from `spec_lock.md` (Quick: transient §2 anchor): `<role>_family` → `title_family` / `body_family` → legacy `font_family`. Every stack names faces installed/approved on the delivery target ([`shared-standards-core.md`](./shared-standards-core.md) §4.1); export takes the first Latin and first CJK face. **Missing `typography.font_family`** → stop, return to Generate Step 4 / [`strategist.md`](strategist.md) §6.2; never infer from `design_spec.md`. Locked-stack realization and formula-face rules: [`executor-construction-reference.md`](./executor-construction-reference.md) §5.

## 6. Completion and Export (Default only)

After every page passes the final quality check, load [`executor-notes.md`](./executor-notes.md) only when the effective Speaker Notes outcome in `design_spec.md §I` is enabled, then proceed to the route's conditional motion handling and [`generate-pptx.md`](../workflows/generate-pptx.md) Step 7, which owns post-processing and export.

## Detail Files

- [`executor-expression-reference.md`](./executor-expression-reference.md) — full Page Expression Core. Open with `muse.read` when composing a page.
- [`executor-page-decision-reference.md`](./executor-page-decision-reference.md) — full §1, §2.1, and §2.2. Open with `muse.read` before P01 and whenever an exact condition or warning matters.
- [`executor-construction-reference.md`](./executor-construction-reference.md) — full §3, §3.0, naming, §4 icons, §5 fonts. Open with `muse.read` when drawing, gating, reviewing carriers, choosing a contour, or placing icons/fonts.
