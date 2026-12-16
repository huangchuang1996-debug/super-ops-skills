# NOTICE

Source: sandbaseai/workbuddy-skill skills/data-governance (MIT, Copyright (c) 2026 SandBase; per-skill LICENSE Copyright (c) 2024 majiayu000, adapted from majiayu000/claude-skill-registry — see SOURCE.json). Pure Markdown, no scripts, no API/account/payment surface.

Local rules: narrow use only — data contracts/versioning, consent & suppression propagation, identity-resolution merge/split discipline, lineage, and reversible change/incident management across systems. Day-to-day quality checks stay with data-quality-auditor; metric definitions stay with metrics-definer. Never merge customer identities, send messages, or trigger automation from unvalidated/stale data; consent/suppression checked at the last step before any send. External numbers/thresholds/SLAs banned, not five-store parameters; store data reference only, cross-verify before decisions; empty field is unknown, never zero. Real customer-data merges, deletions, or system changes require approval.
