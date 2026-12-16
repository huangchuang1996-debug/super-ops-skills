# SVG Pipeline — Authoring IR, Round-Trip, and Template Tools (detail)

Detail for [`scripts/docs/svg-pipeline.md`](scripts/docs/svg-pipeline.md). Open when editing imported decks, round-trip page plans, or template materialization; ordinary generation does not need it.

## `svg_authoring_view.py`

Create a lightweight editable authoring IR bundle from one PPTX-imported SVG or
a directory of imported SVGs:

```bash
python3 scripts/svg_authoring_view.py <svg-file-or-directory> -o <output-dir> \
  --projection-kind layered
```

The operation is non-destructive and refuses existing output files unless
`--force` is explicit. It never writes back to the source SVG. The JSON report
on stdout records original/projected byte counts and removals by category. The
output directory contains the editable SVGs, one model-readable
`authoring_summary.json`, and one tool-only `authoring_manifest.json`.

The projected copy:

- translates each recognized native shape into one visible geometry carrier
  plus at most one structured text body;
- translates each recognized native table into one inline
  `ppt-master.semantic-table.v2` payload with table/cell/run defaults and named
  cell styles, plus an external authoring-preview cache;
- removes duplicate render geometry, embedded `txbody`, and import-only
  identity/style/hash payloads;
- keeps visible semantic paths, text, images, stable ids, Master/Layout root
  markers, native-shape intent, and a document-local `data-pptx-source-ref` on
  each imported logical object;
- rewrites relative local asset references for the projection's new location;
- compacts model-facing coordinates, promotes a common page font to the root,
  and removes descendant presentation declarations equal to inherited values.

PPTX authoring publication applies two object-level reductions inside its
staging transaction, before the editable bundle first appears:

- non-semantic vector decorations that cross the readability threshold may
  move to `icons/imported/*.svg`; the asset, placeholder, and v2 inventory all
  declare the fixed `decoration` role. Any subtree containing semantic
  authoring content remains inline;
- unsupported graphic frames (including SmartArt and OLE) become atomic source
  proxies, retaining their existing labelled preview. Large text-free,
  schema-free source ornaments may also become
  `<image data-pptx-source-proxy="native-restore">` references whose hashed SVG
  previews live under `images/source-object-previews/`.

The live editor expands `data-icon` references for complete-page preview. Read
an imported vector asset only when editing that decoration. An unchanged asset
restores its native source objects; editing the asset rebuilds every slide whose
placeholder references that vector edit unit. A source proxy remains atomic: leave it unchanged
to restore the original native PowerPoint object. A complete Slide-local proxy
may be removed to delete that object. Every inherited Master/Layout source ref
must remain unchanged because one flat page cannot edit shared structure. Editing the proxy
or its preview asset fails round-trip export instead of silently rasterizing or
flattening the object.

The summary stores the current SVG roster plus compact per-file canvas, size,
text, image, vector, placeholder, icon, source-ref, and source-proxy counts.
Models read the summary and editable SVGs; they do not read the machine
manifest. The manifest stores relative source/authoring filenames, source and initial authoring
hashes, source element paths, and immutable preview hashes for source proxies.
It deliberately does not copy the opaque payload.
The layered authoring bundle remains the editable source for template creation;
the complete imported SVG remains immutable native-payload backing. Final
`templates/*.svg` files are materialized and validated from that pair. A
complete-page `authoring-svg-flat/` bundle is the user's editable source for an
imported-deck round-trip. `pptx_template_import.py` publishes its compact
layered authoring bundle and decoration inventory in the same transaction as
its immutable backing. `pptx_to_svg.py --roundtrip` places image media in
`images/`, decoration-only vectors in `icons/imported/`, cues/audio/video/notes in their named
directories, opaque payloads in `native-payloads/`, the source package in
`sources/`, and tool-owned backing/contracts in `analysis/`; `assets/` is
invalid. `svg_to_pptx.py --roundtrip` always reads `authoring-svg-flat/`,
restores unchanged source refs from `analysis/roundtrip-svg/`, expands imported
vector edit units from `icons/imported/`, and retains edits/deletions/new
content without rewriting the bundle. Unchanged slides and resources pass
through byte-for-byte. Object comparison includes effective ancestor transforms,
opacity, inherited styles, and enclosing links; changing a proxy's context also
fails. When an edited shape's text and effective text style still match the
baseline, unchanged geometry or a pure translation retains its relationship-free
source `txBody` through the existing fingerprint/relationship checks. This
preserves the complete text body, including native Office Math, fields,
numbering, autofit, language, and text effects. Translation may change frame
x/y without changing width/height, or move the object or its ancestors with
unchanged effective rotation, flip, and scale. Moving frame, geometry, and
text coordinates together is also supported: when absolute text positions
differ, the materializer compares every numeric `text`/`tspan` x/y coordinate
relative to the frame origin. Relative text positions, text-local transforms,
and styles remain part of the fingerprint; moving only one line or editing
text/style never restores stale text over the edit.

