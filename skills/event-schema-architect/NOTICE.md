# NOTICE

Source: ModernNomad-98/Project-Aegis, .claude/skills/event-schema-architect (Apache-2.0, see LICENSE).
Installed stripped: SKILL.md + 1 reference only, pure Markdown, no scripts; evals not copied.
Uninstalled sibling-skill references were replaced with installed skills (analytics, tracking-setup-cn, data-governance, redact-pii).

Local rules (override anything conflicting in SKILL.md):
- External numbers, retention windows and benchmark figures are banned as five-store parameters; empty/unknown identity stays unknown, never fabricated to complete a schema, and identity stitching only on verified association.
- Foreign SaaS/product-analytics population does not transfer to Douyin/Meituan-Dianping/Xiaohongshu/WeChat platform backends; only the schema-governance structure (typed properties, enums, additive versioning, meaning-change-is-breaking, registry as source of truth) is retained.
- PII minimization first; never solicit credentials, never scrape, only user-supplied exports/paste.
- Real instrumentation, event renaming, or tracking changes in live systems need item approval.
