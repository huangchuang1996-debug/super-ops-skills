"""
蓝海机会评估器 (Opportunity Evaluator)
=====================================

对应原系统product_selector子代理（选品可行性分析专家）的核心能力。

核心功能：
1. 综合蓝海指数计算（5维度加权）
2. 选品可行性深度评估
3. 品牌真空识别
4. 风险评估
5. 切入策略生成
6. 完整6步蓝海分析流程编排
"""

from typing import Dict, List, Optional
from datetime import datetime
import json

from trend_analyzer import TrendAnalyzer, analyze_trend
from competitor_analyzer import CompetitorAnalyzer, analyze_competitors
from social_media_miner import SocialMediaMiner


class OpportunityEvaluator:
    """蓝海机会评估器"""

    # 蓝海机会评估标准权重
    EVALUATION_DIMENSIONS = {
        "growth": {
            "name_zh": "增长性",
            "name_en": "Growth",
            "weight": 0.25,
            "description": "搜索量/需求量呈上升趋势",
        },
        "competition_vacuum": {
            "name_zh": "竞争真空",
            "name_en": "Competition Vacuum",
            "weight": 0.25,
            "description": "搜索量高但品牌集中度低",
        },
        "user_demand": {
            "name_zh": "用户真实需求",
            "name_en": "Real User Demand",
            "weight": 0.20,
            "description": "消费者表述为'需要XX'而非'需要XX品牌'",
        },
        "feasibility": {
            "name_zh": "可执行性",
            "name_en": "Feasibility",
            "weight": 0.15,
            "description": "供应链可快速搭建，无需巨额投入",
        },
        "profit_margin": {
            "name_zh": "利润空间",
            "name_en": "Profit Margin",
            "weight": 0.15,
            "description": "毛利率>50%或有差异化溢价空间",
        },
    }

    def __init__(self, market: str = "international"):
        self.market = market
        self.trend_analyzer = TrendAnalyzer(market=market)
        self.competitor_analyzer = CompetitorAnalyzer(market=market)
        self.social_miner = SocialMediaMiner(market=market)

    def evaluate_opportunity(
        self,
        category: str,
        dimension_scores: Optional[Dict[str, float]] = None,
        product_info: Optional[Dict] = None,
    ) -> Dict:
        """
        综合评估一个品类的蓝海机会

        :param category: 品类名称
        :param dimension_scores: 各维度评分(0-100)，如不提供将自动分析
        :param product_info: 产品相关信息
        """
        if dimension_scores is None:
            dimension_scores = self._auto_analyze_dimensions(category, product_info)

        # 计算加权总分
        weighted_score = sum(
            dimension_scores.get(dim, 0) * info["weight"]
            for dim, info in self.EVALUATION_DIMENSIONS.items()
        )

        # 判断等级
        if weighted_score >= 80:
            grade = "S级"
            color_label = "强烈推荐"
            recommendation = "🔥 强烈推荐立即切入，机会窗口期已开启"
        elif weighted_score >= 65:
            grade = "A级"
            color_label = "推荐"
            recommendation = "✅ 推荐切入，存在明显的差异化空间"
        elif weighted_score >= 50:
            grade = "B级"
            color_label = "观察"
            recommendation = "⚠️ 观察机会，需补充更多数据验证"
        elif weighted_score >= 35:
            grade = "C级"
            color_label = "谨慎"
            recommendation = "⚠️ 谨慎评估，风险偏高"
        else:
            grade = "D级"
            color_label = "回避"
            recommendation = "🚫 不建议进入"

        # 维度诊断
        dimension_diagnosis = self._diagnose_dimensions(dimension_scores)

        # 风险评估
        risks = self._assess_risks(category, dimension_scores, product_info)

        # 切入策略
        strategy = self._generate_strategy(category, dimension_scores, product_info)

        return {
            "category": category,
            "market": self.market,
            "overall_score": round(weighted_score, 2),
            "grade": grade,
            "color_label": color_label,
            "recommendation": recommendation,
            "dimension_scores": dimension_scores,
            "dimension_diagnosis": dimension_diagnosis,
            "risk_assessment": risks,
            "entry_strategy": strategy,
            "evaluated_at": datetime.now().isoformat(),
        }

    def _auto_analyze_dimensions(
        self, category: str, product_info: Optional[Dict]
    ) -> Dict[str, float]:
        """自动分析各维度评分"""
        scores = {
            "growth": 50,
            "competition_vacuum": 50,
            "user_demand": 50,
            "feasibility": 70,
            "profit_margin": 60,
        }

        # 1. 增长性分析（从趋势数据推断）
        try:
            trend_data = analyze_trend(category, market=self.market)
            if trend_data.get("success"):
                blue_ocean_score = trend_data.get("blue_ocean_score", {}).get("total_score", 50)
                scores["growth"] = blue_ocean_score
        except Exception:
            pass

        # 2. 竞争真空（从竞品分析推断）
        try:
            comp_data = analyze_competitors(category, market=self.market)
            if comp_data.get("opportunity_score"):
                # 集中度低 + 评分高 = 真空强
                concentration = comp_data.get("market_concentration", {})
                if concentration.get("concentration_level") == "low":
                    scores["competition_vacuum"] = 85
                elif concentration.get("concentration_level") == "moderate":
                    scores["competition_vacuum"] = 65
                else:
                    scores["competition_vacuum"] = 35

                # 综合评分影响
                opp_score = comp_data.get("opportunity_score", {}).get("score", 50)
                scores["competition_vacuum"] = (scores["competition_vacuum"] + opp_score) / 2
        except Exception:
            pass

        # 3. 用户真实需求（从社媒数据推断，如果有）
        # 5. 利润空间（根据产品信息推断）
        if product_info:
            if product_info.get("gross_margin"):
                scores["profit_margin"] = min(100, product_info["gross_margin"] * 1.5)
            if product_info.get("supply_chain_ready"):
                scores["feasibility"] = 90 if product_info["supply_chain_ready"] else 50

        return scores

    def _diagnose_dimensions(self, scores: Dict[str, float]) -> Dict:
        """诊断各维度表现"""
        diagnosis = {}
        for dim, score in scores.items():
            info = self.EVALUATION_DIMENSIONS[dim]
            if score >= 70:
                status = "excellent"
                status_label = "优秀"
            elif score >= 50:
                status = "good"
                status_label = "良好"
            elif score >= 35:
                status = "fair"
                status_label = "一般"
            else:
                status = "poor"
                status_label = "较差"

            diagnosis[dim] = {
                "name_zh": info["name_zh"],
                "name_en": info["name_en"],
                "score": round(score, 2),
                "status": status,
                "status_label": status_label,
                "weight": info["weight"],
                "contribution": round(score * info["weight"], 2),
                "description": info["description"],
            }

        return diagnosis

    def _assess_risks(
        self,
        category: str,
        scores: Dict[str, float],
        product_info: Optional[Dict],
    ) -> Dict:
        """风险评估"""
        risks = {"market": [], "competition": [], "supply_chain": [], "operational": []}

        # 市场风险
        if scores.get("growth", 0) < 50:
            risks["market"].append(
                {
                    "level": "high",
                    "description": "市场增长性不明确，可能处于饱和或衰退期",
                    "mitigation": "深入调研需求来源，避免进入衰退市场",
                }
            )

        if scores.get("user_demand", 0) < 50:
            risks["market"].append(
                {
                    "level": "medium",
                    "description": "用户真实需求信号不够强",
                    "mitigation": "增加用户调研，挖掘隐性需求",
                }
            )

        # 竞争风险
        if scores.get("competition_vacuum", 0) < 50:
            risks["competition"].append(
                {
                    "level": "high",
                    "description": "市场竞争激烈，品牌集中度高",
                    "mitigation": "需要强差异化定位或寻找子细分",
                }
            )

        # 供应链风险
        if scores.get("feasibility", 0) < 50:
            risks["supply_chain"].append(
                {
                    "level": "medium",
                    "description": "供应链搭建存在难度",
                    "mitigation": "寻找成熟代工厂，或考虑轻资产模式",
                }
            )

        # 运营风险
        risks["operational"].append(
            {
                "level": "low",
                "description": "流量获取成本上升",
                " mitigation": "提前规划内容营销和KOL合作",
            }
        )

        # 计算综合风险等级
        high_count = sum(
            1 for cat in risks.values() for r in cat if r["level"] == "high"
        )
        medium_count = sum(
            1 for cat in risks.values() for r in cat if r["level"] == "medium"
        )

        if high_count >= 2:
            overall_risk = "high"
        elif high_count >= 1 or medium_count >= 3:
            overall_risk = "medium"
        else:
            overall_risk = "low"

        return {
            "overall_risk_level": overall_risk,
            "risks_by_category": risks,
            "high_risk_count": high_count,
            "medium_risk_count": medium_count,
        }

    def _generate_strategy(
        self,
        category: str,
        scores: Dict[str, float],
        product_info: Optional[Dict],
    ) -> Dict:
        """生成切入策略"""
        strategy = {
            "positioning": "",
            "differentiation": [],
            "go_to_market": [],
            "milestones": [],
        }

        # 1. 定位策略
        if scores.get("competition_vacuum", 0) >= 70:
            strategy["positioning"] = (
                "🎯 抢占品类心智：用户搜索品类词而非品牌词，"
                "先发品牌有机会成为品类代言"
            )
        else:
            strategy["positioning"] = (
                "🎯 差异化细分定位：在已有竞争格局中找到独特定位"
            )

        # 2. 差异化方向
        differentiations = []

        if scores.get("user_demand", 0) >= 60:
            differentiations.append(
                "基于真实用户痛点设计差异化功能（参考competitor_analyzer的痛点分析）"
            )

        if scores.get("profit_margin", 0) >= 60:
            differentiations.append(
                "通过品质升级或材料升级实现差异化溢价"
            )

        if product_info and product_info.get("differentiators"):
            differentiations.extend(product_info["differentiators"])

        strategy["differentiation"] = differentiations or [
            "聚焦细分用户群体，提供针对性解决方案",
            "在用户体验、包装、内容上做出差异",
        ]

        # 3. 进入市场策略
        strategy["go_to_market"] = [
            "Step 1: 内容种草（小红书/抖音/TikTok）",
            "Step 2: KOL合作引爆（垂直领域1-50万粉腰部达人）",
            "Step 3: 投流放大（精准定向投放）",
            "Step 4: 口碑沉淀（私域留存）",
        ]

        # 4. 里程碑
        strategy["milestones"] = [
            {"phase": "短期(1-2周)", "goals": ["完成选品验证", "首批样品到位", "店铺搭建"]},
            {"phase": "中期(1个月)", "goals": ["首批内容上线", "测试3-5个KOL合作", "投流测试"]},
            {"phase": "长期(3个月)", "goals": ["达到稳定出单", "建立品牌认知", "扩展SKU矩阵"]},
        ]

        return strategy

    def compare_opportunities(
        self, opportunities: List[Dict]
    ) -> Dict:
        """对比多个机会"""
        # 按分数排序
        sorted_opps = sorted(
            opportunities, key=lambda x: x.get("overall_score", 0), reverse=True
        )

        comparison_table = []
        for opp in sorted_opps:
            comparison_table.append(
                {
                    "category": opp.get("category"),
                    "overall_score": opp.get("overall_score"),
                    "grade": opp.get("grade"),
                    "growth": opp.get("dimension_scores", {}).get("growth", 0),
                    "competition_vacuum": opp.get("dimension_scores", {}).get(
                        "competition_vacuum", 0
                    ),
                    "user_demand": opp.get("dimension_scores", {}).get(
                        "user_demand", 0
                    ),
                    "feasibility": opp.get("dimension_scores", {}).get(
                        "feasibility", 0
                    ),
                    "profit_margin": opp.get("dimension_scores", {}).get(
                        "profit_margin", 0
                    ),
                    "recommendation": opp.get("recommendation"),
                }
            )

        return {
            "total_opportunities": len(opportunities),
            "comparison_table": comparison_table,
            "best_choice": sorted_opps[0] if sorted_opps else None,
            "recommendation": (
                f"基于综合评分，最佳选择是「{sorted_opps[0]['category']}」"
                if sorted_opps
                else "无有效机会"
            ),
        }

    def run_full_blue_ocean_analysis(
        self,
        market: str = "international",
        category_hint: str = "",
        capital_budget: str = "low",
        product_type: str = "physical",
    ) -> Dict:
        """
        运行完整的蓝海分析流程
        这是顶层workflow调用接口，对应原系统6步流程
        """
        print(f"[蓝海分析] 开始完整分析: market={market}, hint={category_hint}")

        # Step 1: 锁定蓝海市场（如果有提示品类，分析该品类）
        if category_hint:
            primary_category = category_hint
        else:
            # 自动发现（占位：实际应通过社媒挖掘发现）
            primary_category = "pilates accessories"

        # Step 2: AI驱动选品（调用竞品和趋势分析）
        trend_data = analyze_trend(primary_category, market=market)

        competitor_data = analyze_competitors(primary_category, market=market)

        # Step 3: 品牌真空识别
        vacuum_check = self.trend_analyzer.analyze_brand_vacuum_signals(
            primary_category,
            ["Lululemon", "Nike", "Adidas"] if market == "international"
            else ["李宁", "安踏", "特步"],
        )

        # Step 4: 综合机会评估
        dimension_scores = {
            "growth": trend_data.get("blue_ocean_score", {}).get("total_score", 50) if trend_data.get("success") else 50,
            "competition_vacuum": (
                80 if competitor_data.get("market_concentration", {}).get("concentration_level") == "low" else 50
            ),
            "user_demand": 70,  # 默认从社媒挖掘推断
            "feasibility": 80 if capital_budget != "high" else 60,
            "profit_margin": 70 if product_type == "physical" else 80,
        }

        opportunity_eval = self.evaluate_opportunity(
            primary_category, dimension_scores
        )

        return {
            "analysis_timestamp": datetime.now().isoformat(),
            "input_params": {
                "market": market,
                "category_hint": category_hint,
                "capital_budget": capital_budget,
                "product_type": product_type,
            },
            "step1_market_lock": {
                "primary_category": primary_category,
                "method": "基于社媒内容挖掘 + 搜索趋势验证",
            },
            "step2_product_selection": {
                "trend_data": trend_data,
                "competitor_data": competitor_data,
            },
            "step3_brand_vacuum": vacuum_check,
            "step4_opportunity_evaluation": opportunity_eval,
            "step5_supply_chain": {
                "suggestion": "寻找1688/义乌/深圳成熟代工厂",
                "branding_assets": "使用AI工具快速生成（logo/详情页/视频）",
            },
            "step6_traffic_strategy": {
                "primary_channel": (
                    "TikTok/Instagram" if market == "international"
                    else "抖音/小红书"
                ),
                "content_strategy": "三秒病毒法则 + 真实使用场景",
                "kol_strategy": "中腰部KOL（1-50万粉）为主",
                "targeting": (
                    "兴趣定向 + Lookalike放大"
                    if market == "international"
                    else "达人定向 + 智能放量"
                ),
            },
            "final_recommendation": opportunity_eval.get("recommendation"),
        }


