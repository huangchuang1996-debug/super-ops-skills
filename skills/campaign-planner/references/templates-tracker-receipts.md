# Campaign Tracker Receipts (§10 — Publication, Terminal, Close)

Detail file for [templates.md](templates.md). Open with `muse.read` when recording a publication receipt, a terminal non-applicability resolution, a creator close, or a campaign close.

## Publication Receipt and Typed Verification Gate

Append a receipt for each observation of an exact checkpoint from the current locked contract:

```yaml
publication_receipt:
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref as the checkpoint and row>
  checkpoint_ref: <exact unique checkpoint_ref from the current locked contract>
  receipt_ref: publication-receipt-<UUIDv4>
  supersedes_receipt_ref: <exact current head for this campaign/creator/checkpoint or null>
  live_post_ref: <opaque qualified-resolver-backed live-post ref or unknown>
  live_post_resolver_ref: <exact qualified resolver/artifact ref or null>
  observed_at: <ISO-8601 timestamp>
  live_snapshot_ref: <dated screenshot/platform export or unknown>
  observation_source_ref: <exact user-supplied or qualified-tool observation ref>
  approved_asset_ref: <frozen approved asset/caption version or unknown>
  approved_asset_audit_ref: <exact creator-content-auditor approval ref or null>
  disclosure_status: unknown
  disclosure_evidence_ref: null
  approved_match_status: unknown
  approved_match_evidence_ref: null
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + append-publication-receipt/evidence operation>
```

- `disclosure_status`: `verified | mismatch | unknown | not-applicable`.
- `approved_match_status`: `verified | mismatch | unknown` for live media, caption, claims, CTA, and all approved elements.

Refs other than the new `receipt_ref` must already be supplied by the user, carried from authorized artifacts, or observed through a qualified connector; never invent them. `live_post_ref` is saved only when it is an opaque object/artifact ref that `live_post_resolver_ref` can resolve to this exact post. A raw/canonical URL, slug, shortcode, handle, provider post ID, or deterministic hash remains transient lookup input: never put it in any tracker field (including `live_post_ref`, `observation_source_ref`, or `evidence_refs`) or a hidden map; if no qualified opaque ref exists, use `live_post_ref: unknown` and `live_post_resolver_ref: null`. `disclosure_status: verified | mismatch | not-applicable` requires a non-null exact `disclosure_evidence_ref`; `not-applicable` additionally requires evidence of no disclosure obligation. `approved_match_status: verified | mismatch` requires a non-null exact `approved_match_evidence_ref`, a non-unknown frozen `approved_asset_ref`, non-null `approved_asset_audit_ref`, and non-unknown opaque live-post ref, resolver, live snapshot, plus observation source. Thus `approved_match_status: verified` can never coexist with an unknown/unresolved `live_post_ref` or `approved_asset_ref: unknown`. Missing evidence stays `unknown`.

The first receipt for the `(campaign_id, creator_ref, checkpoint_ref)` chain uses `supersedes_receipt_ref: null`; every later one points to that tuple's exact single current head. Missing/cyclic/cross-scope links or two receipts superseding the same head create a fork and block both branches. Close uses only the unique unsuperseded head. A later evidence-backed verified receipt may supersede an initial unknown without deleting history. Append the receipt and row evidence only after its fresh exact `write_authorization_ref`; it may cover both only when the bounded operation names both changes. A mismatch, removed/private post, unresolved raw locator, or changed live asset stays blocked and routes to [creator-content-auditor](../../../../influencer/activate/creator-content-auditor/SKILL.md); the tracker never edits the post or starts amplification.

## Terminal Checkpoint Non-Applicability Resolution

`declined`, `cancelled`, or `no-response` may make an unfulfilled publication checkpoint inapplicable. Do not fabricate a publication receipt. Append this evidence-backed alternative head for each such checkpoint:

```yaml
checkpoint_terminal_resolution:
  resolution_ref: checkpoint-resolution-<UUIDv4>
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref>
  checkpoint_ref: <exact checkpoint from the current locked contract>
  supersedes_resolution_ref: <exact prior resolution head for this tuple or null>
  terminal_outcome: <declined | cancelled | no-response>
  resolution_status: not-applicable
  resolved_at: <ISO-8601 timestamp>
  resolution_authorization_ref: <exact authorized terminal decision/cadence-stop ref>
  evidence_refs: [<decline, cancellation, cadence-stop, and no-obligation evidence>]
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + append-terminal-resolution/evidence operation>
```

The same-scope chain must have one head; a fork blocks close. `resolution_authorization_ref` authorizes the terminal business decision; it does not authorize a tracker mutation, which requires the separate fresh `write_authorization_ref`. A resolution cannot hide an already observed mismatch, removed post, live obligation, or unpaid commitment. `completed` never uses it. `measurement-unavailable` still requires verified publication heads for fulfilled deliverables. For each checkpoint, creator close must cite either its unique verified publication head or its unique terminal-resolution head, never neither or both for the same unresolved obligation.

## Creator Close Receipt and Gate

Append beside the creator only when moving to `stage: closed`:

