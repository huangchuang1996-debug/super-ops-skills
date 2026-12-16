> See [`image-base.md`](./image-base.md) for the common framework. For the web sourcing path, see [`image-searcher.md`](./image-searcher.md).

# Image_Generator Reference Manual

**AI image generation path**: turn each active `Acquire Via: ai` row into one prose prompt, generate into `project/images/`, derive `slice` elements from illustration/illustrated-icon/lettering sheets.

**Trigger**: the Default resource list contains `Acquire Via: ai` or `slice`, or Quick has resolved a required AI/sliced image in active context.

## 1. Core Principle — Maximize AI Image Capability in Service of the Deck

Pick `page_role`/`text_policy` to make the page work; the rest inside the bitmap is the AI's judgment — no mandated padding, type-locked text policy, or scenario whitelist.

- `page_role: local` — composed by SVG within the page (boxed, unboxed, repeated chrome, or dominant non-full-canvas visual); SVG owns geometry/carrier combination.
- `page_role: hero_page` — the page's main voice (cover, divider, mood transition, single-number hero, closing quote); SVG above may be minimal or empty.
- `text_policy: none` — no text inside the image. `embedded` — stable text as artwork (decorative lettering, wordmarks, hand-lettered words, figure-internal labels).

**Hard rules**: one `deck_rendering` + same core color anchors for every image; HEX/color names are guidance, never visible text; long copy/data/bullets/quotes stay in SVG; in-image text only for words that will never need editing; one coherent prose paragraph, not tag soup.

## 2. Style and Composition Inputs

- **Rendering** (once/deck): style family (vector/sketch-notes/3d-isometric/corporate-photo/…) — how it's drawn.
- **Deck colors**: background/primary/accent/secondary-accent/text anchors from `spec_lock.md colors` (Default, post-Stage 2) or active context (Quick, pre-acquisition). Background/secondary dominate, primary carries forms, accents scarce; justified lighting/material/tint transitions allowed, never an unrelated palette.
- **Type** (per image, optional): local-infographic skeleton recall (infographic/flowchart/framework/matrix/cycle/funnel/pyramid/comparison/timeline/map/scene); omit if no fit, single-subject/portrait, `hero_page`.

**Hard rule — on-demand loading**: read [`image-renderings/_index.md`](./image-renderings/_index.md) and [`image-type-templates/_index.md`](./image-type-templates/_index.md) once at role entry; then only the selected rendering file, exact custom references, and type files actually used. Never glob a subdirectory.

## 3. Workflow

1. Load the indices above.
2. Resolve deck rendering + colors, then read the single resolved rendering file (80–120-word style paragraph plus two fewshots).
3. Per image, resolve type (below) and assemble one paragraph: rendering paragraph + deck color behavior + type/composition prose + `Reference` intent as concrete visual nouns + container note + §5 hard rules.
4. Write the manifest (§6) and execute the selected path (§7) — Default's confirmed path, Quick's explicit path or `auto`, without asking.

**Rendering/color resolution**: Default — `spec_lock.md colors` already carries `image_rendering` and role HEX; identity anchors, not a second user choice. Quick — agent resolves one set in context, writes it to `image_prompts.json`. `custom` — read every `image_rendering_references` file if present: one basis under `image_rendering_behavior`, or synthesize several by their stated line/texture/depth/material/mood contributions; no references → behavior alone; never infer adjacent references. Missing `image_rendering` in an existing lock ([`failure-recovery.md`](../workflows/governance/failure-recovery.md) §2) — infer from `design_spec.md d. Style` + intended image jobs against the complete catalog, keep color rows as anchors, sanity-check `icons.library`, choose strongest fit without presenting a choice, print "spec_lock.md has no `image_rendering`—inferring `<X>` from design_spec; image colors still use the locked deck roles."; stop for lock repair if inference lands on `custom` or value is empty/invalid. Absent lock outside Quick stops at Generate Step 5.

**Per-image** (explicit values bind; Quick resolves omissions): never copy `Image pattern` into prompt — carry `Reference`/§IX/context composition contract (subject/quiet zones, boundary/direction, overlap/seam, share) without inventing layout. `page_role` default `local` (`hero_page` Strategist-explicit in Default). `text_policy` from `Purpose`/`Reference`/intent. Type: sheet omits (§4.3); local infographic one of 11 only on real match else §4.1 E; single-subject/portrait A/B; `hero_page` A–E. Read type file only when selected.

## 4. Prompt Assembly Template

One paragraph, in order: [rendering style paragraph, 80–120 words] + [deck color behavior — anchors/tonal treatment] + [composition from type file or §4.1] + [subject — `Reference` intent as concrete visual nouns] + [container note — "composed as a {W}x{H}px image for {page_role} use", carrying any owned composition contract; reserve an SVG-overlay region for `hero_page`, or for `local` only when §VIII/§IX explicitly plans native labels/hotspots/lenses/overlays there — otherwise opaque local reserves no interior space, transparent slice is isolated] + [§5 hard rules].

