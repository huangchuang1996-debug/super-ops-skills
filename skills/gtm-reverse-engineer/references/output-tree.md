# Output tree

Initialize with:

```bash
python3 ~/.claude/skills/gtm-reverse-engineer/scripts/init_run.py \
  --target "https://example.com" \
  --modules standard \
  --depth standard \
  --out-parent outputs
```

(`--out-parent`, not `--out`.)

```
outputs/gtm-playbook-<slug>/
  00-meta/
    RUN-CONFIG.json
    README.md
    SOURCE-INDEX.md
    CONFIDENCE-MAP.md
    GAPS-AND-UNKNOWNS.md
    COMPLETENESS-SCORECARD.md
  01-entity/
    COMPANY-LOCK.md
    ...
  02-raw-evidence/   # only subdirs for enabled gather modules
  03-analysis/       # if analyze enabled
  04-playbook/       # if playbook enabled
  05-verification/   # if verify enabled
```

Only create subfolders for enabled modules (`init_run.py` behavior). Do not prefill company-specific content.
