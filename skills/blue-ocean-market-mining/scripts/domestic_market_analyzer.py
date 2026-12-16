"""
国内市场分析脚本 (Domestic Market Analyzer)
==========================================

对应原系统 domestic_market_analyzer 子代理。
挖掘抖音、小红书、淘宝、拼多多等国内平台的蓝海商品机会。

这是一个调度编排层，整合了：
- social_media_miner.py (小红书/抖音挖掘)
- competitor_analyzer.py (淘宝/拼多多竞品)
- trend_analyzer.py (百度指数)
- opportunity_evaluator.py (综合评估)
"""

from typing import Dict, List, Optional
from datetime import datetime

from trend_analyzer import TrendAnalyzer
from competitor_analyzer import CompetitorAnalyzer
from social_media_miner import SocialMediaMiner
from opportunity_evaluator import OpportunityEvaluator
from report_generator import ReportGenerator


class DomesticMarketAnalyzer:
    """国内市场分析器（子代理对应物）"""

    PLATFORMS = ["xiaohongshu", "douyin", "taobao", "pdd", "jd", "bilibili"]
    REGIONS = ["全国", "一线城市", "新一线", "二三线城市", "下沉市场"]

    # 国内消费特点
    MARKET_CHARACTERISTICS = {
        "消费决策": "快决策、被信任",
        "内容平台": "小红书、抖音、B站",
        "电商平台": "淘宝、天猫、拼多多、京东、抖音电商",
        "价格带": [
            {"tier": "极致性价比", "range": "0-30元", "platform": "拼多多"},
            {"tier": "性价比", "range": "30-100元", "platform": "淘宝/抖音"},
            {"tier": "中端", "range": "100-300元", "platform": "天猫/京东"},
            {"tier": "高端", "range": "300元+", "platform": "天猫/京东"},
        ],
    }

    def __init__(self, target_region: str = "全国"):
        self.target_region = target_region
        self.trend_analyzer = TrendAnalyzer(market="domestic")
        self.competitor_analyzer = CompetitorAnalyzer(market="domestic")
        self.social_miner = SocialMediaMiner(market="domestic")
        self.opportunity_evaluator = OpportunityEvaluator(market="domestic")
        self.report_generator = ReportGenerator()

    def discover_blue_ocean(
        self,
        niche: str,
        target_price_tier: str = "性价比",
        budget: str = "low",
    ) -> Dict:
        """发现蓝海机会主流程"""
        print(f"[国内市场] 开始分析: niche={niche}, region={self.target_region}")

        result = {
            "market": "domestic",
            "target_region": self.target_region,
            "niche": niche,
            "target_price_tier": target_price_tier,
            "analyzed_at": datetime.now().isoformat(),
            "steps": {},
        }

        # Step 1: 百度指数趋势
        print("[国内市场] Step 1: 百度指数分析")
        trend_data = self.trend_analyzer.analyze_trend(niche, "5y", "CN")
        result["steps"]["trend_analysis"] = trend_data

        # Step 2: 淘宝/拼多多竞品分析
        print("[国内市场] Step 2: 淘宝/拼多多竞品分析")
        comp_data = self.competitor_analyzer.full_competitor_analysis(niche, "standard")
        result["steps"]["competitor_analysis"] = comp_data

        # Step 3: 品牌真空识别
        print("[国内市场] Step 3: 品牌真空识别")
        brand_vacuum = self.trend_analyzer.analyze_brand_vacuum_signals(
            niche,
            ["李宁", "安踏", "特步", "鸿星尔克"],
        )
        result["steps"]["brand_vacuum"] = brand_vacuum

        # Step 4: 拼多多价格带分析
        print("[国内市场] Step 4: 拼多多价格带分析")
        result["steps"]["price_band_analysis"] = self._analyze_price_bands(niche)

        # Step 5: 小红书/抖音信号评估
        result["steps"]["social_signals_evaluation"] = (
            self._evaluate_social_signals_strength(niche)
        )

        # Step 6: 综合机会评分
        opportunity = self.opportunity_evaluator.evaluate_opportunity(
            niche, product_info={"gross_margin": 50, "supply_chain_ready": True}
        )
        result["steps"]["opportunity_evaluation"] = opportunity

        # Step 7: 国内流量策略
        result["steps"]["traffic_strategy"] = self._generate_traffic_strategy(target_price_tier)

        # 总结建议
        result["final_recommendation"] = self._generate_final_recommendation(result)
        result["blue_ocean_score"] = opportunity.get("overall_score", 0)
        result["grade"] = opportunity.get("grade", "")

        return result

    def _analyze_price_bands(self, niche: str) -> Dict:
        """分析拼多多等平台的价格带"""
        return {
            "niche": niche,
            "price_bands": self.MARKET_CHARACTERISTICS["价格带"],
            "recommendation": (
                "新品牌切入建议从「性价比」价格带起步（30-100元），"
                "积累口碑后再升级到「中端」价格带"
            ),
        }

    def _evaluate_social_signals_strength(self, niche: str) -> Dict:
        """评估社媒信号强度"""
        return {
            "xiaohongshu_signal": "调用social_media_miner.py的mine_xhs_demands获取",
            "douyin_signal": "调用social_media_miner.py的mine_douyin_demands获取",
            "bilibili_signal": "B站长视频内容深度种草",
            "recommendation": "国内重点关注小红书种草 + 抖音短视频转化",
        }

    def _generate_traffic_strategy(self, target_price_tier: str) -> Dict:
        """生成国内营销流量策略"""
        strategy = {
            "primary_channel": "小红书种草",
            "secondary_channel": "抖音短视频/直播",
            "content_strategy": "真实测评 + 场景展示 + 价格优势",
            "kol_strategy": "中腰部达人（1万-50万粉）为主",
            "targeting": "兴趣定向 + 智能放量",
        }

        # 根据价格带调整
        if target_price_tier == "极致性价比":
            strategy["primary_channel"] = "拼多多"
            strategy["content_strategy"] = "低价钩子 + 性价比演示"
        elif target_price_tier == "中端":
            strategy["primary_channel"] = "小红书"
            strategy["kol_strategy"] = "中高端KOL（10万-100万粉）"

        strategy["budget_recommendation"] = {
            "low": "< 5000元/月，重内容自然流量",
            "medium": "5000-20000元/月，内容+千川投流",
            "high": "> 20000元/月，强投流+品牌联动",
        }
        strategy["key_metrics"] = ["GPM", "ROI", "互动率", "搜索转化率"]

        return strategy

    def _generate_final_recommendation(self, result: Dict) -> Dict:
        """生成最终建议"""
        opportunity = result["steps"].get("opportunity_evaluation", {})
        trend = result["steps"].get("trend_analysis", {})
        vacuum = result["steps"].get("brand_vacuum", {})

        recommendations = []

        # 趋势
        if trend.get("success") and trend.get("blue_ocean_score", {}).get("total_score", 0) >= 65:
            recommendations.append(
                f"✅ 百度指数确认：{trend['trend_type']['name_zh']}，蓝海指数{trend['blue_ocean_score']['total_score']}"
            )
        else:
            recommendations.append("⚠️ 搜索趋势信号偏弱，需补充验证")

        # 品牌真空
        if vacuum.get("vacuum_level") in ["extreme", "high"]:
            recommendations.append(f"✅ 品牌真空度高：{vacuum['opportunity_level']}机会")
        else:
            recommendations.append("⚠️ 品牌格局已形成，需差异化定位")

        # 综合
        grade = opportunity.get("grade", "")
        score = opportunity.get("overall_score", 0)
        if "S级" in grade or "A级" in grade:
            recommendations.append(f"🔥 综合评级{grade}（{score}分），强烈推荐切入")
        elif "B级" in grade:
            recommendations.append(f"⚠️ 综合评级{grade}（{score}分），需要差异化")
        else:
            recommendations.append(f"❌ 综合评级{grade}（{score}分），不建议进入")

        return {
            "summary": recommendations[0] if recommendations else "",
            "details": recommendations,
            "action_priority": (
                "high" if "S级" in grade or "A级" in grade
                else "medium" if "B级" in grade else "low"
            ),
        }

    def generate_report(self, analysis_result: Dict) -> str:
        """生成Markdown报告"""
        standard_format = {
            "input_params": {
                "market": "domestic",
                "category_hint": analysis_result.get("niche", ""),
                "capital_budget": "medium",
                "product_type": "physical",
            },
            "step1_market_lock": {
                "primary_category": analysis_result.get("niche", ""),
                "method": "基于小红书/抖音内容挖掘 + 百度指数验证",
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


def analyze_domestic_market(
    niche: str, target_region: str = "全国", target_price_tier: str = "性价比", budget: str = "low"
) -> Dict:
    """国内市场分析顶层接口"""
    analyzer = DomesticMarketAnalyzer(target_region=target_region)
    return analyzer.discover_blue_ocean(niche, target_price_tier, budget)


def generate_domestic_market_report(
    niche: str, target_region: str = "全国", target_price_tier: str = "性价比", budget: str = "low"
) -> str:
    """国内市场分析报告顶层接口"""
    analyzer = DomesticMarketAnalyzer(target_region=target_region)
    result = analyzer.discover_blue_ocean(niche, target_price_tier, budget)
    return analyzer.generate_report(result)


if __name__ == "__main__":
    print("=" * 60)
    print("国内市场分析脚本测试")
    print("=" * 60)

    result = analyze_domestic_market("瑜伽裤", target_region="一线城市", target_price_tier="性价比")
    print(f"\n市场: {result['market']}")
    print(f"区域: {result['target_region']}")
    print(f"品类: {result['niche']}")
    print(f"蓝海评分: {result['blue_ocean_score']}")
    print(f"评级: {result['grade']}")
    print(f"\n最终建议:")
    for rec in result["final_recommendation"]["details"]:
        print(f"  {rec}")