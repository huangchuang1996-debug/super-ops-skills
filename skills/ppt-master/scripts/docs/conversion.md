# Conversion Tools

> **Design boundary**: use native-Python converters for supported formats,
> invoke Pandoc only for explicit fallback formats, and let web conversion use
> `curl_cffi` when available for sites that reject Python's default TLS
> fingerprint.

Source conversion tools turn PDFs, documents, slide decks, and web pages into
Markdown before project creation. Default entry: `source_to_md.py`, unless a
backend-specific diagnostic or forced route is needed.

## Shared Output Contract

All `source_to_md` backends preserve their Markdown output and attempt a
sidecar profile after conversion. Direct calls treat the sidecar as
best-effort: an I/O failure warns without changing the Markdown result. The
unified `source_to_md.py` dispatcher writes a missing profile before success.

| Output | Convention |
|---|---|
| Markdown | `<stem>.md` beside the local source unless `-o` selects another path |
| Asset directory | `<stem>_files/` when the backend extracts images or media |
| Image manifest | `<stem>_files/image_manifest.json` when image metadata is available |
| Conversion profile | `<stem>.conversion_profile.json` beside the Markdown output when written |

Multi-file/directory inputs get distinct Markdown paths within the run (unified
entry and direct PDF/document/Excel/PowerPoint backends): without `-o` each
output stays in its source's directory, with `-o` outputs share that directory.
Collisions gain `_2`, `_3`, etc., reported as `[INFO] Renamed output ...` on
stderr; assets and profiles follow the chosen stem. Separate runs keep the
existing overwrite behavior for unrelated outputs. Web conversions in a batch
share planned/completed names the same way, so repeated page titles gain
`_2`, `_3`, etc. before anything is written.

Before conversion, the unified entry and local batch helpers reject a selected
Markdown target that is the same file as any input, including symbolic and hard
links; choose a different `-o` path or remove the output alias first. Batch
renaming still avoids symbolic aliases during path allocation; an own-file
Markdown/text passthrough remains allowed because it does not rewrite the input.

The conversion profile is metadata only: converter, source path, Markdown
structure counts, asset directory, image manifest path, and image count.
Downstream PPT workflows still use Markdown and the image manifest as the
content/asset contract; the profile is for inspection and debugging.

## `source_to_md.py`

Unified dispatcher for ad hoc explicit-source conversion. It auto-detects each
listed input file or URL and calls the existing backend converter, so backend
behavior remains the source of truth. Routing is centralized in
`source_to_md/_dispatcher.py` and reused by `project_manager.py
import-sources`; do not add a second type-to-backend table. It and the backend
converters support single files, explicit multi-file inputs, and non-recursive
directory inputs.

```bash
python3 scripts/source_to_md.py paper.pdf report.docx deck.pptx
python3 scripts/source_to_md.py ./sources -o ./markdown  # explicit separate output directory
python3 scripts/source_to_md.py workbook.xlsx --json
python3 scripts/source_to_md.py https://example.com/article -o article.md
```

- `-t pdf|doc|excel|pptx|web|markdown|text` forces a route when extension
  detection is not enough. Unknown backend-specific flags pass through to each
  selected converter.
- Local text conversion and project import share strict UTF-8 / GB18030
  decoding, with UTF-8 and UTF-16 BOM detection. Undecodable bytes or binary
  control characters fail instead of producing replacement text; save the
  source as UTF-8 text and retry.
- Office literal text is escaped before Markdown structures are composed, so
  literal markup, HTML tags, and entities do not create links or image
  dependencies; native hyperlinks, footnotes, and equations keep their
  generated Markdown syntax. Exact escaping rules:
  [`conversion-backend-details.md`](conversion-backend-details.md).
- `--json` prints a compact machine-readable result after success when the
  output path is known; with multiple inputs, each successful conversion prints
  its own JSON line after that source finishes.
