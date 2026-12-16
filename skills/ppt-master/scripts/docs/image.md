# Image Tools

> **Design boundary**: keep provider credentials explicit, keep in-pipeline
> acquisition manifest-driven, and treat external image references as authoring
> inputs while delivery writes self-contained SVG previews and native PPTX
> media.

Image tools cover prompt-based AI generation, web image search, image
inspection, and Gemini watermark removal. Native formula authoring belongs to
the SVG pipeline, not the image pipeline.

## Configuration (shared)

`image_gen.py` and `image_search.py` resolve configuration the same way:
current process environment first, then the first `.env` found in the current
working directory, the skill directory (e.g. `~/.agents/skills/ppt-master/.env`),
the clone repo root, then `~/.ppt-master/.env`. Process environment wins over
`.env`.

For generation the active backend must always be selected explicitly via
`IMAGE_BACKEND`, even when several providers share one `.env`. Use
provider-specific keys only (e.g. `GEMINI_API_KEY`, `OPENAI_API_KEY`, plus
`{PROVIDER}_BASE_URL` / `_MODEL`); `IMAGE_API_KEY`, `IMAGE_MODEL`, and
`IMAGE_BASE_URL` are intentionally unsupported. See `.env.example` in clone
mode or `${SKILL_DIR}/.env.example` in skill-install mode for the full list per
backend. Provider specifics (OpenAI, MiniMax, Volcengine, Gemini ratio sets,
animated GIF) are in [image-backends.md](image-backends.md).

## `image_gen.py`

Unified image generation entry point, and the **Path A** API/proxy executor for
generated images. Default Generate checks `design_spec.md §I / AI Image
Acquisition Path` before manifest mode: only `api` / `auto` permits Path A; a
missing or unknown value fails closed and returns to Step 4 recovery. Quick
Generate has no Design Spec: use the explicit active-context path when
supplied, otherwise `auto` selects the A → B chain defined in
[`image-generator.md`](../../references/image-generator.md) §7 without asking;
exhausted automation triggers Quick's no-AI replan rather than Offline Manual.
In either profile, `host-native` uses the host image tool directly and an
explicit `manual` choice uses the read-only Markdown sidecar.

```bash
python3 scripts/image_gen.py "A modern futuristic workspace"
python3 scripts/image_gen.py "Abstract tech background" --aspect_ratio 16:9 --image_size 4K
python3 scripts/image_gen.py "Concept car" -o projects/demo/images
python3 scripts/image_gen.py --list-backends
python3 scripts/image_gen.py "A cat" --backend openai
```

Backends are grouped into Core / Extended / Experimental tiers; run
`--list-backends` for the current list. Default to Core for routine PPT work,
Extended only for a specific model style, Experimental as opt-in.

