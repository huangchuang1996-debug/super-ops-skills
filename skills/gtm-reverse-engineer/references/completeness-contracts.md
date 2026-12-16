# Channel Completeness Contracts

Mandatory on **every gather agent** (including `entity` and single-module runs).  
Orchestrator rolls contracts into `00-meta/COMPLETENESS-SCORECARD.md` and `RUN-CONFIG.completeness_contracts` **after** gather (gather agents do not race-append the shared scorecard).

## Why

Sample ≠ census. Playbook and scorecards must not imply full channel history unless proven.

## Canonical schema (emit ALL keys; do not invent extra keys)

| Key | Type | Allowed / rules |
|-----|------|-----------------|
| module | string | Exact gather module id |
| channel | string | Channel enum below |
| method | string | `web` \| `archive` \| `browser` \| `mixed` only (never `archive+web`) |
| claimed_complete | bool | **Default false.** true only if exhaustiveness proven for date_span |
| items_captured | int | Count of primary units (see unit table). Never estimate |
| date_span | object | `{"start":"YYYY-MM-DD"\|null,"end":"YYYY-MM-DD"\|null}` |
| sample_note | string | How sample was drawn |
| what_was_not_covered | string[] | Gaps; `[]` only if claimed_complete true |
| grade_of_collection | string | `A`\|`B`\|`C`\|`D` (collection quality, not claim truth) |
| login_required_surfaces | string[] | Surfaces blocked / needing login |
| blockers | string[] | from: `none`, `rate_limit`, `login_wall`, `geo`, `tooling`, `not_found`, `robots`, `other` |

### Channel enum (module → channel)

| module | channel |
|--------|---------|
| entity | entity_lock |
| press_funding | press_funding |
| product_pricing | product_pricing |
| jobs | jobs |
| social_x | x_twitter |
| social_linkedin | linkedin |
| social_instagram | instagram |
| ads | ads_libraries |
| community | community |
| seo_distribution | seo_distribution |
| youtube_interviews | youtube_interviews |

### Per-module item unit

| module | items_captured counts |
|--------|----------------------|
| entity | identity candidates documented |
| press_funding | graded articles/announcements |
| product_pricing | distinct URLs/pages fetched |
| jobs | distinct roles |
| social_* | posts/items in evidence tables |
| ads | distinct creatives/ad records |
| community | threads/posts |
| seo_distribution | URLs/hubs inventoried |
| youtube_interviews | videos listed (transcribed subset in sample_note) |

### grade_of_collection rubric

- **A** — Primary surface reachable; high recall for stated span  
- **B** — Solid public/archive sample; systematic queries; gaps listed  
- **C** — Partial/opportunistic; major surfaces thin or blocked  
- **D** — Anecdotal crumbs only  

Prefer `blockers: ["login_wall"]` over a non-schema `coverage` field.

## Markdown block

```markdown
## Completeness Contract
- module: social_x
- channel: x_twitter
- method: mixed
- claimed_complete: false
- items_captured: 48
- date_span: start=2025-04-01; end=2026-07-19
- sample_note: Public syndication + search index sample; not full status history
- what_was_not_covered: [full archive export, most RT/quote graphs, deleted posts]
- grade_of_collection: B
- login_required_surfaces: []
- blockers: [none]
```

## JSON twin (authoritative for RUN-CONFIG)

```json
{
  "module": "social_x",
  "channel": "x_twitter",
  "method": "mixed",
  "claimed_complete": false,
  "items_captured": 48,
  "date_span": {"start": "2025-04-01", "end": "2026-07-19"},
  "sample_note": "Public syndication + search index sample; not full status history",
  "what_was_not_covered": ["full archive export", "most RT/quote graphs", "deleted posts"],
  "grade_of_collection": "B",
  "login_required_surfaces": [],
  "blockers": []
}
```

## Scorecard rollup path

Two artifacts — do not conflate:

1. **Meta rollup:** `00-meta/COMPLETENESS-SCORECARD.md` + `RUN-CONFIG.completeness_contracts[]`  
2. **Channel scorecards** (analyze): e.g. `SOCIAL-PLATFORM-SCORECARD.md` — must **open with** that channel’s contract summary + non-extrapolation note  

### Owner

- Gather agents: write contract into module evidence file + return `completeness_contract` JSON  
- **Orchestrator (post-gather):** merge all contracts, write scorecard table, update RUN-CONFIG  
- Gather agents must **not** parallel-append the shared scorecard  

### Orchestrator algorithm

1. Collect contracts from every enabled gather module (including entity, single-module runs)  
2. Validate keys/enums; `claimed_complete` boolean  
3. Write `RUN-CONFIG.completeness_contracts`  
4. Write `COMPLETENESS-SCORECARD.md`  
5. **QA fail** if any enabled gather module missing contract (`scripts/validate_run.py --phase post_gather`)  

### COMPLETENESS-SCORECARD template

```markdown
# Completeness scorecard

| module | channel | method | claimed_complete | items | date_span | grade | blockers |
|--------|---------|--------|------------------|-------|-----------|-------|----------|
| social_x | x_twitter | mixed | false | 48 | 2025-04-01→2026-07-19 | B | none |

## Rollup notes
- claimed_complete true: none
- grade C/D channels: …
- Login/tooling blockers: …
- Playbook constraint: no full-channel census when claimed_complete=false
```

## Rules

1. Default `claimed_complete: false`  
2. true only if method provably exhausts channel for span (rare)  
3. Never invent `items_captured` or engagement  
4. Analyze/playbook: if contract thin, hedge; ban "all posts" / "full history" unless claimed_complete true  
