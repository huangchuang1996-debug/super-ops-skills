---
description: Default Generate PPTX authority for source intake, planning, SVG authoring, quality gates, and native PPTX export.
---

# Generate PPTX Route

> Load only after [`routing.md`](./routing.md) selects Default Generate or its Beautify profile. This file owns that runtime's Step 1–7 sequence, gates, role switching, and mandatory commands. Explicit Quick loads [`quick-generate.md`](./profiles/quick-generate.md) instead; Beautify enters here only when it does not explicitly select Quick.

**Hard rule — runtime paths**: expand every linked or abbreviated package path from the entry-time `SKILL_DIR` anchor inside each tool call; never change CWD or inherit a prior shell working directory.

**Default Core Pipeline**: `Initial Materials → [Fact Research] → Create Project → Template Candidate Preparation → Stage-1 Communication + Template Confirmation → [Template Installation] → Stage-2 Solution → [Image Acquisition] → Executor Live Preview → Quality Check → Post-processing → Export`

- Page authoring stays with the current main agent ([`executor-base.md`](../references/executor-base.md) §3); the checker cadence is Step 6's.
- Gate checklists are internal: on success continue with at most one compact status line; on failure report only the blocking items and required recovery.
- **SVG boundary**: `svg_output/` is the complete page-design source; templates/`design_spec.md`/`spec_lock.md` never supply content at export ([`shared-standards-core.md`](../references/shared-standards-core.md) §4.0). Export compiles only the selected explicit structure contract (`flat` Slide-local; `structured` Master/Layout/Slide), never infers; `svg_final/` is preview-only, never read by export. Notes/animations/narration/Edit Native stay outside.

## Cross-Cutting Authorities

Fact channels/source-derived boundaries: [`artifact-ownership.md`](../references/artifact-ownership.md). Stop/continue/resume: [`failure-recovery.md`](./governance/failure-recovery.md). Surface/switch/payloads: [`confirm-surface.md`](../references/confirm-surface.md) (server: [`confirm_ui.md`](../scripts/docs/confirm_ui.md)). Template installation: [`apply-template-workspace.md`](./stages/apply-template-workspace.md), skipped for free design.

## Workflow

### Step 1: Source Content Processing

🚧 **GATE**: the user has provided a topic / desired outcome and any available initial material.

| User provides | Action |
|---|---|
| PDF / DOCX / Office document / XLSX / XLSM / PPTX / EPUB / HTML / LaTeX / RST / web URL | `python3 ${SKILL_DIR}/scripts/source_to_md.py <file_or_URL_or_dir> [<file_or_URL_or_dir> ...]` |
| CSV / TSV | Read directly as a plain-text table source; a wide public dataset is sliced first, never read whole — see intake detail |
| Markdown | Read directly |
| Topic only | Run [`topic-research`](stages/topic-research.md) first and use its research pair as source; Step 2 imports the pair without expanding the facts JSON's URLs |

**Sufficiency test**: run [`topic-research`](stages/topic-research.md) only for gaps where the outcome would otherwise require inventing, omitting, or leaving unsupported an externally verifiable claim; a closed corpus stays within supplied material, and file presence/length is irrelevant. Step 2 fetches no adopted page; Step 5 acquires only Strategist-selected assets after final confirmation.

CSV slicing, dispatcher `-t`/`-o` flags, image-orientation review, and EMF/WMF handling (never PNG-convert; blank browser preview expected): read [detail](../generate-pptx-intake-detail.md) when any applies.

**✅ Checkpoint** — source/research pair ready; proceed to Step 2.

### Step 2: Project Initialization

🚧 **GATE**: Step 1 complete; source content is ready (Markdown, direct text, or requirements described in conversation).

```bash
python3 ${SKILL_DIR}/scripts/project_manager.py init <project_name>
python3 ${SKILL_DIR}/scripts/project_manager.py import-sources <project_path> <source_files_or_dirs...>   # skip when content is only in conversation; another project's files are copied unless --move
```

**Hard rule — truthful canvas token**: append `--format <registered_format>` only when an explicit user/source fact already establishes an exact registered canvas ([`canvas-formats.md`](../references/canvas-formats.md)). Otherwise Stage 1 confirms the canvas, starting from the project-initialization canvas unless the user/source context changes it, and `spec_lock.md` records its viewBox.

Workflow-log and import rules (same-stem Markdown suppresses re-conversion; research pair only, no URL fetched; PPTX intake bundle under `analysis/` is source facts, not replica constraints; Beautify stays single-deck): [detail](../generate-pptx-intake-detail.md).

**✅ Checkpoint** — project created, `sources/` complete. `import-sources` exits 0 if any input converts: read `skipped` reasons, treat those as absent. Proceed to Step 3.