`--aspect_ratio` and manifest `aspect_ratio` accept any positive `W:H`,
decimals included (`1.85:1`); only a malformed value fails before any request.
A ratio never fails a request: each backend outputs the nearest size its model
allows and prints `Ratio: requested … -> output …` when the output differs by
more than 1%; the manifest keeps the requested ratio and downstream placement
crops to it. Which backends fit free sizes vs send a nearest listed ratio, and
each Gemini model's ratio set, are in
[image-backends.md](image-backends.md#ratio-and-size-fitting-by-backend-family).

Animated GIF output is OpenAI-only (`--gif-frames 2–16` on `gpt-image-2.6-*` or
later 2.x, single-image only); sizing and billing detail is in
[image-backends.md](image-backends.md#animated-gif-output-openai-only).

### Manifest runner and legacy spellings

Each item is written once in its filename's format, whatever the backend
returns (a `.jpg` item as JPEG quality 90, a `.png` item as PNG). The runner
validates the file behind every `Generated` row before skipping it, iterates
retryable rows with bounded adaptive concurrency, and writes each status
atomically; a missing or corrupt file returns to `Failed`, and persistent rate
limits end the run as retryable `Failed`. Options: `--concurrency` (default
`IMAGE_CONCURRENCY` or 3; halves on rate limit, min 1 — in manifest mode a
backend returns a rate limit at once instead of retrying it, so the runner's
halving and Retry-After pause act on the first 429; other transient errors keep
the backend's own retries), `--image_size`, `--output`/`-o`, `--backend`/`-b`,
`--model`/`-m`, `--list-backends`. Interrupting is safe (completed items stay
`Generated`); the Markdown sidecar re-renders on completion, or run
`--render-md` after an interruption. The single-image form
`image_gen.py "prompt" --filename …` remains for ad-hoc re-rolls.

**Compatibility**: legacy `type` values read as `background` → `hero_page` + no
type, `hero` → `hero_page` + Primitive A, `portrait` → `local` + Primitive B,
`typography` → `hero_page` + `embedded` + Primitive C; a missing `page_role` is
`local`, a missing `text_policy` is `none` (one aggregate warning per
manifest); an existing manifest lacking `deck_rendering` or an item lacking
`type` replays its assembled `prompt` verbatim without reconstruction; a legacy
`deck_style_anchor` or `deck_palette` never overrides `deck_rendering` /
`color_scheme`; legacy `page_role: full_page` reads as `hero_page`.

## Legacy standalone `latex_render.py`

This retained standalone utility renders a user-authored
`images/formula_manifest.json` to PNG. Neither Default nor Quick Generate calls
it, and new projects do not create formula manifests or formula images. The
supported generated-deck path authors a native formula marker in SVG and lets
`svg_to_pptx.py` compile its LaTeX payload to editable PowerPoint OMML.

```bash
python3 scripts/latex_render.py <project_path>
python3 scripts/latex_render.py <project_path> --dry-run
```

Use it only for an explicitly requested external raster workflow. It is not a
compatibility fallback for Keynote, WPS, LibreOffice, or another client.

## `slice_images.py`

Slice a contact sheet with `--grid RxC`, optionally naming outputs with
`--names` or `--prefix` and choosing their directory with `--output`. All
outputs are checked before any slice is written: an output resolving to the
source sheet or sharing its file identity (including a hard link) is rejected,
as are output symlinks including dangling links; existing ordinary slices are
overwritten, so rerunning the same names refreshes manifest files. 16-bit
grayscale is reduced by high byte before RGB/RGBA conversion (encoded depth,
never observed brightness; PNG transparent samples matched at full depth). A
sheet already carrying transparency (any alpha below 20) is cut on its own
alpha: `--trim`/`--alpha` use it, `--bg` is ignored, `--strict-alpha` checks
only content reaching a cell edge. Full rules and flat-key cutout behaviour:
[image-processing-details.md](image-processing-details.md).

## `image_treat.py`

Create a non-destructive PNG derivative from one bitmap already prepared under
`<project_path>/images/`. Use this only when a slide needs a baked bitmap
effect; crop, mask, rotation, mirror, opacity, shadow, scrim, outline, and
overlap remain native SVG/PPT treatments. This tool does not perform semantic
background removal: use `slice_images.py --alpha --bg <key> --strict-alpha` for
flat-color keys, an already prepared RGBA asset or the active host image
editor for a standalone cutout, and
[`image-generator.md`](../../references/image-generator.md) §4.4 only for
registered subject/base layers. Flat-key cutout behaviour (soft-alpha
recovery, spill, strict-alpha haze, non-flat grounds) is in
[image-processing-details.md](image-processing-details.md#flat-key-cutout-behaviour-slice_imagespy---alpha).

```bash
python3 scripts/image_treat.py projects/demo hero.jpg \
  --output hero_soft.png --brightness 0.9 --contrast 1.1 --blur 12
python3 scripts/image_treat.py projects/demo hero.jpg \
  --output hero_duotone.png --duotone "#14213D" "#FCA311"
python3 scripts/image_treat.py projects/demo title_art.png \
  --output title_art_fit.png --fit 920x228
```

Supported operations are brightness, contrast, desaturation/grayscale,
duotone, Gaussian blur, and `--fit WxH` (downscale to fit inside a pixel box,
aspect ratio and alpha preserved; never upscales). They compose in a fixed
order: brightness → contrast → tone treatment → blur → fit. For a cropped
(cover) placement, pass the size the uncropped image takes when it covers the
slot: a 1776x592 source cropped into a 920x228 slot takes `--fit 920x307`;
`--fit 920x228` would leave 684x228 and force an upscale. Desaturation,
grayscale, and duotone are mutually exclusive. At least one option must produce
a real change; animated sources are rejected rather than reduced to one frame,
while a camera multi-picture JPEG (MPO) contributes its primary frame. Before
treatments, 16-bit grayscale uses the same depth normalization as
`slice_images.py`, including for a `--fit`-only derivative.

Both input and output are bare filenames directly under `images/`; output must
be a new `.png` file, or a new `.jpg` file when the source is opaque (a
photograph downscaled with `--fit` keeps its weight in check that way; a
source with transparency is refused for `.jpg`). The tool keeps the
EXIF-corrected display dimensions, leaves any alpha mask unchanged, and never
overwrites the source or an existing derivative. If `images/image_sources.json`
contains the source filename, the new record inherits that legal provenance
and records `derived_from` plus the ordered `treatments`. Run
`analyze_images.py` after all planned derivatives are ready so the inventory
reflects the files that SVG authoring will consume.

## `image_ocr.py` and `image_layers.py` (Image to PPTX)

OCR and layer helpers for the
[Image to PPTX](../../workflows/profiles/image-to-pptx.md) profile; full
commands, block fields, merge/text-layer rules, and layer checks are in
[image-processing-details.md](image-processing-details.md). Essentials:
`rapidocr`/`onnxruntime` are optional (~170 MB with OpenCV, not in
`requirements.txt`); `scan` prints the install command and exits `2` when
missing. `scan` writes `analysis/ocr/<page-stem>.json` in canvas pixels and
rewrites it, so run it before review and never after; correct misreads in
`lines[].text`, mark image-owned text `skip: true`, keep the line count.
`merge-base` keeps source pixels byte-identical outside unskipped line boxes,
exits `3` on residue (file still written), `0` with the check skipped when OCR
is absent. `text-layer` writes the base-image SVG plus one text group per
unskipped block; weight, emphasis, and non-left alignment are added by hand.
`image_layers.py` (Pillow + numpy) provides `check` (registration, exit
`0`/`3`, `1` for mask/no-pixel errors, `--occlusion-mask` for completed hidden
parts), `diff-matte` (page-minus-base RGBA, registered by construction, loses
background-coloured parts), and `mono-matte` (single-colour graphic from a
flat-key plate, key cannot bleed into edges).

## `analyze_images.py`

Analyze objective image-file facts in a project directory before writing the
design spec or authoring SVG.

```bash
python3 scripts/analyze_images.py <project_path>/images
```

The tool does not resolve a canvas or recommend a left/right, top/bottom, or
other slide layout. Its atomic CSV records EXIF-corrected native dimensions
and `AspectRatio`, the objective aspect-ratio category, optional source
`SourceDisplayRatio`, format, actual transparent-pixel presence, usage count,
and bitmap/vector capability facts. The usage count (`Uses` in the table) is
how many source occurrences the import manifest recorded for the asset; it is
not a count of SVG references and does not find unused assets. An empty folder
rewrites a header-only report; unreadable supported files still refresh the
report and produce a non-zero exit.

Use this as the default factual inventory; it does not perform semantic image
understanding or choose composition. Generate planning follows the Strategist's
context-first boundary: source context, captions / alt text / titles,
filenames, user notes, and existing resource records come first. Only an
already-selected provided/web asset whose focal-safe crop, overlay contrast, or
quiet region remains materially ambiguous may be inspected for that placement;
this never reopens selection or provenance, never bulk-opens the image folder,
and never restores routine readback of AI-generated images.

## `image_search.py`

Zero-config web image search across openly-licensed providers. Sister tool to
`image_gen.py` — used when the resource list row has `Acquire Via: web`. For
multiple web rows, `--batch images/image_queries.json` searches them
concurrently (modest default, `--concurrency N` / `IMAGE_SEARCH_CONCURRENCY`
to tune) instead of one call per row — the web sister of
`image_gen.py --manifest`. Schema and status semantics:
[`image-searcher.md`](../../references/image-searcher.md) §5; parameter table,
batch runner, ranking, provenance format, and failure handling are in
[image-search-details.md](image-search-details.md).

```bash
python3 scripts/image_search.py "offshore wind farm" \
  --filename cover_bg.jpg --slide 01_cover \
  --orientation landscape -o projects/demo/images
```

Providers (Pexels / Pixabay are tried first when keyed; Openverse and Wikimedia
are zero-config fallbacks):

| Provider | Config | Strength |
|---|---|---|
| `pexels` | recommended: `PEXELS_API_KEY` | modern stock photography, people, workplace, lifestyle |
| `pixabay` | recommended: `PIXABAY_API_KEY` | broad type coverage including photos and illustrations |
| `openverse` | zero-config | fallback aggregator: Wikimedia + Flickr + museums + rawpixel |
| `wikimedia` | zero-config | educational, scientific, geographic, historical |

Default search chain (when `--provider` is unset): configured Pexels,
configured Pixabay, Openverse, then Wikimedia. Missing keyed credentials are
silently skipped. Keyed providers broaden stock-photo coverage but are
optional; zero-config providers remain valid. It uses the shared `.env` lookup
above, so skill installs can keep `PEXELS_API_KEY` / `PIXABAY_API_KEY` in
`~/.ppt-master/.env`.

Query guidance: keep the Design Spec §VIII `Reference` as the full visual/crop
intent; write a separate concise provider query for this CLI. Start with the
shortest phrase that preserves identity, but retain exact multi-word names and
necessary disambiguators beyond four words. For exact entities with multiple
common names, add repeatable `--query-variant` values (batch:
`query_variants`) for materially different official translations, spellings,
aliases, or Chinese names. Results are aggregated and deduplicated before
ranking. Patterns: generic stock concept `boardroom meeting`; China-specific
landmark = precise official place/identity name plus necessary geography;
avoid negative prompt wording such as `not tourist snapshot`.

License filter:

- **Default**: search all providers with `cc0,pdm,pexels,pixabay,cc by,cc by-sa`
  allowed together. The chosen image may be `no-attribution` or
  `attribution-required`; Executor adds an inline credit only when needed.
- `--strict-no-attribution` restricts the search to `cc0,pdm,pexels,pixabay` —
  useful for full-bleed hero images or templates that cannot host a credit
  element.

Allowed licenses (default): CC0, Public Domain, Pexels License, Pixabay Content
License, CC BY, CC BY-SA. Auto-rejected: CC BY-NC, CC BY-ND, CC BY-NC-SA,
CC BY-NC-ND, all rights reserved, unknown.

```bash
# Pin Wikimedia
python3 scripts/image_search.py "Olympics opening ceremony" \
  --filename event.jpg --provider wikimedia \
  --orientation landscape -o projects/demo/images
# Strict mode — refuse CC BY / CC BY-SA
python3 scripts/image_search.py "abstract gradient" \
  --filename hero.jpg --strict-no-attribution \
  -o projects/demo/images
```

Suitability & manual replacement (a web top hit is metadata-relevant, not
guaranteed visually right; full flow in
[image-search-details.md](image-search-details.md#suitability-candidate-review-and-output)
and [`image-searcher.md`](../../references/image-searcher.md) §5):

- Best-only (default) downloads the best match plus a review copy at
  `images/.review/<stem>.jpg`; MPO originals are rewritten as their primary
  frame and originals above ~89.5 megapixels are reduced by the smallest power
  of two that fits, keeping format, EXIF, and ICC.
- For exact subjects use `--require-terms` / batch `required_terms` as an
  identity gate (e.g. `--require-terms Chongqing --require-terms
  "Jiefangbei|Liberation Monument"`); never broaden to generic terms to improve
  coverage.
- With image inspection available, `--save-candidates` saves one ranked page
  (8 by default) plus `review_sheet.jpg` and downloads no original; `--promote
  candidate_03.jpg` then downloads exactly the passing original. Exhaust a
  page via `--candidate-page 2` (saved pool request inherited, changed query
  refused) before changing identity wording. Without multimodal inspection,
  omit `--save-candidates`: best-only accepts only a strict metadata candidate
  (`selection_method: metadata-ranked`) or ends `Needs-Manual`.
- `--from-url <url> --filename <name>.jpg` is the manual path
  (`license_tier: manual`), working without vision. Best-only / `--promote`
  writes `image_sources.json` provenance, idempotent on `filename`, atomic;
  damaged existing provenance blocks replacement. `--max-candidates 0` dumps
  the whole pool, debugging only.

The full role-level reference (intent → query translation, on-slide attribution
contract) is in [`references/image-searcher.md`](../../references/image-searcher.md).

## `gemini_watermark_remover.py`

Remove Gemini watermark assets after manual download. Requires
`scripts/assets/bg_48.png` and `scripts/assets/bg_96.png`; best used after
downloading “full size” Gemini images. Dependencies: `pip install Pillow numpy`.

```bash
python3 scripts/gemini_watermark_remover.py <image_path>
python3 scripts/gemini_watermark_remover.py <image_path> -o output_path.png
python3 scripts/gemini_watermark_remover.py <image_path> -q
```

## Detail Files

- [`scripts/docs/image-backends.md`](image-backends.md) — provider-specific
  `image_gen.py` detail: free-size vs fixed-ratio backend families and Gemini
  model ratio sets, OpenAI `.env` and model/quality/transparency/fidelity
  rules (including shutdown dates and the Agnes example), MiniMax and
  Volcengine gateway configuration, and animated GIF sizing/billing. Open with
  `muse.read` when configuring a backend, diagnosing a provider rejection, or
  generating a GIF.
- [`scripts/docs/image-processing-details.md`](image-processing-details.md) —
  `slice_images.py` output/alpha rules, flat-key cutout behaviour, and the
  Image-to-PPTX `image_ocr.py` / `image_layers.py` commands, block fields,
  review contract, and exit codes. Open with `muse.read` when slicing,
  keying, or rebuilding a page from OCR and layers.
- [`scripts/docs/image-search-details.md`](image-search-details.md) —
  `image_search.py` parameter table, batch runner semantics, metadata ranking
  rules, the `image_sources.json` provenance format, candidate review/output,
  and failure handling /
  exit codes. Open with `muse.read` when running batch search, tuning ranking
  expectations, reading provenance, or handling a failed search row.
