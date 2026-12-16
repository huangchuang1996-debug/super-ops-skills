#!/usr/bin/env python3
"""Build deterministic commerce creative scaffolds, not platform facts."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from typing import Sequence


SCHEMA_VERSION = 1
DRAMAS = ("逆袭", "温情", "职场", "家庭", "搞笑", "测评")
STAGES = (
    ("证据钩子", "用已核验事实提出具体问题，不承诺结果"),
    ("使用情境", "展示目标受众的真实任务与限制"),
    ("产品介入", "演示与卖点证据直接对应的功能"),
    ("异议验证", "说明限制、适用条件和待验证信息"),
    ("决策提示", "复述可核验规格、价格条件与披露要求"),
    ("行动指引", "使用清晰且不过度施压的行动提示"),
)
STAGE_WEIGHTS = (10, 25, 25, 20, 12, 8)
BUDGET_WEIGHTS = (55, 30, 15)


@dataclass(frozen=True)
class Brief:
    product: str
    category: str
    audience: str
    evidence: tuple[str, ...] = ()
    duration: int = 60
    drama: str = "测评"
    budget_yuan: str | None = None


def _clean(value: str, field: str) -> str:
    cleaned = " ".join(value.split())
    if not cleaned:
        raise ValueError(f"{field} must not be empty")
    if len(cleaned) > 500:
        raise ValueError(f"{field} must not exceed 500 characters")
    return cleaned


def allocate_units(total: int, weights: Sequence[int]) -> list[int]:
    """Allocate an integer total by cumulative half-up boundaries."""
    if total <= 0:
        raise ValueError("total must be positive")
    if not weights or any(weight < 0 for weight in weights) or sum(weights) <= 0:
        raise ValueError("weights must contain a positive total and no negatives")

    weight_total = Decimal(sum(weights))
    boundaries = [0]
    cumulative = 0
    for weight in weights:
        cumulative += weight
        boundary = (Decimal(total) * Decimal(cumulative) / weight_total).quantize(
            Decimal("1"), rounding=ROUND_HALF_UP
        )
        boundaries.append(int(boundary))
    return [boundaries[index + 1] - boundaries[index] for index in range(len(weights))]


def _parse_yuan(value: str) -> int:
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("budget must be a decimal amount") from exc
    if not amount.is_finite() or amount <= 0 or amount.as_tuple().exponent < -2:
        raise ValueError("budget must be positive with at most two decimal places")
    return int((amount * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def allocate_budget(value: str) -> dict[str, int]:
    """Return a planning allocation in fen; this is not a performance forecast."""
    production, media, contingency = allocate_units(_parse_yuan(value), BUDGET_WEIGHTS)
    return {
        "production": production,
        "media": media,
        "contingency": contingency,
    }


def build_scaffold(brief: Brief) -> dict[str, object]:
    product = _clean(brief.product, "product")
    category = _clean(brief.category, "type")
    audience = _clean(brief.audience, "audience")
    if brief.duration < 15 or brief.duration > 600:
        raise ValueError("duration must be between 15 and 600 seconds")
    if brief.drama not in DRAMAS:
        raise ValueError(f"drama must be one of: {', '.join(DRAMAS)}")

    evidence = tuple(_clean(item, "evidence") for item in brief.evidence)
    durations = allocate_units(brief.duration, STAGE_WEIGHTS)
    scenes = []
    elapsed = 0
    for index, ((stage, purpose), seconds) in enumerate(zip(STAGES, durations), start=1):
        scenes.append(
            {
                "duration_seconds": seconds,
                "end_second": elapsed + seconds,
                "index": index,
                "purpose": purpose,
                "stage": stage,
                "start_second": elapsed,
            }
        )
        elapsed += seconds

    gaps = []
    if not evidence:
        gaps.append("缺少可引用的商品规格、资质或演示证据")
    gaps.extend(("核验当前商品价格与库存", "核验发布当日平台规则和类目要求"))

    result: dict[str, object] = {
        "audience": audience,
        "category": category,
        "drama": brief.drama,
        "duration_seconds": brief.duration,
        "evidence": list(evidence),
        "product": product,
        "schema_version": SCHEMA_VERSION,
        "scenes": scenes,
        "status": "scaffold_not_platform_fact",
        "verification_gaps": gaps,
    }
    if brief.budget_yuan is not None:
        result["budget"] = {
            "allocation_fen": allocate_budget(brief.budget_yuan),
            "currency": "CNY",
            "input_yuan": format(Decimal(_parse_yuan(brief.budget_yuan)) / 100, ".2f"),
            "note": "规划占位，不是投放建议或效果预测",
        }
    return result


def _md_cell(value: object) -> str:
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def render_markdown(scaffold: dict[str, object]) -> str:
    lines = [
        "# 短剧电商创意脚手架",
        "",
        "> 状态：创意脚手架，不代表当前平台规则、审核结论或业绩预测。发布前须完成核验。",
        "",
        "## Brief",
        "",
        "| 字段 | 内容 |",
        "| --- | --- |",
    ]
    for label, key in (("产品", "product"), ("类目", "category"), ("受众", "audience"), ("叙事", "drama"), ("时长", "duration_seconds")):
        value = scaffold[key]
        suffix = " 秒" if key == "duration_seconds" else ""
        lines.append(f"| {label} | {_md_cell(value)}{suffix} |")

    evidence = scaffold["evidence"]
    lines.extend(("", "## 输入证据", ""))
    lines.extend(f"- {_md_cell(item)}" for item in evidence)
    if not evidence:
        lines.append("- 待补充：不可据此撰写功效或结果主张")

    lines.extend(("", "## 分镜", "", "| # | 时间 | 阶段 | 任务 |", "| ---: | --- | --- | --- |"))
    for scene in scaffold["scenes"]:
        lines.append(
            f"| {scene['index']} | {scene['start_second']}-{scene['end_second']}s | "
            f"{_md_cell(scene['stage'])} | {_md_cell(scene['purpose'])} |"
        )

    budget = scaffold.get("budget")
    if budget:
        lines.extend(("", "## 预算占位", "", f"- 输入：CNY {budget['input_yuan']}", f"- 制作：{budget['allocation_fen']['production']} 分", f"- 媒体：{budget['allocation_fen']['media']} 分", f"- 预备：{budget['allocation_fen']['contingency']} 分", f"- {budget['note']}"))

    lines.extend(("", "## 发布前核验", ""))
    lines.extend(f"- [ ] {_md_cell(item)}" for item in scaffold["verification_gaps"])
    return "\n".join(lines) + "\n"


def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="生成确定性的短剧电商创意脚手架（不是平台事实或效果预测）")
    subparsers = parser.add_subparsers(dest="command", required=True)
    script = subparsers.add_parser("script", help="生成脚手架")
    script.add_argument("product", help="产品名称")
    script.add_argument("--type", required=True, dest="category", help="产品类目")
    script.add_argument("--audience", required=True, help="基于 brief 的目标受众")
    script.add_argument("--evidence", action="append", default=[], help="可核验的公开证据，可重复")
    script.add_argument("--drama", choices=DRAMAS, default="测评", help="叙事框架")
    script.add_argument("--duration", type=int, default=60, help="总时长，15-600 秒")
    script.add_argument("--budget", help="可选规划预算（人民币元），不预测效果")
    script.add_argument("--format", choices=("markdown", "json"), default="markdown")
    script.add_argument("--output", type=Path, help="可选 UTF-8 输出文件；省略时写入标准输出")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = create_parser()
    args = parser.parse_args(argv)
    try:
        scaffold = build_scaffold(
            Brief(
                product=args.product,
                category=args.category,
                audience=args.audience,
                evidence=tuple(args.evidence),
                duration=args.duration,
                drama=args.drama,
                budget_yuan=args.budget,
            )
        )
    except ValueError as exc:
        parser.error(str(exc))

    content = (
        json.dumps(scaffold, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
        if args.format == "json"
        else render_markdown(scaffold)
    )
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(content, encoding="utf-8", newline="\n")
        except OSError as exc:
            parser.error(f"cannot write output: {exc}")
    else:
        sys.stdout.write(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
