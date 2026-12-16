# Module catalog, dependencies, done-when

All modules are **parameterized by target entity**. No fixed company names.

**Scorecard is not a module** — it is the post-gather rollup phase.

**Depth vs modules:** module list = what runs; depth = effort / whether to attempt browser enrich after confirm.

## Presets → module ids

| Preset | modules_resolved |
|--------|------------------|
| quick | entity, product_pricing, press_funding, analyze, verify |
| standard | all gather + analyze, verify, playbook |
| full / max | same as standard |

Always prepend `entity` if missing when any other module is enabled (`init_run.py`).

## Gather modules

### entity
- **Need:** target name/URL
- **Does:** resolve official site, brand names, founders if public, social handle candidates, careers URL
- **Outputs:** `01-entity/COMPANY-LOCK.md` (required); optional FOUNDERS/TIMELINE stubs
- **Done-when:** single entity locked OR multi-match documented awaiting user; contract emitted (`channel=entity_lock`)
- **Web recipes:** homepage, /about, /pricing, /careers, site search for brand; LinkedIn company search; YC/Crunchbase search by name
- **Depends on:** none

### press_funding
- **Outputs:** `02-raw-evidence/web/PRESS-FUNDING-RAW.md`; funding claims file if material
- **Done-when:** contract + ≥0 graded items (0 OK with blockers/not_found); chronology attempted
- **Web recipes:** `"{brand}" funding`, `"{brand}" launches`, site:techcrunch.com, etc.
- **Depends on:** entity recommended

### product_pricing
- **Outputs:** `02-raw-evidence/product-pricing/*`
- **Done-when:** tried pricing/product/enterprise paths; packaging notes or explicit not_found
- **Web recipes:** `{origin}/pricing`, `/enterprise`, `/affiliates`, `/customers`, curl homepage nav
- **Depends on:** entity

### jobs
- **Outputs:** `02-raw-evidence/jobs-hiring/*`
- **Done-when:** careers URL probed; role sample or not_found
- **Web recipes:** `{origin}/careers`, Greenhouse/Ashby/Lever search by brand
- **Depends on:** entity

### social_x
- **Outputs:** `02-raw-evidence/social/X-*.md`, table rows
- **Done-when:** handles from lock queried via archive/web; contract with items_captured
- **Web recipes:** syndication/public profile APIs, `site:x.com/{handle}`, web_search
- **Browser escalate:** only if enrich confirmed AND public sample empty/blocked
- **Depends on:** entity

### social_linkedin
- **Outputs:** `02-raw-evidence/social/LINKEDIN-*.md`
- **Done-when:** company URL probed; contract (login_wall common)
- **Browser escalate:** if public HTML insufficient and enrich confirmed
- **Depends on:** entity

### social_instagram
- **Outputs:** `02-raw-evidence/social/INSTAGRAM-*.md`
- **Done-when:** profile identity + sample or blocker contract
- **Browser escalate:** login wall + enrich confirmed
- **Depends on:** entity

### ads
- **Outputs:** `02-raw-evidence/ads/*`
- **Done-when:** ad library queries run with brand/domain tokens from lock; creatives counted or UI blocked documented
- **Web recipes:** Meta Ad Library query by name/domain; Google ads transparency if reachable
- **Depends on:** entity

### community
- **Outputs:** `02-raw-evidence/community-reddit/*`
- **Done-when:** reddit/site queries listed; thread count in contract
- **Web recipes:** `site:reddit.com "{brand}"`, product-name variants
- **Depends on:** entity

### seo_distribution
- **Outputs:** `02-raw-evidence/traffic-seo/*`, app-reviews if relevant
- **Done-when:** nav/blog/docs/PH/affiliate surfaces tried
- **Depends on:** entity

### youtube_interviews
- **Outputs:** `02-raw-evidence/youtube/*`
- **Done-when:** search list written; transcripts best-effort
- **Depends on:** entity

## Synthesis modules

### analyze
- **Depends on:** ≥1 gather with evidence
- **Rule:** only write dimensions supported by evidence (see map below)
- **Skip** empty analyses with UNKNOWN stub if needed

#### Channel-only analyze scope map

| Enabled gathers (examples) | Prefer analysis files |
|----------------------------|------------------------|
| social_* only | SOCIAL-PLATFORM-SCORECARD (+ thin positioning if enough) |
| ads only | ADS-WHAT-WORKS |
| product_pricing + entity | FUNNEL-AND-MONETIZATION (thin), POSITIONING slice |
| jobs only | HIDDEN-GTM-SIGNALS hiring section only |
| full gather | full analysis suite as evidence allows |

### verify
- ADVERSARIAL-REVIEW, CLAIM-AUDIT, CONFIDENCE-MAP, GAPS
- **Depends on:** analyze or substantial raw

### playbook
- `04-playbook/*` per playbook-chapters.md
- **Depends on:** analyze; verify recommended (warn if missing)

## Composition rules

1. Always run `entity` before channel modules when handles/URLs unknown.
2. Single-channel user ask → `entity` + channel + rollup + scoped analyze; playbook only if asked.
3. `full`/`standard` → all gather + analyze + verify + playbook.
4. Browser enrich is a **collector capability**, not a module id.
