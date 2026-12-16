# Campaign Plan Templates

Fill-in templates for each step of [campaign-planner](../SKILL.md). This file is the index and core rules; full copy blocks live in detail files (see ## Detail Files).

Back to the repo: [skill-contract.md](../../../../references/skill-contract.md) · [state-model.md](../../../../references/state-model.md) · [CONNECTORS.md](../../../../CONNECTORS.md).

## Mode selection

- `plan-only`: §§1–9.
- `tracker-only`: §10 only, from an existing campaign ID/plan/measurement contract.
- `both`: §§1–9 followed by §10.

Copy only the blocks for the selected mode.

## Fill rules (all modes)

- Replace a bracket only with a user-provided value or compatible source-dated planning evidence.
- Unsupported required choice = `NEEDS_INPUT`; optional field = `Unknown`/omitted. Never invent a number, identity, benchmark, or fact to eliminate a placeholder.
- No universal follower bands or partner-model choice; use user-declared or compatible source-dated taxonomy (see [influencer-tiers.md](influencer-tiers.md)), else `Unknown/NEEDS_INPUT`.
- Do not invent an "industry average" or carry an undated comparator forward. Missing source/date/window/cohort → `Unknown`/`NEEDS_INPUT`; a target is a planning assumption, not measured evidence.
- §10 is a WARM execution tracker plus read-only derived views, not a campaign-plan schema or workflow runtime.

## Planning §§1–9 (summary)

Full blocks: open `references/templates-plan.md` with `muse.read`.

1. **Gather** — brand, product/service, value prop, audience; campaign ID (explicit or random `campaign-<UUIDv4>` once), type (launch/awareness/seasonal/always-on), reason, timeline, budget; constraints.
2. **Objectives** — name; primary (goal/metric/target); secondary table; SMART check; success/failure definition.
3. **Strategy** — big idea, strategy statement; audience (demo/psychographics/pain points/media behavior); key messages (primary, supporting 1–3, proof points); pillars; platform strategy (% budget); differentiation.
4. **Influencer criteria** — creator mix table (declared band, range, platform/market, taxonomy source/date, qty, role, budget %); must-have + preferred/weight + exclusions; ideal profile; relationship types.
5. **Content** — deliverables table + total; required elements (brand mention, feature/demo, CTA, disclosure, hashtags, link, promo code); creative direction (tone, visual, do's/don'ts, freedom High/Medium/Low); themes; approval chain.
6. **Timeline** — 11 key dates; 4 phases (Pre W1–2, Production W3–4, Activation W5–6, Post W7+); Gantt.
7. **Budget** — total; by category (fees, gifting, production, amplification, agency/tools, contingency, 100%); by declared band; by platform; CPM/CPE/cost-per-content only with supplied rule/anchor else `NEEDS_INPUT`.
8. **Metrics** — primary KPIs vs source-dated comparators; secondary (reach, impressions, engagement, views, clicks, promo uses, EMV); conversion (UTM visits, promo+pixel conversions, revenue, ROAS); benchmarks; cadence; measurement contract (below).
9. **Compile** — executive summary, full sections, appendix (shortlist, brief, examples, approvals, risk table), version/owner/approvals. Inline by default; save only with exact WARM authorization.

## Measurement contract (§8 lock)

Full YAML: `references/templates-plan.md` §8.

- `locked` only with exact campaign/plan binding, immutable plan version/hash, authorization, non-empty creator scope, complete checkpoint list. Else `contract_status: needs-input`, list missing, do not supply to close-eligible tracker.
- Fields: `measurement_contract_ref` (`measurement-contract-<UUIDv4>`), campaign_id, plan_ref/version/sha256, contract_version, supersedes ref, locked_at, lock_authorization_ref, baseline_ref, outcome_unit, readback_window, attribution_basis, decision_rule, decision_owner, creator_scope (ref/version/auth, non-empty duplicate-free creator_refs), required_publication_checkpoints (each `publication-checkpoint-<UUIDv4>`: campaign, creator, deliverable, type `first-observed|preregistered-readback|pre-amplification`, trigger, applicability required).
- Each checkpoint_ref unique, binds one campaign/creator/deliverable/type. Include every required instance; no global `readback` ID. One non-forked supersession head. Any change → new contract ref + explicit §10 migration; never edit locked block in place. Missing roster = open loop; tracking/close blocked until locked.

## Tracker §10 (summary)

Full spec: `references/templates-tracker-core.md`, `references/templates-tracker-receipts.md`, `references/templates-tracker-late-events.md`.

- Entry: `tracker-only` needs existing campaign_id, exact plan_ref/version/sha256, one current locked §8 contract head with non-empty scope + complete unique checkpoints. Missing/mismatched/forked → `NEEDS_INPUT`; never generate ID, reconstruct §§1–9, borrow another contract, or create placeholder evidence.
- Source of record is validated control artifacts, not Markdown. Generate as deterministic read-only projection with `projection_metadata` (authoritative false, VERIFIED|NOT_VERIFIED). YAML is compatibility view, not schema-valid; shared schema has exactly five kinds: `evidence-observation`, `measurement-contract`, `action-intent`, `action-receipt`, `cycle-retro`.
- Save: return complete snapshot inline, then fresh exact WARM authorization naming path + bounded operation. Prior approval/blanket instruction not reusable. Atomic ops (`close-creator`, `close-campaign`, `manual-reopen`, `migrate-contract-scope`) must enumerate every append/change/pointer. Missing/stale/wrong-path → return patch inline, no write.
- Campaign state: `campaign_tracker_state` with expected_creator_refs exactly equal locked scope; rows must exactly equal set. `closed` only when current_close_receipt_ref is unique non-forked current campaign-close head passing all gates. Header updates only with fresh authorization naming path, field, old→new.
- Migration: never edit locked binding in place. Append new contract version superseding prior head, then `tracker_migration` (`tracker-migration-<UUIDv4>`). Migration auth authorizes business change, not tracker write; write auth must be new, path+operation-scoped, enumerating all updates. Missing mapping/unresolved/fork/stale header blocks transitions/close.
- Banner: place exactly `PARTIAL CHECKPOINT COVERAGE — NOT CLOSE-ELIGIBLE` at top whenever any close blocker exists; show exact blocker list. Persist partial snapshot only after fresh single-use authorization naming path, operation, every blocker; else return inline, write nothing.
- Identity: reuse opaque `creator_ref`; raw handle/URL only → generate random `creator-<UUIDv4>`, never persist raw locator. One `creator_tracker_state` per creator; identity observations immutable same-scope superseding; fork blocks action/close. `resolved` needs non-null resolver + non-empty verification refs.
- Eight-field row (exactly): campaign_id, creator_ref, stage (`shortlisted|contacted|negotiating|contracted|submitted|revision|approved|published|measured|closed`), next_action, due_at, rights_expiry, evidence_refs, payment_status (`not-ready|handoff-ready|externally-paid|not-applicable`). Change only from exact refs + fresh authorization naming path, creator, field, old→new. `published` due_at = next readback. `handoff-ready` never means paid. None sends money.
- Refs: generate each resolution/receipt/event/migration ref once from random UUIDv4 with shown prefix; preserve, never recycle, never derive from timestamps/handles/content. All adjacent objects match tracker campaign; creator-level also match row creator. Cross-scope invalid.
- Publication: `publication_receipt` (`publication-receipt-<UUIDv4>`) per checkpoint observation. disclosure_status `verified|mismatch|unknown|not-applicable`; approved_match_status `verified|mismatch|unknown`. live_post_ref only when opaque ref resolvable by qualified resolver; raw URL/slug/handle/provider ID stays transient, never in tracker field. Verified needs non-null exact evidence + frozen asset + auditor + opaque live-post refs. First receipt supersedes null; later points to single current head; fork blocks both. Mismatch/removed/unresolved stays blocked, routes to creator-content-auditor.
- Terminal: `declined|cancelled|no-response` → append `checkpoint_terminal_resolution` (`checkpoint-resolution-<UUIDv4>`) instead of fabricating receipt. One head per chain; fork blocks close. Resolution auth authorizes business decision, not tracker mutation. Cannot hide observed mismatch/removed post/live obligation/unpaid commitment. Per checkpoint, close cites either verified publication head or terminal-resolution head, never neither/both.
- Creator close: `close_receipt` (`creator-close-receipt-<UUIDv4>`) only when moving to `stage: closed`, with terminal_outcome `completed|declined|cancelled|no-response|measurement-unavailable` and gates per outcome (see detail file). Close refs unique same-scope; first supersedes null, corrections supersede exact most recent historical head. Fresh write auth must name receipt append, stage change, evidence append, pointer update as one atomic `close-creator`. `closed` = no remaining campaign-owned action, not success. At close, only evidence-backed actual rate, signed rights window/expiry, measured baseline may be proposed to creator-registry with separate authorization.
- Campaign close: `campaign_close_receipt` (`campaign-close-receipt-<UUIDv4>`) only after deriving exact state from locked scope + current creator-close heads. Gates: non-forked current chains, exact creator-set equality, every creator closed with matching pointer + resolved identity + exactly one controlling object per checkpoint, no unknown/mismatch/fork/cross-scope/removed/rights/late-event blocker, measurement_report_ref covers locked §8 readback (measurement-unavailable limitations explicitly accepted, preserved not counted as measured), budget_payment_reconciliation_ref reconciles spend + payment evidence (no not-ready/handoff-ready), every row due_at null, terminal counts sum to scope count, unresolved_exceptions []. First supersedes null; later supersede exact most recent historical head. Gate fails → keep open, show banner. All pass → fresh write auth naming close append, evidence append, current_state closed, pointer update as one atomic `close-campaign`.
- Late events: one immutable `late_event_note` (`late-event-<UUIDv4>`) per exactly affected object; never insert into eight-field row. event_type `rights-revoked|rights-disputed|post-removed|late-attribution|payment-reversal|data-correction`. Decisions: `no-change` (evidence no change, all supersession/action fields null), `supersede-artifact` (non-null supersedes+replacement, replacement exists same scope/meaning, equal-or-higher authority, itself points to old head; second replacement = fork), `manual-reopen` (both supersession null, non-null action/owner/real due_at; invalidates current close use without rewriting history). If corrected evidence passes gates + no new work: append fresh same-chain close receipts, move pointers directly. If fails gate: do not append passing receipt; either record resolution action + manual-reopen or report stale/not close-eligible. Baseline stage/action per event type in detail file; latest non-forked evidence overrides baseline; event never advances stage alone. Append only under fresh path+operation-scoped write auth. Retain all history, no `reopened` stage.
- Exception queue (read-only, only when requested, explicit as_of + rights horizon): Evidence/scope blocker, Overdue (stage != closed, due_at < as_of), Published measurement due (stage == published, due_at <= as_of), Payment handoff pending (payment_status == handoff-ready), Rights expiring (rights_expiry in [as_of, as_of+horizon]). Render only queue, campaign_id, creator_ref or null, trigger date, next_action, evidence refs. Never write back, schedule/poll, or mutate without new exact authorization.

## Worked example and tips

Full text: `references/templates-examples.md`. Key rule: return useful skeleton with supplied values; mark sustainability claim/message canon, creator mix, content format, promo/attribution mechanic, rates, contingency, KPI targets, exact dates `NEEDS_INPUT` unless user supplies or compatible source-dated anchors. Do not infer micro-heavy mix, UGC focus, promo code, 10% buffer, or any other default from prompt.

## Detail Files

- [templates-plan.md](templates-plan.md) — Full §§1–9 fill-in templates (copy blocks), §8 measurement-contract YAML + checkpoint rules, §9 plan structure. Open with `muse.read` when authoring or assembling a campaign plan.
- [templates-tracker-core.md](templates-tracker-core.md) — §10 binding, projection metadata + domain mapping, save gate, campaign state, migration, banner, identity + eight-field row. Open with `muse.read` for tracker-only/both, binding checks, projection, save authorization, campaign state, migration, banner, identity, or eight-field row.
- [templates-tracker-receipts.md](templates-tracker-receipts.md) — §10 publication receipts, typed verification gate, terminal resolutions, creator close + campaign close YAML and gates. Open with `muse.read` when recording a publication receipt, terminal resolution, creator close, or campaign close.
- [templates-tracker-late-events.md](templates-tracker-late-events.md) — §10 late events, correction/manual-reopen, baseline table, read-only exception queue. Open with `muse.read` when handling a late correction, manual reopen, or exception queue.
- [templates-examples.md](templates-examples.md) — Worked example (sustainable sneaker launch) and Tips for Success. Open with `muse.read` when you need the worked example or tips.
- [influencer-tiers.md](influencer-tiers.md) — Partner-model and follower-band declaration contract (no universal ranges). Open with `muse.read` when declaring a taxonomy for §4/§7.
