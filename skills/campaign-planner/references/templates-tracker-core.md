# Campaign Tracker Core (§10 — Binding, Projection, Save Gate)

Detail file for [templates.md](templates.md). Open with `muse.read` when working on tracker-only or both mode, binding checks, projection generation, save authorization, campaign state, migration, close-ineligible banner, creator identity, or the eight-field row.

## 10. Optional Lightweight Campaign Tracker

Use this only in `tracker-only` or `both` mode. `tracker-only` requires an existing `campaign_id`, exact immutable/versioned `plan_ref`, `plan_version`, `plan_sha256`, and the one current locked §8 contract head with a locked non-empty creator scope and complete unique checkpoints. Verify that every binding agrees before creating rows. Missing, mismatched, or forked input returns `NEEDS_INPUT`; never generate a tracker-only ID, reconstruct §§1–9, borrow another campaign's contract, or create placeholder evidence. In `both`, use the ID and plan from §§1–9. If creator selection is not locked, the plan may finish with an open loop, but any requested view remains explicitly partial and not close-eligible.

The source of record for governed tracking is the validated set of control artifacts and selected run ancestry, not this Markdown. Generate this section as a deterministic read-only projection and include:

```yaml
projection_metadata:
  authoritative: false
  verification_status: <VERIFIED | NOT_VERIFIED>
  source_artifact_refs: [<exact validated refs>]
  source_artifact_sha256: [<matching digests>]
  selected_head_ref: <exact non-forked head or null>
  generated_at: <ISO-8601 timestamp>
```

The YAML below is an **Influencer domain compatibility view**, not an instance of `references/control-artifact.schema.json`. Do not pass `tracker_write_authorization`, `publication_receipt`, `close_receipt`, or another domain block to `validate-control-artifact.py` or call that YAML schema-valid. Project only independently validated JSON controls using this deterministic mapping:

| Domain compatibility block | Shared control mapping |
|---|---|
| `tracker_write_authorization` and every `*_authorization_ref` / `write_authorization_ref` | Host authorization provenance only. When the host models the proposed mutation, put the exact provenance ref and observation time in `action-intent.permission_ref` / `permission_observed_at` with `permission_effect: provenance-only`; it never creates a sixth authorization artifact or grants authority. A matching `action-receipt` may record the host's actual completed mutation, never the approval alone. |
| `campaign_tracker_state`, locked scope/checkpoints, `tracker_migration`, identity/rights/payment state | Exact bindings and field facts projected from `measurement-contract` and `evidence-observation`; the view does not establish currentness. |
| `identity_resolution`, `publication_receipt`, `checkpoint_terminal_resolution`, and `late_event_note` | `evidence-observation` with the exact campaign/creator/checkpoint target binding, dated source bindings, field states, missingness/conflict, and readiness. A post observed live is evidence, not proof that this skill executed publication. |
| A real send, publish, amplify, pay, save, or other executor mutation | Exact `action-intent` before execution plus matching `action-receipt` after an observed executor result. The receipt binds the intent and actual target/content/scope; neither artifact authorizes the action. |
| `close_receipt` and `campaign_close_receipt` | A domain read of a validated `cycle-retro` plus its measurement contract and evidence observations. Closing the view is a decision projection, not an external-action receipt. |

The shared schema still has exactly five kinds: `evidence-observation`, `measurement-contract`, `action-intent`, `action-receipt`, and `cycle-retro`. The labels retained below exist for backward-compatible Influencer rendering only.

Changing or tampering with the projection does not change source artifacts, current head, close eligibility, or runtime state; regenerate it from the source set. A standalone host without the validator may return the same structure inline or, after exact path-scoped WARM authorization, save a **semantic-only compatibility snapshot** at a path such as `memory/influencer/campaign-planner/YYYY-MM-DD-<campaign>-tracker.md`. Such a snapshot must say `authoritative: false` and `verification_status: NOT_VERIFIED`; it does not create a schema, drive a workflow runtime, mutate a registry, prove persistence/currentness, or authorize outreach, publication, amplification, payment, or another external action.

### Legacy Compatibility-Snapshot Save Gate

