#!/usr/bin/env python3
"""Local planning only: shortlist sources, check a brief, compile an asset prompt.

No networking, installations, generation, rendering, publishing or API credentials.
Validation checks declared records; it cannot judge aesthetics or semantic truth.
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def emit(value, output=None):
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2)
    if output:
        target = Path(output)
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("x", encoding="utf-8") as stream:
            stream.write(text.rstrip() + "\n")
    else:
        print(text)


def check(plan, base, stage="plan"):
    errors, warnings = [], []
    if not isinstance(plan, dict):
        return ["plan must be an object"], warnings
    surface = plan.get("surface", {})
    for key in ("page_id", "reader_takeaway"):
        if not surface.get(key):
            errors.append(f"surface.{key} is required")
    context = plan.get("context", {})
    mode = context.get("subject_mode")
    if mode not in {"real_identity", "fictional_concept", "generic_editorial"}:
        errors.append("context.subject_mode must distinguish real identity and fiction")
    execution = plan.get("execution", {})
    if execution.get("requires_external_key") is True:
        errors.append("third-party API Key route is excluded from this workflow")
    if not execution.get("capability_verified"):
        warnings.append("execution capability not verified; prompt preparation is not production")
    copy = plan.get("copy", {})
    units = copy.get("units", [])
    if not isinstance(units, list):
        errors.append("copy.units must be a list")
        units = []
    unit_map = {}
    for unit in units:
        if not isinstance(unit, dict) or not unit.get("id"):
            errors.append("every copy unit needs an id")
            continue
        if unit["id"] in unit_map:
            errors.append(f"duplicate copy id: {unit['id']}")
        unit_map[unit["id"]] = unit
    for ident, exact in copy.get("locked_strings", {}).items():
        if unit_map.get(ident, {}).get("text") != exact:
            errors.append(f"locked copy changed or missing: {ident}")
    references = plan.get("references", [])
    refs = {}
    for ref in references:
        if not ref.get("id") or ref.get("id") in refs:
            errors.append("reference ids must be present and unique")
        refs[ref.get("id")] = ref
        if not ref.get("roles") or not ref.get("adopt"):
            errors.append(f"reference needs explicit role and observed adoption: {ref.get('id')}")
        if not ref.get("viewed_pixels"):
            warnings.append(f"reference pixels not inspected: {ref.get('id')}")
    if not references:
        warnings.append("no external reference inspected; do not claim benchmark research completed")
    if mode == "real_identity":
        identity = refs.get(context.get("identity_reference_id"), {})
        if "identity" not in identity.get("roles", []) or not identity.get("viewed_pixels"):
            errors.append("real identity preservation needs an inspected identity reference")
    design = plan.get("design", {})
    if design.get("asset_topology") not in {
        "continuous_scene", "cutout_stack", "layered_collage", "slot_matrix", "type_geometry"
    }:
        errors.append("select asset topology from the actual composition")
    assets = plan.get("assets", [])
    asset_map = {}
    for asset in assets:
        ident = asset.get("id")
        if not ident or ident in asset_map:
            errors.append("asset ids must be present and unique")
        asset_map[ident] = asset
        for field in ("expected_visual", "relation_reason", "prompt"):
            if not asset.get(field):
                errors.append(f"asset {ident} missing {field}")
        for ref_id in asset.get("reference_ids", []):
            if ref_id not in refs:
                errors.append(f"asset {ident} binds unknown reference {ref_id}")
        if stage == "delivery":
            path = asset.get("actual_path")
            if not path or not (base / path).is_file():
                errors.append(f"asset {ident} has no actual file")
            if not asset.get("version"):
                errors.append(f"asset {ident} has no version")
    for layer in plan.get("layers", []):
        if layer.get("kind") == "live_text" and layer.get("text_id") not in unit_map:
            errors.append(f"text layer {layer.get('id')} binds unknown copy")
        if layer.get("kind") == "raster" and layer.get("asset_id") not in asset_map:
            errors.append(f"image layer {layer.get('id')} binds unknown asset")
    if copy.get("text_delivery") == "separate_layout":
        placed = {l.get("text_id") for l in plan.get("layers", []) if l.get("kind") == "live_text"}
        for ident in unit_map:
            if ident not in placed:
                errors.append(f"copy {ident} lacks an editable text layer")
    review = plan.get("review", {})
    if stage == "delivery":
        if not execution.get("capability_verified"):
            errors.append("delivery requires a verified execution route")
        if not review.get("actual_files") or not review.get("pixels_inspected"):
            errors.append("delivery requires actual composed-page pixel review")
        for path in review.get("actual_files", []):
            if not (base / path).is_file():
                errors.append(f"review file missing: {path}")
        if review.get("user_feedback") == "rejected":
            errors.append("current version was rejected; preserve rejection and repair")
        if review.get("status") not in {"reviewed_candidate", "accepted"}:
            errors.append("current version has not completed internal review")
    warnings.append("structure check does not verify beauty, truth, image-copy relevance or click-through")
    return errors, warnings


def compile_asset(plan, asset_id):
    asset = next((a for a in plan.get("assets", []) if a.get("id") == asset_id), None)
    if not asset:
        raise ValueError(f"unknown asset: {asset_id}")
    refs = {r["id"]: r for r in plan.get("references", [])}
    parts = [f"画面任务：{asset['expected_visual']}", f"画面内容：{asset['prompt']}"]
    if asset.get("preserve"):
        parts.append("保持：" + "；".join(asset["preserve"]))
    if asset.get("change"):
        parts.append("本次只改变：" + "；".join(asset["change"]))
    for ident in asset.get("reference_ids", []):
        ref = refs[ident]
        parts.append(f"参考 {ident} 只控制 {'/'.join(ref['roles'])}：{ref['adopt']}。不采用：{ref.get('do_not_adopt', '未授权的品牌/人物/素材内容')}")
    if plan.get("copy", {}).get("text_delivery") == "native_text":
        parts.append("画面内准确文字：\n" + "\n".join(u["text"] for u in plan["copy"]["units"]))
    elif plan.get("copy", {}).get("text_delivery") == "separate_layout":
        parts.append("输出本次图像素材；文字由独立排版层处理。按上面的物理场景描述完成安静区域，不绘制标题占位框。")
    return "\n\n".join(parts) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    p = subs.add_parser("sources")
    p.add_argument("--query", required=True)
    p.add_argument("--limit", type=int, default=6)
    p = subs.add_parser("example")
    p.add_argument("--id", choices=["family-dinner", "folding-table"], required=True)
    p.add_argument("--output")
    p = subs.add_parser("check")
    p.add_argument("plan")
    p.add_argument("--stage", choices=["plan", "delivery"], default="plan")
    p = subs.add_parser("compile")
    p.add_argument("plan")
    p.add_argument("--asset-id", required=True)
    p.add_argument("--output")
    args = parser.parse_args()
    if args.command == "sources":
        terms = [x for x in re.split(r"[\s,，/]+", args.query.casefold()) if x]
        found = []
        for src in load(ROOT / "assets/creative_sources_v7.json")["items"]:
            text = json.dumps(src, ensure_ascii=False).casefold()
            score = sum(term in text for term in terms)
            if score:
                found.append((score, src))
        found.sort(key=lambda pair: (-pair[0], pair[1]["id"]))
        emit({"matched": [x[1] for x in found[:max(1, min(args.limit, 12))]], "note": "local source index only; not ranked aesthetic or performance evidence"})
        return 0
    if args.command == "example":
        emit(load(ROOT / "assets/visual_examples_v7.json")[args.id], args.output)
        return 0
    path = Path(args.plan)
    plan = load(path)
    errors, warnings = check(plan, path.parent, getattr(args, "stage", "plan"))
    if args.command == "check" or errors:
        emit({"stage": getattr(args, "stage", "plan"), "structure_valid": not errors,
              "errors": errors, "warnings": warnings, "visual_quality_verified": False})
    if errors:
        return 2
    if args.command == "compile":
        emit(compile_asset(plan, args.asset_id), args.output)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)
