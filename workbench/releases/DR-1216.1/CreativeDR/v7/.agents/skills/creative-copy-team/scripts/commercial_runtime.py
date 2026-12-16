#!/usr/bin/env python3
"""Read a curated source/prompt shelf; validate explicit briefs, never rate beauty."""
import argparse
import json
from pathlib import Path
import re
import sys

SKILL = Path(__file__).resolve().parents[1]
SCOPE = "Local retrieval and declared evidence checks only; no network, install, generation, aesthetic certification or AI-authorship detection."


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def records(name):
    value = read(SKILL / "assets" / name)
    return value["entries"] if "entries" in value else value["prompts"]


def search(items, query="", team=None, category=None, limit=8):
    tokens = [x.casefold() for x in query.split() if x]
    ranked = []
    for item in items:
        if team and team not in item.get("team_ids", item.get("teams", [])):
            continue
        if category and category.casefold() not in str(item.get("category", "")).casefold():
            continue
        blob = json.dumps(item, ensure_ascii=False).casefold()
        if tokens and not all(x in blob for x in tokens):
            continue
        rank = sum(blob.count(t) for t in tokens)
        ranked.append((rank, item))
    ranked.sort(key=lambda p: (-p[0], p[1]["id"]))
    return [v for _, v in ranked[:limit]]


def brief_template():
    return {
        "schema_version": "4.0",
        "objective": None,
        "audience_scene": None,
        "format": None,
        "facts": [],
        "locked_copy": [],
        "reference_selection": [],
        "art_direction": {
            "focal_point": None,
            "composition": None,
            "light_and_material": None,
            "type_hierarchy": None,
            "motion_and_sound": None,
            "intentional_simplicity": None
        },
        "prompt_selection": [],
        "execution": {
            "capability_id": None, "access": None, "verified": False,
            "verification_evidence": None, "supported_controls": [],
            "requested_controls": [], "negative_prompt_supported": None,
            "generation_budget": None
        },
        "inspection": {"actual_artifact_viewed": False, "evidence": None, "defects": []},
        "scope": SCOPE
    }


def nonblank(v):
    return isinstance(v, str) and bool(v.strip())


def check_brief(obj):
    errors, warnings = [], []
    for key in ("objective", "audience_scene", "format"):
        if not nonblank(obj.get(key)):
            errors.append({"code": "BRIEF_MISSING", "field": key})
    refs = obj.get("reference_selection")
    if not isinstance(refs, list) or not refs:
        errors.append({"code": "REFERENCE_EVIDENCE_MISSING", "field": "reference_selection"})
    else:
        for i, ref in enumerate(refs):
            if not isinstance(ref, dict):
                errors.append({"code": "REFERENCE_INVALID", "field": str(i)})
                continue
            # A URL or a count alone is not evidence of looking at a reference.
            if not all(nonblank(ref.get(k)) for k in ("source", "role", "observed_detail")):
                errors.append({"code": "REFERENCE_NOT_EXPLAINED", "field": str(i)})
            if ref.get("actually_viewed") is not True:
                errors.append({"code": "REFERENCE_NOT_VIEWED", "field": str(i)})
            if ref.get("prompt_origin") not in ("author_published", "original_reconstruction", "not_applicable"):
                errors.append({"code": "PROMPT_PROVENANCE_MISSING", "field": str(i)})
    direction = obj.get("art_direction", {})
    if not isinstance(direction, dict):
        direction = {}
    for key in ("focal_point", "composition"):
        if not nonblank(direction.get(key)):
            errors.append({"code": "DIRECTION_UNSPECIFIED", "field": key})
    exe = obj.get("execution", {})
    if not isinstance(exe, dict):
        exe = {}
    if exe.get("access") not in ("native", "no_key_local", "subscription_login", "oauth_only"):
        errors.append({"code": "NO_KEY_ROUTE_UNVERIFIED", "field": "execution.access"})
    if exe.get("verified") is not True or not nonblank(exe.get("verification_evidence")):
        errors.append({"code": "EXECUTOR_UNVERIFIED", "field": "execution"})
    for control in exe.get("requested_controls", []):
        if control not in exe.get("supported_controls", []):
            errors.append({"code": "UNSUPPORTED_CONTROL", "field": str(control)})
    if "negative_prompt" in exe.get("requested_controls", []) and exe.get("negative_prompt_supported") is not True:
        errors.append({"code": "NEGATIVE_PROMPT_UNVERIFIED", "field": "negative_prompt"})
    if not obj.get("facts"):
        warnings.append("No fact records; do not invent product claims or personal experience.")
    if not obj.get("inspection", {}).get("actual_artifact_viewed"):
        warnings.append("No actual output inspection yet; this cannot establish commercial visual quality.")
    return {"ready_to_compile": not errors, "errors": errors, "warnings": warnings,
            "aesthetic_quality_verified": False, "scope": SCOPE}


