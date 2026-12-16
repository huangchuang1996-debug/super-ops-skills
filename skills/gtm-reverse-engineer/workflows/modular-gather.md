# Modular gather task blurbs

Concatenate with `references/agent-prompt-templates.md` RULES and done-when from `references/modules.md`.

## Universal (every gather, including single-module / inline)

1. Emit full canonical Completeness Contract (all keys).  
2. `claimed_complete: false` unless exhaustiveness proven.  
3. Write contract markdown into the module’s primary evidence file.  
4. Return `completeness_contract` JSON to the orchestrator — **do not** append COMPLETENESS-SCORECARD.md yourself.  
5. Single-channel asks still require contracts for `entity` and every enabled channel module.  

## entity
Resolve and lock a single legal/product identity for {{target}}. Official site, alternate names, social handle candidates, careers URL. Write COMPANY-LOCK.md. Do not proceed on multi-match without user confirmation in RUN-CONFIG. Contract: channel=entity_lock, items_captured=identity candidates.

## press_funding
Public press + funding claims for locked entity only. Chronology table. Grade each metric. Completeness: outlets searched, date span, items_captured=articles.

## product_pricing
Fetch official pricing/product/enterprise/affiliate pages via HTTP. Packaging matrix. Completeness: pages found vs paths tried.

## jobs
Careers/jobs boards. Role families and geo. Completeness: boards queried, role count.

## social_x
Handles from COMPANY-LOCK. Archives/syndication/web first. Completeness: items_captured, date_span, claimed_complete false unless proven.

## social_linkedin
Company page posts/about. Contract channel=linkedin; blockers if login wall. Browser only if enrich confirmed and public HTML insufficient.

## social_instagram
Official IG. Contract channel=instagram; claimed_complete false unless proven. Web mirrors first; browser under caps if confirmed.

## ads
Ad library queries using entity brand/domain tokens from lock (**not** hardcoded brands). Creative angles; no ROAS invention. Completeness: queries run, creatives counted, library UI blocked or not.

## community
site:reddit.com and public forums. Official vs organic. Completeness: query list, thread count.

## seo_distribution
Blog/docs/learn/PH/affiliates. Completeness: sitemap or nav areas covered.

## youtube_interviews
Search founder/exec + brand. Transcripts if tool available. Completeness: videos listed vs transcribed.

## After all gathers (orchestrator)

Merge returned contracts → RUN-CONFIG.completeness_contracts + COMPLETENESS-SCORECARD.md.  
Run `python3 <skill>/scripts/validate_run.py --run-dir <out> --phase post_gather`. Fail closed before analyze.
