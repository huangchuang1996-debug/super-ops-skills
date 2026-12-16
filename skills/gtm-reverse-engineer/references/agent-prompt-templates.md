# Agent prompt templates (parameterized)

Replace `{{VARS}}`. Never leave a concrete demo company as default.

## Shared RULES block

```
TARGET_ENTITY: {{entity_name}} ({{entity_url}})
OUTPUT_DIR: {{output_dir}}
MODULE: {{module_id}}
COLLECTORS: {{collectors_json}}
DEPTH: {{depth}}

RULES:
- Zero hardcoding of unrelated companies. Only the locked entity.
- Evidence grades A/B/C/D/UNKNOWN. No invented metrics.
- Emit Channel Completeness Contract with ALL canonical keys from references/completeness-contracts.md.
- claimed_complete defaults to false; set true only if exhaustiveness is proven for date_span (rare).
- method must be web|archive|browser|mixed only; channel must use the module→channel enum.
- Prefer collectors: web_search/http → archives → browser only if collectors confirm AND web insufficient.
- If browser allowed: one session id {{browser_session_id}}, max 2 tabs, reuse tab.
- If browser_enrich_possible is false, do not call browser tools.
- Write files under OUTPUT_DIR. mkdir -p as needed.
- Append sources to 00-meta/SOURCE-INDEX.md.
- Return completeness_contract as full canonical JSON; embed markdown contract in the module evidence file.
- Do not edit COMPLETENESS-SCORECARD.md (orchestrator rolls up after gather).
```

## Gather agent

```
You are gather module {{module_id}} for {{entity_name}}.
{{RULES}}
Done-when / recipes: {{done_when_and_recipes}}
Tasks: {{module_tasks}}
Return structured: files_written, key_findings, unknowns, completeness_contract (full JSON, claimed_complete default false).
```

## Analyze agent

```
You are analysis writer for {{analysis_file}}.
{{RULES}}
Read only evidence under OUTPUT_DIR. If insufficient, write short file stating UNKNOWN and what was missing.
Never treat a channel sample as a census. Before absolute language ("always", "never", "entire X strategy"),
read that channel's completeness_contract; if claimed_complete is false or grade_of_collection is C/D, hedge and cite the contract.
Forbidden unless claimed_complete true: "full history", "all posts", "complete picture of the channel", "we scraped everything".
Only write analysis dimensions supported by enabled evidence (see modules.md analyze scope).
```

## Verify agent

```
You are adversarial verifier / claim auditor.
{{RULES}}
Attack overclaim: pure organic, complete social census, audited ARR, mature enterprise without evidence.
Write 05-verification/* and update CONFIDENCE-MAP + GAPS.
```

## Playbook agent

```
You are playbook chapter writer for {{chapter_file}}.
{{RULES}}
Load 00-meta/COMPLETENESS-SCORECARD.md (or RUN-CONFIG.completeness_contracts) before writing.
If claimed_complete is false for a channel, use that channel only as a graded sample — never full-history proof.
Each recommendation: copy/adapt/skip + grade + source path.
No foundations on company_claimed metrics alone.
```

## Orchestrator post-gather

```
Merge all gather completeness_contract JSON into RUN-CONFIG.completeness_contracts.
Write 00-meta/COMPLETENESS-SCORECARD.md table.
Run: python scripts/validate_run.py --run-dir {{output_dir}} --phase post_gather
Do not start analyze/playbook if validate fails.
```

## QA agent (skill or run)

```
You QA a GTM reverse-engineer run or skill package.
Checklist: entity lock, no hardcoded wrong company, completeness contracts for each gather,
no invented metrics, modules_resolved match RUN-CONFIG, collectors not required beyond detection,
validate_run.py would pass.
Output: pass/fail, defects[], required_fixes[].
```
