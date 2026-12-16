#!/usr/bin/env python3
"""Check declared editable-project state changes against an explicit allowlist.

This compares JSON state, not the actual pixels/audio in an exported movie.
No generation, rendering, network requests or in-place media modification.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

SCOPE = "JSON state invariants and replacement evidence only; actual rendered image/video/audio still require inspection."
ROUTES = {"template_swap", "layered_rebuild", "tracked_composite", "generative_edit", "reference_reconstruction"}
MISSING = object()


def read(path):
    value = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object")
    return value


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def pointer(parts):
    return "/" + "/".join(str(x).replace("~", "~0").replace("/", "~1") for x in parts) if parts else ""


def differences(a, b, parts=()):
    # Distinguish booleans and integers; absent and null are different.
    if a is MISSING or b is MISSING:
        return [pointer(parts)]
    if type(a) is not type(b):
        return [pointer(parts)]
    if isinstance(a, dict):
        return [p for key in sorted(set(a) | set(b))
                for p in differences(a.get(key, MISSING), b.get(key, MISSING), parts + (key,))]
    if isinstance(a, list):
        if len(a) != len(b):
            return [pointer(parts)]
        return [p for i, (x, y) in enumerate(zip(a, b)) for p in differences(x, y, parts + (i,))]
    return [] if a == b else [pointer(parts)]


def allowed(change, selectors):
    # Exact leaf by default; a trailing /* explicitly permits that subtree.
    return any(change == s or (s.endswith("/*") and change.startswith(s[:-1])) for s in selectors)


def audit(baseline_path, candidate_path, lock_path):
    baseline, candidate, contract = read(baseline_path), read(candidate_path), read(lock_path)
    errors, warnings = [], []
    if contract.get("baseline_sha256") != digest(baseline_path):
        errors.append({"code": "BASELINE_UNSEALED_OR_CHANGED"})
    route = contract.get("route")
    if route not in ROUTES:
        errors.append({"code": "ROUTE_UNSPECIFIED"})
    if type(contract.get("require_untouched_pixels")) is not bool:
        errors.append({"code": "PRESERVATION_TARGET_UNSPECIFIED"})
    if contract.get("require_untouched_pixels") is False and not contract.get("visual_tolerance_basis"):
        errors.append({"code": "VISUAL_TOLERANCE_BASIS_REQUIRED"})
    if contract.get("require_untouched_pixels") and route in ("generative_edit", "reference_reconstruction"):
        errors.append({"code": "EXACT_PIXELS_NOT_GUARANTEED_BY_ROUTE"})
    paths = contract.get("allowed_change_paths")
    if not isinstance(paths, list) or not paths:
        errors.append({"code": "EXPLICIT_CHANGE_ALLOWLIST_REQUIRED"})
        paths = []
    if any(not isinstance(x, str) or not x.startswith("/") or x in ("/", "/*") for x in paths):
        errors.append({"code": "CHANGE_ALLOWLIST_TOO_BROAD_OR_INVALID"})
        paths = [x for x in paths if isinstance(x, str) and x.startswith("/") and x not in ("/", "/*")]
    changes = differences(baseline, candidate)
    unauthorized = [x for x in changes if not allowed(x, paths)]
    errors.extend({"code": "LOCKED_STATE_CHANGED", "path": x} for x in unauthorized)
    replacements = contract.get("replacements")
    if not isinstance(replacements, list) or not replacements:
        errors.append({"code": "REPLACEMENT_MAPPING_MISSING"})
    else:
        for i, item in enumerate(replacements):
            if not isinstance(item, dict) or not all(isinstance(item.get(k), str) and item[k].strip()
                    for k in ("slot_id", "user_asset_id", "semantic_role", "fit_evidence")):
                errors.append({"code": "REPLACEMENT_NOT_JUSTIFIED", "index": i})
            if isinstance(item, dict) and item.get("inspected") is not True:
                errors.append({"code": "USER_ASSET_NOT_INSPECTED", "index": i})
    if not changes:
        warnings.append("No project-state changes detected; verify this is the intended output.")
    warnings.append("Even a passing state diff does not prove unchanged pixels, timing of a rendered file, optical flow, audio identity or visual quality.")
    return {"structural_locks_passed": not errors, "state_changes": changes,
            "errors": errors, "warnings": warnings,
            "media_preservation_verified": False, "scope": SCOPE}


def template(kind):
    return {
        "schema_version": "4.0", "kind": kind,
        "route": None, "baseline_sha256": None,
        "require_untouched_pixels": None,
        "visual_tolerance_basis": None,
        "allowed_change_paths": [],
        "replacements": [],
        "preservation_targets": {
            "canvas": "lock", "timeline_timebase": "lock", "clip_order": "lock",
            "cut_points": "lock", "transitions": "lock", "typography": "lock",
            "music_and_original_audio": "lock unless explicitly changed",
            "camera_path": "only provable from project/control evidence",
            "background_pixels": "requires actual visual/composite evidence"
        },
        "render_review": {"status": "not_run", "evidence": None},
        "scope": SCOPE
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    make = sub.add_parser("template")
    make.add_argument("--kind", choices=["image", "video"], required=True)
    make.add_argument("--output", required=True, type=Path)
    seal = sub.add_parser("hash")
    seal.add_argument("file", type=Path)
    check = sub.add_parser("audit")
    check.add_argument("--baseline", type=Path, required=True)
    check.add_argument("--candidate", type=Path, required=True)
    check.add_argument("--contract", type=Path, required=True)
    args = p.parse_args()
    if args.command == "template":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            json.dump(template(args.kind), out, ensure_ascii=False, indent=2, allow_nan=False)
            out.write("\n")
        result = {"created": str(args.output), "structural_locks_passed": False, "scope": SCOPE}
    elif args.command == "hash":
        result = {"path": str(args.file), "sha256": digest(args.file)}
    else:
        result = audit(args.baseline, args.candidate, args.contract)
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 2 if args.command == "audit" and not result["structural_locks_passed"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"error": str(exc), "scope": SCOPE}, ensure_ascii=False))
        raise SystemExit(2)
