#!/usr/bin/env python3
"""Check a creative brief's explicit prerequisites; no network or production calls."""
import json
import math
import sys
from pathlib import Path


def validate(b):
    errors, warnings = [], []
    if not isinstance(b, dict):
        return {"ready": False, "errors": ["Brief must be an object"], "warnings": []}
    mode = b.get("mode")
    if mode not in ("image", "ui", "social", "video", "research"):
        errors.append("Unknown mode")
    for k in ("objective", "audience", "platform"):
        if not isinstance(b.get(k), str) or not b[k].strip():
            errors.append("Specify " + k + " or record a reasonable assumption")
    for k in ("deliverables", "acceptance_criteria"):
        if not isinstance(b.get(k), list) or not b[k]:
            errors.append(k + " must be a nonempty list")
    text = b.get("exact_copy")
    if not isinstance(text, list) or any(not isinstance(x, str) for x in text):
        errors.append("exact_copy must list exact strings; [] means no on-asset text")
    caps = b.get("capabilities", [])
    required = b.get("required_capabilities", [])
    if not isinstance(caps, list) or not isinstance(required, list):
        errors.append("Capabilities and required_capabilities must be lists")
        caps, required = [], []
    capmap = {x.get("name"): x for x in caps if isinstance(x, dict) and isinstance(x.get("name"), str)}
    for name in required:
        if not isinstance(name, str):
            errors.append("Required capability names must be strings")
            continue
        c = capmap.get(name, {})
        if c.get("status") != "available":
            errors.append("Required capability unavailable: " + name)
        if b.get("no_self_managed_api_keys", True) and c.get("access") not in ("native", "no_key_local", "subscription_login", "oauth_only"):
            errors.append("No verified key-free route for: " + name)
    assets = b.get("required_assets", [])
    if not isinstance(assets, list):
        errors.append("required_assets must be a list")
    else:
        for a in assets:
            if not isinstance(a, dict) or a.get("accessible") is not True:
                errors.append("A required asset is not confirmed accessible")
    budget = b.get("budget", {})
    if not isinstance(budget, dict):
        budget = {}
    for limit, used in (("principal_limit", "principal_used"), ("edit_limit", "edits_used")):
        a, n = budget.get(limit), budget.get(used)
        if type(a) is not int or type(n) is not int or min(a, n) < 0:
            errors.append("Budget fields must be nonnegative integers: " + limit + ", " + used)
        elif n > a:
            errors.append("Budget exceeded: " + used)
    if mode in ("image", "ui", "video"):
        for k in ("aspect_ratio", "direction", "production_contract"):
            if not isinstance(b.get(k), str) or not b[k].strip():
                errors.append("Specify " + k)
        if b.get("direction_locked") is not True:
            errors.append("Lock one coherent production direction")
        if not required:
            errors.append("Declare the actual production capability")
    refs = b.get("references", [])
    if not isinstance(refs, list):
        errors.append("references must be a list")
    else:
        for r in refs:
            if not isinstance(r, dict):
                errors.append("Each reference must be an object")
            elif r.get("selected") and r.get("inspected") is not True:
                errors.append("A selected reference has not been inspected")
        if mode in ("image", "ui") and not refs:
            warnings.append("No references recorded; explain an intentionally reference-free task")
    if mode == "social":
        s = b.get("social", {})
        if not isinstance(s, dict):
            s = {}
        for k in ("topics", "platforms", "window"):
            if not s.get(k):
                errors.append("Specify social." + k)
        if not required:
            errors.append("Declare the actual data/search source")
    if mode == "video":
        v = b.get("video", {})
        if not isinstance(v, dict):
            v = {}
        d = v.get("duration_seconds")
        if isinstance(d, bool) or not isinstance(d, (int, float)) or not math.isfinite(d) or d <= 0:
            errors.append("Video duration must be positive")
        if v.get("script_locked") is not True:
            errors.append("Lock the video script/shot structure")
    return {"ready": not errors, "errors": errors, "warnings": warnings,
            "scope": "Structure and explicit prerequisites only; not aesthetic, factual or performance certification."}


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Usage: preflight.py <brief.json>")
        result = validate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if result["ready"] else 2
    except (ValueError, OSError, TypeError) as e:
        print(json.dumps({"ready": False, "error": str(e)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