Imported text runs retain resolved normal weight/style, no decoration, and full
opacity as explicit overrides. Editing one run therefore does not make later
runs inherit the first run's formatting; rebuilt DrawingML writes explicit off
values for inline overrides while omitted inline properties continue to inherit.

On rebuilt pages, restored source connectors follow surviving Slide-local
endpoint IDs, including replaced pictures and nested source objects. Deleting
an endpoint removes only its `stCxn`/`endCxn` attachment and preserves connector
geometry; reusing the deleted numeric ID does not reconnect it. Generated
connections follow their own remapped IDs. If an edited endpoint maps to
multiple objects, export removes that attachment, preserves connector geometry,
and continues. A warning in stderr and the output page's round-trip report
`warnings` names the connector, attachment end, and original endpoint ID.
Reconnect that end to the intended object in PowerPoint, or keep one endpoint
object in the authoring SVG before the next export.

For imported groups carrying a pure rotation, temporary placeholders for
unchanged native objects retain that rotation on the group until source XML
restoration. Replacing a picture href keeps the unedited siblings' native
geometry and style, including through nested rotation groups.

Width/height or non-translation transform changes continue to rebuild from
SVG. Whenever a source `txBody` is not restored and its `a14:m` count exceeds
the remaining formula marker count, including after text or style edits, the
materializer emits a non-blocking `[ROUNDTRIP][WARNING]` to stderr with the
output page, SVG filename, object id, and source ref, stating that native
formulas will become plain text. Its reason is `size/transform-changed` or
`text-edited`. An unreadable payload has an unknown formula count, produces
no formula-loss warning, and remains subject to the converter's existing
payload validation when consumed. The same `native-formula-to-text` diagnostic
is recorded under each document's `warnings` in the postflight report's
`source.authoring_roundtrip`; ordinary text and formulas rebuilt from native
markers do not receive this warning. This does not expand the formula reverse
import boundary, certify resized text layout/autofit, or change the existing
POSTFLIGHT quality-gate status.

Native charts rebuilt from edited JSON retain the marker's scoped source shape
id on the chart `graphicFrame`, just like restored source chart packages.
For a rebuilt imported frame, `data-pptx-shape-name` takes precedence over the
payload name. Source animation targets and forced-Morph `!!` names survive.
Synthesized companion text receives fresh ids and follows the frame as sibling
shapes without a new wrapper or inherited source name. The frame retains its
original hierarchy level and `graphicFrame` type. Markers without a source id
keep generated chart grouping, id allocation, and naming unchanged. Rebuilt
chart relationships point to the newly generated chart/workbook parts;
restored packages keep their source parts.
Data-only edits in older imported workspaces may encounter a normalized chart
preview containing invisible one-point line segments. Materialization omits
those segments with a `native-chart-empty-line-segment` warning while preserving
values, gaps, markers, labels, and the native source package. Reimporting the
source deck refreshes that stored preview; malformed or edited geometry still
passes through the ordinary geometry checks.
New chart part families reserve unused names across the complete export
(including source/template parts, workbooks, relationships, and ChartEx
styles/colors); conflicting writes or content types fail with the part path
and both owners, while identical immutable source dependencies may be reused.

A page edit rebuilds that output page; a changed
materialized or derived resource rebuilds every output page that references it.
Changed materialized bytes must still match the source package part's extension
and Content-Type. Resource hrefs resolve exactly relative to the page or
extracted asset and must remain inside the workspace.

### Round-trip deck page plans

