---
description: Create Template entry workflow and shared contract for the Create Brand, Create Style, Create Layout, and Create Deck sub-workflows.
---

# Create Template Workflow

> **Fixed entry name**: template creation always enters **Create Template**, which selects exactly one child — [`create-brand.md`](./create-template/create-brand.md), [`create-style.md`](./create-template/create-style.md), [`create-layout.md`](./create-template/create-layout.md), or [`create-deck.md`](./create-template/create-deck.md) — and owns their shared execution contract. Create Layout/Create Deck invoke the [Template_Designer](../references/template-designer.md) role. Tool behavior (import workspace, template-mode checker, review deck, registrar) is documented in [`template-tools.md`](../scripts/docs/template-tools.md).

Create one reusable template workspace under the local library (default) or `projects/` from one or more reference channels or a direct brief, then dispatch to one child.

| Scope | `<template_workspace>` | `<design_spec_path>` | Registration |
|---|---|---|---|
| `library` (default) | `skills/ppt-master/templates/local/<kind_dir>/<template_id>/` | `templates/design_spec.md` | `register_template.py` writes `templates/local/<kind_dir>/<kind_dir>_index.json` |
| `project` | `<target_project>/` (initialized by `project_manager.py init`) | `templates/design_spec.<kind>.<id>.md` (kind/id equal frontmatter `kind` / `<kind>_id`) | None; the root stays an ordinary explicit workspace whose `templates/` may accumulate one Brand, Style, Layout, and Deck over separate runs — Layout owns the active roster when both coexist, Deck keeps identity and application context |

**Hard rule — one workspace routing contract**: scope changes the parent path, spec filename, and registration — never the spec schema or asset routes. Do not maintain a library-only flat package or project-only thin-bundle branch.

| Directory | Rule |
|---|---|
| `templates/` | Required in both scopes |
| `images/` | Optional; every bitmap; SVG href `../images/<name>` |
| `icons/imported/` | Optional; one canonical copy of each imported decoration vector |
| `exports/` | Conditional; review evidence, required for multi-Master templates, Git-ignored in the library, never consumed by application |

Never create an optional directory or placeholder solely to keep an empty path; leave pre-existing empty project scaffolding untouched and omit it from completion. Create Style contributes only its spec.

**Boundaries**: Create Template never fills content into a PPTX, adds Master/Layout structure to an existing PPTX/SVG, or outputs the final deck. The workspace root returns to [`generate-pptx`](./generate-pptx.md) Step 3 as an exact candidate (project-scoped for its own project: consumed in place). Page images becoming final editable slides use [`image-to-pptx.md`](./profiles/image-to-pptx.md).

## Child Workflow Dispatch

| Child | Select when | Library output | Exclusive responsibility |
|---|---|---|---|
| Create Brand | Reuse identity only: colors, typography, logo, voice, icon style | `templates/local/brands/<brand_id>/` | Identity-only spec; no SVG roster |
| Create Style | Reuse a communication method and visual direction without identity truth or prototypes | `templates/local/styles/<style_id>/` | Method, page-role vocabulary, evidence expression, visual defaults, image/icon direction, advisory review focus; no roster |
| Create Layout | Reuse a brand-neutral structural skeleton without a recurring application | `templates/local/layouts/<layout_id>/` | Canvas, page grammar, semantic text roles, Master/Layout/slot contract, SVG roster; no identity or application contract |
| Create Deck | Reuse a branded structural system or a recurring application | `templates/local/decks/<deck_id>/` | Descriptive application context, integrated identity/structure, SVG roster |

A complete source PPTX does not determine the kind — classify only stable reusable rules (organisation "layout and style" recurring = Deck; brand-neutral skeleton = Layout; method alone = Style; identity alone = Brand). Ask one discriminator only if genuinely ambiguous. Once selected, never reopen kind selection, execute two children for one workspace, or blend schemas. Shared kind and workspace model: [`templates/README.md`](../templates/README.md); application: [`apply-template-workspace`](./stages/apply-template-workspace.md).

## Process Overview

```
Reference Bundle Intake & Analysis → Fact-Based Brief Proposal → User Confirmation Gate → Preflight + Invoke Selected Child → Validate Child Output → [Prototype Review Round: Layout/Deck] → [Review PPTX: optional for one Master, required for multi-Master] → [Register Library Index] → Output
```

