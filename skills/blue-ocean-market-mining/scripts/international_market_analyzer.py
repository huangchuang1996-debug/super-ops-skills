"""
国际市场分析脚本 (International Market Analyzer)
================================================

对应原系统 international_market_analyzer 子代理。
挖掘YouTube、TikTok、Amazon等海外平台的蓝海商品机会。

这是一个调度编排层，整合了：
- social_media_miner.py (YouTube/TikTok挖掘)
- competitor_analyzer.py (Amazon竞品)
- trend_analyzer.py (Google Trends)
- opportunity_evaluator.py (综合评估)
"""

from typing import Dict, List, Optional
from datetime import datetime

from trend_analyzer import TrendAnalyzer
from competitor_analyzer import CompetitorAnalyzer
from social_media_miner import SocialMediaMiner
from opportunity_evaluator import OpportunityEvaluator
from report_generator import ReportGenerator


class InternationalMarketAnalyzer:
    """国际市场分析器（子代理对应物）"""

    PLATFORMS = ["youtube", "tiktok", "amazon", "instagram"]
    REGIONS = ["US", "GB", "DE", "FR", "JP", "KR", "AU", "CA"]

    def __init__(self, region: str = "US"):
        self.region = region
        self.trend_analyzer = TrendAnalyzer(market="international")
        self.competitor_analyzer = CompetitorAnalyzer(market="international")
        self.social_miner = SocialMediaMiner(market="international")
        self.opportunity_evaluator = OpportunityEvaluator(market="international")
        self.report_generator = ReportGenerator()

    def discover_blue_ocean(
        self,
        niche: str,
        budget: str = "low",
        depth: str = "standard",
    ) -> Dict:
        """
        发现蓝海机会主流程
        对应子代理的核心功能调用
        """
        print(f"[国际市场] 开始分析: niche={niche}, region={self.region}")

        result = {
            "market": "international",
            "region": self.region,
            "niche": niche,
            "analyzed_at": datetime.now().isoformat(),
            "steps": {},
        }

        # Step 1: Google Trends 验证
        print("[国际市场] Step 1: Google Trends分析")
        trend_data = self.trend_analyzer.analyze_trend(niche, "5y", self.region)
        result["steps"]["trend_analysis"] = trend_data

        # Step 2: Amazon竞品分析
        print("[国际市场] Step 2: Amazon竞品分析")
        comp_data = self.competitor_analyzer.full_competitor_analysis(niche, depth)
        result["steps"]["competitor_analysis"] = comp_data

        # Step 3: 品牌真空识别
        print("[国际市场] Step 3: 品牌真空识别")
        brand_vacuum = self.trend_analyzer.analyze_brand_vacuum_signals(
            niche,
            self._get_default_brands(self.region),
        )
        result["steps"]["brand_vacuum"] = brand_vacuum

        # Step 4: 社媒信号强度（如果有数据）
        print("[国际市场] Step 4: 社媒信号评估")
        result["steps"]["social_signals_evaluation"] = (
            self._evaluate_social_signals_strength(niche)
        )

        # Step 5: 综合机会评分
        print("[国际市场] Step 5: 综合评分")
        opportunity = self.opportunity_evaluator.evaluate_opportunity(
            niche, product_info={"gross_margin": 60, "supply_chain_ready": budget != "low"}
        )
        result["steps"]["opportunity_evaluation"] = opportunity

        # Step 6: 流量策略
        result["steps"]["traffic_strategy"] = self._generate_traffic_strategy()

        # 总结建议
        result["final_recommendation"] = self._generate_final_recommendation(result)
        result["blue_ocean_score"] = opportunity.get("overall_score", 0)
        result["grade"] = opportunity.get("grade", "")

        return result

    def _get_default_brands(self, region: str) -> List[str]:
        """获取区域默认品牌词列表"""
        brand_dict = {
            "US": ["Nike", "Adidas", "Lululemon", "Under Armour"],
            "GB": ["Nike", "Adidas", "Lululemon", "Sweaty Betty"],
            "DE": ["Nike", "Adidas", "Puma", "Lululemon"],
            "JP": ["Nike", "Adidas", "Mizuno", "Lululemon"],
        }
        return brand_dict.get(region, ["Nike", "Adidas", "Lululemon"])

    def _evaluate_social_signals_strength(self, niche: str) -> Dict:
        """评估社媒信号强度（占位）"""
        return {
            "youtube_signal": "需要调用实际API获取",
            "tiktok_signal": "需要调用实际API获取",
            "instagram_signal": "需要调用实际API获取",
            "recommendation": "调用social_media_miner.py获取详细数据",
        }

    def _generate_traffic_strategy(self) -> Dict:
        """生成国际市场营销流量策略"""
        return {
            "primary_channel": "TikTok",
            "secondary_channel": "Instagram Reels",
            "content_strategy": "三秒病毒法则 + 真实使用场景",
            "kol_strategy": "中腰部KOL（10K-500K）为主",
            "targeting": "兴趣定向 + 相似受众扩展",
            "budget_recommendation": {
                "low": "< $1000/月，重内容轻投放",
                "medium": "$1000-5000/月，内容+投流并重",
                "high": "> $5000/月，强投流+品牌联动",
            },
            "key_metrics": ["CTR", "CVR", "ROAS", "品牌词搜索量"],
        }

    def _generate_final_recommendation(self, result: Dict) -> Dict:
        """生成最终建议"""
        opportunity = result["steps"].get("opportunity_evaluation", {})
        vacuum = result["steps"].get("brand_vacuum", {})
        trend = result["steps"].get("trend_analysis", {})

        recommendations = []

        # 趋势信号
        if trend.get("success") and trend.get("blue_ocean_score", {}).get("total_score", 0) >= 70:
            recommendations.append(
                f"✅ 搜索趋势验证通过：{trend['trend_type']['name_zh']}，蓝海指数{trend['blue_ocean_score']['total_score']}"
            )
        else:
            recommendations.append("⚠️ 搜索趋势信号偏弱，建议补充验证")

        # 品牌真空
        if vacuum.get("vacuum_level") in ["extreme", "high"]:
            recommendations.append(
                f"✅ 品牌真空度高：{vacuum['opportunity_level']}机会"
            )
        else:
            recommendations.append(
                "⚠️ 品牌化程度较高，需差异化定位"
            )

        # 综合评分
        score = opportunity.get("overall_score", 0)
        grade = opportunity.get("grade", "")
        if "S级" in grade:
            recommendations.append(
                f"🔥 综合评级{grade}（{score}分），强烈推荐立即切入"
            )
        elif "A级" in grade:
            recommendations.append(
                f"✅ 综合评级{grade}（{score}分），推荐切入"
            )
        else:
            recommendations.append(
                f"⚠️ 综合评级{grade}（{score}分），谨慎评估"
            )

        return {
            "summary": recommendations[0] if recommendations else "",
            "details": recommendations,
            "action_priority": (
                "high" if "S级" in grade or "A级" in grade
                else "medium" if "B级" in grade else "low"
            ),
        }

    def generate_report(self, analysis_result: Dict) -> str:
        """生成可读的Markdown报告"""
        # 转换为标准分析结果结构
        standard_format = {
            "input_params": {
                "market": "international",
                "category_hint": analysis_result.get("niche", ""),
                "capital_budget": "medium",
                "product_type": "physical",
            },
            "step1_market_lock": {
                "primary_category": analysis_result.get("niche", ""),
                "method": "基于社媒内容挖掘 + 搜索趋势验证",
            },
            "step2_product_selection": {
                "trend_data": analysis_result["steps"].get("trend_analysis", {}),
                "competitor_data": analysis_result["steps"].get("competitor_analysis", {}),
            },
            "step3_brand_vacuum": analysis_result["steps"].get("brand_vacuum", {}),
            "step4_opportunity_evaluation": analysis_result["steps"].get("opportunity_evaluation", {}),
            "step6_traffic_strategy": analysis_result["steps"].get("traffic_strategy", {}),
        }

        return self.report_generator.generate_full_report(standard_format)


def analyze_international_market(
    niche: str, region: str = "US", budget: str = "low"
) -> Dict:
    """国际市场分析顶层接口"""
    analyzer = InternationalMarketAnalyzer(region=region)
    return analyzer.discover_blue_ocean(niche, budget)


def generate_international_market_report(
    niche: str, region: str = "US", budget: str = "low"
) -> str:
    """国际市场分析报告顶层接口"""
    analyzer = InternationalMarketAnalyzer(region=region)
    result = analyzer.discover_blue_ocean(niche, budget)
    return analyzer.generate_report(result)


if __name__ == "__main__":
    print("=" * 60)
    print("国际市场分析脚本测试")
    print("=" * 60)

    result = analyze_international_market("pilates grip socks", region="US")
    print(f"\n市场: {result['market']}")
    print(f"区域: {result['region']}")
    print(f"品类: {result['niche']}")
    print(f"蓝海评分: {result['blue_ocean_score']}")
    print(f"评级: {result['grade']}")
    print(f"\n最终建议:")
    for rec in result["final_recommendation"]["details"]:
        print(f"  {rec}")