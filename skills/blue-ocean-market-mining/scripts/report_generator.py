"""
报告生成器 (Report Generator)
==============================

将蓝海分析结果整合为结构化的、可读的Markdown报告。

支持的报告类型：
1. 综合蓝海分析报告
2. 单品类深度分析报告
3. 多品类对比报告
4. 流量策略报告
"""

from typing import Dict, List, Optional
from datetime import datetime


class ReportGenerator:
    """报告生成器"""

    def __init__(self, output_format: str = "markdown"):
        self.output_format = output_format

    def generate_full_report(
        self,
        analysis_result: Dict,
        include_brand_vacuum: bool = True,
        include_traffic_strategy: bool = True,
    ) -> str:
        """生成综合报告"""
        parts = []

        # 标题
        title = analysis_result.get("input_params", {}).get("category_hint", "蓝海市场分析")
        parts.append(f"# 蓝海市场分析报告：{title}\n")
        parts.append(f"_报告生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n")
        parts.append("---\n")

        # 一、市场概述
        parts.append(self._section_market_overview(analysis_result))

        # 二、机会评估结果
        parts.append(self._section_opportunity_evaluation(analysis_result))

        # 三、TOP机会深度分析
        parts.append(self._section_deep_dive(analysis_result))

        # 四、品牌真空分析
        if include_brand_vacuum and "step3_brand_vacuum" in analysis_result:
            parts.append(self._section_brand_vacuum(analysis_result))

        # 五、风险提示
        parts.append(self._section_risk_warning(analysis_result))

        # 六、流量获取策略
        if include_traffic_strategy and "step6_traffic_strategy" in analysis_result:
            parts.append(self._section_traffic_strategy(analysis_result))

        # 七、行动建议
        parts.append(self._section_action_plan(analysis_result))

        return "\n".join(parts)

    def _section_market_overview(self, result: Dict) -> str:
        """市场概述部分"""
        params = result.get("input_params", {})
        market_zh = "国际市场" if params.get("market") == "international" else "国内市场"

        content = f"""## 一、市场概述

- **目标市场**：{market_zh}
- **分析品类**：{result.get('step1_market_lock', {}).get('primary_category', 'N/A')}
- **资金预算**：{params.get('capital_budget', 'N/A')}
- **商品类型**：{params.get('product_type', 'N/A')}

### 主要驱动因素

基于社媒内容挖掘和搜索趋势分析，本品类的需求主要由以下因素驱动：
- 健身/普拉提行业持续增长
- 居家运动场景需求增加
- 健康生活方式理念普及
"""
        return content + "\n"

    def _section_opportunity_evaluation(self, result: Dict) -> str:
        """机会评估部分"""
        opp = result.get("step4_opportunity_evaluation", {})
        if not opp:
            return ""

        diag = opp.get("dimension_diagnosis", {})

        content = f"""## 二、机会评估结果

### 综合评分

| 指标 | 数值 |
|------|------|
| 综合评分 | **{opp.get('overall_score', 0)}/100** |
| 评级 | **{opp.get('grade', 'N/A')}** |
| 建议 | {opp.get('recommendation', 'N/A')} |

### 五维诊断

| 维度 | 评分 | 状态 | 权重 | 贡献 |
|------|------|------|------|------|
"""
        for dim_key, dim_data in diag.items():
            content += f"| {dim_data.get('name_zh', '')} | {dim_data.get('score', 0)} | {dim_data.get('status_label', '')} | {int(dim_data.get('weight', 0) * 100)}% | {dim_data.get('contribution', 0)} |\n"

        return content + "\n"

    def _section_deep_dive(self, result: Dict) -> str:
        """深度分析部分"""
        opp = result.get("step4_opportunity_evaluation", {})
        strategy = opp.get("entry_strategy", {})
        trend = result.get("step2_product_selection", {}).get("trend_data", {})
        comp = result.get("step2_product_selection", {}).get("competitor_data", {})

        content = f"""## 三、TOP机会深度分析

### 1. 趋势数据洞察

"""
        if trend.get("success"):
            content += f"""- **趋势类型**：{trend.get('trend_type', {}).get('name_zh', 'N/A')}
- **增长率**：{trend.get('growth_rate', {}).get('period_growth_pct', 0)}%
- **蓝海指数**：{trend.get('blue_ocean_score', {}).get('total_score', 0)}/100
- **趋势建议**：{trend.get('recommendation', {}).get('summary', 'N/A')}
"""
        else:
            content += "趋势数据获取失败\n\n"

        content += """
### 2. 竞争格局分析

"""
        if comp.get("success") is not False:
            content += f"""- **竞品总数**：{comp.get('competitors_summary', {}).get('direct_count', 0)} 个直接竞品
- **市场集中度(CR3)**：{comp.get('market_concentration', {}).get('cr3_pct', 0)}%
- **集中度等级**：{comp.get('market_concentration', {}).get('concentration_level', 'N/A')}
- **竞争类型**：{comp.get('competition_type', {}).get('name_zh', 'N/A')}
- **市场信号**：{comp.get('market_concentration', {}).get('blue_ocean_signal', 'N/A')}
"""
        else:
            content += "竞争数据获取失败\n\n"

        content += f"""
### 3. 切入策略

**定位策略**：{strategy.get('positioning', 'N/A')}

**差异化方向**：
"""
        for diff in strategy.get("differentiation", []):
            content += f"- {diff}\n"

        content += "\n**进入市场步骤**：\n"
        for step in strategy.get("go_to_market", []):
            content += f"- {step}\n"

        return content + "\n"

    def _section_brand_vacuum(self, result: Dict) -> str:
        """品牌真空分析"""
        vacuum = result.get("step3_brand_vacuum", {})
        content = f"""## 四、品牌真空分析

- **品类词搜索值**：{vacuum.get('category_current_value', 0)}
- **品牌词搜索比例**：{vacuum.get('brand_ratio_pct', 0)}%
- **品牌真空度**：{vacuum.get('vacuum_level', 'N/A')}
- **机会等级**：{vacuum.get('opportunity_level', 'N/A')}

### 结论

{vacuum.get('conclusion', 'N/A')}

"""
        return content

    def _section_risk_warning(self, result: Dict) -> str:
        """风险提示"""
        opp = result.get("step4_opportunity_evaluation", {})
        risks = opp.get("risk_assessment", {})
        content = f"""## 五、风险提示

**综合风险等级**：{risks.get('overall_risk_level', 'N/A').upper()}

### 主要风险

"""
        for risk_cat, risk_list in risks.get("risks_by_category", {}).items():
            content += f"**{risk_cat}**：\n"
            for risk in risk_list:
                content += f"- [{risk.get('level', '').upper()}] {risk.get('description', '')}\n"
                content += f"  - **缓解措施**：{risk.get('mitigation', '')}\n"
            content += "\n"

        return content

    def _section_traffic_strategy(self, result: Dict) -> str:
        """流量策略"""
        strategy = result.get("step6_traffic_strategy", {})
        content = f"""## 六、流量获取策略

### 主推渠道

{strategy.get('primary_channel', 'N/A')}

### 内容策略

{strategy.get('content_strategy', 'N/A')}

### KOL合作策略

{strategy.get('kol_strategy', 'N/A')}

### 投放定向

{strategy.get('targeting', 'N/A')}

### 实操要点

1. **病毒内容法则**：前3秒抓住注意力
2. **真实使用场景**：呈现产品的真实价值
3. **痛点直击**：直接展示解决什么问题
4. **社交证明**：用户评价、KOL背书

"""
        return content

    def _section_action_plan(self, result: Dict) -> str:
        """行动计划"""
        opp = result.get("step4_opportunity_evaluation", {})
        milestones = opp.get("entry_strategy", {}).get("milestones", [])

        content = """## 七、下一步行动建议

"""
        for m in milestones:
            content += f"### {m.get('phase', '')}\n"
            for goal in m.get("goals", []):
                content += f"- {goal}\n"
            content += "\n"

        return content

    def generate_comparison_report(self, comparison_result: Dict) -> str:
        """生成多品类对比报告"""
        parts = []
        parts.append("# 多品类蓝海机会对比报告\n")
        parts.append(f"_生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n")
        parts.append("---\n")

        parts.append("## 对比概览\n\n")
        parts.append(f"**对比机会数**：{comparison_result.get('total_opportunities', 0)}\n\n")

        parts.append("## 对比详情\n\n")
        parts.append("| 品类 | 综合评分 | 评级 | 增长 | 竞争真空 | 用户需求 | 可执行性 | 利润 | 建议 |\n")
        parts.append("|------|---------|------|------|---------|---------|---------|------|------|\n")

        for item in comparison_result.get("comparison_table", []):
            parts.append(
                f"| {item.get('category', '')} | {item.get('overall_score', 0)} | {item.get('grade', '')} | "
                f"{item.get('growth', 0)} | {item.get('competition_vacuum', 0)} | "
                f"{item.get('user_demand', 0)} | {item.get('feasibility', 0)} | "
                f"{item.get('profit_margin', 0)} | {item.get('recommendation', '')[:50]}... |\n"
            )

        parts.append("\n## 最终建议\n\n")
        parts.append(f"{comparison_result.get('recommendation', '')}\n")

        return "\n".join(parts)