**No final template directory, template SVG, or Design Spec may be written until `[TEMPLATE_BRIEF_CONFIRMED]` is emitted in Step 3.** Reference-analysis intermediates (import workspaces under `/tmp/`) are not subject to this gate.

## Step 1: Reference Bundle Intake & Analysis

Open [`create-template-intake-detail.md`](../create-template-intake-detail.md) for the full type/strategy tables, per-type read rules, and norm extraction. In brief:

- Run every applicable branch for the bundle (one source, several files, mixed types, direct text, or nothing); produce analysis only. Create Brand/Create Style follow their child analysis rules and never run page-topology analysis merely because the reference is a PPTX/PDF.
- Types: **A** `.pptx` via `pptx_template_import.py` (`standard`/`fidelity`/`mirror`); **B** SVG assets via throwaway IR bundle (`standard`/`fidelity`; existing template only via exact root `apply_template.py`); **C** images/visuals multimodal, **D** text/document/website/assets via `source_to_md.py` where needed, **E** nothing (collect Required in Steps 2–3) — C/D/E `standard` only by themselves.
- `standard` may combine every confirmed channel — never force one source type. The AI derives the internal strategy from natural-language intent plus evidence and never asks the user to choose these labels. Keep facts, explicit user decisions, and AI suggestions distinct; surface contradictions in Step 2. Supplemental inputs may explain a confirmed `mirror` source but cannot alter its graph or visuals.
- `standard`/`fidelity` author a compact/broader source-aligned roster (one Slide prototype per retained Layout); `mirror` (A only) publishes the importer output through the tool path. Layout mirror requires brand/application-neutral evidence. Future decks need not keep source page count/order.
- Extract observable operating rules — not generic design advice — into `design_spec.md` (mandatory when reference content exists; Brand identity subset, Style method only, Layout/Deck full norm table in the detail file).

## Step 2: Fact-Based Brief Proposal

Open [`create-template-brief-and-gate-detail.md`](../create-template-brief-and-gate-detail.md) for the field/item tables and frontmatter persistence. Compose one concise natural-language proposal, in the user's language, describing the intended result with every material value labelled. Present one recommended creation plan — never a menu of modes, fidelity levels, or checklists; map a request such as "restore it as-is", "extract a reusable master and layouts", or "keep the style but redesign it" (in any language) directly into the plan. Ask a follow-up only when a missing decision would materially change the artifact. Technical IDs appear only in a compact audit note.

| Label | Meaning |
|---|---|
| `[fact]` | External authority or machine-observable metadata — a user-written brief file is not a fact |
| `[suggested]` | AI-inferred |
| `[decision]` | Explicit user-authored, in chat, pasted text, or a brief file |
| `[derived]` | Internal execution value recorded for provenance, never a user choice |

The proposal shows per kind (field/item tables in the detail file): scope and target project, dispatched child, Style method/direction or Layout/Deck category/theme/canvas (exact pixels and `viewBox`)/creation and native-structure plans, Deck application context (descriptive, not policy), asset bundling with exclusions, template ID, display name, scenarios, summary, norms, source, and 3–5 keywords (not Brand).

**Persist the portable brief into `<design_spec_path>`** in Step 4 as YAML frontmatter with the child ID key (`brand_id` / `style_id` / `layout_id` / `deck_id`) and only child-owned fields. Never persist a generic `template_id`, `output_scope`, or `target_project`. In library scope `register_template.py` reads this frontmatter in Step 7.

## Step 3: User Confirmation Gate

**MANDATORY interactive gate — blocks Steps 4 onward.** Echo the finalized brief in one message, then emit `[TEMPLATE_BRIEF_CONFIRMED]` on its own line. Silently inferring values from files, direct text, an opened IDE file, or prior conversation is a route violation: even a complete PPTX, website, or written brief only informs the brief. When the user has explicitly delegated this confirmation, decide the open items yourself, record each decision with its reason in the brief and the completion summary, and emit the marker — never fabricate a reply ([`confirm-surface.md`](../references/confirm-surface.md) §1).

Before emitting the marker, all conditions in the brief/gate detail file hold: Required items with provenance accepted/corrected, scope confirmed, channels analyzed or excluded with conflicts surfaced, and kind-specific conditions met.

## Step 4: Preflight Output + Invoke the Selected Child

Open [`create-template-build-and-validate-detail.md`](../create-template-build-and-validate-detail.md) for the preflight checks, Template_Designer package, mode/mirror rules, and expected outputs. Precondition: `[TEMPLATE_BRIEF_CONFIRMED]` emitted in Step 3.

