#!/usr/bin/env python3
"""Generate a Chinese exception report from normalized store observations."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path


VALID_PERIODS = {"daily", "weekly", "monthly", "all"}
VALID_STATUSES = {"alert", "ok", "unknown", "not_applicable"}
VALID_PRIORITIES = {"P0", "P1", "P2"}
PRIORITY_ORDER = {"P0": 0, "P1": 1, "P2": 2}


def fail(message: str) -> None:
    raise ValueError(message)


def load_catalog(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    required = {
        "id",
        "cadence",
        "default_priority",
        "group",
        "title",
        "default_owner",
        "default_action",
    }
    if not rows or not required.issubset(rows[0]):
        fail(f"检查目录字段不完整: {path}")
    catalog = {row["id"]: row for row in rows}
    if len(catalog) != len(rows):
        fail("检查目录存在重复 id")
    return catalog


def load_payload(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    for field in ("store", "period", "generated_at", "observations"):
        if field not in payload:
            fail(f"缺少顶层字段: {field}")
    if not isinstance(payload["store"], str) or not payload["store"].strip():
        fail("store 必须是非空字符串")
    if payload["period"] not in VALID_PERIODS:
        fail("period 必须是 daily、weekly、monthly 或 all")
    if not isinstance(payload["generated_at"], str) or not payload["generated_at"].strip():
        fail("generated_at 必须是包含时区的 ISO 8601 字符串")
    if not isinstance(payload["observations"], list):
        fail("observations 必须是数组")
    return payload


def expected_catalog(catalog: dict[str, dict[str, str]], period: str) -> dict[str, dict[str, str]]:
    if period == "all":
        return catalog
    return {item_id: row for item_id, row in catalog.items() if row["cadence"] == period}


def normalize_observations(payload: dict, expected: dict[str, dict[str, str]]) -> list[dict]:
    normalized: dict[str, dict] = {}
    for raw in payload["observations"]:
        if not isinstance(raw, dict):
            fail("每条 observation 必须是对象")
        item_id = raw.get("id")
        if item_id not in expected:
            fail(f"检查项不属于当前周期或不存在: {item_id}")
        if item_id in normalized:
            fail(f"检查项重复: {item_id}")
        status = raw.get("status")
        if status not in VALID_STATUSES:
            fail(f"{item_id} 的 status 无效")
        summary = raw.get("summary")
        if not isinstance(summary, str) or not summary.strip():
            fail(f"{item_id} 缺少 summary")

        row = expected[item_id]
        item = dict(raw)
        item.update(
            {
                "title": row["title"],
                "group": row["group"],
                "priority": raw.get("priority", row["default_priority"]),
                "owner": raw.get("owner", row["default_owner"]),
                "recommended_action": raw.get("recommended_action", row["default_action"]),
            }
        )
        if item["priority"] not in VALID_PRIORITIES:
            fail(f"{item_id} 的 priority 无效")
        if status != "alert" and "priority" in raw:
            fail(f"{item_id} 只有 alert 可以覆盖 priority")
        if (
            status == "alert"
            and "priority" in raw
            and raw["priority"] != row["default_priority"]
            and not str(raw.get("priority_reason", "")).strip()
        ):
            fail(f"{item_id} 覆盖默认优先级时必须提供 priority_reason")
        approval_required = raw.get("approval_required", False)
        if not isinstance(approval_required, bool):
            fail(f"{item_id} 的 approval_required 必须是布尔值")
        if status != "alert" and (approval_required or raw.get("approval_action")):
            fail(f"{item_id} 只有 alert 可以包含审批动作")
        if approval_required and not str(raw.get("approval_action", "")).strip():
            fail(f"{item_id} 标记需要审批时必须提供 approval_action")
        missing_evidence = raw.get("missing_evidence", [])
        if not isinstance(missing_evidence, list) or any(
            not isinstance(value, str) or not value.strip() for value in missing_evidence
        ):
            fail(f"{item_id} 的 missing_evidence 必须是非空字符串数组")
        item["evidence_complete"] = all(
            str(item.get(field, "")).strip()
            for field in ("observed_value", "source", "observed_at")
        )
        normalized[item_id] = item

    for item_id, row in expected.items():
        if item_id not in normalized:
            normalized[item_id] = {
                "id": item_id,
                "status": "unknown",
                "summary": "本次未提供该检查项的当前证据",
                "title": row["title"],
                "group": row["group"],
                "priority": row["default_priority"],
                "owner": row["default_owner"],
                "recommended_action": row["default_action"],
                "missing_evidence": ["本周期当前证据"],
                "evidence_source": "未提供",
                "next_action": row["default_action"],
                "evidence_complete": False,
            }
    return list(normalized.values())


def render_alert(item: dict) -> list[str]:
    source = str(item.get("source", "未提供"))
    observed_at = str(item.get("observed_at", "未提供"))
    observed_value = str(item.get("observed_value", "未提供"))
    evidence = "完整" if item["evidence_complete"] else "不完整，需复核"
    lines = [
        f"### [{item['priority']}] {item['title']}",
        "",
        f"- 观测：{item['summary']}",
        f"- 实际值：{observed_value}",
        f"- 来源与时间：{source}；{observed_at}",
        f"- 证据状态：{evidence}",
        f"- 建议动作：{item['recommended_action']}",
        f"- 负责人：{item['owner']}",
    ]
    if item.get("priority_reason"):
        lines.append(f"- 优先级说明：{item['priority_reason']}")
    lines.extend(
        [
            "- 审批边界：本报告仅提出动作，不授权外部修改或发送。",
            "",
        ]
    )
    return lines


def render_unknown(item: dict) -> list[str]:
    missing = item.get("missing_evidence") or ["未明确列出"]
    source = str(item.get("evidence_source") or item.get("source") or "未明确")
    next_action = str(item.get("next_action") or item.get("recommended_action") or "补充当前证据")
    return [
        f"- {item['title']}",
        f"  - 当前边界：{item['summary']}",
        f"  - 缺失证据：{'、'.join(missing)}",
        f"  - 应补来源：{source}",
        f"  - 补数动作：{next_action}",
        f"  - 负责人：{item['owner']}",
    ]


def render_report(
    payload: dict, observations: list[dict], include_ok: bool, exceptions_only: bool
) -> str:
    applicable = [item for item in observations if item["status"] != "not_applicable"]
    verified = [item for item in applicable if item["status"] in {"alert", "ok"}]
    alerts = sorted(
        (item for item in observations if item["status"] == "alert"),
        key=lambda item: (PRIORITY_ORDER[item["priority"]], item["title"]),
    )
    unknown = sorted(
        (item for item in observations if item["status"] == "unknown"),
        key=lambda item: item["title"],
    )
    ok_items = sorted(
        (item for item in observations if item["status"] == "ok"),
        key=lambda item: item["title"],
    )
    not_applicable = sorted(
        (item for item in observations if item["status"] == "not_applicable"),
        key=lambda item: item["title"],
    )
    counts = Counter(item["priority"] for item in alerts)
    coverage = 100.0 if not applicable else len(verified) / len(applicable) * 100

    if counts["P0"]:
        decision = f"存在 {counts['P0']} 项 P0，需在 24 小时内处理。"
    elif counts["P1"]:
        decision = f"无 P0；存在 {counts['P1']} 项 P1，需在 7 天内处理。"
    elif counts["P2"]:
        decision = f"仅有 {counts['P2']} 项 P2，纳入 30 天排期。"
    elif unknown:
        decision = "未发现已验证异常，但证据覆盖不完整，不能判定全部正常。"
    else:
        decision = "本周期未发现异常，当前适用检查项已全部验证。"

    lines = [
        f"# {payload['store']} 独立站运营异常报告",
        "",
        f"- 周期：{payload['period']}",
        f"- 生成时间：{payload['generated_at']}",
        f"- 当前证据覆盖率：{coverage:.1f}%（{len(verified)}/{len(applicable)}）",
        f"- 异常：P0 {counts['P0']} / P1 {counts['P1']} / P2 {counts['P2']}",
        f"- 结论：{decision}",
        "",
        "## 需要老板关注",
        "",
    ]

    boss_alerts = [item for item in alerts if item["priority"] in {"P0", "P1"}]
    if boss_alerts:
        for item in boss_alerts:
            lines.extend(render_alert(item))
    else:
        lines.extend(["无需老板立即处理。", ""])

    lines.extend(["## 待审批动作", ""])
    approval_items = [item for item in alerts if item.get("approval_required")]
    if approval_items:
        for item in approval_items:
            lines.append(
                f"- [{item['priority']}] {item['title']}：{item['approval_action']}（负责人：{item['owner']}）"
            )
    else:
        lines.append("无待审批动作。")
    lines.append("")

    p2_alerts = [item for item in alerts if item["priority"] == "P2"]
    if p2_alerts:
        lines.extend(["## 运营排期", ""])
        for item in p2_alerts:
            lines.extend(render_alert(item))
    elif not exceptions_only:
        lines.extend(["## 运营排期", ""])
        lines.extend(["无 P2 异常。", ""])

    lines.extend(["## 未验证与数据限制", ""])
    if unknown:
        for item in unknown:
            lines.extend(render_unknown(item))
    else:
        lines.append("- 无 unknown 项。")
    if not_applicable:
        lines.append("- 不适用项：" + "、".join(item["title"] for item in not_applicable))
    if not exceptions_only:
        lines.extend(["", "## 已验证正常", ""])
        lines.append(f"已验证正常 {len(ok_items)} 项。")
        if include_ok and ok_items:
            lines.extend(f"- {item['title']}：{item['summary']}" for item in ok_items)

    lines.extend(
        [
            "",
            "---",
            "",
            "本报告为只读诊断结果，不授权调整预算、改价、改库存、退款、发信、联系客户或发布内容。",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    skill_dir = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="归一化观察结果 JSON")
    parser.add_argument("--out", required=True, type=Path, help="输出 Markdown 报告")
    parser.add_argument(
        "--catalog",
        type=Path,
        default=skill_dir / "references" / "check-catalog.csv",
        help="检查目录 CSV",
    )
    parser.add_argument("--include-ok", action="store_true", help="展开已验证正常项")
    parser.add_argument(
        "--exceptions-only",
        action="store_true",
        help="只输出异常、缺失证据和待审批动作；省略空的 P2 区块和正常项",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        if args.include_ok and args.exceptions_only:
            fail("--include-ok 与 --exceptions-only 不能同时使用")
        catalog = load_catalog(args.catalog)
        payload = load_payload(args.input)
        expected = expected_catalog(catalog, payload["period"])
        observations = normalize_observations(payload, expected)
        report = render_report(payload, observations, args.include_ok, args.exceptions_only)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