```yaml
close_receipt:
  campaign_id: <same campaign_id>
  creator_ref: <same creator_ref>
  receipt_ref: creator-close-receipt-<UUIDv4>
  supersedes_receipt_ref: <exact most recent historical creator-close head or null>
  terminal_outcome: <completed | declined | cancelled | no-response | measurement-unavailable>
  closed_at: <ISO-8601 timestamp>
  identity_resolution_ref: <exact current resolved identity head>
  checkpoint_receipt_refs: [<controlling verified publication heads>]
  checkpoint_terminal_resolution_refs: [<controlling allowed non-applicability heads>]
  measurement_readback_ref: <exact §8 readback/accepted limitation ref or null>
  rights_evidence_ref: <exact signed rights/no-obligation ref or null>
  payment_evidence_ref: <exact external-paid/no-obligation ref or null>
  terminal_evidence_refs: [<outcome-specific evidence refs>]
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + atomic close-creator transaction>
```

Minimum gates:

| Terminal outcome | Evidence required before close |
|------------------|--------------------------------|
| `completed` | Resolved identity; every checkpoint has its current verified publication head; contracted deliverables were approved/fulfilled; exact measured §8 readback, signed rights scope/expiry, and external-paid/not-applicable evidence exist. No terminal checkpoint resolution is allowed. |
| `declined` | Explicit decline, no commitment/obligation, and a current terminal-resolution head for every unfulfilled checkpoint. Silence is not decline. |
| `cancelled` | Authorized cancellation/effective date, resolved deliverable/rights/payment obligations, and current receipt or terminal-resolution coverage for every checkpoint as applicable. |
| `no-response` | Approved cadence and wait/stop condition ended, no follow-up/other obligation remains, and a current terminal-resolution head covers every unfulfilled checkpoint. |
| `measurement-unavailable` | Resolved identity and verified publication heads for fulfilled checkpoints; unusable source evidence; explicit §8 decision-owner acceptance; resolved rights/payment. |

Every close ref is unique and same-scope. The first creator close uses `supersedes_receipt_ref: null`; every correction/reclose supersedes the exact most recent historical creator-close head, including after manual reopen. A fork blocks all branches. The fresh `write_authorization_ref` must name the close-receipt append, `stage: closed`, `next_action`, `due_at`, evidence append, and `creator_tracker_state.current_close_receipt_ref` update as one atomic `close-creator` transaction; anything omitted needs a different new authorization. Apply them only after the gate passes. On a separately authorized manual reopen set the pointer to null but retain historical heads. A close pointer that is not the unique head is stale and blocks campaign close. `closed` means no remaining campaign-owned action, not success.

At close, do not promote the tracker wholesale. With separate authorization, only evidence-backed actual rate, signed rights window/expiry, and measured performance baseline may be proposed to [creator-registry](../../../../protocol/creator-registry/SKILL.md).

## Campaign Close Receipt and Gate

Append only after deriving exact state from the locked scope and current creator-close heads:

```yaml
campaign_close_receipt:
  campaign_id: <same campaign_id>
  receipt_ref: campaign-close-receipt-<UUIDv4>
  supersedes_receipt_ref: <exact most recent historical campaign-close head or null>
  creator_scope_ref: <exact current locked non-empty scope ref>
  measurement_contract_ref: <exact current locked contract head>
  closed_at: <ISO-8601 timestamp after latest supporting evidence>
  creator_close_receipts:
    - creator_ref: <exact scoped creator_ref>
      receipt_ref: <that creator state’s exact current close head>
  terminal_counts:
    completed: <count>
    declined: <count>
    cancelled: <count>
    no-response: <count>
    measurement-unavailable: <count>
  measurement_report_ref: <dated performance/final report and §8 readback ref>
  budget_payment_reconciliation_ref: <dated actual-budget/payment reconciliation>
  unresolved_exceptions: []
  write_authorization_ref: <fresh exact WARM approval binding this tracker path + atomic close-campaign transaction>
```

The campaign gate passes only when:

1. The plan/contract/migration chains are non-forked and current; creator scope is locked, non-empty, and duplicate-free; header, rows, contract checkpoints, and `creator_close_receipts` have exact creator-set equality. Each mapping uses that creator's unique current close head once—no ref reuse.
2. Every creator is `closed`, its state pointer matches its close head, identity head is resolved, and every contract checkpoint has exactly one applicable controlling object: a typed verified publication head, or an allowed terminal-resolution head consistent with that creator's terminal outcome. Mixed terminal outcomes are valid evidence states, not campaign success.
3. No unknown/mismatch, chain fork, cross-scope object, removed/private post, rights issue, unresolved material late event, or other close blocker remains.
4. `measurement_report_ref` covers the locked §8 campaign readback. Each `measurement-unavailable` limitation is explicitly accepted by the §8 decision owner and preserved, not counted as measured.
5. `budget_payment_reconciliation_ref` reconciles planned/actual spend and every creator's payment evidence. No row is `not-ready` or `handoff-ready`; each is evidence-backed `externally-paid` or `not-applicable`.
6. Every row has `due_at: null`; no campaign-owned exception remains; terminal counts derive from the mapped close heads, sum exactly to the non-zero scope count, and `unresolved_exceptions` is exactly `[]`.

The first campaign close has `supersedes_receipt_ref: null`; every later correction/reclose supersedes the exact most recent historical campaign-close head, even after a manual reopen. A fork blocks close. If a gate fails, keep `current_state: open`, do not append a partial close receipt, and show the banner. When all gates pass, the fresh `write_authorization_ref` must name the campaign-close append, campaign-evidence append, `current_state: closed`, and `current_close_receipt_ref` update as one atomic `close-campaign` transaction; apply only those named changes.