Budget 150–300 words (embedded-text longer, pure backgrounds shorter). Tag soup (`"modern, flat design, gradient, vibrant, professional, clean, 4K"`) is forbidden — model-average output; write one coherent visual scene.

### 4.1 No-type composition primitives

A/B: hero or local single-subject region. C/D: hero-page. E: any custom composition, including a structural infographic no type matches. Fewshots A–D: [`image-generator-examples.md`](./image-generator-examples.md).

- **A — single dominant subject**: one focal subject placed with intent, scaled to command the container, context subordinate, deliberate open side only if page needs it. Product reveal, concept introduction, chapter-opener, brand statement, local object.
- **B — single human subject**: one person, frontal/three-quarter, head and upper body, face focal, eyes near upper-third line, neutral/softly blurred background, comfortable headroom. Founder/speaker/testimonial/executive/bio; figure treatment follows rendering (§5.2).
- **C — typographic hero**: one large text element (word/phrase/headline/number/lockup) as art, dominant weight, supporting visual subordinate. `embedded`; exact/editable copy goes to SVG (use D).
- **D — atmospheric backdrop** (`hero_page` only): gradients/patterns/restrained color blocks, no dominant subject, activity arranged so planned SVG overlay region stays calm (a `local` image reserves only a named focal/quiet area). Covers, dividers, breathing pages.
- **E — custom**: write composition directly, 2–5 concrete sentences (subject count, layout structure, breathing/overlay only if needed); a primitive name alone is not a description. E.g. *three equal vertical bands, one symbolic object each on a shared low horizon, 2px hairline separators, one composed page.*

### 4.2 Prompt depth — expand for subject-domain accuracy

Scientific/academic/engineering/medical/legal/regulated figures: expand without ceiling (500–1000+ words normal); §4 budget never caps. No pre-emptive shortening. Name conventions — chemistry (IUPAC colors, bonds, lattice, Å/ps, subplot circles), biology (compartments, scale bars, staining), physics (axes, curve shapes, units, peak labels), engineering (notation, dimension callouts, section cuts). Read `sources/` if uncertain.

### 4.3 Illustration sheets — one generation, many composable elements

Full contract: [`image-generator-sheets.md`](./image-generator-sheets.md). Sheet prompt: one `page_role: local` item, `image_size` from final placement, spot sheets `text_policy: none`, lettering `embedded`; name each element and its job (icon: cue that must survive at placement size). A sheet generates compatible transparent **illustration**/**illustrated-icon**/**decorative lettering** elements sharing rendering, color treatment, finish; SVG composes after slicing. Lettering is stable Layer 1 artwork, never page copy as image. Batch compatible elements (icons normally; lettering by letterform character, not font name); split if separate generation improves style/geometry/detail/quality/precision. Single element may use keyed `1x1`. Opaque/full-canvas take §4.1; several opaque photos may share a sheet (`--grid`+`--inset`, no key/`--trim`/`--alpha`).

- **Sheet = generation source, not slide asset**: never referenced from SVG; out of `spec_lock.md images` (Default), generation-only in Quick context/manifest; only sliced element rows are placed. Sheet item carries `slice_grid`/`slice_names` (complete required output set); element rows are `Acquire Via: slice`, filename matching `--names`, normally `crop=no-crop`.
- **Separable treatment before keying**: if the slice excludes a supporting surface, its complete visible geometry must stand alone against the key. Engraved/etched/debossed/inlaid/bas-relief only when the carrier belongs in the slice.
- **Grid**: derive `aspect_ratio`/`--grid` from target shape, not a universal square. Invisible logical R×C grid, stated cell shape; element centered in ~65% of cell, ≥10% key-only margin every side (tips/steam/particles/effects included). Never draw cells/panels/dividers/borders/frames; never shrink subjects into square stickers. `cell_ratio = sheet_ratio × rows / cols`.
- **Key**: one flat pure `#00FF00`/`#0000FF`/`#FF0000` whose hue is absent from every element/effect (near hues count; all three present → split sheets, never recolor/key on another color). Exact HEX stated first, key rule repeated last; deck colors only inside elements; every non-element pixel is key — no white card/panel/paper/mat/frame.
- **Lettering sheet**: one named stable string per cell, quoted literally, only text; glyph-bound artistry, no topic motifs/icons/particles unless approved lockup. Lone mark: narrow band (~4:1), not wide sheet; inspect every slice for a faded ghost copy.
- **Delivery floor**: enlarge cell/change grid/larger or separate sheet rather than weaken an approved treatment to fit a crop. Each cell ≥1.5–2× display size (`1K` small, `2K` medium, `4K` large).
- **Slicing**: `slice_images.py <sheet> --grid RxC --names … --trim --alpha --bg KEY --strict-alpha`; names count = `rows*cols`; strict-alpha writes nothing on incomplete cut. Fused cells/scene backgrounds/crossing flourishes = unusable; re-roll only after strict keying failure or user/preview evidence, never taste.
- **Placement**: decorative accessory, not boxed picture — unboxed margin, off-canvas, behind/beside text, slight rotation, varied size/angle, combined elements; stable chrome may repeat exactly. No quota.

