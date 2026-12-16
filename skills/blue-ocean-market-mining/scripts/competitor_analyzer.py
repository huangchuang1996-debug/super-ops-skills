"""
竞品分析脚本 (Competitor Analyzer)
==================================

对应原系统的competitor_analysis技能，提供系统性竞争对手分析能力。

核心能力：
1. 竞品分层（直接/间接/潜在）
2. 市场集中度评估（CR3/CR10）
3. 竞品画像（产品/价格/营销）
4. 用户评价痛点挖掘
5. GAP分析与差异化定位
6. 竞争壁垒评估
"""

import json
from typing import Dict, List, Optional
from collections import Counter
import re


class CompetitorAnalyzer:
    """竞品分析器"""

    # 竞争类型定义
    COMPETITION_TYPES = {
        "price": {
            "name_zh": "价格竞争型",
            "characteristics": "主要玩家靠低价取胜，利润空间被压缩",
            "strategy": "差异化难度大，需谨慎进入",
        },
        "brand": {
            "name_zh": "品牌竞争型",
            "characteristics": "用户愿意为品牌溢价付费",
            "strategy": "品牌建设是核心壁垒，需要长期投入",
        },
        "feature": {
            "name_zh": "功能竞争型",
            "characteristics": "产品创新是主要竞争点",
            "strategy": "技术壁垒可能较高，差异化空间大",
        },
        "service": {
            "name_zh": "服务竞争型",
            "characteristics": "体验/服务是差异化点",
            "strategy": "运营能力要求高，适合运营型团队",
        },
    }

    # 壁垒类型定义
    BARRIER_TYPES = {
        "brand": {"name_zh": "品牌壁垒", "strength": "高", "suggestion": "寻找品牌真空地带切入"},
        "technology": {"name_zh": "技术壁垒", "strength": "中到高", "suggestion": "微创新或差异化功能"},
        "scale": {"name_zh": "规模壁垒", "strength": "高", "suggestion": "寻找小而美的细分市场"},
        "channel": {"name_zh": "渠道壁垒", "strength": "中", "suggestion": "从小渠道建立，逐步扩张"},
    }

    def __init__(self, market: str = "international"):
        self.market = market
        self.analysis_cache = {}

    def identify_competitors(
        self, category: str, depth: str = "standard"
    ) -> Dict:
        """
        识别品类的竞争对手
        分层模型：直接竞品 / 间接竞品 / 潜在竞品

        :param category: 品类名称
        :param depth: 分析深度 (standard / deep)
        """
        # 实际生产：调用电商平台搜索API/爬虫获取竞品列表
        competitors = self._fetch_competitors(category, depth)

        # 分层
        layered = {"direct": [], "indirect": [], "potential": []}
        for comp in competitors:
            layer = comp.get("layer", "direct")
            layered[layer].append(comp)

        return {
            "category": category,
            "market": self.market,
            "depth": depth,
            "total_competitors": len(competitors),
            "layered_competitors": layered,
            "summary": {
                "direct_count": len(layered["direct"]),
                "indirect_count": len(layered["indirect"]),
                "potential_count": len(layered["potential"]),
            },
        }

    def _fetch_competitors(self, category: str, depth: str) -> List[Dict]:
        """获取竞品数据（接口层）"""
        # 模拟3-10个竞品
        num = 10 if depth == "deep" else 5
        competitors = []
        for i in range(num):
            competitors.append(
                {
                    "name": f"竞品{i + 1}",
                    "layer": ["direct", "indirect", "potential"][i % 3],
                    "price_min": 50 + i * 10,
                    "price_max": 100 + i * 20,
                    "monthly_sales": 1000 - i * 80,
                    "rating": 4.5 - i * 0.05,
                    "review_count": 5000 - i * 300,
                    "founded_year": 2020 - (i % 5),
                    "key_features": [f"功能{j}" for j in range(1, 4)],
                }
            )
        return competitors

    def analyze_market_concentration(self, competitors: List[Dict]) -> Dict:
        """
        评估市场集中度
        CR3 / CR10 指标
        if competitors为空，则使用identify_competitors的默认数据
        """
        # 计算市场份额
        total_sales = sum(c.get("monthly_sales", 0) for c in competitors)
        if total_sales == 0:
            total_sales = 1

        sorted_comps = sorted(
            competitors, key=lambda c: c.get("monthly_sales", 0), reverse=True
        )
        shares = [
            (c.get("monthly_sales", 0) / total_sales) * 100 for c in sorted_comps
        ]

        cr3 = sum(shares[:3])
        cr10 = sum(shares[:10])

        # 判断集中度
        if cr3 > 50:
            concentration = "high"
            description = "高度集中，少数品牌占据大部分市场"
        elif cr3 > 30:
            concentration = "moderate"
            description = "适中，头部有一定话语权但仍有空间"
        else:
            concentration = "low"
            description = "分散型市场，竞争激烈但无绝对霸主"

        return {
            "cr3_pct": round(cr3, 2),
            "cr10_pct": round(cr10, 2),
            "concentration_level": concentration,
            "description": description,
            "top_competitors": [
                {"name": c.get("name"), "share": round(s, 2)}
                for c, s in zip(sorted_comps[:5], shares[:5])
            ],
            "blue_ocean_signal": (
                "✅ 品牌真空机会存在"
                if concentration == "low"
                else "⚠️ 市场已形成头部格局，机会较小"
            ),
        }

    def identify_competition_type(self, competitors: List[Dict]) -> Dict:
        """识别竞争类型"""
        if not competitors:
            return {"type": "unknown", "name_zh": "未知"}

        # 分析价格分布
        prices = [c.get("price_min", 0) for c in competitors]
        price_std = (
            sum((p - sum(prices) / len(prices)) ** 2 for p in prices) / len(prices)
        ) ** 0.5
        avg_price = sum(prices) / len(prices)
        cv = (price_std / max(avg_price, 1)) * 100

        # 分析评价数量（高服务型营销更注重评价管理）
        ratings = [c.get("rating", 0) for c in competitors]
        avg_rating = sum(ratings) / len(ratings)

        # 简单规则判断
        if cv > 50 and avg_rating > 4.5:
            comp_type = "price"  # 价格分化大，但评分都高，说明靠性价比
        elif cv < 30 and avg_rating > 4.5:
            comp_type = "brand"  # 价格集中，评分高，说明品牌价值
        else:
            comp_type = "feature"  # 功能差异化

        type_info = self.COMPETITION_TYPES[comp_type]

        return {
            "type": comp_type,
            "name_zh": type_info["name_zh"],
            "characteristics": type_info["characteristics"],
            "strategy": type_info["strategy"],
            "metrics": {
                "price_cv": round(cv, 2),
                "avg_rating": round(avg_rating, 2),
                "avg_price": round(avg_price, 2),
            },
        }

    def build_competitor_profile(self, competitor_name: str, category: str) -> Dict:
        """构建单个竞品的详细画像"""
        # 实际生产：爬取电商页面、社交媒体、用户评论
        return {
            "name": competitor_name,
            "category": category,
            "basic_info": {
                "price_range": "$50-100",
                "monthly_sales_est": 800,
                "rating": 4.5,
                "review_count": 3500,
                "founded": "2021",
                "origin": "深圳/广州等",
            },
            "product_analysis": {
                "core_features": ["核心功能A", "核心功能B", "核心功能C"],
                "key_selling_points": ["卖点1", "卖点2"],
                "advantages": ["优势1", "优势2"],
                "pain_points": ["用户提到的不满意点1", "用户提到的不满意点2"],
            },
            "user_reviews_summary": {
                "top_positive_keywords": ["质量好", "发货快", "性价比高"],
                "top_negative_keywords": ["尺寸偏大", "颜色有色差"],
                "improvement_suggestions": ["希望增加颜色选项", "希望能出加大码"],
            },
            "marketing_strategy": {
                "main_channels": ["抖音", "小红书", "KOL合作"],
                "content_style": "年轻化/生活方式向",
                "kol_partnerships": "中腰部KOL为主",
            },
            "pricing_strategy": {
                "price_range": "$50-100",
                "promotion_frequency": "每月1-2次",
                "gift_strategy": "买二送一",
            },
        }

    def extract_review_pain_points(
        self, reviews: List[str], top_n: int = 10
    ) -> Dict:
        """从评论中提取痛点关键词"""
        if not reviews:
            return {"pain_points": [], "positive_points": []}

        # 痛点关键词词典
        pain_keywords = [
            "不好", "差", "坏", "烂", "差评", "失望",
            "贵", "不划算", "不值得",
            "太大", "太小", "不合适", "偏大", "偏小",
            "不耐用", "容易坏", "质量差",
            "不合适", "不舒服", "难用",
            "不透气", "闷热",
            "色差", "色差大", "颜色不对",
            "慢", "快递慢", "发货慢",
            "客服差", "服务差",
        ]

        positive_keywords = [
            "好", "不错", "满意", "喜欢", "棒", "完美",
            "便宜", "划算", "值",
            "合适", "合身", "舒服",
            "耐用", "质量好",
            "透气", "凉爽",
            "颜色正", "颜色好看",
            "快", "快递快", "发货快",
            "客服好", "服务好",
        ]

        pain_counter = Counter()
        positive_counter = Counter()

        for review in reviews:
            for kw in pain_keywords:
                if kw in review:
                    pain_counter[kw] += 1
            for kw in positive_keywords:
                if kw in review:
                    positive_counter[kw] += 1

        pain_list = [
            {"keyword": kw, "count": cnt}
            for kw, cnt in pain_counter.most_common(top_n)
        ]
        positive_list = [
            {"keyword": kw, "count": cnt}
            for kw, cnt in positive_counter.most_common(top_n)
        ]

        return {
            "total_reviews_analyzed": len(reviews),
            "pain_points": pain_list,
            "positive_points": positive_list,
            "improvement_opportunities": self._infer_improvements(pain_list),
        }

    def _infer_improvements(self, pain_points: List[Dict]) -> List[Dict]:
        """从痛点推断改进机会"""
        improvements = []
        for pp in pain_points:
            kw = pp["keyword"]
            count = pp["count"]

            # 映射痛点到改进方向
            if "尺寸" in kw or "偏" in kw:
                improvements.append(
                    {
                        "direction": "精准尺码",
                        "implementation": "提供更精准的尺码表+AI推荐",
                        "cost_addition": "0%",
                        "impact": "高",
                    }
                )
            elif "不透气" in kw or "闷" in kw:
                improvements.append(
                    {
                        "direction": "透气设计",
                        "implementation": "采用透气面料或网眼设计",
                        "cost_addition": "+10%",
                        "impact": "中",
                    }
                )
            elif "耐用" in kw or "容易坏" in kw:
                improvements.append(
                    {
                        "direction": "品质升级",
                        "implementation": "采用更高品质材料",
                        "cost_addition": "+15%",
                        "impact": "高",
                    }
                )
            elif "色差" in kw:
                improvements.append(
                    {
                        "direction": "颜色管理",
                        "implementation": "拍摄专业色彩图 + 色卡对照",
                        "cost_addition": "0%",
                        "impact": "中",
                    }
                )

        # 去重
        seen = set()
        unique_improvements = []
        for imp in improvements:
            key = imp["direction"]
            if key not in seen:
                seen.add(key)
                unique_improvements.append(imp)

        return unique_improvements

    def gap_analysis(
        self, user_demands: List[str], current_supply: List[Dict]
    ) -> Dict:
        """
        GAP分析：用户需求 vs 现有供给 = 机会GAP
        """
        demand_supply_set = {d.lower() for d in user_demands}
        supply_set = set()
        for sup in current_supply:
            for feat in sup.get("features", []):
                supply_set.add(feat.lower())

        # 未满足的需求
        unmet_demands = demand_supply_set - supply_set
        # 已饱和的供给
        over_supplied = supply_set - demand_supply_set

        return {
            "user_demands_count": len(demand_supply_set),
            "current_supply_count": len(supply_set),
            "unmet_demands": list(unmet_demands),
            "over_supplied_features": list(over_supplied),
            "opportunity_gaps": [
                {
                    "demand": demand,
                    "opportunity_type": "feature_gap",
                    "priority": "high" if i < 3 else "medium",
                }
                for i, demand in enumerate(list(unmet_demands))
            ],
        }

    def evaluate_barriers(
        self, category: str, competitor_data: Dict
    ) -> Dict:
        """评估竞争壁垒"""
        # 简单规则评估（实际应基于行业数据和竞品分析）
        barrier_scores = {
            "brand": 5,  # 默认中等
            "technology": 5,
            "scale": 5,
            "channel": 5,
        }

        # 根据竞品评分调整
        if competitor_data.get("concentration_level") == "high":
            barrier_scores["brand"] = 8  # 高集中度意味着品牌壁垒高
        if competitor_data.get("avg_rating", 4.5) > 4.6:
            barrier_scores["service"] = 7

        barrier_analysis = []
        for btype, score in barrier_scores.items():
            info = self.BARRIER_TYPES.get(btype, {})
            barrier_analysis.append(
                {
                    "type": btype,
                    "name_zh": info.get("name_zh", ""),
                    "strength_score": score,
                    "strength_label": info.get("strength", ""),
                    "breakthrough_suggestion": info.get("suggestion", ""),
                }
            )

        avg_barrier = sum(barrier_scores.values()) / len(barrier_scores)

        if avg_barrier < 4:
            overall = "low"
            conclusion = "竞争壁垒低，新进入者机会大"
        elif avg_barrier < 7:
            overall = "moderate"
            conclusion = "竞争壁垒适中，需要差异化策略"
        else:
            overall = "high"
            conclusion = "竞争壁垒高，新进入者面临挑战"

        return {
            "overall_level": overall,
            "conclusion": conclusion,
            "barriers": barrier_analysis,
            "recommendation": (
                "✅ 建议进入：壁垒适中或低，存在突破空间"
                if overall in ["low", "moderate"]
                else "⚠️ 谨慎评估：壁垒较高，需充分准备"
            ),
        }

    def full_competitor_analysis(
        self, category: str, depth: str = "standard"
    ) -> Dict:
        """完整竞品分析流程"""
        # 1. 识别竞品
        competitors_data = self.identify_competitors(category, depth)
        competitors = competitors_data["layered_competitors"]["direct"]

        # 2. 集中度分析
        concentration = self.analyze_market_concentration(competitors)

        # 3. 竞争类型
        comp_type = self.identify_competition_type(competitors)

        # 4. 壁垒评估
        barriers = self.evaluate_barriers(category, concentration)

        # 5. 综合判断
        opportunity_score = self._calculate_opportunity_score(
            concentration, comp_type, barriers
        )

        return {
            "category": category,
            "market": self.market,
            "competitors_summary": competitors_data["summary"],
            "market_concentration": concentration,
            "competition_type": comp_type,
            "barriers": barriers,
            "opportunity_score": opportunity_score,
            "recommendation": self._generate_recommendation(
                opportunity_score, concentration, barriers
            ),
        }

    def _calculate_opportunity_score(
        self, concentration: Dict, comp_type: Dict, barriers: Dict
    ) -> Dict:
        """计算机会分数"""
        score = 50

        # 集中度加分
        if concentration["concentration_level"] == "low":
            score += 25
        elif concentration["concentration_level"] == "moderate":
            score += 10

        # 竞争类型调整
        type_adjust = {"feature": 15, "service": 10, "brand": 0, "price": -10}
        score += type_adjust.get(comp_type["type"], 0)

        # 壁垒调整
        barrier_level = barriers["overall_level"]
        if barrier_level == "low":
            score += 20
        elif barrier_level == "high":
            score -= 20

        score = max(0, min(100, score))

        if score >= 75:
            grade = "S级机会"
            recommendation = "强烈推荐进入，竞争格局有利"
        elif score >= 60:
            grade = "A级机会"
            recommendation = "推荐进入，存在差异化空间"
        elif score >= 40:
            grade = "B级机会"
            recommendation = "谨慎评估，需要明显差异化"
        else:
            grade = "C级机会"
            recommendation = "不建议进入，竞争过于激烈"

        return {
            "score": score,
            "grade": grade,
            "recommendation": recommendation,
        }

    def _generate_recommendation(
        self, opportunity: Dict, concentration: Dict, barriers: Dict
    ) -> Dict:
        """生成最终建议"""
        return {
            "summary": opportunity["recommendation"],
            "score": opportunity["score"],
            "grade": opportunity["grade"],
            "key_takeaways": [
                f"市场集中度: {concentration['description']}",
                f"竞争类型: {concentration['blue_ocean_signal']}",
                f"竞争壁垒: {barriers['conclusion']}",
                f"综合评分: {opportunity['score']}/100 ({opportunity['grade']})",
            ],
        }