- `--images all|filtered|none`, `--no-images`, and `--filter-images` map to the
  PDF image mode. `--no-images` (or `--images none`) also applies to web pages
  (images stay remote links, no `<stem>_files/`) and is a no-op on
  Markdown/text.
- A URL that serves a PDF / Office document (by Content-Type, body magic, or
  suffix) is saved beside the Markdown and converted by that document's
  backend; a `.md` / `.txt` URL whose body is not HTML is saved verbatim under
  a `Source:` header, named by the URL stem.
- `-o/--output` selects one Markdown file for one input, or an output directory
  for multiple inputs / directory inputs. A path that names an existing
  directory, or ends in `/`, is always a directory, even for a single input:
  the file keeps its default `<stem>.md` name inside it. An extension-less
  `-o` for one input gains `.md`. A single-input file `-o` refuses an existing
  file except its own Markdown/text passthrough.

For multi-source project intake, use `project_manager.py import-sources` with
all source paths / URLs. Same-stem convertible sources receive distinct
archive names such as `budget_2.xlsm`, so their Markdown, profiles, assets, and
PPTX intake artifacts stay separate. Pre-existing Markdown and explicitly
supplied same-stem Markdown still suppress automatic conversion; PPTX intake
remains separate for each archived deck. See [`project.md`](project.md). For
standalone local conversion, generated Markdown and profiles stay beside the
original source by default.

## `source_to_md/pdf_to_md.py`

Recommended first choice for native PDFs: exports from Word, PowerPoint, or
LaTeX, privacy-sensitive documents that should stay local, and fast first-pass
extraction. Prefer MinerU or another OCR/layout tool when the PDF is scanned
or image-based, multi-column parsing is poor, or encoding is garbled.

```bash
python3 scripts/source_to_md/pdf_to_md.py book.pdf
python3 scripts/source_to_md/pdf_to_md.py ./pdfs -o ./markdown
python3 scripts/source_to_md/pdf_to_md.py book.pdf --images filtered  # default: size/quality filters
python3 scripts/source_to_md/pdf_to_md.py book.pdf --images all       # extract all, no filtering
python3 scripts/source_to_md/pdf_to_md.py book.pdf --images none      # text only
```

Embedded-image soft masks, table-cell extraction, rotated pages, and
header/footer filtering behave as specified in
[`conversion-backend-details.md`](conversion-backend-details.md).

Dependency: `pip install PyMuPDF`. PyMuPDF is licensed under AGPL-3.0, with a
commercial license available from Artifex. It is the only AGPL dependency in
this repository and is imported only by this converter, so it can be left
uninstalled when no PDF sources are involved. Anyone redistributing PPT Master
together with its installed dependencies should review the AGPL terms first.

## `source_to_md/doc_to_md.py`

Hybrid converter: pure-Python for the common formats, Pandoc fallback for the
rest.

Native path (no external binary required): `.docx` via `mammoth`, `.html` /
`.htm` via `markdownify` + `beautifulsoup4`, `.epub` via `ebooklib` +
`markdownify`, `.ipynb` via `nbconvert`. Pandoc fallback covers `.doc`,
`.odt`, `.rtf`, `.tex`/`.latex`, `.rst`, `.org`, `.typ`. A `.doc` still
requires a Pandoc build with a `doc` reader; a build without that reader
reports an explicit conversion failure, not an empty success.

Format-specific normalization (DOCX/EPUB/HTML/notebook details; Pandoc include
resolution, diagnostics, media, and `.odt`/`.rtf`/`.typ` preparation) is in
[`conversion-backend-details.md`](conversion-backend-details.md).

```bash
python3 scripts/source_to_md/doc_to_md.py lecture.docx notes.html
python3 scripts/source_to_md/doc_to_md.py ./docs -o ./markdown
python3 scripts/source_to_md/doc_to_md.py paper.tex -o paper.md  # uses pandoc
```

Dependencies:

```bash
# Native path — always required
pip install mammoth markdownify ebooklib nbconvert beautifulsoup4

# Fallback path — only for .doc/.odt/.rtf/.tex/.rst/.org/.typ
# macOS:   brew install pandoc
# Ubuntu:  sudo apt install pandoc
# Windows: https://pandoc.org/installing.html
```

## `source_to_md/excel_to_md.py`

Excel workbook converter for presentation source intake. Supports `.xlsx` and
`.xlsm`; `.xls` is unsupported — resave as `.xlsx` first. CSV/TSV files are
already plain-text table sources and do not require this converter.

```bash
python3 scripts/source_to_md/excel_to_md.py report.xlsx budget.xlsm
python3 scripts/source_to_md/excel_to_md.py report.xlsm --max-rows 200 --max-cols 40
python3 scripts/source_to_md/excel_to_md.py report.xlsx --include-hidden  # also export hidden sheets
```

Behavior:

- preserves workbook and sheet structure in Markdown
- exports visible sheets by default; skipped hidden sheets are named in a
  warning, and `--include-hidden` exports them with a `(hidden)` heading
- trims empty outer rows and columns
- propagates merged-cell values for readable Markdown tables; merged numeric
  regions are noted below the table (`> Merged cells: A2:A3 (shared value)`)
  so a shared amount is not counted twice
- shows percent formats as percentages and keeps leading zeros of zero-padded
  identifiers; other number formats keep the stored value at Excel's 15-digit
  precision
- exports formula cells as cached values; it does not recalculate formulas

Dependency: `pip install openpyxl`.

## `source_to_md/ppt_to_md.py`

Structured PowerPoint-to-Markdown converter for Open XML slide decks:
`.pptx`, `.pptm`, `.ppsx`, `.ppsm`, `.potx`, `.potm`. Legacy `.ppt` is not
parsed directly; resave it as `.pptx` or export it to PDF first.

```bash
python3 scripts/source_to_md/ppt_to_md.py sales_deck.pptx appendix.pptx
python3 scripts/source_to_md/ppt_to_md.py ./decks -o ./markdown
```

Behavior:

- extracts slide text in reading order; author-hidden shapes and groups
  (`cNvPr/@hidden`) are excluded with warnings, and their text, pictures,
  tables, charts, and SmartArt descendants do not enter Markdown or the
  Beautify intake inventory
- rewrites Office Math equations (`a14:m` OMML) as `$...$` inline or
  `$$...$$` display LaTeX, using the same converter as `.docx`
- converts tables to Markdown tables (cell line breaks become `<br>`),
  transcribes charts as data tables and SmartArt nodes as hierarchical
  Markdown; unreadable diagram data emits a placeholder and warning. Chart
  titles/alt text, `mc:Fallback` previews, multilevel/date-axis categories, and
  `[Chart data warning: ...]` vs `[Chart data unavailable: ...]` are in
  [`conversion-backend-details.md`](conversion-backend-details.md).
- exports embedded pictures to a sibling `_files/` directory
- preserves supported run, table-cell, picture, and text-shape links as
  Markdown links, including `#slide-N` jumps
- appends speaker notes when present

Dependency: `pip install python-pptx`.

## `pptx_intake.py`

Enrichment layer complementing `ppt_to_md.py`: Markdown stays the normalized
content source; intake artifacts provide source facts for Strategist and
standalone PPTX workflows.

```bash
python3 scripts/pptx_intake.py deck.pptx -o projects/demo/analysis
```

Outputs (per source deck, prefixed by file stem):

- `<stem>.identity.json` — canvas size/aspect, theme palette/fonts, observed
  colors/fonts
- `<stem>.slide_library.json` — text slots, geometry, native tables, native
  chart titles/display caches (titles include rich text and linked-string
  caches; Beautify carries them into its frozen inventory and verifies them in
  the exported deck), and SmartArt nodes/connections