`page_plan.json` is an optional, model-authored file at the root of a
`pptx_to_svg.py --roundtrip` workspace. Without it, export uses the existing
identity roster and preserves the no-plan package behavior. With it, the
`pages` array is the complete output order and may select, reorder, repeat, or
omit source slides:

```json
{
  "schema": "ppt-master.roundtrip-page-plan.v1",
  "pages": [
    {"source_slide": 3},
    {"source_slide": 1, "svg": "intro.svg"},
    {"source_slide": 3, "svg": "intro_b.svg"}
  ]
}
```

`source_slide` is the one-based source presentation index. `svg` defaults to
that source slide's canonical imported filename, normally `slide_03.svg`, and
must name one file directly inside `authoring-svg-flat/`. Each output entry
must use a different SVG filename. To author independent edits from one source
page, copy its SVG to a new filename and list that filename on the repeated
entry. The exporter always compares the copy with the baseline regenerated
from its declared `source_slide`, so source-ref restoration, proxy checks, and
edit detection remain source-correct. Every extra authoring SVG must appear in
the plan; an unknown, duplicate, or cross-owned canonical filename fails.

Move an object between pages before export with the authoring helper:

```bash
python3 scripts/svg_authoring_view.py <authoring-dir> \
  --adopt-object <from.svg>:<element-id> --into <target.svg>
```

The helper appends a copy to the target page, removes its source/native restore
transport, gives colliding ids fresh local names, inlines any source-owned
`icons/imported/` vector reference, and refreshes the page-plan-aware summary.
It refuses a source proxy because that atomic object cannot leave its source
page. Raw cross-page source refs remain invalid and export reports that the page
contains unknown source refs.

An unchanged planned page keeps the source slide XML and receives its own
relationship graph. Repeated pages clone notes slides, charts, diagrams,
embeddings, and other private structured parts under unique part names while
ordinary media may remain shared. An edited copy overlays only its edited
owners onto its cloned source page. Inherited same-deck slide jumps retain
source-page identity through text edits and adoption, then map to the output
roster. New links and changed destinations use output-page `#slide-N` numbers.
An inherited target must map to exactly one output page; omitted or repeated
destinations fail, except that a source self-jump follows its own output copy.
An adopted link still targets its source destination. Removed/replaced object
links do not block the source-package preflight; surviving links still do.
External links remain unchanged.
Omitting a source slide deliberately drops its private video, audio, or opaque
native payloads; a kept slide still fails if rebuilding it would discard such
relationships.
With a plan present, presentation-level `sectionLst` and custom-show rosters
are dropped, show/range playback selections reset to all output slides, every Master and Layout part is retained, output
`p:sldId` values are renumbered, and the slide count in `docProps/app.xml` is
updated. A retained action targeting a removed custom show fails with its
slide/part and show ID; delivery checking also verifies this semantic closure.

After a slide edit, unused explicit payload relationships are removed before
package reachability pruning. This removes replaced charts, their workbooks,
and deleted diagram dependencies. Layout/notes and other implicit structural
relationships stay. Legacy SmartArt drawing-cache references in live diagram
data also stay. Delivery checking reports explicit Slide relationships with no
remaining XML consumer under `relationships.problems`.

Output-page sidecars are keyed by the authoring SVG stem. A repeated copy
inherits its source row from `animations.json` unless that output stem has its
own row. Canonical pages keep identity notes semantics: a manifest `notes.file`
must equal `notes/<svg-stem>.md`; deleting that file removes the source notes,
different bytes override them, and matching bytes remain unchanged. A canonical
page without source notes treats a present stem-keyed file as an addition. For
a copied SVG, a present `notes/<svg-stem>.md` overrides its inherited source
notes and an absent file keeps them. Deleting inherited source notes only on a
copy is not supported in v1.

Imported notes Markdown excludes text in author-hidden notes shapes or groups
and records a `hidden-notes-content` diagnostic. Unchanged round-trip notes
still retain their original native XML, including its hidden state; editing a
visible note does not promote the excluded text into the replacement notes.

When a round-trip recorded-narration export omits `--animation-config`, it reads the workspace `animations.json` the importer wrote; that sidecar is part of the workspace contract, so deleting it fails export rather than restoring source motion.

