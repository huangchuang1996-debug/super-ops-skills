#!/usr/bin/env python3
"""Fail-closed validation for a gtm-reverse-engineer run directory."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GATHER_IDS = {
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
}

REQUIRED_CONTRACT_KEYS = [
    "module",
    "channel",
    "method",
    "claimed_complete",
    "items_captured",
    "date_span",
    "sample_note",
    "what_was_not_covered",
    "grade_of_collection",
    "login_required_surfaces",
    "blockers",
]

METHOD_OK = {"web", "archive", "browser", "mixed"}
GRADE_OK = {"A", "B", "C", "D"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-dir", required=True, help="Path to gtm-playbook-<slug>")
    ap.add_argument(
        "--phase",
        choices=["post_gather", "final"],
        default="final",
        help="post_gather: entity+contracts; final: also source index sanity",
    )
    args = ap.parse_args()
    root = Path(args.run_dir)
    errors: list[str] = []
    warnings: list[str] = []

    cfg_path = root / "00-meta" / "RUN-CONFIG.json"
    if not cfg_path.is_file():
        errors.append("missing 00-meta/RUN-CONFIG.json")
        print_report(errors, warnings)
        return 2
    cfg = json.loads(cfg_path.read_text())
    modules = cfg.get("modules_resolved") or cfg.get("modules") or []
    gather = [m for m in modules if m in GATHER_IDS or m == "entity"]

    lock = root / "01-entity" / "COMPANY-LOCK.md"
    if not lock.is_file():
        errors.append("missing 01-entity/COMPANY-LOCK.md")
    elif lock.stat().st_size < 40:
        errors.append("COMPANY-LOCK.md too thin")

    contracts = cfg.get("completeness_contracts") or []
    by_mod = {c.get("module"): c for c in contracts if isinstance(c, dict)}
    for m in gather:
        if m not in by_mod:
            errors.append(f"missing completeness_contract for gather module: {m}")
            continue
        c = by_mod[m]
        for k in REQUIRED_CONTRACT_KEYS:
            if k not in c:
                errors.append(f"contract {m}: missing key {k}")
        if c.get("method") not in METHOD_OK:
            errors.append(f"contract {m}: invalid method {c.get('method')}")
        if c.get("grade_of_collection") not in GRADE_OK:
            errors.append(f"contract {m}: invalid grade_of_collection")
        if c.get("claimed_complete") is True:
            wnc = c.get("what_was_not_covered")
            if wnc not in ([], None, ""):
                warnings.append(
                    f"contract {m}: claimed_complete true but what_was_not_covered non-empty"
                )
        if c.get("claimed_complete") is not False and c.get("claimed_complete") is not True:
            errors.append(f"contract {m}: claimed_complete must be boolean")

    scorecard = root / "00-meta" / "COMPLETENESS-SCORECARD.md"
    if gather and not scorecard.is_file():
        errors.append("missing 00-meta/COMPLETENESS-SCORECARD.md")
    elif gather and scorecard.is_file():
        text = scorecard.read_text()
        if "_pending gather_" in text and contracts:
            warnings.append("COMPLETENESS-SCORECARD still has pending placeholder")

    if args.phase == "final":
        src = root / "00-meta" / "SOURCE-INDEX.md"
        if not src.is_file() or src.stat().st_size < 30:
            errors.append("missing or empty 00-meta/SOURCE-INDEX.md")
        if "playbook" in modules and "verify" not in modules:
            warnings.append("playbook enabled without verify module")
        if "playbook" in modules:
            pb = root / "04-playbook"
            if not pb.is_dir() or not any(pb.glob("*.md")):
                errors.append("playbook module enabled but 04-playbook has no md files")

    # Refuse accidental demo path as target
    t = (cfg.get("target_input") or "").lower()
    if "emergent-sh-gtm-playbook" in t:
        errors.append("target_input must not be the example output path")

    print_report(errors, warnings)
    return 1 if errors else 0


def print_report(errors: list[str], warnings: list[str]) -> None:
    status = "FAIL" if errors else "PASS"
    print(f"validate_run: {status}")
    for e in errors:
        print(f"ERROR: {e}")
    for w in warnings:
        print(f"WARN: {w}")


if __name__ == "__main__":
    sys.exit(main())