# 顶层便捷接口
def analyze_competitors(category: str, market: str = "international", depth: str = "standard") -> Dict:
    """竞品分析顶层接口"""
    analyzer = CompetitorAnalyzer(market=market)
    return analyzer.full_competitor_analysis(category, depth)


def extract_pain_points(reviews: List[str], top_n: int = 10) -> Dict:
    """痛点提取顶层接口"""
    analyzer = CompetitorAnalyzer()
    return analyzer.extract_review_pain_points(reviews, top_n)


def analyze_market_concentration(category: str, market: str = "international") -> Dict:
    """市场集中度分析顶层接口"""
    analyzer = CompetitorAnalyzer(market=market)
    competitors = analyzer.identify_competitors(category)
    direct_competitors = competitors["layered_competitors"]["direct"]
    return analyzer.analyze_market_concentration(direct_competitors)


if __name__ == "__main__":
    print("=" * 60)
    print("竞品分析脚本测试")
    print("=" * 60)

    # 1. 完整竞品分析
    print("\n【测试1】完整竞品分析")
    result = analyze_competitors("yoga pants", market="international", depth="deep")
    print(f"品类: {result['category']}")
    print(f"直接竞品数: {result['competitors_summary']['direct_count']}")
    print(f"CR3: {result['market_concentration']['cr3_pct']}%")
    print(f"竞争类型: {result['competition_type']['name_zh']}")
    print(f"综合评分: {result['opportunity_score']['score']}/100")
    print(f"建议: {result['recommendation']['summary']}")

    # 2. 评论痛点提取
    print("\n【测试2】评论痛点提取")
    sample_reviews = [
        "质量太差了，穿了两天就坏了",
        "尺寸偏大，建议买小一号",
        "颜色有色差，实物比图片深",
        "价格偏贵，但是质量还行",
        "透气性不好，夏天穿很闷",
    ]
    pain_result = extract_pain_points(sample_reviews)
    print(f"分析评论数: {pain_result['total_reviews_analyzed']}")
    print(f"TOP痛点: {pain_result['pain_points'][:3]}")
    print(f"改进机会: {pain_result['improvement_opportunities']}")