- `source_profile.json` — the single multi-deck index: a compact
  Strategist-facing digest per deck (over identity, tables, charts, SmartArt,
  and page types) under `decks[]`, with prefixed artifact pointers

`project_manager.py import-sources` runs this automatically for
PPTX/PPTM/PPSX/PPSM/POTX/POTM inputs and stores the bundle directly under
`analysis/`. Each deck uses its archived stem, including any collision suffix,
for `<stem>.*` artifacts and its `decks[]` entry in the shared
`source_profile.json` index; re-running intake for an existing archived stem
replaces its entry. The beautify profile stays single-deck and reads one
chosen deck's `<stem>.*` artifacts.

Usage boundary: standard generation uses these fields as facts and
recommendation candidates; it does not inherit source slide coordinates or
page order by default. Beautify promotes selected identity/content fields into
locked constraints after confirmation and redraws SmartArt meaning with
ordinary editable shapes.

## `pptx_to_svg.py`

Reconstruct a PPTX package as editable SVG views by reading OOXML directly.

```bash
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode both
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode layered
python3 scripts/pptx_to_svg.py deck.pptx --inheritance-mode flat
python3 scripts/pptx_to_svg.py deck.pptx --strict
```

| Mode | Output |
|---|---|
| `both` (default) | Layered master/layout/slide SVGs under `svg/`, plus self-contained slides under `svg-flat/` |
| `layered` | Only the layered `svg/` view and inheritance metadata |
| `flat` | One self-contained slide SVG per page under `svg/` |

Every mode also writes a canonical `animations.json`. Its default transition
is `none`, so slides without a source transition stay transition-free when the
workspace is exported again. SVG-relationship preference for Office pictures
(`asvg:svgBlip` over the `a:blip` raster preview) and hyperlink transport are
specified in [`conversion-pptx-svg-import.md`](conversion-pptx-svg-import.md).

### Import compatibility and recovery boundary

Import is tolerant by default because the source deck is user-owned or comes
from third-party authoring tools. Recovery happens at the narrowest safe
boundary: first omit only an unsupported property or feature; if that is not
possible, replace only the affected object with a visible diagnostic
placeholder; omit a background without discarding its page. Corrupt ZIP/XML or
missing required package structure remains fatal because no safe local recovery
exists. Pass `--strict` for parser development or contract verification when
the first unsupported/malformed source construct should stop conversion.

Every successful run writes `<output>/conversion-report.json` and prints a
bounded warning summary instead of a raw Python traceback. In the detailed
notes, "fails closed" or "error" describes the native replacement claim or
strict mode; default tolerant import retains the usable fallback/object,
records the degradation, and does not discard unrelated shapes, pages, or the
entire deck. Report fields, diagnostic shape, and the reverse-import contracts
for page transitions and finite object animations are specified in
[`conversion-pptx-svg-import.md`](conversion-pptx-svg-import.md). Maintenance
smoke checks for this importer live in
[`conversion-smoke-checks.md`](conversion-smoke-checks.md).

### Native formula reverse import

The importer reconstructs formulas from the native compiler's closed OMML
vocabulary — block formulas as `<g data-pptx-replace-with="formula">` markers
with canonical LaTeX JSON and a visible preview, inline formulas as
`<tspan data-pptx-inline-formula="...">` markers — after import-only color
normalization. This is normalized semantic read-back, not recovery of the
author's original LaTeX and not a general Office Math converter; anything
outside the reversible subset takes the diagnosed fallback
(`formula-not-reconstructed`; `--strict` stops). Carrier conditions, color and
transparency rules, and canonical read-back form are specified in
[`conversion-pptx-svg-import.md`](conversion-pptx-svg-import.md).

### Native table and chart import claims

