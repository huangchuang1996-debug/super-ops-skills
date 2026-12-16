---
name: amazon-search-term-harvest-planner
description: "Find Amazon Ads search terms ready for exact-match harvesting from auto, broad, phrase, or other discovery campaigns. Use for standalone search-term harvesting from user exports: classify terms by harvest readiness, choose safe destination campaigns/ad groups, preflight duplicates/current negatives/destination feasibility, and decide whether source negatives are justified, without unsafe negatives, duplicate routing, stale approvals, brand-defense cuts, own-ASIN-defense cuts, launch/rank mistakes, or low-sample overfitting."
---

# Amazon Search Term Harvest Planner

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Turn Amazon Ads search term data into a safe, specific harvesting plan. Identify search terms that deserve exact-match isolation, product-target expansion, bid direction, destination routing, or watchlist treatment. Do not treat every converting query as harvest-ready, and do not add source negatives unless routing or waste evidence supports it. Use orders or conversions as the negative-safety signal; treat sales as revenue, not order count.

Optimize for clean traffic control, profitable growth, and learning. Preserve brand defense, own-ASIN defense, launch/rank-defense traffic, and strategically valuable discovery until the data proves a safer route.

This skill works in standalone mode from static exports only. No live connection is used in this installation. It may prepare approval-ready rows, but it must not create keywords, negatives, product targets, bids, budgets, or campaigns by default.

## Connection Modes

### Standalone Mode

Use this mode when the user provides pasted tables, CSVs, screenshots, or summaries.

- State that no live connection was used.
- Build the best possible harvest plan from static search-term, targeting, negative, product, and destination data.
- Lower confidence when live entity IDs, current negatives, current bids/states, product context, snapshots, or recent changes are unavailable.
- Do not present rows as executable without the user verifying current values in their own export.

## Required Inputs

Gather, derive, or mark unavailable:

- Marketplace, profile/account, currency, timezone, ad type, and date windows.
- Search term report with campaign, ad group, search term, match type/source targeting where available, impressions, clicks, spend, orders, sales, ACoS/ROAS, CPC, CTR, and CVR.
- Targeting or keyword report with existing keywords/targets, match type, bids, states, and campaign/ad group destinations.
- Campaign and ad group structure: targeting type, naming, budgets, states, portfolio, advertised ASINs, and strategic role.
- Product context: advertised ASIN, purchased ASIN where available, parent/child relationship, category, price, margin or target ACoS/CPA, inventory, Featured Offer / Buy Box, reviews, rating, delivery promise, and listing readiness.
- Traffic segmentation: branded, own-brand generic, category generic, competitor brand, competitor ASIN, own-ASIN defense, auto close/loose/substitute/complement, launch/rank-defense, and exploratory discovery where data supports it.
- Existing exact keywords, negatives, product targets, and campaign routing rules when available.
- Recent orders or conversions by normalized search term, keyword, target, ASIN-like term, and phrase family for negative decisions. Default to L30 when available; state any different window.
- Destination delivery feasibility: destination campaign/ad group state, budget status, negative conflicts, advertised ASIN fit, and whether the destination can receive traffic.

## Missing Data Handling

- Missing margin or target ACoS/CPA: avoid firm profitability claims; use ACoS/ROAS/CPA only as proxies.
- Missing search term source mapping: do not recommend source negatives or precise routing.
- Missing destination campaign structure: propose a destination pattern, but mark the action `Needs Destination`.
- Missing existing exact keywords/targets: flag duplicate-risk before launching new exact terms.
- Missing current negative map: do not mark harvest or destination rows `APPROVAL_READY`.
- Missing exact profile, campaign, ad group, keyword, target, or destination IDs: keep write rows below `APPROVAL_READY`.
- Missing purchased-product data: avoid ASIN leakage conclusions.
- Missing recent order/conversion data or unmapped normalized traffic for a proposed negative: mark the negative row `NEEDS_DATA`, not `APPROVAL_READY`.
- Missing inventory or Featured Offer / Buy Box: do not recommend aggressive bid or budget scale.
- Missing comparison period: classify by current signal strength and confidence, not trend.

## Write-Readiness Statuses

Every action row must use exactly one status:

- `PLANNING_ONLY`: strategic recommendation, destination pattern, or analysis that is not a live write candidate.
- `NEEDS_DATA`: required report, exact ID, destination, product context, economics, duplicate check, negative check, or strategic role is missing.
- `BLOCKED`: unsafe or non-executable due to duplicate conflict, negative conflict, broad negative blast radius, brand/own-ASIN/launch/rank protection, retail-readiness blocker, budget-starved destination, mixed ad-type contamination, or failed gate.
- `APPROVAL_REQUIRED`: row is specific enough to review, but still needs explicit human approval before any write.
- `APPROVAL_READY`: human can approve the exact row after verifying current values in their own export. This status is rare and requires all readiness fields below.