### 4.4 Registered reconstruction groups and shared plates

Full procedure/prompt core/commands: [`image-generator-sheets.md`](./image-generator-sheets.md). Use when an element must cross native titles/panels/frames/shapes with the original scene behind it. Minimum: clean base (full canvas, removables removed, hidden background reconstructed) + subject/foreground layer (full canvas, RGBA); extra layers only for overlap/independent editing. Non-overlapping objects may share a plate, each still becoming an independent picture; overlapping/differently ordered objects take separate layers.

**Preserve registration**: derive each full-canvas member independently from the same canonical source (dimensions/pose/scale/position/lighting/style); never trim/crop registered outputs; record source/group in owning rows; save in `<project>/images/`, `no-crop`; inspect members + recomposition. Prefer RGBA, else exact flat key (§4.3; `#FF00FF` if every pure hue appears) + `1x1` `--alpha` slice, no `--trim`. Image to PPTX: its §3 per-region decision. Elsewhere Path A edit/Path B host tool is the declared derivation exception for planned group rows (members in resource authority + sidecar).

## 5. Global Hard Rules

Append to every prompt.

### 5.1 HEX is rendering guidance, not text

Append: *Color values (HEX codes like #1E3A5F) and color names are rendering guidance only — do NOT display HEX codes, color names, or palette labels as visible text anywhere in the image.*

### 5.2 Human depiction follows the selected rendering

Match facial detail/anatomy/texture/realism to rendering + Reference. **Likeness**: never request an identifiable real-person/celebrity likeness unless Reference names a user-authorized subject; generic/fictional people are free.

### 5.3 Text policy — two-layer ownership

**Layer 1 (image-owned, baked in)**: figure-internal annotations (axis/panel labels, A/B/C markers, units, scale bars), schematic module/node/signal-path labels, stable artistic lettering that *is* the visual. **Layer 2 (SVG-owned `<text>`)**: authoritative titles, navigation, footer, bullets, conclusion callouts, readable copy/captions.

`text_policy` controls only Layer 1, per image. Start `embedded` for figure panels, math/signal figures, schematics (`Self-Attention`, `FFN`, node ids), stable-axis data figures, typographic heroes — then editability filter. Defaulting all `ai` to `none` ("SVG can overlay") is the failure mode. Cues: `none` → *"NO text of any kind anywhere in the image — no letters, numbers, signs, watermarks, labels, or written symbols."* `embedded` → describe exact characters, rendering, and treatment in-scene.

**Decide by editability, not model capability**: Layer 1 text can't be edited/corrected/searched/restyled/reflowed. Stable artwork text may be Layer 1; exact/searchable/editable/rewordable text is Layer 2 whatever `text_policy` says. Bake title-like wording only if the approved plan treats those characters as stable artwork; editable headline → Primitive D + overlay.

**Never pre-judge by script or length**: don't push to SVG, shorten, or downgrade `embedded` assuming a script/long string "won't render" — multi-word/two-line lockups qualify like one word. Name exact characters literally; don't re-read the image to verify. Exception: non-Latin `embedded` (CJK/Arabic/Indic/Thai/…) allows one look, only to check exact character match; mismatch regenerates that item without reopening selection/taste; after three misses on the same character, keep it as native text, record fallback in notes, never explain on the page.

Controlled artistic authorship and font/deck-family echo: [`image-generator-text.md`](./image-generator-text.md).

### 5.4 No brand names or trademarks in the subject

The image must not depict identifiable logos, trademarks, or product likenesses unless the Reference explicitly names a real brand asset the user owns.

## 6. Manifest Schema

Write `project/images/image_prompts.json`: top-level `project`, `generated_at` (ISO-8601), `deck_rendering`, `color_scheme`, `items[]`. Example: [`image-generator-examples.md`](./image-generator-examples.md). Legacy spellings: [`image.md`](../scripts/docs/image.md).

Required/item: `filename` (resource authority), `page_role`, `text_policy`, `aspect_ratio` (any positive `W:H` from placement, never backend-narrowed; backend nearest size, Executor crop-fits, sheets slice actual), `prompt`, `status` (`Pending`; CLI: `Generated`/`Failed`/`Needs-Manual`). `deck_rendering`/`color_scheme` required, shared by all items.

Optional: `type` (11 types, only genuine local-infographic fit; omit for §4.1 E, `hero_page`, sheets, single-subject/portrait), `image_size` (`512px`/`1K`/`2K`/`4K` tier, long edge ~1024/2048/4096px — smallest tier covering 1.5–2× display long edge; full-bleed 1280px hero → `2K`), `model` (per-item override), `alt_text`. Sheets require `slice_grid` + `slice_names` (`RxC`, comma-separated basenames, `rows*cols` unique across manifest; re-cutting rewrites parent's names/grid, never a duplicate item).

## 7. Generation Execution

Full behavior/recovery: [`image-generator-execution.md`](./image-generator-execution.md). Prerequisite: §3 complete, `images/image_prompts.json` validates. The manifest is the shared contract; it never implies `image_gen.py --manifest` runs (Path A only). Planning never inspects configuration/probes a provider. Every mode outputs `project/images/<filename>`.

- **Path A** (`api`, or `auto`+`IMAGE_BACKEND`): `python3 scripts/image_gen.py --manifest project/images/image_prompts.json --output project/images` — validates each `Generated` file before skipping, bounded concurrency, atomic status, safe to interrupt; `--render-md` refreshes sidecar. Backend/`.env`: [`image.md`](../scripts/docs/image.md). Single-image form for re-rolls.
- **Path B** (`host-native`, or `auto` with host tool): agent invokes host capability with `items[].prompt`; never `--manifest`, but run `image_gen.py --render-md …` for the sidecar. Batch ~3–4 if host parallel, else serial; mark `Generated` as each file lands.
- **Offline Manual** (Default confirmed/Quick explicit `manual`): user generates/places files. Verify manifest, set `Needs-Manual` ([`image-base.md`](./image-base.md) §3), one handoff (filenames, prompts, targets, continuation). Default placeholders block Step 7 export until validated; Quick blocks export until required rows `Generated` (original context only).

**Path selection**: Default path from `AI Image Acquisition Path` in `design_spec.md §I` (never reopen `result.json`); `host-native` skips A even if `IMAGE_BACKEND` set. Default `auto`: A when configured (two consecutive failures → B), then B if host tool exists; never Manual by itself. Default missing row → Step 4 recovery. Quick explicit path wins; otherwise `auto` A → B without asking.

**No reopened selection**: confirmed path failing after one retry never switches provider — Default: exhausted-automation decision; Quick: no-AI replan (detail). Backfill actual `Dimensions`; never upscale to fake size (~1.3× display = non-blocking warning); extra pixels don't justify a derivative (`svg_to_pptx.py --image-sizing`). No file = no claimed image; `Needs-Manual` only confirmed/explicit manual. Watermarks (e.g. Gemini web): `scripts/gemini_watermark_remover.py`.

## 8. Common Issues & Variant Workflow

Blank-`Reference` inference by `Purpose` (stop and repair when `Purpose` is blank too) and the symptom→adjustment table for unsatisfactory images: [`image-generator-examples.md`](./image-generator-examples.md). Adjust the one dimension responsible, never rewrite the whole prompt.

**Variant workflow**: set the item's `status` back to `Pending`, update its `prompt` in place, rerun the same resolved path (Path A reprocesses only that item; Path B regenerates it; Manual re-renders the sidecar). For several stylistic tries append items with distinct filenames (`cover_bg_v2.jpg`).

## 9. Forbidden

- Prompts for `web` rows — those go through [`image-searcher.md`](./image-searcher.md)
- Brand names or HEX codes inside the subject description
- Mixing renderings or an unrelated image-only palette within one deck — `hero_page` is no exception
- Tag-soup prompts
- Globbing `image-renderings/*.md` or any subdirectory
- Placing an image without updating `image_prompts.json` `status` and the resource authority
- Embedding body copy, data points, bullet lists, or long quotes in an image

## Detail Files

- [`image-generator-sheets.md`](./image-generator-sheets.md) — full §4.3 sheet contract + §4.4 reconstruction. Open with `muse.read` for sheet/`slice` rows or reconstruction groups.
- [`image-generator-execution.md`](./image-generator-execution.md) — full §7 execution/recovery (manual handoff, exhausted-automation, Quick replan). Open when a path fails.
- [`image-generator-text.md`](./image-generator-text.md) — §5.3 authorship + font echo. Open for expressive `embedded` lettering.
- [`image-generator-examples.md`](./image-generator-examples.md) — §4.1 fewshots, §6 manifest example, §8 inference/repair tables. Open for first prompt/manifest or a failed image.
