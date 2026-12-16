# Full in-depth run (operator checklist)

1. Confirm user target string and modules=`full`/`standard` (or explicit ids).  
2. `python3 ~/.claude/skills/gtm-reverse-engineer/scripts/detect_collectors.py` → RUN-CONFIG.  
3. `python3 ~/.claude/skills/gtm-reverse-engineer/scripts/init_run.py --target "..." --modules full --depth max`  
4. Entity lock agent → user confirm if multiple matches.  
5. Workflow or parallel agents for all gather modules with Completeness Contracts.  
6. Orchestrator-only: validate + write COMPLETENESS-SCORECARD from gather returns (not parallel appends).  
7. `validate_run.py --phase post_gather` — **stop on FAIL**.  
8. Analyze bundle (skip dimensions with zero evidence; use channel-only map).  
9. Verify: adversarial + claim audit + confidence + gaps.  
10. Playbook chapters with copy/adapt/skip.  
11. `validate_run.py --phase final` + index QA checklist from SKILL.md.  

Browser enrich only when operator confirmed enrich AND web path thin.
