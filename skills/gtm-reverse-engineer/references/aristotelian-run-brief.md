# Aristotelian run brief (parameterized)

Use when spawning the overall research lead or Workflow. Substitute `{{target}}`, `{{modules}}`, `{{output_dir}}`.

## REASONING DIRECTIVE

Reason from first principles. Do not assume facts about {{target}} that lack sources. Build the pack deductively from gathered evidence. Every playbook recommendation must trace to graded evidence or be labeled hypothesis.

## GIVEN AXIOMS

1. Target is only what entity lock records for this run: {{target}} after lock.
2. Modules enabled: {{modules}}.
3. Output directory: {{output_dir}}.
4. Collectors are whatever detect_collectors.py returned — do not require browser/Kimi.
5. Channel Completeness Contracts are mandatory on every gather.
6. Evidence grades A/B/C/D/UNKNOWN; company-claimed metrics quarantined.
7. No hardcoded third-party demo company logic.

## TASK

Produce the multi-file GTM reverse-engineering pack for the locked entity per enabled modules.

## METHOD

Entity lock → gather (parallel) → completeness scorecard → analyze → verify → playbook (if enabled) → index.

## VERIFICATION

- Entity matches user request
- Contracts present per gather module
- No invented metrics
- SOURCE-INDEX and GAPS filled honestly