Narration audio is keyed by the output SVG stem. A copied output page uses its
own stem-keyed notes when present and otherwise inherits the declared source
slide's canonical notes.

`-t`, `-a`, `--recorded-narration`, `--use-narration-timings`,
`--no-animations`, and `--no-notes` continue to resolve per output page.

Import and export from the repository root:

```bash
python3 skills/ppt-master/scripts/pptx_to_svg.py source.pptx \
  -o /path/to/workspace --inheritance-mode both --roundtrip
python3 skills/ppt-master/scripts/svg_to_pptx.py /path/to/workspace \
  --roundtrip -o /path/to/output.pptx
```

Successful round-trip export prints one deck receipt:
`Round-trip export summary: output_pages=N passthrough=P
cloned_passthrough=C patched=M rebuilt=R`. `patched` keeps source shape XML
while order, notes, or motion may change; `rebuilt` means visible authoring or
one of its referenced resources changed.
Without `-o`, round-trip export names the deck `<workspace-directory-name>_<timestamp>[<flavor-suffix>].pptx` under `exports/`.

Round-trip export rejects an output that would replace `sources/source.pptx`
or the original source recorded in `analysis/roundtrip_manifest.json`
(`source.originalPath`, an absolute path saved by new imports), before writing
export artifacts. Choose a different output path, such as `exports/revised.pptx`.
Parent-directory aliases are resolved for this check. A distinct leaf symlink
or hardlink is still allowed: publishing atomically replaces only that alias
entry, preserving the source. If atomic replacement fails, export stops without
copying through the alias; choose a writable local output location. Older
workspaces without `originalPath` protect the workspace source only; re-import
the original deck to record its external path. Absolute paths from a different
operating system do not block a moved workspace and are not compared locally.
Ordinary Generate export is unaffected.

Before export, run `python3 scripts/svg_quality_checker.py <workspace> --roundtrip --json`
as the round-trip text-capacity gate. It resolves the output roster from
`authoring-svg-flat/` and optional `page_plan.json`, then applies the shared
font-family, font-size, text-width, and canvas metrics only to new text or
changed source-ref objects. The gate asserts horizontal capacity: it estimates
single-line width for each positioned line and does not model vertical
wrapping. Width beyond the nearest owning `data-pptx-frame` (imported) or
`data-pptx-bounds` (authored) is blocking. Without explicit bounds, only a rect
in the text's own group containing its anchor can supply an advisory frame;
page-level decorations and rectangles beside ancestor groups are excluded.
Bounds leaving the page canvas remain blocking. Other advisories remain non-blocking.
Unchanged source refs, source proxies, and generated-project-only spec,
template, canonical-authoring, and resource-manifest checks are excluded.

The checker also enforces the exporter's semantic shape text contract on
converted content: a `data-pptx-semantic-object="shape"` group may contain at
most one direct `<text>`, with `data-pptx-frame` on its owner. Multiple lines
belong in that component's `<tspan>` paragraphs. Ordinary groups are unaffected;
unchanged native source objects remain excluded. Generate checks the same
contract.

`--json` writes `validation/svg_quality_report.json`. Both tools fingerprint
`authoring-svg-flat/*.svg` and the optional `page_plan.json`; changing either
after validation makes the export receipt `quality_gate=stale`. A current
report with no blocking errors yields `quality_gate=passed`. Without a report,
export remains allowed and reports `quality_gate=not-provided`.

`--roundtrip --no-notes` removes all speaker notes slide/master parts, their
relationships, and Content-Type overrides, including on the identity export
without a page plan. `pptx_delivery_check.py` reports unreferenced notes parts
as an advisory.

Regenerate the summary after direct edits that do not pass through one of the
in-place normalization tools:

```bash
python3 scripts/svg_authoring_view.py <authoring-dir> --refresh-summary
```

This projection is separate from canonical preset authoring. New project SVGs
and project-owned templates use the compact authored form: one atomic
`<g data-pptx-authoring="preset">` owns the preset intent and base paint, with
the registry-generated visible `<path>` layers as direct children. Quality
check and export rerender the locked registry to validate that group, so the
compact form has no hidden carrier, preview wrapper, or serialized preview
fingerprint. `pptx_to_svg.py` continues to emit the expanded carrier/preview
evidence required for import and round-trip decisions. The normative boundary
is owned by [`shared-standards-core.md`](references/shared-standards-core.md) §1.5, with
authoring guidance in
[`native-shape-authoring.md`](references/native-shape-authoring.md).