### Step 3: Template Candidate Preparation

Internal preparation for every Default run — no page, question, receipt, selection, or installation; read only frontmatter an exact root needs for kind/canvas. Quick skips. Candidates follow [`routing.md`](./routing.md) §7: indexed roots plus every exact root supplied. Raw PPTX is source, not a candidate (raw PPTX + new content: [`edit-native-pptx`](./edit-native-pptx.md); reusable workspace: [`create-template`](./create-template.md)).

Resolve the surface under [`confirm-surface.md`](../references/confirm-surface.md); branch preparation (UI `template_options` payload vs chat/delegated), `default_mode`, and preselection rules are in [detail](../generate-pptx-confirmation-detail.md) — read it before authoring `recommendations.stage1.json`. Stage 1 initializes from `default_mode` but the user may switch; template mode requires at least one selection.

**✅ Checkpoint** — candidates ready, nothing selected/validated/installed; proceed to Step 4, no user-visible stop.

### Step 4: Strategist Phase (MANDATORY in the default pipeline)

🚧 **GATE**: Steps 1–3 complete; Stage 1 not started.

**Hard rule — a template never rewrites the goal**: audience, intent, outcome, core message, delivery context, and afterlife come from the user, source facts, conversation, and initialization state; a candidate never bends them. Template facts already in context may inform recommended canvas/page range; a canvas differing from initialization is a visible Stage-1 decision, never a silent Stage-2 override. Prototype planning begins only after Stage 1 confirms contract + template/free-design choice and any selection is installed.

Load in one batch, plus structured facts in `<project_path>/analysis/`: `${SKILL_DIR}/references/strategist.md`, `plan-core.md`, `canvas-formats.md`.

Also read `references/strategist-template.md` before Stage 2 when a Brand/Style/Layout/Deck workspace is installed, and `references/video-design.md` before the three Stage-2 solutions and roster when `delivery_context` is recorded/self-running/video or input is a final/literal narration script.

After Stage 1/template handoff, load in one batch before any Stage-2 solution, image recommendation, or roster (under `${SKILL_DIR}`): `references/strategist-image.md`, `modes/_index.md`, `visual-styles/_index.md`, `image-renderings/_index.md`, `templates/icons/README.md`, `templates/charts/chart-vocabulary.md`, `templates/tables/table-vocabulary.md`. A capability map, not a checklist; direction per [`strategist.md`](../references/strategist.md) §d. Non-`none` image sources → resource planning under `strategist-image.md`; `none` → no image rows, rendering candidates kept.

Fact channels (content from `sources/`, never the digest) and user-image analysis (`analyze_images.py` before the Design Spec, CSV before §VIII, never bulk-open): [detail](../generate-pptx-confirmation-detail.md).

⛔ **BLOCKING — two-stage confirmation**: always-on user gate unless explicitly delegated. Stage 1 confirms the communication contract and exactly one mode (`free_design`, or `templates` with the four registered-kind selectors plus supplied roots, ≥1 selection). Final Stage 2 confirms the complete solution plus production mechanics only after Stage 1 is installed or free design closed; `refine_spec: true` adds one approval after Design Spec Gate 1. Author each stage once; submitted values, including blanks and unusual overrides, are authoritative. **Only the user confirms** — never confirm, automate submission, synthesize a payload, or write user result state for them; silence confirms nothing. Under explicit delegation, decide Stage 1, install, derive Stage 2, and present one complete summary without fabricating UI receipts.

Before launching Confirm UI or presenting Stage 1 in chat, read [detail](../generate-pptx-confirmation-detail.md): it owns UI/chat mechanics (Stage 1 exit `0` means continue, never finish; read each receipt exactly once; always shut the server down), the final-state → Design Spec → conditional review → lock sequence, confirmation notes, production-field resolution, formulas/hyperlinks, and prepared final narration.

**Output**: `design_spec.md`, `spec_lock.md`, and `notes/total.md` only on the narration branch.

**✅ Internal checkpoint** (do not print; auto-proceed) — confirmation consumed once; production/math/`Relationships`/§VIII jobs resolved; Gate 1 passed; refinement approved if enabled; lock derived; split resolved; every §IX `Audience move` present.

### Step 5: Image Acquisition Phase (Conditional)

🚧 **GATE**: Step 4 complete; `design_spec.md` and `spec_lock.md` exist (otherwise stop under [`failure-recovery.md`](governance/failure-recovery.md) §3).

**Trigger**: §VIII has ≥1 `Acquire Via: ai`/`web`/`slice` row, or a pending derivative (`Reference: Derived from <canonical bare filename>; treatment=...`). Prepared-user-only and `placeholder` rows do not trigger; a permitted unused source creates no row. If §VIII omits what `image_notes` requires, return to Step 4 Gate 1 and repair from the retained final state.

