"""
选品可行性分析脚本 (Product Selector)
=====================================

对应原系统 product_selector 子代理。
对特定品类进行深度评估，判断是否值得切入。

这是一个深度分析脚本，包含：
- 全维度品类评估
- 切入策略生成
- 风险评估
- 实施路径规划
"""

from typing import Dict, List, Optional
from datetime import datetime

from trend_analyzer import TrendAnalyzer, analyze_trend
from competitor_analyzer import CompetitorAnalyzer, analyze_competitors, extract_pain_points
from social_media_miner import SocialMediaMiner
from opportunity_evaluator import OpportunityEvaluator, evaluate_category


class ProductSelector:
    """选品可行性分析器（子代理对应物）"""

    def __init__(self, market: str = "international"):
        self.market = market
        self.trend_analyzer = TrendAnalyzer(market=market)
        self.competitor_analyzer = CompetitorAnalyzer(market=market)
        self.social_miner = SocialMediaMiner(market=market)
        self.opportunity_evaluator = OpportunityEvaluator(market=market)

    def deep_evaluate(
        self,
        category: str,
        user_reviews: Optional[List[str]] = None,
        budget: str = "low",
        target_audience: Optional[str] = None,
    ) -> Dict:
        """
        深度选品可行性评估

        :param category: 品类
        :param user_reviews: 用户评论列表（可选）
        :param budget: 预算规模
        :param target_audience: 目标受众描述
        """
        print(f"[选品分析] {category}")

        result = {
            "category": category,
            "market": self.market,
            "budget": budget,
            "target_audience": target_audience,
            "analyzed_at": datetime.now().isoformat(),
            "analysis_modules": {},
        }

        # 1. 趋势评估
        trend = analyze_trend(category, market=self.market)
        result["analysis_modules"]["trend"] = trend

        # 2. 竞品评估
        competitor = analyze_competitors(category, market=self.market)
        result["analysis_modules"]["competitor"] = competitor

        # 3. 评论痛点分析
        if user_reviews:
            pain_points = extract_pain_points(user_reviews)
            result["analysis_modules"]["pain_points"] = pain_points

        # 4. 综合评估
        opportunity = evaluate_category(category, market=self.market)
        result["analysis_modules"]["opportunity"] = opportunity

        # 5. 预算适配评估
        result["budget_feasibility"] = self._evaluate_budget_feasibility(
            opportunity, budget
        )

        # 6. 目标受众画像
        if target_audience:
            result["target_audience_profile"] = self._build_audience_profile(
                target_audience, opportunity
            )

        # 7. 决策建议
        result["final_decision"] = self._make_final_decision(
            opportunity, result["budget_feasibility"]
        )

        # 8. 实施路径
        result["implementation_roadmap"] = self._build_roadmap(opportunity)

        return result

    def _evaluate_budget_feasibility(
        self, opportunity: Dict, budget: str
    ) -> Dict:
        """预算适配评估"""
        score = opportunity.get("overall_score", 0)
        feasibility = opportunity.get("dimension_scores", {}).get("feasibility", 50)

        budget_score_map = {"low": 30, "medium": 60, "high": 90}
        budget_score = budget_score_map.get(budget, 50)

        # 匹配度
        if budget_score >= feasibility - 10:
            match_level = "good"
            match_description = "预算充足，可执行性强"
        elif budget_score >= feasibility - 25:
            match_level = "moderate"
            match_description = "预算适中，需控制成本"
        else:
            match_level = "tight"
            match_description = "预算紧张，建议轻资产模式启动"

        # 预算分配建议
        budget_allocation = self._suggest_budget_allocation(budget)

        return {
            "budget": budget,
            "budget_score": budget_score,
            "feasibility_required": feasibility,
            "match_level": match_level,
            "match_description": match_description,
            "budget_allocation": budget_allocation,
        }

    def _suggest_budget_allocation(self, budget: str) -> Dict:
        """预算分配建议"""
        if budget == "low":
            return {
                "库存": "30%",
                "内容/KOL": "50%",
                "投流": "10%",
                "运营": "10%",
                "建议": "重内容轻投流，自然流量为主",
            }
        elif budget == "medium":
            return {
                "库存": "40%",
                "内容/KOL": "30%",
                "投流": "20%",
                "运营": "10%",
                "建议": "内容+投流并重，测试多渠道",
            }
        else:
            return {
                "库存": "50%",
                "内容/KOL": "15%",
                "投流": "25%",
                "运营": "10%",
                "建议": "强投流+品牌联动，多渠道布局",
            }

    def _build_audience_profile(
        self, target_audience: str, opportunity: Dict
    ) -> Dict:
        """构建目标受众画像"""
        return {
            "target_description": target_audience,
            "demographics": self._infer_demographics(target_audience),
            "psychographics": self._infer_psychographics(target_audience),
            "pain_points": "参考competitor_analysis的用户评价痛点",
            "purchase_motivation": self._infer_motivation(target_audience),
            "preferred_channels": self._infer_channels(target_audience),
        }

    def _infer_demographics(self, target_audience: str) -> Dict:
        """推断人群画像"""
        # 简化的推断规则
        ta = target_audience.lower()
        if "女性" in target_audience or "woman" in ta or "women" in ta:
            gender = "女性为主"
        elif "男性" in target_audience or "man" in ta or "men" in ta:
            gender = "男性为主"
        else:
            gender = "男女皆可"

        if "年齿" in target_audience or "age" in ta:
            age_range = target_audience.split("年齿")[-1].split("岁")[0] + "岁"
        else:
            age_range = "18-35岁（推测）"

        return {
            "gender": gender,
            "age_range": age_range,
            "income": "中等及以上",
            "location": "一二线城市为主",
        }

    def _infer_psychographics(self, target_audience: str) -> List[str]:
        """推断心理特征"""
        return [
            "追求生活品质",
            "关注健康/自我提升",
            "社交媒体活跃用户",
            "愿意为兴趣付费",
        ]

    def _infer_motivation(self, target_audience: str) -> List[str]:
        """推断购买动机"""
        return [
            "解决具体问题/痛点",
            "提升生活质量",
            "社交展示",
            "从众心理（KOL推荐）",
        ]

    def _infer_channels(self, target_audience: str) -> List[str]:
        """推断偏好渠道"""
        if self.market == "international":
            return ["TikTok", "Instagram", "Amazon", "品牌独立站"]
        else:
            return ["小红书", "抖音", "淘宝", "天猫"]

    def _make_final_decision(
        self, opportunity: Dict, budget_feasibility: Dict
    ) -> Dict:
        """最终决策"""
        score = opportunity.get("overall_score", 0)
        grade = opportunity.get("grade", "")
        match_level = budget_feasibility.get("match_level", "moderate")

        # 综合决策
        if score >= 75 and match_level == "good":
            decision = "STRONG_GO"
            decision_zh = "强烈推荐进入"
            color = "🟢"
        elif score >= 65 and match_level in ["good", "moderate"]:
            decision = "GO"
            decision_zh = "推荐进入"
            color = "🟡"
        elif score >= 50:
            decision = "TEST"
            decision_zh = "小规模测试"
            color = "🟠"
        else:
            decision = "NO_GO"
            decision_zh = "不建议进入"
            color = "🔴"

        return {
            "decision": decision,
            "decision_label": f"{color} {decision_zh}",
            "score": score,
            "grade": grade,
            "budget_match": match_level,
            "rationale": (
                f"综合评分{score}分({grade})，预算匹配度{match_level}，"
                f"综合判断：{decision_zh}"
            ),
        }

    def _build_roadmap(self, opportunity: Dict) -> Dict:
        """构建实施路径"""
        decision = self._make_final_decision(opportunity, {"match_level": "moderate"})
        is_go = decision["decision"] in ["GO", "STRONG_GO"]

        if is_go:
            return {
                "week_1_2": [
                    "完成选品终审、锁定供应链",
                    "设计品牌视觉、Logo、包装",
                    "搭建店铺（独立站/亚马逊/淘宝）",
                    "准备首批样品（5-10款）",
                ],
                "week_3_4": [
                    "拍摄产品图、视频素材",
                    "联系KOL（5-10位中腰部）",
                    "策划首发内容（3-5条）",
                    "测试首批投流（小额）",
                ],
                "month_2": [
                    "上线产品、投放广告",
                    "跟踪数据、优化转化",
                    "扩展KOL合作",
                    "迭代产品和定价",
                ],
                "month_3": [
                    "评估渠道ROI",
                    "扩展SKU矩阵",
                    "建立私域留存",
                    "复盘+扩展品类",
                ],
            }
        else:
            return {
                "建议": "不建议投入资源",
                "可选行动": [
                    "继续观察市场变化",
                    "寻找更细分的子品类",
                    "尝试更低成本的测试方式",
                ],
            }