Supported text-grid tables and conservative classic-chart caches carry a
`data-pptx-replace-with` claim plus `data-pptx-native-authority="json"` beside
their SVG preview, with the authoritative payload in a child
`<metadata type="application/json">`. Markers remain dormant unless a later
export uses `--native-charts-and-tables` (data-object-first); the default
fallback exports as editable DrawingML shapes. The table/chart schemas,
fallback kinds, SVG-first baseline hashing, legacy attribute spellings, and
the accepted chart and ChartEx subsets are specified in
[`conversion-pptx-svg-import.md`](conversion-pptx-svg-import.md).

## `source_to_md/web_to_md.py`

Convert web pages to Markdown and download images locally by default. Use
`--no-images` to retain remote image links without downloading their files.
Pages, images, and redirect targets must be public HTTP(S) hosts with valid
TLS; `--insecure` skips certificate checks, `--allow-private-hosts` admits
intranet and loopback addresses.

```bash
python3 scripts/source_to_md/web_to_md.py https://example.com/article
python3 scripts/source_to_md/web_to_md.py -f urls.txt
python3 scripts/source_to_md/web_to_md.py https://example.com -o evidence.md --no-images
python3 scripts/source_to_md/web_to_md.py https://example.com --emit-result /tmp/result.json
```

With `curl_cffi` installed (in `requirements.txt`) it impersonates a modern
Chrome TLS fingerprint — fetching WeChat Official Accounts
(`mp.weixin.qq.com`) and other sites that block Python's default fingerprint,
no extra flags — and falls back to plain `requests` without it.
`--emit-result` gives wrapper scripts the actual saved path when the filename
is title-derived.

## Image Orientation Review

Run this when the user requests orientation correction, converted text asks
the reader to rotate the device, or a downloaded asset is visibly sideways.
EXIF and dimensions may trigger review but cannot determine the semantic
direction of pixels already stored sideways. Generate a labeled static contact
sheet (first frame after EXIF normalization; sources unmodified):

```bash
python3 ${SKILL_DIR}/scripts/rotate_images.py sheet <images_directory>
```

The default output is
`<images_directory>/../analysis/<directory>_orientation_contact_sheet.jpg`.
Inspect it with the current multimodal agent, identify only visually confirmed
rotations, and write a temporary JSON list. `rotation` is clockwise degrees and
must be `90`, `180`, or `270`:

```json
[
  {"path": "/absolute/path/to/sideways.jpg", "rotation": 270}
]
```

Apply the confirmed fixes and regenerate image facts:

```bash
python3 ${SKILL_DIR}/scripts/rotate_images.py fix /tmp/orientation_fixes.json
python3 ${SKILL_DIR}/scripts/analyze_images.py <images_directory>
```

GIF files are excluded: `sheet` does not list them, and `fix` rejects a batch
that references one so all GIF files remain unchanged.

Do not infer a rotation from prose, EXIF, or aspect ratio alone, and do not
launch the HTML `gen` command in source intake. `auto` remains an in-place EXIF
normalizer. `gen` is a compatibility UI that runs the same normalization before
writing HTML; neither belongs to source intake.

## Detail Files

- [`conversion-backend-details.md`](conversion-backend-details.md) — Office
  literal-text escaping, PDF mask/table/header-footer extraction, DOCX/EPUB/
  HTML/notebook and Pandoc-fallback normalization, and PowerPoint chart/shape
  transcription. Open with `muse.read` when a backend edge case matters.
- [`conversion-pptx-svg-import.md`](conversion-pptx-svg-import.md) — PPTX-to-SVG
  import internals: picture/hyperlink transport, recovery report and
  diagnostics, transition/animation/formula reverse import, and native
  table/chart claims. Open with `muse.read` when changing or debugging the
  importer or its round-trip contracts.
- [`conversion-smoke-checks.md`](conversion-smoke-checks.md) — the healthy-deck
  and tolerant/strict color-structure smoke checks. Open with `muse.read` and
  run them after changing `pptx_to_svg/` or its CLI.