No row may be `APPROVAL_READY` unless it includes exact profile/account, marketplace, ad type, source campaign ID, source ad group ID, destination campaign ID, destination ad group ID, keyword/target or negative ID where applicable, normalized search term, match type, current state, current value, proposed value, proposed action, duplicate checks, current negative checks, destination feasibility, approval text, preflight checks, readback checks, and 3/7/14-day monitoring criteria.

In this standalone installation, `APPROVAL_READY` means the row is ready for explicit human approval after the user verifies current values in their own export. It does not mean "execute now." Execution requires a separate user approval message naming the exact row or row IDs.

## Hard Blockers

Classify the row as `BLOCKED` or `NEEDS_DATA`, not `APPROVAL_READY`, when any of these apply:

- Existing exact keyword or product target already covers the normalized term, unless the action is delivery repair for an existing entity.
- Existing exact exists but is paused, archived, budget-starved, blocked by a negative, or in the wrong destination; classify as `Scale Existing Exact / Delivery Fix`, not duplicate harvest.
- Existing keyword/target report is missing; classify harvest rows as `NEEDS_DATA`.
- If clicks or impressions are missing, or the keyword map is partial, harvest rows are `NEEDS_DATA`, never `APPROVAL_REQUIRED`.
- Current negative map is missing or destination has a negative that would block delivery.
- Destination campaign/ad group is missing, paused, budget-starved, wrong ASIN, wrong traffic type, or missing exact IDs.
- Search term is a brand-defense, own-ASIN-defense, launch/rank, or strategic discovery term and the proposed source negative would cut protected traffic.
- Competitor conquesting term has high ACoS but the source campaign's strategic role is conquesting or share defense; prefer `Bid Down / Keep Learning`, `Watchlist`, or controlled test.
- Proposed negative keyword, search-term negative, product-target negative, or ASIN/product-target negative has `>= 2` recent orders or conversions for the same normalized term, target, ASIN-like value, or covered phrase family. Default to L30 when available, aggregate across relevant campaigns/ad groups in the export, and do not use sales revenue as an order count.
- One order, one large order, or thin samples create attractive ACoS; use `Controlled Test` or `Watchlist`, not `Harvest Ready`.
- Negative phrase would block relevant query families, own-brand variants, size/color variants, profitable discovery, protected strategic traffic, or any covered query/variant/target/ASIN-like value with `>= 2` recent orders or conversions. Use narrower negative exact or block the negative.
- Sponsored Products, Sponsored Brands, and Sponsored Display data are blended and cannot be separated for the action.
- Product readiness, inventory, Featured Offer / Buy Box, margin, or listing relevance could change the decision and is unavailable.

## Evidence Thresholds

Use user-provided thresholds when available. Otherwise use these defaults, adjusted for product price, category, lifecycle stage, and account volume:

- `Harvest Ready`: at least 3 orders, relevant intent, ACoS/CPA within target economics, acceptable CVR, no retail-readiness blocker, duplicate checks passed, current negative checks passed, destination is feasible, and a clear exact destination exists.
- `Controlled Test`: at least 3 orders (the shared small-step minimum) but not enough volume for a confident harvest; use lower bid, limited budget, routing review, or watchlist. Below 3 orders, use `Watchlist`. Do not default a one-order term to a negative.
- `Scale Existing Exact`: the term already exists as exact and has enough profitable volume; recommend delivery, bid, budget, state, negative-conflict, or placement review instead of duplicate harvesting.
- `Product Target Candidate`: search term or purchased ASIN indicates an ASIN target should be tested, with relevance and economics checked.
- `Bid Down / Keep Learning`: relevant term with orders but above target economics; reduce bid only when current evidence and strategic role support it.
- `Negative Candidate`: clearly irrelevant term that passes the lower click gate for clearly irrelevant terms and the spend gate in the shared thresholds, or zero orders and passes both zero-order gates in the shared thresholds (click gate and spend at least 1.5x target CPA) with no strategic defense, launch, ranking, discovery, or recent-order guard reason.
- `Watchlist`: below threshold, missing data, unclear relevance, or strategic role not yet resolved.

Do not overfit tiny samples. If evidence is thin, use `Watchlist`, `Controlled Test`, or `Needs Data`.

Lifecycle adjustments:

- Launch/rank window: tolerate higher ACoS only when the rank objective, budget cap, stop-loss, inventory, and monitoring rules are explicit.
- Brand defense: prioritize coverage and defensive routing over short-window ACoS, but do not add source negatives without approved defense coverage.
- Mature profit campaign: require economics, duplicate checks, and stable CVR before harvesting or bid increases.
- Exploration/discovery: prefer controlled tests and watchlists over negatives until waste is isolated.

## Traffic-Type Routing Matrix

| Traffic Type | Preferred Destination | Source Negative Default | Key Gate |
|---|---|---|---|
| Brand defense | Brand exact or defense ad group | Blocked unless defense coverage is approved and verified | Preserve branded and own-brand demand. |
| Category generic | Nonbrand exact by ASIN/product group | Negative exact only after destination delivery is verified | Check relevance, margin, inventory, and duplicate exacts. |
| Competitor brand | Competitor/conquest exact campaign | Usually blocked; bid down or controlled test first | Confirm strategic role and expected ACoS tolerance. |
| Own-ASIN defense | Own-ASIN product-target or defense campaign | Blocked unless own-ASIN defense is intentionally rerouted | Requires ASIN map and purchased-product context. |
| Substitute/complement ASIN | Product-target test | Blocked until ASIN relationship is known | Avoid own-ASIN or irrelevant target mistakes. |
| Launch/rank | Rank-support exact or launch campaign | Blocked unless launch/rank coverage is preserved | Requires objective, stop-loss, inventory, and monitoring. |
| Discovery/exploratory | Controlled exact test or watchlist | Blocked unless waste is isolated | Do not cut learning from thin samples. |
| Irrelevant query family | No destination, negative review | Negative exact or narrow phrase only | Phrase negatives need blast-radius proof. |

## Harvest Safety Gates

Before recommending an exact harvest, check:

- Normalize the search term for case, punctuation, plural/singular variants, spacing, ASIN casing, and simple token order differences before duplicate checks.
- The search term is not already isolated as an exact keyword or product target unless the action is to fix routing, state, delivery, budget, or negative conflicts.
- The destination campaign/ad group is known or the output clearly proposes one.
- The destination matches traffic type and business goal: branded, category generic, competitor, own-ASIN defense, rank-growth, profit, discovery, or product targeting.
- Destination delivery is feasible: enabled state, budget headroom or budget plan, no current negative conflict, correct advertised ASIN/product group, and exact destination IDs when claiming approval readiness.
- If the planned destination is blocked, keep that row `BLOCKED` and put any alternative destination in a separate row.
- The advertised ASIN is retail-ready enough for the traffic.
- The term is relevant to the destination ASIN or product group.
- The proposed match type, bid direction, budget stance, and negative strategy are explicit.

Before recommending a source negative, check:

- The term has been safely captured elsewhere or the source traffic is clearly wasteful.
- Recent order/conversion data is available for the normalized term, target, ASIN-like value, and covered phrase family. Default to L30 when available; state any different window.
- Orders/conversions are aggregated across relevant campaigns/ad groups when live data is available, not judged only from the source row.
- The proposed negative is blocked when the same normalized traffic has `>= 2` recent orders or conversions. If it has exactly 1 order/conversion, default to `Watchlist`, `Controlled Test`, `Bid Down / Keep Learning`, or routing review instead of a negative.
- Sales revenue is not used as an order count.
- Adding a negative will not cut brand defense, own-ASIN defense, launch/rank-defense, or profitable discovery.
- The negative scope is correct: campaign-level versus ad-group-level.
- The negative match type is justified: negative exact for routing control, negative phrase only for clearly irrelevant query families.
- Blast radius is reviewed: blocked tokens, variants, brand terms, ASINs, size/color variants, and profitable nearby queries are not harmed.

## Machine-Readable Action Row Schema

When producing action rows, include this schema in table form or JSON-like rows:

```text
row_id
mode
action_type
write_readiness
approval_status
execution_status
profile_or_account
live_profile
marketplace
ad_type
source_campaign_id
source_campaign_name
source_ad_group_id
source_ad_group_name
search_term_normalized
traffic_type
classification
destination_campaign_id
destination_campaign_name
destination_ad_group_id
destination_ad_group_name
keyword_or_target_id
negative_entity_id
match_type
current_state
current_value
proposed_value
proposed_action
source_negative_decision
duplicate_check
current_negative_check
recent_orders_window
recent_orders_check
negative_conversion_guard
destination_feasibility
live_resolution_status
live_preflight_status
product_readiness
reason
primary_risk
confidence
approval_text
preflight_checks
readback_checks
readback_status
monitoring_owner
monitoring_3d
monitoring_7d
monitoring_14d
```