def deep_evaluate_product(
    category: str,
    user_reviews: Optional[List[str]] = None,
    budget: str = "low",
    market: str = "international",
    target_audience: Optional[str] = None,
) -> Dict:
    """选品深度评估顶层接口"""
    selector = ProductSelector(market=market)
    return selector.deep_evaluate(category, user_reviews, budget, target_audience)


if __name__ == "__main__":
    print("=" * 60)
    print("选品可行性分析脚本测试")
    print("=" * 60)

    sample_reviews = [
        "质量太差，穿两天就坏了",
        "尺寸偏大，建议买小一号",
        "颜色有色差，实物比图片深",
    ]

    result = deep_evaluate_product(
        "pilates grip socks",
        user_reviews=sample_reviews,
        budget="low",
        market="international",
        target_audience="25-35岁都市女性",
    )

    print(f"\n品类: {result['category']}")
    print(f"市场: {result['market']}")
    print(f"预算: {result['budget']}")

    decision = result["final_decision"]
    print(f"\n决策: {decision['decision_label']}")
    print(f"理由: {decision['rationale']}")

    print(f"\n预算分配建议:")
    for k, v in result["budget_feasibility"]["budget_allocation"].items():
        print(f"  {k}: {v}")

    print(f"\n实施路径:")
    for phase, tasks in result["implementation_roadmap"].items():
        print(f"\n{phase}:")
        if isinstance(tasks, list):
            for t in tasks:
                print(f"  - {t}")
        else:
            print(f"  {tasks}")