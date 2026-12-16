# Campaign Tracker Late Events & Exception Queue (§10)

Detail file for [templates.md](templates.md). Open with `muse.read` when handling a late correction, manual reopen, or an exception queue.

## Material Late Event, Correction, and Manual Reopen

Append one immutable note per exactly affected object; never insert it into the eight-field row:

```yaml
late_event_note:
  event_ref: late-event-<UUIDv4>
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref, or null only for a campaign-level object>
  observed_at: <ISO-8601 timestamp>
  event_type: <allowed value>
  source_ref: <dated external evidence ref>
  affected_evidence_ref: <one exact existing same-scope object ref>
  impact: <fact, close gate, or action that may change>
  decision: <no-change | supersede-artifact | manual-reopen>
  supersedes_ref: <exact old comparable artifact/receipt ref or null>
  replacement_ref: <exact newly appended corrected artifact/receipt ref or null>
  campaign_owned_next_action: <one concrete action or null>
  action_owner: <named owner or null>
  due_at: <ISO-8601 timestamp or null>
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + append-late-event operation and any named state/pointer changes>
```

- `event_type`: `rights-revoked | rights-disputed | post-removed | late-attribution | payment-reversal | data-correction`.
- `affected_evidence_ref` identifies one existing object. Put new external evidence in `source_ref`. If multiple creator/campaign receipts are directly affected, append separately scoped notes so each pointer is singular.
- `no-change` requires evidence that no support/action changes; both supersession fields and all three action fields are null.
- `supersede-artifact` requires non-null `supersedes_ref` and `replacement_ref`. The replacement must already exist, be same campaign/creator/type/unit/window/meaning, have equal-or-higher authority, and itself point to the old current head where its schema has a supersession field. The two refs cannot be equal. A second replacement of the same head is a fork, not a selectable correction. Its three action fields are null when no work is created.
- `manual-reopen` keeps both supersession fields null and requires non-null `campaign_owned_next_action`, `action_owner`, and real `due_at`; it invalidates current close use without rewriting or superseding historical close receipts.

If a comparable corrected measurement, reconciliation, identity, checkpoint, or receipt changes close-support refs but all gates still pass and no new work exists, preserve history and append fresh same-chain creator/campaign close receipts as affected, moving pointers directly to the fresh heads without an open/reopen cycle. If corrected evidence fails a gate, do not append a passing receipt. Either record an evidence-backed campaign-owned resolution action and use `manual-reopen`, or report the tracker stale/not close-eligible until an owner supplies that resolution; never leave a known-invalid receipt presented as current.

Use this baseline only after evidence creates new campaign-owned work:

| Event type | Baseline stage | Required `next_action` baseline |
|------------|----------------|---------------------------------|
| `rights-revoked` / `rights-disputed` | `published` if the post remains live; otherwise latest supported pre-publication stage | Named rights owner resolves pause/remove/re-license scope and records evidence. |
| `post-removed` | `approved` if the frozen approved asset remains valid; otherwise `submitted`/`revision` as supported | Named content owner verifies cause and obtains restore, replacement, or authorized waiver evidence. |
| `late-attribution` | `published` until corrected §8 readback completes | Named measurement owner reruns locked readback/reconciliation. |
| `payment-reversal` | `measured` if measurement remains valid; otherwise latest supported earlier stage | Named finance/ops owner resolves reversal and records external payment evidence. |
| `data-correction` | Latest stage whose prerequisites remain supported | Named evidence owner regenerates the affected artifact/gate and records the corrected ref. |

Latest non-forked evidence overrides the baseline; an event never advances stage by itself. Append the event/evidence refs only under its fresh path-and-operation-scoped `write_authorization_ref`. For a creator-specific manual reopen, that atomic authorization must also name copying its action/owner/due date into the active row, returning the creator to the supported existing stage, and nulling its current-close pointer. For a campaign-level event (`creator_ref: null`), keep unaffected creator rows and pointers closed and carry the campaign-owned action only in this note. In both cases, any campaign `current_state: open` and `current_close_receipt_ref: null` changes must also be named; otherwise request another new authorization. Retain all historical refs and do not add a `reopened` stage. After resolution, each fresh creator close and campaign close requires its own new path+operation-scoped authorization and supersedes its most recent historical same-scope head. Every live-post, rights, payment, or other external mutation still needs separate exact approval.

## Read-Only Exception Queue

Generate only when requested, using explicit `as_of` and user-selected rights horizon. A creator may appear in multiple rows:

| Queue | Derived condition |
|-------|-------------------|
| Evidence/scope blocker | Any condition requiring the close-ineligible banner. |
| Overdue action | `stage != closed` and non-null `due_at < as_of`. |
| Published, measurement due | `stage == published` and non-null `due_at <= as_of`. |
| Payment handoff pending | `payment_status == handoff-ready`. |
| Rights expiring | Non-null `rights_expiry` falls from `as_of` through `as_of + selected horizon`. |

Render only `queue`, `campaign_id`, `creator_ref` (or null for campaign-level blockers), trigger date, current `next_action`, and existing evidence refs. This is an inline read-only projection: never write it back, schedule/poll it, or mutate state from it without a new exact authorization naming the tracker path and exact operation.