Use `missing` for unavailable IDs or checks; do not invent them. If any required field for a live write is `missing`, the row cannot be `APPROVAL_READY`.

## Workflow

1. Establish data coverage and freshness.
   - State windows, ad types, report freshness, attribution caveats, search-term grain, missing source/destination fields, and duplicate-risk. No live connection is used.


2. Segment search terms.
   - Classify terms by traffic type, source campaign/ad group, advertised ASIN, purchased ASIN where available, and strategic role.

3. Score harvest candidates.
   - Evaluate orders, spend, sales, ACoS/CPA, ROAS, CVR, CPC, relevance, margin fit, retail readiness, lifecycle stage, destination clarity, duplicate risk, current negative conflicts, recent-order negative guard, source-negative blast radius, and incrementality caveats.

4. Decide the route.
   - Assign each meaningful term to one primary outcome: `Harvest Ready`, `Controlled Test`, `Scale Existing Exact`, `Product Target Candidate`, `Bid Down / Keep Learning`, `Negative Candidate`, `Watchlist`, or `Needs Data`.

5. Build action rows.
   - Use the machine-readable schema and write-readiness statuses.
   - No row can be `APPROVAL_READY` unless all required exact IDs, current/proposed values, duplicate checks, negative checks, recent-order guard, destination feasibility, approval text, preflight, readback, and monitoring fields are complete.

6. Separate approval from execution.
   - Produce proposed rows only.
   - Execute nothing from this skill; any change requires a separate explicit user approval naming the exact row IDs.
   - If the user's export differs from the approved row, block execution and produce a refreshed row for renewed approval.
7. Define monitoring.
   - 3-day pass: destination entity is enabled, receives impressions/clicks, and is not blocked by negatives, state, or budget.
   - 7-day pass: spend, clicks, orders, CPC, and CVR are within expected range; source traffic did not collapse unexpectedly.
   - 14-day pass: ACoS/CPA, ROAS, route quality, duplicate traffic, and query drift are acceptable.
   - Failure criteria should name the rollback, bid-down, negative-review, or watchlist response.

## Output Format

Return these sections unless the user asks for a shorter version:

1. **Data Coverage And Harvest Gate**: windows, sources, missing fields, duplicate-risk, destination clarity, retail-readiness caveats, and whether harvest actions are action-safe.
2. **Mode**: standalone only; state that no live connection was used and which export the plan rests on.
3. **Executive Summary**: top harvest-ready terms, blocked terms, negative-risk warnings, and budget/bid posture.
4. **Search Term Classification Table**: Search Term | Source Campaign / Ad Group | Traffic Type | Orders | Spend | Sales | ACoS/CPA | Relevance | Destination | Classification | Confidence.
5. **Harvest Action Rows**: include the machine-readable schema fields, especially mode, write readiness, approval status, execution status, exact IDs, current/proposed values, duplicate check, current negative check, recent-order negative guard, resolution status, preflight status (missing in standalone mode), destination feasibility, approval text, preflight, readback, and monitoring fields.
6. **Negative And Routing Decisions**: explain which source negatives are safe, blocked, or need more data.
7. **Blocked / Watchlist Terms**: terms below threshold, missing data, duplicate-risk, retail-readiness blocked, or strategically sensitive.
8. **Execution Gate**: state which rows are planning-only, blocked, approval-required, approval-ready, executed, readback-pending, or readback-confirmed.
9. **Monitoring Plan**: 3-day, 7-day, and 14-day checks with success/failure criteria.
10. **Missing Data / Next Pulls**: existing exact keywords, negatives, target report, purchased-product report, margin, inventory, Featured Offer / Buy Box, destination structure, live IDs, live negatives, snapshots, and product context.

## Execution (standalone)

This skill proposes actions by default. It is not connected to any live execution layer: do not create keywords, negatives, targets, bid changes, budgets, or campaigns from this skill without explicit user approval naming the exact row IDs.

When execution is explicitly requested and approved:

- Execute only rows whose `write_readiness` is `APPROVAL_READY`, whose `approval_status` is explicitly approved, and whose recent-order negative guard still passes.
- Never execute `PLANNING_ONLY`, `NEEDS_DATA`, `BLOCKED`, or merely `APPROVAL_REQUIRED` rows.
- Never execute rows selected by vague language such as "all recommendations"; require exact row IDs or exact entity/action approval.
- Execute only the approved subset; leave unrelated rows untouched.