## `compact_svg_coordinates.py`

Compact safe model-facing page-space coordinates without rewriting unrelated
SVG formatting:

```bash
python3 scripts/compact_svg_coordinates.py <svg-file-or-directory>
python3 scripts/compact_svg_coordinates.py <template-directory> \
  --inplace --keep-native-frames
```

The default run is a dry-run JSON report. `--inplace` atomically replaces only
changed legacy SVG files. `--keep-native-frames` compacts `data-pptx-bounds`,
translation values, rotation centers, and matrix `e/f`, while preserving canonical
authored-preset or inline native frames. `svg_authoring_view.py` separately
compacts imported model-facing frames because the compact authoring tree owns
visible coordinates; lossless backing only validates identity and recovers
supported non-visible semantics.

The compactor never rounds path/points geometry, normalized crop or nested
`viewBox` ratios, gradient offsets, opacity, scale arguments, rotation angles,
or matrix `a/b/c/d` coefficients. Type A mirror materialization invokes the
same tree-level implementation before its first write. The CLI is a migration
and diagnostic tool; standard authoring is checked read-only.

## `compact_svg_styles.py`

Diagnose or migrate older authoring SVG to shared root/group defaults plus
local overrides:

```bash
python3 scripts/compact_svg_styles.py <svg-file-or-directory>
python3 scripts/compact_svg_styles.py <svg-file-or-directory> --inplace
```

The default run reports proposed changes without writing. `--inplace` prepares
the complete input set first and then atomically replaces changed files. When
every rendered `<text>` has a resolvable typeface, the most common page
`font-family` becomes one root declaration. Descendants retain only true
exceptions. The same pass removes any supported inheritable presentation
attribute or inline declaration that exactly repeats its effective parent
value; it never invents a paint, size, weight, or other non-font default.

PPTX import projections and mirror materialization call the same tree-level
implementation before publishing their authoring SVG. Standard workflows do
not rewrite completed SVG: they pass `--canonical-authoring` to
`svg_quality_checker.py`, which reports any remaining deterministic change as an
advisory warning (run `compact_svg_styles.py <svg_output> --inplace` for
style findings or `compact_svg_coordinates.py <svg_output> --inplace
--keep-native-frames` for page-space metadata on authored project pages, re-run `stamp_native_fallbacks.py --write` on pages
that carry Chart/Table fallbacks because the rewrite changes their
fingerprinted subtree, then rerun the final gate to normalize, or keep the
explicit form). Structured template rosters keep their explicit form: per-slide
compaction would make shared Master/Layout atoms diverge and shift native
fallback hashes, so the normalizer is not applied to them; mirror
materialization compacts its own tree before publication. SVG-to-PPTX accepts
valid explicit declarations either way; canonical compact
authoring is a generated-source contract, not a compatibility restriction on
external SVG input.

## `extract_svg_assets.py`

Factor large vector subtrees out of lightweight authoring IR documents and
replace them with compact `<use data-icon>` references:

```bash
python3 scripts/extract_svg_assets.py <layered_svg_dir> \
  --icons-dir <icons_dir> --icon-namespace imported \
  --inplace --id-prefix layered
python3 scripts/extract_svg_assets.py <flat_svg_dir> \
  --icons-dir <icons_dir> --icon-namespace imported \
  --reuse-inventory <layered_inventory.json> \
  --inplace --id-prefix flat
```

`pptx_template_import.py` and `pptx_to_svg.py --roundtrip` invoke the same
extractor automatically inside their staging transactions. They use the
imported namespace and record thresholds in the adjacent vector inventory so
template materialization and round-trip export can regenerate the same
baseline before comparing edits. The CLI form is for external SVG and legacy
migration input, not a standard post-generation rewrite.