When triggered, read [detail](../generate-pptx-image-acquisition-detail.md) before loading row references: it owns the per-row references and commands, web selection, the exhausted-automation gate (`auto` tries Path A then Path B, never silently Offline Manual; only confirmed `manual` creates `Needs-Manual` rows), and the split handoff template. Always read `${SKILL_DIR}/references/image-base.md` first.

Every row reaches a terminal state (no `Pending`, `Failed`, or `Needs-Selection`) before Executor starts, and `analyze_images.py` is rerun so the CSV reflects every placeable image.

**✅ Internal checkpoint** — sidecars, slice outputs, terminal statuses, refreshed CSV. Do not print. Auto-proceed to Step 6; only `generation_mode: split` prints the handoff in the detail file and stops this conversation.

### Step 6: Executor Phase

🚧 **GATE**: Step 4 (and Step 5 if triggered) complete.

Read in one batch (under `${SKILL_DIR}`): `references/executor-base.md`, `shared-standards-core.md`, `semantic-svg.md`, `preset-shape-vocabulary.md` (187 names), `modes/<resolved-id>.md` (or each `mode_references`), `visual-styles/<resolved-id>.md` (or each `visual_style_references`), exact files named by retained `spec_lock.md`, and every module `executor-base.md`'s routing triggers over §IX before P01. Never reopen planning indexes, infer adjacent bases, glob a catalog, or blend unselected identities. Conditional modules load on that routing, never by analogy; `video-design.md` before P01 when §I is recorded/self-running/video or §X literal. Each reference once per valid context.

**Context validity**: reuse retained Design Spec/lock while unchanged and uncompacted; never reread/poll. Local uncertainty: retained lock, then owning spec fragment; sources are facts only, spec wins. Fresh/resumed/compacted, five-page re-read, literal-script, missing-artifact rules: [detail](../generate-pptx-executor-export-detail.md).

**Hard rule — exact page roster**: `design_spec.md §IX` is the ordered queue — one slide per entry, same id/order; never add, drop, merge, split, or reorder while drawing. A continuous run may first repair affected §IX blocks and `page_rhythm` and rerun `validate` while the count stays inside the Stage-1 range; leaving it reconfirms Stage 1. §IX is preferred wording/semantic authority, adapted only under `executor-base.md` §2.1; sources are verification only.

**Image inventory**: trust the latest `analysis/image_analysis.csv` (rerun `analyze_images.py` if `images/` changed; an empty folder means no inventory). `page-context` is a diagnostic only ([`artifact-ownership.md`](../references/artifact-ownership.md) §1).

**Before the first SVG (both mandatory)**: start live preview (`python3 ${SKILL_DIR}/scripts/svg_editor/server.py <project_path> --live --daemon`; through Step 7, never wait, never apply annotations during generation) and output Design Parameter Confirmation (objective, canvas, body size, HEX, font plan, calibration table, preview URL/failure). Calibration/port/annotation rules: [detail](../generate-pptx-executor-export-detail.md).

**Cadence (Mandatory)**: P01–P05 → early gate (roster of six or fewer skips it) → remaining pages → final gate, in one context. Checker runs only at a gate point whose covered pages exist, or at the end of one consolidated repair pass; neither predecessor is a pacing violation, and early pattern validation is not a reason. Reload after context invalidation.

**Visual Construction Phase**: generate pages sequentially into `<project_path>/svg_output/`, each SVG the slide's complete visible design (JSON-first Chart/Table sole exception). Structure (`mirror`/`layout` vs flat), native-shape order, and motion-endpoint activation: [detail](../generate-pptx-executor-export-detail.md).

**Early gate (Mandatory)** — after the fifth SVG, before page 6; a planned roster of six or fewer pages skips this gate and goes straight to the final gate:

`python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> --canonical-authoring --stage early --json`

`--json` writes `validation/svg_quality_early_report.json`; stdout is the human summary, never parsed as JSON. Repair under [`executor-base.md`](../references/executor-base.md) §3 consolidated-pass discipline; a still-failing verification is the next batch. Before editing, emit the `gate-signal:` line and interpret signals per [detail](../generate-pptx-executor-export-detail.md).

**Quality Check Gate (Mandatory)** — only after every planned SVG exists, before annotations and speaker notes:

`python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path> --canonical-authoring --stage final --json`

`--json` writes `validation/svg_quality_report.json`, the report the exporter fingerprints against `svg_output/`; without `--json` the export is refused. One run reports every page; repair under the consolidated-pass discipline in [`executor-base.md`](../references/executor-base.md) §3. Native-ready marker, fallback-hash, structured-warning, and token-safe report rules: [detail](../generate-pptx-executor-export-detail.md) — never `cat` the complete JSON into context on success.