This gate applies only to saving a semantic-only compatibility snapshot when governed projection is unavailable. Return the complete proposed snapshot inline, then obtain a fresh exact WARM authorization naming the normalized snapshot path and bounded save operation. Future changes are new complete snapshots projected from the available source evidence; never treat an edit to the old Markdown as a runtime mutation. A prior save approval, a blanket "keep tracking" instruction, a business decision, or authority for another path/operation is not reusable and never authorizes an external action.

Record or cite the authorization beside the mutation, never inside the eight-field active creator block:

```yaml
tracker_write_authorization:
  authorization_ref: <fresh exact user/authorized-artifact ref>
  tracker_path: <exact normalized WARM path>
  operation: <exact single mutation or explicitly bounded atomic transaction>
  target_refs: [<new/existing object refs and exact fields/pointers>]
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref, or null only for campaign-level mutation>
```

An atomic operation such as `close-creator`, `close-campaign`, `manual-reopen`, or `migrate-contract-scope` is authorized only when `operation`/`target_refs` enumerate every included append, stage/evidence change, and pointer update. Anything not named needs another new authorization. Missing, stale, reused, wrong-path, or broader-than-proposed authorization returns the patch inline and performs no write.

### Campaign Binding and Current State

Put campaign-level state in this separate header; it is not a creator field:

```yaml
campaign_tracker_state:
  campaign_id: <exact bound campaign ID>
  plan_ref: <exact immutable/versioned campaign-plan ref>
  plan_version: <exact bound plan version>
  plan_sha256: <exact bound SHA-256>
  measurement_contract_ref: <exact current locked §8 contract head>
  creator_scope_ref: <exact locked non-empty scope ref from that contract>
  scope_version: <exact immutable scope version>
  expected_creator_refs: [<duplicate-free non-empty list exactly equal to the locked scope>]
  current_state: open
  evidence_refs: [<plan, contract, scope, migration, and campaign-level evidence refs>]
  current_close_receipt_ref: null
```

The set of creator rows must exactly equal `expected_creator_refs`; an omitted, duplicated, or extra creator blocks close. `current_state` is `open | closed`. It is `closed` only when `current_close_receipt_ref` points to the unique non-forked current campaign-close head and that receipt still passes every gate. Historical close refs remain in `evidence_refs`. Update any header field only with a fresh authorization naming this exact tracker path, field/pointer, old value, and new value.

### Explicit Contract/Scope Migration

Never edit a locked plan binding, contract, creator scope, or checkpoint list in place. First append a new contract version whose `supersedes_measurement_contract_ref` points to the exact prior contract head, then record this migration:

```yaml
tracker_migration:
  migration_ref: tracker-migration-<UUIDv4>
  campaign_id: <same campaign_id>
  supersedes_migration_ref: <exact prior migration head or null>
  from_plan_ref: <old exact plan ref>
  to_plan_ref: <new exact plan ref>
  from_measurement_contract_ref: <old exact contract head>
  to_measurement_contract_ref: <new exact locked contract head>
  from_creator_scope_ref: <old exact scope ref>
  to_creator_scope_ref: <new exact non-empty scope ref>
  creator_ref_mapping: [<old→new mapping refs, including null for authorized additions/removals>]
  checkpoint_ref_mapping: [<old→new mapping refs, including preserved completed evidence>]
  removed_creator_resolution_refs: [<evidence that removed rows have no remaining campaign obligation>]
  migrated_at: <ISO-8601 timestamp>
  migration_authorization_ref: <exact approval for this migration>
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + migrate-contract-scope operation>
  unresolved_mappings: []
```

The new contract must bind its new plan version/hash and full non-empty scope. `migration_authorization_ref` authorizes the business binding change; it does not authorize the tracker write. `write_authorization_ref` must be new and path+operation-scoped, and its atomic migration operation must enumerate the migration append plus every header, row, stage, evidence, and pointer update. Every preserved receipt remains historical and may control only a checkpoint explicitly mapped to an equivalent new checkpoint of the same campaign, creator, deliverable, unit, window, and meaning. A missing mapping, non-empty `unresolved_mappings`, removed creator with unresolved obligations, contract/migration fork, or header still pointing to the old binding blocks tracking transitions and close. Only after an authorized complete migration may the header and rows move to the new refs.

