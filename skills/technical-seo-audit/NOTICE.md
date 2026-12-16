# NOTICE — technical-seo-audit

- Source: saizul/seo-audit-skills, skills/technical-seo-audit (MIT, LICENSE included). Installed 2026-12-11, cross-parallel line 1k9 (search/SEO round 15).
- Narrow increment vs installed `seo-audit`: deterministic offline audit from a static build directory or a crawler CSV export (canonical/indexability/redirect/orphan/click-depth findings), script `scripts/site_audit.py` pure Python stdlib, no network, reviewed not run; run only on user-supplied build dirs/exports.
- Uninstalled siblings replaced: on-page-seo-review → seo-content-audit/target-serp; robots-sitemap-check → seo-audit manual check (sibling scripts not installed, invocation lines removed); core-web-vitals-triage → seo-audit; hreflang-check → seo-hreflang; redirect-map → website-migration.
- External numbers/thresholds banned; foreign Google scale does not transfer to domestic platforms (抖音/美团点评/小红书/微信搜一搜/百度) — verify current official surface. Empty field = unknown, never zero.
- Do not crawl a live site unless the user explicitly asks and names it. Real site changes (redirects, canonical, robots, sitemap, delisting) need item approval.