- **Workspace resolution**: resolve `<template_workspace>` from scope, `mkdir -p "$template_workspace/templates"`, optional roots only for a real asset. Normally `<authoring_workspace>` equals `<template_workspace>`; if the project already has the other structural kind, author in an isolated project-shaped root and install its spec at `<installed_design_spec_path>` and assets atomically after validation/preview (Layout replaces the Deck roster; Deck beside Layout installs no structural payload), deleting staging only after the final root passes.
- **Preflight (atomic, before any final write)**: any failure aborts before writing; never overwrite an unrelated name conflict (checks in the detail file).
- **Create Brand / Create Style**: continue in the child's §3 with the confirmed brief and resolved paths, then return to that child's branch in Step 5 — no Template_Designer, no SVG, no structure.
- **Create Layout / Create Deck**: switch to Template_Designer with `<template_workspace>` bound to `<authoring_workspace>`, `<design_spec_path>`, the Step 3 brief, and the Step 1 analysis bundle.
- **Mandatory authored construction bundle**: as soon as the strategy resolves to `standard` or `fidelity`, and before selecting any contour, read [`native-shape-authoring.md`](../references/native-shape-authoring.md) and [`preset-shape-vocabulary.md`](../references/preset-shape-vocabulary.md) completely; never load them for `mirror`.
- **Hard rule — multi-Master**: more than one Master only when `mirror` preserves a source graph or an authored template defines distinct design families — never one Master per Layout or duplicates. Every Master owns ≥1 emitted Layout; every Layout is selected by ≥1 prototype. Exporter owns OOXML/Theme/`p14:creationId`/registration; never encode package repair in SVGs or package `native_structure.json`/`source.pptx`.
- **Sprite sheets**: nested `<svg viewBox>` crop wrappers around `<image width="1" height="1">` are load-bearing — preserve crop and placement, never flatten (pixel aspect ≠ on-page aspect means sprite).
- **Mirror (A only)**: execute [Mirror publication](../scripts/docs/template-tools.md#mirror-publication) on unchanged importer output into a workspace with no existing roster; the materializer writes the factual Design Spec skeleton and Template_Designer completes its TODOs before registration.
- **Hard rule — placeholder examples are executable defaults**: in authored templates a carrier is the prototype Slide placeholder and `data-pptx-bounds` the reusable Layout frame — the complete intended box, never the sample text's glyph bounds. General `body` and text-carried `object` slots begin upper-left, left-aligned, wrapping inside the frame; center alignment is reserved for short focal content (record a template-wide exception in `§IV`).

## Step 5: Validate Template Assets

**Create Brand / Create Style**: run the child's §4 checklist and `svg_quality_checker.py "<template_workspace>/templates" --template-mode --canonical-authoring` in both scopes (it detects the kind and validates the roster-free contract); in `library` add `register_template.py <id> --kind brand|style --dry-run`. Then skip the rest of this step and Step 6. Style Review Focus is advisory only and never activates visual review.

**Create Layout / Create Deck**: `<template_source>` is the active authoring root's `templates/`. `ls` it and the `images/` / `icons/` roots, then run read-only validation:

```bash
python3 skills/ppt-master/scripts/svg_quality_checker.py "<template_source>" --template-mode --canonical-authoring --format <canvas_format>
```

Checker behavior in template mode: [`template-tools.md`](../scripts/docs/template-tools.md#svg_quality_checkerpy---template-mode). It validates the authoring contract; Theme ownership, package IDs, and registrations are verified by Step 6. The full checklist (spec, roster, geometry, placeholders, assets, native contract, authored-mode and mirror conditions) is in [`create-template-build-and-validate-detail.md`](../create-template-build-and-validate-detail.md).

This step is a **hard gate**: no review PPTX, registration, staged install, or handoff until it passes. After a staged project install, rerun the checker on the final `<target_project>/templates/`. A one-Master template may skip Step 6 when no review was requested; a multi-Master template must pass Step 6 before registration or completion.

### Step 5.1: Prototype Review Round

Layout/Deck only. Show the validated prototypes (one roster line each: basename, role, slots; point to files or the Step 6 review PPTX) and wait for the user's reaction before they become durable. Feedback revises inside the confirmed brief; scope/kind/canvas/replication changes return to Step 2; `mirror` feedback lands only in the spec or returns to Step 2. After revision rerun Step 5 (and Step 6 when triggered) before Step 7. Under explicit delegation, self-review per the detail file and record `Prototype review: delegated` with items checked and any revision.

## Step 6: Template Review PPTX and Multi-Master Package Gate

**Trigger — Layout/Deck only**: a requested PowerPoint review file, or a validated roster declaring more than one unique Master key (required even without a request). Brand and Style always skip it. The review PPTX is derived local evidence, never consumed by application.

```bash
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>"            # exports/<template_id>_template_preview.pptx
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>" --native-charts-and-tables -o "<authoring_workspace>/exports/<template_id>_template_preview_native.pptx"   # explicit native review; typed chart/table slots already compile natively in the default run
python3 skills/ppt-master/scripts/template_preview_pptx.py "<authoring_workspace>" --force    # intentional replacement after a fix
```

Copy a requested/required artifact into the target project's `exports/` on staged install. Every validation item in the build detail file is a hard gate for the artifact. Multi-Master failure blocks registration/completion; unrequested one-Master preview failure does not block a Step 5-passing workspace.

## Step 7: Register Template in Library Index (Library Scope Only)

| Scope | Action |
|---|---|
| `library` | After Step 5.1 (and Step 6 when requested or required), run `python3 skills/ppt-master/scripts/register_template.py <template_id> --kind brand|style|deck|layout` to update `templates/local/<kind_dir>/<kind_dir>_index.json`; leave built-in workspaces and Git-tracked indexes unchanged |
| `project` | Skip the registrar, edit no index or README, and report `Not registered (project workspace)` |

Selection follows [`routing.md`](./routing.md) §7. Frontmatter examples live in the child workflows. Official built-in maintenance requires an explicit maintainer request and `--builtin`; registrar behavior and bulk rebuilding are in [`template-tools.md`](../scripts/docs/template-tools.md#register_templatepy).

## Step 8: Output Confirmation

Report with the exact template in the build detail file: name/id, kind, scope, workspace/source/spec paths, bitmap/vector paths (omit if none), review PPTX and prototype review (Layout/Deck only), primary color (Brand/Deck only), registration, files table (Brand/Style listing rules with the template in the detail file).

**Handoff**: the exact `<template_workspace>/` root goes to Generate Step 3 as the specified candidate (defaults Stage 1 to template mode; preselected only if sole root). After Stage 1, application resolves its spec(s), ignores `exports/`, and authors new `svg_output/` pages — reference/prototypes are not upgraded in place; older flat/legacy packages are evidence only.

## Notes

1. Layout/Deck load [`shared-standards-core.md`](../references/shared-standards-core.md) and [`pptx-structure-interface.md`](../references/pptx-structure-interface.md), plus [`svg-effects.md`](../references/svg-effects.md) only when the design uses those effects; Brand and Style author no SVG and load none. Never restate these contracts in a template spec.
2. Deck SVGs use the spec's §II Color Scheme; Layout owns no identity colors; Style owns only overrideable defaults.
3. Theme/Master/Layout/Placeholder are compiled PowerPoint objects, not template kinds: Layout owns topology and placement, Brand identity values and assets, Style portable direction, Deck descriptive application context.
4. Placeholders use `{{}}` with the canonical names in [template-designer.md §4](../references/template-designer.md#4-placeholder-reference-canonical-convention-overridable-per-template), overridden per template through `placeholders:` frontmatter.
5. Library templates are discoverable only after Step 7; project workspaces stay out of the catalog (exact `explicit` root). Stage 1 confirms communication plus free/template use together; only a non-free confirmed selection installs before Stage 2.

## Detail Files

- [`../create-template-intake-detail.md`](../create-template-intake-detail.md) — Step 1 in full: type/strategy tables, 1A–1E read rules, complex-SVG picture normalization, mirror gate, and the norm-extraction table. Open with `muse.read` before analysing any reference bundle.
- [`../create-template-brief-and-gate-detail.md`](../create-template-brief-and-gate-detail.md) — Steps 2–3 in full: brief field/item tables with provenance, frontmatter persistence, and confirmation-gate conditions. Open with `muse.read` when composing the brief or checking the gate.
- [`../create-template-build-and-validate-detail.md`](../create-template-build-and-validate-detail.md) — Steps 4–6 and 8 in full: preflight checks, Template_Designer package, mode/mirror rules, expected outputs, Step 5/6 validation checklists, and the exact Step 8 completion template. Open with `muse.read` before preflight and again for validation, review, and output.