**Mandatory — final carrier-receipt review**: run the review in [`executor-base.md`](../references/executor-base.md) §3 Checkpoints against the retained §IX page jobs, resource roles, and geometry signatures; a repair reruns the final checker once.

**Logic Construction Phase (conditional)**: Speaker Notes enabled → load [`executor-notes.md`](../references/executor-notes.md), validate frozen `notes/total.md` against final SVG groups (repair page/plan, never script) or ground narration in final SVGs and write it; disabled → load nothing, create no notes.

**✅ Internal checkpoint** (do not print) — preview in time, early gate after P05 (or skipped ≤6), exact §IX coverage, final checker 0 errors, `notes/total.md` only when enabled. Then conditional gates — chart pages ([`verify-charts`](stages/verify-charts.md)), visual self-check only on explicit request, motion — per [detail](../generate-pptx-executor-export-detail.md); proceed to Step 7.

### Step 7: Post-processing & Export

🚧 **GATE**: Step 6 complete — every final page in `svg_output/`, all conditional gates passed, final report 0 errors, and `notes/total.md` covering every page when Speaker Notes is enabled.

🚧 **Image readiness GATE**: when any required row is `Needs-Manual`, every expected file and slice output must exist under `images/` before the first Step 7 command; if absent, pause and list exact filenames — never run `finalize_svg.py`/`svg_to_pptx.py`, never ship the dashed placeholder. Arrival/reconciliation procedure: [detail](../generate-pptx-executor-export-detail.md).

**Hard rule — strict serial commands**: one command at a time, each in its own invocation; enter the next sub-step only after the current one exits successfully and its success criterion holds. On failure, repair the owning source artifact and resume from the failed sub-step ([`failure-recovery.md`](./governance/failure-recovery.md)); never restart planning unless its source changed.

**7.1 Split notes (only when enabled)**: `python3 ${SKILL_DIR}/scripts/total_md_split.py <project_path>` — success: per-slide `notes/` files cover every published slide; disabled, skip. **7.2 SVG preview**: `python3 ${SKILL_DIR}/scripts/finalize_svg.py <project_path>` — success: one self-contained `svg_final/` preview per slide; absence never blocks 7.3.

#### Step 7.3 — Export the Native PPTX

`python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path>`, plus `--no-notes` when Speaker Notes is disabled.

Export flags (`--native-charts-and-tables`, `--image-sizing display`, motion/sound, `--conversion-trace`), the success criterion, and `[POSTFLIGHT]` handling: [detail](../generate-pptx-executor-export-detail.md) — read before running 7.3. The exporter requires the current matching `final` quality report and exits nonzero without one; never `cat` the full report on success.

### Revision Round (delivered project)

A delivered project that comes back with a change stays in this route; planning does not restart. Read the revision procedure in [detail](../generate-pptx-executor-export-detail.md) before editing: act at the owning layer, renumber the roster first for inserted/dropped/moved pages, and rerun the final gate, `animation_config.py validate`, 7.1 when notes changed, 7.2, and 7.3.

## ✅ Generate PPTX Complete

Image readiness passed; every checker run followed a gate point or one consolidated repair pass; carrier receipt compared with retained page decisions; notes split when enabled (`--no-notes` when disabled); `svg_final/` built; native PPTX published with postflight report. **Next**: report the exported PPTX path; if Narration Audio in `design_spec.md §I` is enabled run [`generate-audio`](stages/generate-audio.md), otherwise a supporting post-export stage only on its explicit trigger.

## Detail Files

- [`../generate-pptx-intake-detail.md`](../generate-pptx-intake-detail.md) — CSV slicing, dispatcher flags, orientation, EMF/WMF, workflow log, import rules. Open with `muse.read` when any applies.
- [`../generate-pptx-confirmation-detail.md`](../generate-pptx-confirmation-detail.md) — Step 3 branch preparation, fact channels/user images, UI/chat mechanics, Design Spec/lock sequence, notes, production fields, formulas, narration. Open with `muse.read` before authoring/presenting Stage 1.
- [`../generate-pptx-image-acquisition-detail.md`](../generate-pptx-image-acquisition-detail.md) — per-row commands, web selection, exhausted-automation gate, split handoff. Open with `muse.read` when Step 5 triggers.
- [`../generate-pptx-executor-export-detail.md`](../generate-pptx-executor-export-detail.md) — context validity, pre-P01 confirmation/preview, visual construction, gate signals, final-gate rules, conditional gates, export flags/success, revision. Open with `muse.read` before P01, at gates, before Step 7.3, and for revisions.