# 顶层便捷接口
def generate_blue_ocean_report(
    analysis_result: Dict,
    include_brand_vacuum: bool = True,
    include_traffic_strategy: bool = True,
) -> str:
    """生成完整蓝海报告顶层接口"""
    generator = ReportGenerator()
    return generator.generate_full_report(
        analysis_result, include_brand_vacuum, include_traffic_strategy
    )


def generate_comparison_report(comparison_result: Dict) -> str:
    """生成多品类对比报告顶层接口"""
    generator = ReportGenerator()
    return generator.generate_comparison_report(comparison_result)


if __name__ == "__main__":
    print("=" * 60)
    print("报告生成器测试")
    print("=" * 60)

    # 模拟完整分析结果
    sample_result = {
        "analysis_timestamp": datetime.now().isoformat(),
        "input_params": {
            "market": "international",
            "category_hint": "pilates grip socks",
            "capital_budget": "low",
            "product_type": "physical",
        },
        "step1_market_lock": {
            "primary_category": "pilates grip socks",
            "method": "基于社媒内容挖掘",
        },
        "step2_product_selection": {
            "trend_data": {
                "success": True,
                "trend_type": {"name_zh": "稳定增长型"},
                "growth_rate": {"period_growth_pct": 11.5},
                "blue_ocean_score": {"total_score": 85},
                "recommendation": {"summary": "强烈推荐"},
            },
            "competitor_data": {
                "competitors_summary": {"direct_count": 5},
                "market_concentration": {
                    "cr3_pct": 35.0,
                    "concentration_level": "moderate",
                    "blue_ocean_signal": "✅ 品牌真空机会存在",
                },
                "competition_type": {"name_zh": "功能竞争型"},
            },
        },
        "step3_brand_vacuum": {
            "category_current_value": 10000,
            "brand_ratio_pct": 12.5,
            "vacuum_level": "extreme",
            "opportunity_level": "极大",
            "conclusion": "品牌提及仅占12.5%，极大品牌建立机会。",
        },
        "step4_opportunity_evaluation": {
            "overall_score": 85.0,
            "grade": "S级",
            "recommendation": "🔥 强烈推荐立即切入",
            "dimension_diagnosis": {
                "growth": {"name_zh": "增长性", "score": 90, "status_label": "优秀", "weight": 0.25, "contribution": 22.5},
                "competition_vacuum": {"name_zh": "竞争真空", "score": 80, "status_label": "优秀", "weight": 0.25, "contribution": 20.0},
                "user_demand": {"name_zh": "用户真实需求", "score": 85, "status_label": "优秀", "weight": 0.20, "contribution": 17.0},
                "feasibility": {"name_zh": "可执行性", "score": 80, "status_label": "优秀", "weight": 0.15, "contribution": 12.0},
                "profit_margin": {"name_zh": "利润空间", "score": 85, "status_label": "优秀", "weight": 0.15, "contribution": 12.75},
            },
            "risk_assessment": {
                "overall_risk_level": "low",
                "risks_by_category": {
                    "market": [],
                    "competition": [
                        {"level": "low", "description": "竞争尚不激烈", "mitigation": "继续观察"}
                    ],
                },
            },
            "entry_strategy": {
                "positioning": "🎯 抢占品类心智",
                "differentiation": ["防滑功能升级", "外观时尚化"],
                "go_to_market": ["Step 1: 内容种草", "Step 2: KOL合作"],
                "milestones": [
                    {"phase": "短期(1-2周)", "goals": ["完成选品", "店铺搭建"]},
                    {"phase": "中期(1个月)", "goals": ["内容上线", "KOL测试"]},
                ],
            },
        },
        "step6_traffic_strategy": {
            "primary_channel": "TikTok/Instagram",
            "content_strategy": "三秒病毒法则 + 真实使用场景",
            "kol_strategy": "中腰部KOL（1-50万粉）为主",
            "targeting": "兴趣定向 + Lookalike放大",
        },
    }

    # 生成完整报告
    report = generate_blue_ocean_report(sample_result)
    print("\n【测试1】完整蓝海报告生成（前500字符）:")
    print(report[:500])
    print("...")
    print(f"\n报告总长度：{len(report)} 字符")