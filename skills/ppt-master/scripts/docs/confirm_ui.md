# Confirm UI — Strategist and Template Confirmation Page

The interactive surface for [`generate-pptx`](../../workflows/generate-pptx.md)
Step 4. Stage 1 shows the communication recommendation and the
template/free-design choice on one page and confirms both with one submission.
That submission writes the Strategist contract to `result.json` and the
selection sidecar to `template_selection.json`. The agent then installs any
selected workspace; the server verifies its `template_install.json` before
exposing final Stage 2, which reads installed template state and confirms the
coordinated deck solution plus production mechanics. The chat path mirrors
these boundaries without fabricating UI receipts.

This is a confirmation surface only: the Strategist authors every
recommendation, the page never generates deck content, and there is no SVG or
layout preview here — that is the live preview server's job
(`workflows/stages/live-preview.md`, Step 6).

## Authority

- [`generate-pptx.md`](../../workflows/generate-pptx.md) owns the Stage-1
  combined confirmation and post-confirmation installation order, the Step 4
  gate and pipeline order, and confirmed-value precedence (with this
  document's `result.json` contract).
- This document and its detail files own the template option/selection schema and page transport,
  the Confirm UI schema, Stage 1 / final Stage 2 field membership, server
  launch / wait / shutdown behavior, port and lock behavior, and chat
  fallback equivalence.
- [`confirm-surface.md`](../../references/confirm-surface.md) owns the
  model-facing procedure the Strategist reads: the surface decision,
  chat/delegated listing, the always-on Stage-1 chat handoff, the in-run
  UI → chat switch, and the authoring shapes of
  `recommendations.stage1.json`, `recommendations.stage2.json`, and
  `result.json`.

**Hard rule**: keep detailed Confirm UI behavior here (or in the detail files
below). The Generate route may summarize orchestration, but it should not
duplicate the full JSON schema, catalog behavior, or launcher lifecycle.

## `confirm_ui/server.py`

The following launch and wait commands belong to the **UI branch only**:

```bash
python3 scripts/confirm_ui/server.py <project_path> --daemon         # launch combined Stage 1
python3 scripts/confirm_ui/server.py <project_path> --wait-only --wait-stage stage1  # communication + template selection
python3 scripts/confirm_ui/server.py <project_path> --wait-only       # current final Stage 2
python3 scripts/confirm_ui/server.py <project_path> --daemon --port 5051
python3 scripts/confirm_ui/server.py <project_path> --no-browser
python3 scripts/confirm_ui/server.py <project_path> --timeout 0   # disable idle auto-shutdown
python3 scripts/confirm_ui/server.py <project_path> --shutdown    # Step 4 cleanup (idempotent)
```

Dependency: `pip install flask`.

- Without `--port`, the server binds the first free port from
  `127.0.0.1:5050`; the launch log prints the actual URL. `--port N` is exact
  and fails when unavailable. `--no-browser` suppresses auto-open.
- In `--daemon` mode the launcher starts the child with browser opening
  suppressed, then accepts readiness only when `GET /api/health` identifies
  this confirm service, project, and child process. It opens the printed
  `http://127.0.0.1:<port>` URL only after that check, and returns after it.
  Every Default UI run launches directly into combined Stage 1 and keeps the
  same process live through final Stage 2.
- Confirm UI and live preview use different defaults (`5050` / `6060`) and
  separate project-local locks (`.confirm_ui.lock` /
  `live_preview/lock.json`). Concurrent projects may use different ports.
  Step 4 shuts the confirm service down before ending, so the port is
  released before live preview starts.
- The wait budget defaults to **590 s** (`--wait-timeout`); timeout stops only
  the waiter, not the server, and the caller re-checks both Stage-1 receipts
  before chat fallback.
- **Foreground mode (managed hosts / Windows Job sandboxes)**: omitting
  `--daemon` runs Flask in the foreground with the same port, lock, and
  `--no-browser` / `--timeout` behavior. On Windows hosts that forbid Job
  breakaway and tear down per-command Jobs when a command exits, `--daemon`
  logs a breakaway warning and the child cannot outlive the launcher; start
  the foreground command as a host-managed background task instead, verify
  `GET /api/health` from a separate call, and continue using `--wait-only`
  and `--shutdown` as usual.
- `--wait-only` attaches to the page opened by `--daemon` and blocks until
  the requested receipt. If it is already persisted, the command returns
  before recovery, so a fast submit between launch, chat handoff, and wait
  is not lost. Otherwise, if the recorded server died, it restarts on the
  recorded/default port. Use `stage1` for the combined
  communication/template submission and the default/final wait for Stage 2.
  A successful Stage-1 wait is intermediate and cannot end the task.
- Stage 2 checks the selected roots and the installer's receipt directly.
  There is no manual completion command or handoff sidecar.
- `--shutdown` stops a confirm server left running for this project —
  **idempotent**, a no-op when nothing is running. It tries a graceful
  `/api/shutdown`, falls back to killing the recorded pid, then clears the
  lock. Generate Step 4 runs this on every path, so a never-confirmed page
  does not outlive Step 4.
- Per-project lock at `<project_path>/.confirm_ui.lock`: duplicate launches
  are refused; stale locks (dead pid) are overwritten.
- Idle auto-shutdown after 900 s by default; `/api/shutdown` exits gracefully
  and releases the lock.
- Stage-1 `GET /api/recommendations` embeds the server-built candidate
  catalog as top-level `template_options`. Its `/api/confirm` submission
  validates the rendered options digest and current candidate keys, then
  writes `template_selection.json` beside the pure Strategist `result.json`;
  there is no independent template-options endpoint, template-confirm
  endpoint, or template wait stage. The same APIs later serve Stage 2 and
  strip legacy `template_reuse_scope` / `template_adherence` fields. The
  completed template handoff is authoritative: `free_design` strips a stray
  `template_application`, while `templates` exposes that editable
  natural-language field in Stage 2.

### Rounds

A run starts with `recommendations.stage1.json` containing
`template_options`. The complete recommendation's canonical JSON SHA-256
participates in the option digest. Changing its content starts a new round
and invalidates old selections, results, installation receipts, and Stage-2
recommendations; unchanged content resumes the current round, and completed
results stay closed until a new round starts. To deliberately repeat
identical choices in a new round, change a top-level `revision` value;
touching timestamps or reformatting JSON does not start a round. Legacy
standalone options/handoff files are ignored, and old results without the
content binding require Stage 1 again. A new round does not delete prior
files, but they cannot authorize Stage 2 for the new input; keep the
confirmed Stage-1 file unchanged while authoring Stage 2.

## Two-stage flow

All UI files live under `<project_path>/confirm_ui/`. The page runs a
two-stage Strategist wizard in one browser session; each stage has its own
Strategist-authored file and top-level `"stage"` selector. The active,
unconfirmed stage may be overwritten any number of times when the user asks
for a better recommendation — refresh the page to load the replacement. Once
the user confirms it, normal progression writes the next stage file rather
than repurposing the previous one. The server derives the active Strategist
filename from `result.json` and its Stage-1 content binding.

| Recommendation file | Page renders | Button | On submit |
|---|---|---|---|
| `recommendations.stage1.json` (embedded `template_options`, `"stage": "stage1"`) | Communication contract — content language; audience; open `communication_intent`; audience outcome; core message; primary delivery context + optional secondary use; artifact afterlife; `content_divergence` (all prose may be blank); canvas; free-design/template mode and conditional candidate selectors | **Confirm contract & template choice** | Writes Stage-1 `result.json` plus `template_selection.json` in one submission; the page stays open and polls while the agent installs and the server verifies the selected roots |
| `recommendations.stage2.json` (`"stage": "stage2"`) | Complete deck solution and production — conditional natural-language `template_application`, reading mode, mode, page count, visual direction, color, icons, typography, image usage/rendering, conditional AI acquisition path, proactive notes/custom-animation/narration-audio toggles, generation mode, Design Spec review toggle, and Design Spec depth | **Confirm final plan** | Writes `result.json` `{ stage: "final", status: "confirmed", <all fields> }`, then shuts the page down |

In the UI branch, the AI authors Stage 1 without reading candidate indexes or
workspaces — template facts already in context inform only the canvas and
page range ([`generate-pptx.md`](../../workflows/generate-pptx.md) Step 4) —
then launches the combined page. In chat/delegated confirmation it authors
the same communication recommendation before listing template candidates.
After the one Stage-1 confirmation, the AI installs any selection (free
design skips installation), then inspects only the project-local template and
authors the complete final Stage-2 solution plus production mechanics once,
from the user's actual communication contract, in the same active run while
the page keeps polling. An edit inside the current stage never requests
another recommendation. The page preserves earlier answers across
transitions: `GET /api/session` reports `phase: "strategist"` with current
Stage 1 from launch, then `waiting_agent` after Stage-1 submission until the
bound handoff and fresh Stage-2 file exist; `GET /api/recommendations` is
`no-store`, and the server folds confirmed earlier-stage choices back into
the final Stage-2 payload so an in-run refresh preserves the confirmed
Stage-1 contract. Unsubmitted Stage-2 edits are browser-local, and a
completed final result is never reopened. The AI reads each receipt at its
owning boundary; chat fallback mirrors the same decisions without UI
artifacts.

**Progression guard.** Stage 1 requires valid recommendations with embedded
template options; its submit binds the result and selection to that content.
Stage 2 requires the current confirmed result, the selected roots' verified
installation (or free design), and a recommendation with matching
`selection_sha256`. File timestamps do not authorize progression.
`/api/confirm` accepts only the submit stage matching the active filename and
its required predecessor; the declared `stage` must also match the filename.
A confirmed templates-mode workspace does not exempt final Stage 2: its
recommendations must include `template_application.value`.

## Detail Files

- [`confirm_ui-template-selection.md`](confirm_ui-template-selection.md) —
  the Stage-1 template-selection sidecar: `template_options` input, the
  server-built candidate catalog and page selection model,
  `template_selection.json` output with root snapshots and hashes, and
  installation / Stage-2 readiness. Open with `muse.read` when authoring
  `template_options`, debugging a selection receipt, or checking why Stage 2
  is blocked.
- [`confirm_ui-stage-authoring.md`](confirm_ui-stage-authoring.md) — exact
  `recommendations.stage1.json` and `recommendations.stage2.json` shapes,
  the Stage-2 production contract, `template_application`, color/typography
  candidates and per-role sizes, reading mode, previews, and
  `content_divergence`. Open with `muse.read` when authoring either
  recommendation file.
- [`confirm_ui-fields-catalogs.md`](confirm_ui-fields-catalogs.md) — field
  semantics (enumerable/custom/closed/prose, image usage, proactive
  booleans, `design_directions`, the Stage-2 catalog read gate, the Stage-1
  current-value contract) and `static/catalogs.json`. Open with `muse.read`
  when choosing field values or editing catalogs.
- [`confirm_ui-result.md`](confirm_ui-result.md) — final `result.json` shape
  and the consumption contract (read once, audit the Design Spec against it,
  never silently drop a confirmed requirement). Open with `muse.read` when
  consuming a confirmed result.
