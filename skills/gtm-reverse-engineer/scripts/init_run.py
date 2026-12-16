#!/usr/bin/env python3
"""Initialize a parameterized GTM reverse-engineer output tree. No company hardcoding."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

# Single source of truth for presets (keep in sync with SKILL.md)
GATHER_ALL = [
    "entity",
    "press_funding",
    "product_pricing",
    "jobs",
    "social_x",
    "social_linkedin",
    "social_instagram",
    "ads",
    "community",
    "seo_distribution",
    "youtube_interviews",
]
SYNTHESIS_ALL = ["analyze", "verify", "playbook"]

PRESETS = {
    "quick": ["entity", "product_pricing", "press_funding", "analyze", "verify"],
    "standard": GATHER_ALL + SYNTHESIS_ALL,
    "full": GATHER_ALL + SYNTHESIS_ALL,
    "max": GATHER_ALL + SYNTHESIS_ALL,
}

# gather module → evidence subdir under 02-raw-evidence (entity uses 01-entity)
GATHER_DIRS = {
    "press_funding": ["web"],
    "product_pricing": ["product-pricing"],
    "jobs": ["jobs-hiring"],
    "social_x": ["social"],
    "social_linkedin": ["social"],
    "social_instagram": ["social"],
    "ads": ["ads"],
    "community": ["community-reddit"],
    "seo_distribution": ["traffic-seo", "app-reviews"],
    "youtube_interviews": ["youtube", "youtube/transcripts"],
}


def slugify(text: str) -> str:
    s = text.strip().lower()
    s = re.sub(r"^https?://", "", s)
    s = re.sub(r"^www\.", "", s)
    s = s.split("/")[0]
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or "target"


def resolve_modules(raw: str) -> tuple[str | None, list[str]]:
    """Return (preset_name|None, resolved module ids). Ensures entity first if any gather."""
    parts = [m.strip() for m in raw.split(",") if m.strip()]
    if len(parts) == 1 and parts[0] in PRESETS:
        preset = parts[0]
        modules = list(PRESETS[preset])
    else:
        preset = None
        modules = []
        for p in parts:
            if p in PRESETS:
                modules.extend(PRESETS[p])
            else:
                modules.append(p)
        # dedupe preserve order
        seen = set()
        modules = [m for m in modules if not (m in seen or seen.add(m))]

    gather = [m for m in modules if m in GATHER_ALL or m == "entity"]
    # entity first when any gather-like module present
    needs_entity = any(m in GATHER_ALL or m in SYNTHESIS_ALL for m in modules)
    if needs_entity and "entity" not in modules:
        modules = ["entity"] + modules
    elif "entity" in modules:
        modules = ["entity"] + [m for m in modules if m != "entity"]

    return preset, modules


def main() -> int:
    p = argparse.ArgumentParser(description="Init gtm-reverse-engineer run folder")
    p.add_argument("--target", required=True, help="Company name or URL (required)")
    p.add_argument("--slug", default=None, help="Output slug (default: from target)")
    p.add_argument("--out-parent", default="outputs", help="Parent directory")
    p.add_argument(
        "--modules",
        default="standard",
        help="Comma-separated module ids or preset: quick|standard|full|max",
    )
    p.add_argument("--depth", default="standard", choices=["quick", "standard", "max"])
    args = p.parse_args()

    slug = args.slug or slugify(args.target)
    root = Path(args.out_parent) / f"gtm-playbook-{slug}"
    preset, modules_resolved = resolve_modules(args.modules)
    gather_modules = [m for m in modules_resolved if m in GATHER_ALL or m == "entity"]
    synthesis_modules = [m for m in modules_resolved if m in SYNTHESIS_ALL]

    dirs = [root / "00-meta", root / "01-entity"]
    if "analyze" in modules_resolved:
        dirs.append(root / "03-analysis")
    if "playbook" in modules_resolved:
        dirs.append(root / "04-playbook")
    if "verify" in modules_resolved:
        dirs.append(root / "05-verification")

    evidence_subs: set[str] = set()
    for m in gather_modules:
        for sub in GATHER_DIRS.get(m, []):
            evidence_subs.add(sub)
    for sub in sorted(evidence_subs):
        dirs.append(root / "02-raw-evidence" / sub)
    if evidence_subs:
        dirs.append(root / "02-raw-evidence")

    for d in dirs:
        d.mkdir(parents=True, exist_ok=True)

    config = {
        "target_input": args.target,
        "entity_locked": None,
        "slug": slug,
        "modules_preset": preset,
        "modules": modules_resolved,
        "modules_resolved": modules_resolved,
        "gather_modules": gather_modules,
        "synthesis_modules": synthesis_modules,
        "depth": args.depth,
        "collectors_detected": {},
        "output_dir": str(root.resolve()),
        "started_at": datetime.now(timezone.utc).isoformat(),
        "completed_at": None,
        "completeness_contracts": [],
        "notes": {
            "scorecard": "phase after gather — not a module id",
            "depth_vs_modules": "depth controls effort/browser willingness; modules control what runs",
        },
    }
    cfg_path = root / "00-meta" / "RUN-CONFIG.json"
    cfg_path.write_text(json.dumps(config, indent=2) + "\n")

    readme = root / "00-meta" / "README.md"
    if not readme.exists():
        readme.write_text(
            f"# GTM playbook run\n\n"
            f"- target_input: `{args.target}`\n"
            f"- slug: `{slug}`\n"
            f"- modules_preset: `{preset}`\n"
            f"- modules_resolved: `{', '.join(modules_resolved)}`\n"
            f"- depth: `{args.depth}`\n\n"
            f"Entity lock and evidence go in sibling folders. "
            f"No content is prefilled for a specific company.\n"
        )

    placeholder = root / "00-meta" / "COMPLETENESS-SCORECARD.md"
    if not placeholder.exists():
        placeholder.write_text(
            "# Completeness scorecard\n\n"
            "Orchestrator fills this **after** gather from each module's "
            "`completeness_contract` return. Gather agents do not race-append here.\n\n"
            "| module | channel | method | claimed_complete | items | date_span | grade | blockers |\n"
            "|--------|---------|--------|------------------|-------|-----------|-------|----------|\n"
            "| _pending gather_ | | | | | | | |\n"
        )

    print(str(root.resolve()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