### Close-Ineligible Banner

Place this exact banner at the top whenever **any** close blocker exists:

```text
PARTIAL CHECKPOINT COVERAGE — NOT CLOSE-ELIGIBLE
```

Blockers include a missing/mismatched/forked plan, contract, migration, or creator scope; empty scope or row/scope inequality; unresolved/forked identity or live-post ref; missing/not-yet-observed/unknown/mismatched/cross-scope/forked checkpoint evidence; missing typed verification refs; invalid/forked terminal-checkpoint resolution; stale/forked close pointers; or an unresolved material late event. Show the exact blocker list. Ordinary tracker-save approval is insufficient: persist that snapshot only after a fresh single-use authorization names the exact WARM path, the exact partial-snapshot operation, and every listed blocker; otherwise return it inline and write nothing. A future checkpoint that is not yet due is still legitimately incomplete and keeps the banner—it is not evidence of failure.

### Creator Identity, Current Pointers, and Eight-Field Row

Reuse the explicitly carried opaque `creator_ref` from discovery/fit, or a creator-registry aggregate ID only when its identity link is verified. If only a raw handle/profile URL is available, generate one random `creator-<UUIDv4>` and reuse it for that unresolved lineage. A raw handle, name, URL, email, provider ID, or deterministic hash is never a `creator_ref`; do not persist the transient locator or a hidden map.

Keep one adjacent state block per scoped creator:

```yaml
creator_tracker_state:
  campaign_id: <same campaign_id>
  creator_ref: <same scoped creator_ref>
  current_identity_resolution_ref: <exact unique identity-resolution head>
  current_close_receipt_ref: null
```

Identity observations are immutable and same-scope superseding:

```yaml
identity_resolution:
  resolution_ref: identity-resolution-<UUIDv4>
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref>
  supersedes_resolution_ref: <exact prior identity-resolution head or null>
  identity_status: <resolved | unresolved>
  resolver_ref: <exact authorized identity artifact or verified registry-link ref; null when unresolved>
  verification_evidence_refs: [<refs proving resolver_ref binds this creator; empty when unresolved>]
  observed_at: <ISO-8601 timestamp>
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + identity append/pointer operation>
```

The current pointer must identify the one unsuperseded same-campaign/same-creator head. Two resolutions that supersede the same prior head, a cross-scope pointer, or a missing link is a fork and blocks action/close even if the pointer selects one branch. `resolved` requires non-null `resolver_ref` and non-empty qualified `verification_evidence_refs`; add all exact refs to the active row only when the fresh `write_authorization_ref` names the identity append, evidence append, and pointer update. Otherwise retain `unresolved`, request the transient locator again next session, and block cross-session external action and close.

Copy this active block once per `expected_creator_refs` value and keep it at **exactly eight fields**:

```yaml
campaign_id: <existing campaign identifier>
creator_ref: <creator-UUIDv4 or verified creator-registry aggregate ID>
stage: shortlisted
next_action: <single concrete action and owner>
due_at: <ISO-8601 timestamp or null>
rights_expiry: <ISO-8601 date or null>
evidence_refs: [<identity, state, receipt, and dated evidence refs>]
payment_status: not-ready
```

- `stage`: `shortlisted | contacted | negotiating | contracted | submitted | revision | approved | published | measured | closed`.
- `payment_status`: `not-ready | handoff-ready | externally-paid | not-applicable`.

Advance or roll back `stage`, or change any other active-row field, only from exact supporting refs and after a fresh authorization names the exact tracker path, creator, field, old value, and new value. For `published`, `due_at` is the next scheduled readback; otherwise it is the next campaign-owned action due date. `handoff-ready` never means paid. `externally-paid` needs external completion evidence. `not-applicable` needs terms/terminal evidence proving no obligation; it is never a substitute for unknown or overdue. None of these values sends money.

Generate each resolution/receipt/event/migration ref once from random UUIDv4 using the shown prefix. Preserve it, never recycle it, and never derive it from timestamps, handles, content, or evidence. All adjacent objects must match the tracker campaign; creator-level objects must also match the row creator. A cross-scope object is invalid, not reusable evidence.