The first pass records a source fingerprint before namespacing each extracted
asset's internal ids. The second pass reuses a fingerprint-matched asset and
writes no duplicate SVG file. Unmatched flat-only subtrees still extract
normally. Use `--clean-stale` on both import-workspace passes to remove stale
generated files for their respective prefixes. In create-template workspaces,
`imported` is the fixed decoration-only namespace: assets live once under
`icons/imported/`, and the working SVGs reference them as
`data-icon="imported/<name>"`. Each asset root and placeholder declares
`data-pptx-asset-role="decoration"`; the v2 inventory repeats that role. The
extractor and both consumers fail closed if a semantic marker or semantic
descendant crosses this boundary. Inventory entries may retain source refs from
eligible decoration subtrees, allowing expansion to reconnect the
authoring-manifest mapping. A rerun on an
already rewritten namespaced projection inventories those references and does
not progressively extract their remaining parent or sibling geometry. An
in-place pass over an authoring bundle refreshes `authoring_summary.json`
automatically.

## `stamp_native_fallbacks.py`

After an SVG-first Chart/Table fallback and its inline JSON projection are
updated together, validate and bind the visible subtree explicitly:

```bash
python3 scripts/stamp_native_fallbacks.py <svg-or-directory> --write
```

Omit `--write` for a read-only preview. The command prevalidates every direct
Chart/Table marker, skips JSON-first markers, and atomically adds/updates only
`data-pptx-fallback-sha256` without reformatting the document. The fingerprint
detects later visible edits; it is not a semantic-equivalence proof.

## `mirror_template_materialize.py`

Validate and publish one Type A PPTX import workspace as a deterministic
structured mirror directly from the importer's layered IR; no per-page edit or
summary refresh is needed:

```bash
python3 scripts/mirror_template_materialize.py \
  <import_workspace> <template_workspace> [--kind deck|layout]
```

The command treats `<import_workspace>/authoring-svg/` as the sole visible
editable source. It reads the tool-only layered authoring manifest internally
and validates source SVG/PPTX hashes, known refs, the source Slide roster and reachable Master/Layout
graph, inheritance visibility facts, source-ref closure, and extracted-vector inventory before it
writes anything. It accepts an absent/empty destination or a project
`templates/` containing unique qualified Brand/Style specs plus, for a
Layout-over-Deck transition, one qualified Deck spec with no staged roster. A
bare spec, active structural roster, SVG, Layout spec, or other template payload blocks direct
materialization; Create Template uses its isolated transition workspace when a
new Layout or Deck must be composed with the other structural kind. It stages the whole
result before atomic publication, so a failed preflight cannot leave a partial
template.

Materialization preserves source Slide order and only the Layout/Master chains
reachable from those Slides. Each source Slide becomes one standalone prototype
with Master + Layout + Slide context resolved. Explicit layer markers preserve
ownership; source Master/Layout identities unused by every Slide produce no SVG.
The v2 report lists source counts plus retained and omitted structure keys.
For PPTX-backed mirror input, `templates/source_themes.json` stores the exact
Theme bytes keyed by retained Master. Structured export validates that sidecar
against the Master roster and installs one Theme per Master; it is not an SVG
prototype or page-authoring input.
It mechanically expands fixed Master/Layout group wrappers into direct atoms,
publishes the current compact visible authoring tree for both changed and
unchanged refs, recovers only supported non-visible semantics such as explicit
text hard breaks, and removes every IR-only source ref. It never replaces an
ordinary visible subtree with lossless source XML. Imported axis-flipped groups retain their
geometry reflection while descendant SVG text receives a matching
counter-reflection, preserving PowerPoint's upright glyph appearance in browser
previews. Supported opaque `p:txBody`,
relationship-free `p:style`, and `a:custGeom` payloads are deduplicated into
`templates/native_payloads.json.gz`. Repeated native restoration attributes
are stored there as short `data-pptx-native-ref` records; page and
imported-vector SVGs retain only those record ids and content-hash payload
references. The native record referenced by an imported text placeholder
carrier owns its authoritative source frame, so the Slide-local frame can
differ from reusable Layout bounds without restoring long exact coordinates
inline. Structural Master/Layout, placeholder, layer, and editable-object
fields remain inline. Source `p:sldLayout@showMasterSp` and
`p:sld@showMasterSp` facts become canonical root
`data-pptx-show-master-shapes` and
`data-pptx-show-inherited-shapes` booleans.

Checker, template-structure validation, and export hydrate both store layers in
memory; legacy inline payload and v1 payload-only stores remain readable.