PATTERNS = {
    "品牌措辞：核对调性": r"重新定义|赋能|颠覆|极致体验|全新境界|开启.*?新篇章",
    "开场结构：核对文体": r"在这个.*?时代|随着.*?不断|众所周知|不难发现",
    "事实与经历：核对来源": r"亲测|我用了.*?(?:天|周|个月)|用了都说|全网第一|百分之百",
    "传播语气：核对调性": r"高级感|氛围感|质感拉满|绝绝子|闭眼入|冲就完了|谁懂啊",
    "修辞结构：核对语境": r"不是.{1,24}而是|这不仅.{1,24}更|不止.{1,24}更"
}


def lint_copy(text, approved_phrases=None):
    if approved_phrases is None:
        path = SKILL / "assets" / "editorial_preferences.json"
        approved_phrases = read(path).get("approved_exact_phrases", []) if path.is_file() else []
    protected = []
    for phrase in approved_phrases:
        if isinstance(phrase, str) and phrase:
            protected.extend({"text": phrase, "start": m.start(), "end": m.end()}
                             for m in re.finditer(re.escape(phrase), text))
    findings = []
    for label, pattern in PATTERNS.items():
        for m in re.finditer(pattern, text):
            factual = label == "事实与经历：核对来源"
            if not factual and any(x["start"] <= m.start() and m.end() <= x["end"] for x in protected):
                continue
            findings.append({"category": label, "excerpt": m.group(0),
                             "start": m.start(), "end": m.end(),
                             "action": ("核对事实来源与范围；风格偏好不替代事实证据。" if factual else
                                        "先核对用户认可表达、文案角色和品牌调性；品牌主张与抽象愿景可以保留。词语命中不是缺陷，不默认改成口语、拟人或俏皮表达。")})
    return {"review_candidates": findings, "authorship_score": None,
            "protected_style_spans": protected,
            "automatic_rewrite": False, "scope": "Editorial prompts only; user-approved brand voice takes priority. Phrase matches are not defects or AI-authorship evidence; factual claims still require support."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    for kind in ("sources", "prompts"):
        q = sub.add_parser(kind)
        q.add_argument("--query", default="")
        q.add_argument("--team")
        q.add_argument("--category")
        q.add_argument("--id")
        q.add_argument("--limit", type=int, default=8)
    make = sub.add_parser("brief")
    make.add_argument("--output", required=True, type=Path)
    check = sub.add_parser("check")
    check.add_argument("file", type=Path)
    lint = sub.add_parser("lint-copy")
    lint.add_argument("file", type=Path)
    lint.add_argument("--brief", type=Path, help="Optional JSON with locked_copy list or exact_copy mapping.")
    args = p.parse_args()
    code = 0
    if args.command in ("sources", "prompts"):
        if not 1 <= args.limit <= 100:
            raise ValueError("limit must be between 1 and 100")
        items = records("commercial_sources.json" if args.command == "sources" else "commercial_prompts.json")
        found = [x for x in items if x["id"] == args.id or args.id in x.get("aliases", [])] if args.id else search(items, args.query, args.team, args.category, args.limit)
        result = {"results": found, "result_count": len(found), "scope": SCOPE}
    elif args.command == "brief":
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            json.dump(brief_template(), out, ensure_ascii=False, indent=2, allow_nan=False)
            out.write("\n")
        result = {"created": str(args.output), "ready_to_compile": False, "scope": SCOPE}
    elif args.command == "check":
        result = check_brief(read(args.file))
        code = 0 if result["ready_to_compile"] else 2
    else:
        protected = None
        if args.brief:
            brief = read(args.brief)
            protected = brief.get("locked_copy", brief.get("exact_copy", []))
            if isinstance(protected, dict):
                protected = list(protected.values())
            if not isinstance(protected, list) or any(not isinstance(x, str) for x in protected):
                raise ValueError("locked_copy must be a list of strings, or exact_copy a string mapping.")
        result = lint_copy(args.file.read_text(encoding="utf-8"), protected)
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return code


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"error": str(exc), "scope": SCOPE}, ensure_ascii=False))
        raise SystemExit(2)