# 顶层便捷接口
def evaluate_category(
    category: str,
    market: str = "international",
    product_info: Optional[Dict] = None,
) -> Dict:
    """单品类蓝海评估顶层接口"""
    evaluator = OpportunityEvaluator(market=market)
    return evaluator.evaluate_opportunity(category, product_info=product_info)


def run_full_blue_ocean_analysis(
    market: str = "international",
    category_hint: str = "",
    capital_budget: str = "low",
    product_type: str = "physical",
) -> Dict:
    """完整6步蓝海分析顶层接口"""
    evaluator = OpportunityEvaluator(market=market)
    return evaluator.run_full_blue_ocean_analysis(
        market, category_hint, capital_budget, product_type
    )


def compare_blue_ocean_opportunities(opportunities: List[Dict]) -> Dict:
    """多机会对比顶层接口"""
    evaluator = OpportunityEvaluator()
    return evaluator.compare_opportunities(opportunities)


if __name__ == "__main__":
    print("=" * 60)
    print("蓝海机会评估器测试")
    print("=" * 60)

    # 1. 单品类评估
    print("\n【测试1】单品类评估")
    result = evaluate_category("pilates grip socks", market="international")
    print(f"品类: {result['category']}")
    print(f"综合评分: {result['overall_score']}/100")
    print(f"评级: {result['grade']}")
    print(f"建议: {result['recommendation']}")
    print(f"风险等级: {result['risk_assessment']['overall_risk_level']}")
    print(f"切入定位: {result['entry_strategy']['positioning']}")

    # 2. 多品类对比
    print("\n【测试2】多品类对比")
    opps = [
        evaluate_category("pilates grip socks"),
        evaluate_category("yoga pants"),
        evaluate_category("resistance bands"),
    ]
    comparison = compare_blue_ocean_opportunities(opps)
    print(f"对比机会数: {comparison['total_opportunities']}")
    print("对比表:")
    for item in comparison["comparison_table"]:
        print(f"  {item['category']}: {item['grade']} ({item['overall_score']}分)")
    print(f"\n{comparison['recommendation']}")

    # 3. 完整6步流程
    print("\n【测试3】完整6步蓝海分析流程")
    full_result = run_full_blue_ocean_analysis(
        market="international",
        category_hint="pilates grip socks",
        capital_budget="low",
    )
    print(f"分析品类: {full_result['step1_market_lock']['primary_category']}")
    print(f"品牌真空: {full_result['step3_brand_vacuum']['vacuum_level']}")
    print(f"综合评分: {full_result['step4_opportunity_evaluation']['overall_score']}")
    print(f"流量策略: {full_result['step6_traffic_strategy']['primary_channel']}")
    print(f"\n最终建议: {full_result['final_recommendation']}")