The published `ppt-master.template-execution-manifest.v1` roster points to one
compact `ppt-master.template-text-slots.v2-min` sidecar per prototype. Each text
slot contains only `selector`, `role`, `current_text`, `text_segments`, and
`tspan_count`; a top-level tool hash covers its selectors and immutable
text/tspan topology and attributes. These records are deterministic tool
diagnostics, not page-authoring inputs. Page-context emits only the complete
prototype's path and SHA for that reference, so the model reads the SVG once
per execution context and reuses it until the SHA changes. The model chooses
semantics and edits only permitted visible text values; a direct JSON-first
Chart/Table may regenerate its derived preview children while keeping marker,
metadata, bounds, and structure. Checker and
structured export validate output attributes, text/tspan topology, and
referenced-resource hashes against
the prototype.

The output routes reusable decoration vectors once to `icons/imported/`, image media to
`images/`, audio and video to their semantic directories, and opaque referenced
files to `native-payloads/imported/`. The JSON report
reports payload occurrence, native-record, unique-byte, and compressed-store
counts and is written to stdout only. It also writes a factual Design Spec
skeleton by default (kind `deck`; choose `--kind layout` for a neutral Layout
publication). The skeleton records canvas, source slide count, Master/Layout keys,
picker names, slots, and a Source Preservation Map. Identity and design prose
remain TODOs; finish them before registration. Resolved workspaces under
`skills/ppt-master/templates/<kind_dir>/` (built-in) or
`skills/ppt-master/templates/local/<kind_dir>/` (personal) use `templates/design_spec.md`;
all other workspaces use `templates/design_spec.<kind>.TODO.md`, even when their
`templates/` is empty. The `spec_skeleton` receipt records that path.
See [template-tools.md](scripts/docs/template-tools.md#mirror-publication). This validator/publisher is for Type A mirror,
not `standard` / `fidelity`, loose Type B SVGs, ordinary generation, finalize,
or export.

## `extract_svg_pictures.py`

Normalize one deliberately selected complex SVG object into one PowerPoint
picture. The command accepts exact `<g id>` values only, writes each group as a
tight standalone SVG asset, embeds its local image/CSS dependencies, and
replaces the source group at the same parent index with one `<image>`. Native
export therefore emits one `p:pic` backed by SVG media.

```bash
python3 scripts/extract_svg_pictures.py \
  "<workspace>/authoring-svg/<layered_svg_file>.svg" \
  --select "<group_id>" \
  --resource-root "<workspace>" \
  --images-dir "<workspace>/picture-assets" \
  --inplace
```

Imported PowerPoint groups normally provide `data-pptx-frame`, which is used
as the picture bounds. For a large standalone SVG without frame metadata, the
tool measures the selected group with Playwright; use repeated
`--bounds ID=x,y,width,height` values when browser measurement is unavailable
or when effect overflow needs an explicit frame. `--padding` expands the
chosen bounds. The generated `*_picture_asset_inventory.json` records the
bounds source, asset hash, copied definition ids, and embedded local resources.
Nested selections are accepted only through metadata-only `<g>` ancestors.
When an ancestor carries a transform, style, clip, opacity, or other visual
attribute, select that outer group instead; this prevents applying the ancestor
effect once inside the SVG asset and again to the replacement `<image>`.
Scripts, `foreignObject`, SVG animation, remote resources, and external SVG
fragment references fail closed; local image/CSS resources must stay inside
the declared `--resource-root` and are embedded into the asset.
An in-place rewrite inside an authoring bundle refreshes
`authoring_summary.json` automatically.

This operation belongs only to an explicit `create-template` normalization
decision in `standard` or `fidelity` mode. It does not choose groups, detect
repetition, infer a Master/Layout, or run during ordinary import, free
generation, mirror materialization, finalize, or export. Placeholder, native
single-shape, table/chart, icon-placeholder, and authored-preset groups are
rejected because they already own a different semantic route.

Do not confuse this tool with `extract_svg_assets.py`:

- `extract_svg_assets.py` is a model-readability optimization. It replaces
  heuristic vector runs with `<use data-icon>`, then re-inlines them before
  export so the PPTX still contains native shapes.
- `extract_svg_pictures.py` is an explicit representation change. It replaces
  only named groups with `<image>`, so each result intentionally remains one
  editable PowerPoint picture rather than individually editable paths.

