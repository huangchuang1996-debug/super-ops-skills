"""
搜索趋势分析脚本 (Trend Analyzer)
================================

对应原系统的trend_analysis技能，提供搜索趋势的多维度分析能力。

支持市场：
- 国际: Google Trends, Amazon search data
- 国内: 百度指数, 淘宝指数

核心功能：
1. 趋势类型判断（5种典型模式）
2. 增长质量评估
3. 细分关键词分析
4. 竞品词 vs 品类词分析
5. 蓝海指数计算
"""

import json
import re
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta


class TrendAnalyzer:
    """搜索趋势分析器"""

    # 5种典型趋势类型定义
    TREND_TYPES = {
        "stable_growth": {
            "name_zh": "稳定增长型",
            "name_en": "Stable Growth",
            "characteristics": "5年线平稳上升，无明显季节性波动",
            "interpretation": "市场需求持续增长，生命周期长",
            "recommendation": "可以长期投入",
            "score_bonus": 30,  # 蓝海指数加分
        },
        "rapid_growth": {
            "name_zh": "快速增长型",
            "name_en": "Rapid Growth",
            "characteristics": "近1-2年增长加速，可能有爆款效应",
            "interpretation": "新兴品类，处于高速扩张期",
            "recommendation": "快速切入，但需警惕竞争加剧",
            "score_bonus": 25,
        },
        "seasonal": {
            "name_zh": "季节性波动型",
            "name_en": "Seasonal Fluctuation",
            "characteristics": "每年特定时间有明显高峰和低谷",
            "interpretation": "与季节/节日相关（如泳装、圣诞装饰）",
            "recommendation": "旺季前备货，淡季做内容",
            "score_bonus": 15,
        },
        "declining": {
            "name_zh": "波动下降型",
            "name_en": "Declining",
            "characteristics": "长期看趋势向下，虽有波动但高点越来越低",
            "interpretation": "市场可能正在萎缩",
            "recommendation": "回避或短线操作",
            "score_bonus": -50,
        },
        "random": {
            "name_zh": "随机波动型",
            "name_en": "Random Fluctuation",
            "characteristics": "无明显规律，难以判断方向",
            "interpretation": "数据不足或品类过于小众",
            "recommendation": "补充其他维度的数据",
            "score_bonus": 0,
        },
    }

    def __init__(self, market: str = "international"):
        """
        初始化趋势分析器
        :param market: 'international' (Google/Amazon) 或 'domestic' (百度/淘宝)
        """
        self.market = market
        self.data_cache = {}

    def analyze_trend(
        self, keyword: str, timeframe: str = "5y", region: Optional[str] = None
    ) -> Dict:
        """
        分析关键词搜索趋势

        :param keyword: 要分析的关键词
        :param timeframe: 时间范围 (5y, 1y, 3m, etc.)
        :param region: 地区代码 (US, CN, GB, etc.)
        :return: 趋势分析结果字典
        """
        # 模拟数据采集（生产环境对接真实API）
        raw_data = self._fetch_trend_data(keyword, timeframe, region)

        if not raw_data or "data_points" not in raw_data:
            return {
                "success": False,
                "keyword": keyword,
                "error": "无法获取趋势数据",
            }

        # 1. 趋势类型判断
        trend_type = self._identify_trend_type(raw_data["data_points"])

        # 2. 增长质量评估
        growth_quality = self._evaluate_growth_quality(raw_data["data_points"])

        # 3. 季节性分析
        seasonality = self._analyze_seasonality(raw_data["data_points"])

        # 4. 增长率计算
        growth_rate = self._calculate_growth_rate(raw_data["data_points"])

        # 5. 蓝海指数计算
        blue_ocean_score = self._calculate_blue_ocean_score(
            trend_type, growth_rate, growth_quality
        )

        return {
            "success": True,
            "keyword": keyword,
            "market": self.market,
            "region": region or "global",
            "timeframe": timeframe,
            "trend_type": trend_type,
            "growth_quality": growth_quality,
            "seasonality": seasonality,
            "growth_rate": growth_rate,
            "blue_ocean_score": blue_ocean_score,
            "recommendation": self._generate_recommendation(
                trend_type, growth_rate, blue_ocean_score
            ),
            "raw_data_summary": {
                "data_points_count": len(raw_data.get("data_points", [])),
                "peak_value": max(raw_data.get("data_points", [{"value": 0}]), key=lambda x: x.get("value", 0)).get("value", 0),
                "current_value": raw_data.get("data_points", [{}])[-1].get("value", 0),
                "average_value": sum(x.get("value", 0) for x in raw_data.get("data_points", [])) / max(len(raw_data.get("data_points", [])), 1),
            },
        }

    def _fetch_trend_data(
        self, keyword: str, timeframe: str, region: Optional[str]
    ) -> Dict:
        """
        获取趋势数据（接口层）
        生产实现对接：Google Trends API / 百度指数API / 第三方数据服务
        """
        # 此处为占位实现，实际使用时对接真实数据源
        # 示例结构：
        return {
            "keyword": keyword,
            "region": region or "global",
            "timeframe": timeframe,
            "data_points": self._simulate_data(keyword, timeframe),
        }

    def _simulate_data(self, keyword: str, timeframe: str) -> List[Dict]:
        """模拟数据点（仅用于演示）"""
        # 实际生产环境从Google Trends/百度指数API获取
        data_points = []
        days = {"1m": 30, "3m": 90, "1y": 365, "5y": 1825}.get(timeframe, 365)
        base_value = 50
        for i in range(min(days, 50)):  # 限制数据点数量
            value = base_value + i * 0.5 + (i % 7) * 3
            data_points.append(
                {
                    "date": (datetime.now() - timedelta(days=days - i)).strftime(
                        "%Y-%m-%d"
                    ),
                    "value": value,
                }
            )
        return data_points

    def _identify_trend_type(self, data_points: List[Dict]) -> Dict:
        """识别趋势类型"""
        if not data_points or len(data_points) < 10:
            return {**self.TREND_TYPES["random"], "type": "random"}

        values = [d.get("value", 0) for d in data_points]
        n = len(values)

        # 计算整体趋势
        first_quarter = sum(values[: n // 4]) / max(n // 4, 1)
        last_quarter = sum(values[-n // 4 :]) / max(n // 4, 1)
        overall_change = ((last_quarter - first_quarter) / max(first_quarter, 1)) * 100

        # 计算波动性
        avg = sum(values) / n
        variance = sum((v - avg) ** 2 for v in values) / n
        std_dev = variance ** 0.5
        cv = (std_dev / max(avg, 1)) * 100  # 变异系数

        # 计算近期变化
        recent_n = n // 4
        recent_change = (
            (sum(values[-recent_n:]) / recent_n - sum(values[-2 * recent_n:-recent_n]) / recent_n)
            / max(sum(values[-2 * recent_n:-recent_n]) / recent_n, 1)
            * 100
        )

        # 判断趋势类型
        if overall_change > 30 and recent_change > 10:
            trend_type = "rapid_growth"
        elif overall_change > 15 and cv < 30:
            trend_type = "stable_growth"
        elif cv > 40:
            trend_type = "seasonal"
        elif overall_change < -10:
            trend_type = "declining"
        else:
            trend_type = "random"

        return {
            **self.TREND_TYPES[trend_type],
            "type": trend_type,
            "metrics": {
                "overall_change_pct": round(overall_change, 2),
                "recent_change_pct": round(recent_change, 2),
                "volatility_cv": round(cv, 2),
            },
        }

    def _evaluate_growth_quality(self, data_points: List[Dict]) -> Dict:
        """评估增长质量"""
        if not data_points:
            return {"quality": "unknown", "score": 50}

        values = [d.get("value", 0) for d in data_points]
        n = len(values)

        # 拆分前后两段对比
        mid = n // 2
        first_half_avg = sum(values[:mid]) / max(mid, 1)
        second_half_avg = sum(values[mid:]) / max(n - mid, 1)

        growth_ratio = second_half_avg / max(first_half_avg, 1)

        # 增长质量评分
        if growth_ratio > 1.5:
            quality = "excellent"
            score = 90
        elif growth_ratio > 1.2:
            quality = "good"
            score = 75
        elif growth_ratio > 1.0:
            quality = "moderate"
            score = 60
        elif growth_ratio > 0.9:
            quality = "stagnant"
            score = 40
        else:
            quality = "poor"
            score = 20

        return {
            "quality": quality,
            "score": score,
            "growth_ratio": round(growth_ratio, 3),
            "first_half_avg": round(first_half_avg, 2),
            "second_half_avg": round(second_half_avg, 2),
        }

    def _analyze_seasonality(self, data_points: List[Dict]) -> Dict:
        """分析季节性"""
        if not data_points or len(data_points) < 30:
            return {"has_seasonality": False, "strength": "unknown"}

        # 按月份聚合
        monthly = {}
        for d in data_points:
            try:
                month = d["date"][:7]  # YYYY-MM
                if month not in monthly:
                    monthly[month] = []
                monthly[month].append(d.get("value", 0))
            except (KeyError, IndexError):
                continue

        if len(monthly) < 3:
            return {"has_seasonality": False, "strength": "insufficient_data"}

        # 计算月份间的变异
        month_avgs = [sum(v) / len(v) for v in monthly.values()]
        avg_of_avg = sum(month_avgs) / len(month_avgs)
        variance = sum((v - avg_of_avg) ** 2 for v in month_avgs) / len(month_avgs)
        cv = (variance ** 0.5 / max(avg_of_avg, 1)) * 100

        # 判断季节性强弱
        if cv > 30:
            strength = "strong"
            has_seasonality = True
        elif cv > 15:
            strength = "moderate"
            has_seasonality = True
        else:
            strength = "weak"
            has_seasonality = False

        return {
            "has_seasonality": has_seasonality,
            "strength": strength,
            "monthly_variation_cv": round(cv, 2),
            "peak_month": max(monthly, key=lambda k: sum(monthly[k]) / len(monthly[k]))
            if monthly
            else None,
            "trough_month": min(monthly, key=lambda k: sum(monthly[k]) / len(monthly[k]))
            if monthly
            else None,
        }

    def _calculate_growth_rate(self, data_points: List[Dict]) -> Dict:
        """计算年化增长率"""
        if not data_points or len(data_points) < 2:
            return {"annual_growth_rate": 0, "yoy_change": 0}

        values = [d.get("value", 0) for d in data_points]
        first_value = values[0]
        last_value = values[-1]

        # 简单年化（基于数据点跨度）
        if first_value <= 0:
            growth_pct = 0
        else:
            growth_pct = ((last_value - first_value) / first_value) * 100

        # 同比对比（如果数据足够）
        yoy_change = 0
        if len(values) >= 52:  # 假设周数据，1年前对比
            mid_point = len(values) // 2
            year_ago_avg = sum(values[max(0, mid_point - 26):mid_point]) / 26
            current_avg = sum(values[-26:]) / 26
            if year_ago_avg > 0:
                yoy_change = ((current_avg - year_ago_avg) / year_ago_avg) * 100

        return {
            "period_growth_pct": round(growth_pct, 2),
            "yoy_change_pct": round(yoy_change, 2),
            "first_value": first_value,
            "last_value": last_value,
        }

    def _calculate_blue_ocean_score(
        self, trend_type: Dict, growth_rate: Dict, growth_quality: Dict
    ) -> Dict:
        """计算蓝海指数"""
        # 基础分（来自增长质量）
        base_score = growth_quality.get("score", 50)

        # 趋势类型加分
        type_bonus = trend_type.get("score_bonus", 0)

        # 增长率额外加分
        growth_pct = growth_rate.get("period_growth_pct", 0)
        if growth_pct > 50:
            growth_bonus = 20
        elif growth_pct > 20:
            growth_bonus = 15
        elif growth_pct > 10:
            growth_bonus = 10
        elif growth_pct > 0:
            growth_bonus = 5
        elif growth_pct < -10:
            growth_bonus = -20
        else:
            growth_bonus = 0

        total_score = max(0, min(100, base_score + type_bonus + growth_bonus))

        # 评级
        if total_score >= 80:
            grade = "S级蓝海机会"
        elif total_score >= 65:
            grade = "A级潜力机会"
        elif total_score >= 50:
            grade = "B级观察机会"
        elif total_score >= 35:
            grade = "C级谨慎机会"
        else:
            grade = "D级回避"

        return {
            "total_score": total_score,
            "grade": grade,
            "components": {
                "base_score": base_score,
                "trend_type_bonus": type_bonus,
                "growth_rate_bonus": growth_bonus,
            },
        }

    def _generate_recommendation(
        self, trend_type: Dict, growth_rate: Dict, blue_ocean_score: Dict
    ) -> Dict:
        """生成建议"""
        grade = blue_ocean_score.get("grade", "")
        trend_name = trend_type.get("name_zh", "")

        if "S级" in grade:
            recommendations = [
                "🔥 强烈推荐立即切入",
                "这是典型的蓝海机会，需求真实且增长强劲",
                f"趋势类型为{trend_name}，符合长期投入条件",
            ]
        elif "A级" in grade:
            recommendations = [
                "✅ 推荐切入，建议小规模测试",
                "具备一定潜力，可结合其他维度综合评估",
                "建议验证竞争格局和供应链可行性",
            ]
        elif "B级" in grade:
            recommendations = [
                "⚠️ 观察机会，需补充更多数据",
                "当前信号不够明确，建议先做趋势验证",
                "可作为备选方案",
            ]
        elif "C级" in grade:
            recommendations = [
                "❌ 谨慎选择",
                "趋势信号偏弱，风险较高",
                "如必须进入，需极强差异化",
            ]
        else:
            recommendations = [
                "🚫 建议回避",
                "当前数据不支持蓝海判断",
                "可能处于衰退期或竞争过度饱和",
            ]

        return {
            "summary": recommendations[0],
            "details": recommendations,
            "action_priority": "high" if "S级" in grade or "A级" in grade else "medium" if "B级" in grade else "low",
        }

    def compare_categories(self, keywords: List[str], timeframe: str = "5y") -> Dict:
        """对比多个品类的趋势"""
        results = []
        for kw in keywords:
            result = self.analyze_trend(kw, timeframe)
            if result.get("success"):
                results.append(
                    {
                        "keyword": kw,
                        "trend_type": result["trend_type"]["name_zh"],
                        "growth_rate": result["growth_rate"]["period_growth_pct"],
                        "blue_ocean_score": result["blue_ocean_score"]["total_score"],
                        "grade": result["blue_ocean_score"]["grade"],
                    }
                )

        # 按蓝海指数排序
        results.sort(key=lambda x: x["blue_ocean_score"], reverse=True)

        return {
            "comparison": results,
            "best_choice": results[0] if results else None,
            "recommendation": (
                f"基于综合评分，最佳选择是「{results[0]['keyword']}」"
                if results
                else "无有效数据"
            ),
        }

    def analyze_brand_vacuum_signals(
        self, category_keyword: str, brand_keywords: List[str]
    ) -> Dict:
        """
        分析品牌真空信号
        品类词 vs 品牌词的搜索量对比
        """
        category_data = self.analyze_trend(category_keyword)
        brand_data = []

        for brand in brand_keywords:
            full_keyword = f"{brand} {category_keyword}"
            data = self.analyze_trend(full_keyword)
            if data.get("success"):
                brand_data.append(
                    {
                        "brand_keyword": full_keyword,
                        "current_value": data["raw_data_summary"]["current_value"],
                    }
                )

        # 计算品牌词占品类词比例
        category_current = category_data.get("raw_data_summary", {}).get("current_value", 0)
        brand_total = sum(b["current_value"] for b in brand_data)
        brand_ratio = (brand_total / max(category_current, 1)) * 100

        # 判断品牌真空度
        if brand_ratio < 15:
            vacuum_level = "extreme"  # 极度真空
            opportunity = "极大"
        elif brand_ratio < 35:
            vacuum_level = "high"
            opportunity = "高"
        elif brand_ratio < 60:
            vacuum_level = "moderate"
            opportunity = "中等"
        else:
            vacuum_level = "low"
            opportunity = "低"

        return {
            "category_keyword": category_keyword,
            "category_current_value": category_current,
            "brand_searches": brand_data,
            "brand_ratio_pct": round(brand_ratio, 2),
            "vacuum_level": vacuum_level,
            "opportunity_level": opportunity,
            "conclusion": (
                f"品牌词占比仅{brand_ratio:.1f}%，{opportunity}品牌建立机会。"
                f"用户主要搜索品类词「{category_keyword}」而非品牌词，"
                "意味着先发品牌有机会成为品类代言。"
                if vacuum_level in ["extreme", "high"]
                else f"品牌词占比{brand_ratio:.1f}%，市场品牌格局相对成熟。"
            ),
        }


# 顶层调用便捷接口
def analyze_trend(keyword: str, market: str = "international", timeframe: str = "5y", region: Optional[str] = None) -> Dict:
    """单关键词趋势分析（顶层便捷接口）"""
    analyzer = TrendAnalyzer(market=market)
    return analyzer.analyze_trend(keyword, timeframe, region)


def compare_category_trends(keywords: List[str], market: str = "international", timeframe: str = "5y") -> Dict:
    """多品类趋势对比（顶层便捷接口）"""
    analyzer = TrendAnalyzer(market=market)
    return analyzer.compare_categories(keywords, timeframe)


def check_brand_vacuum(category_keyword: str, brand_keywords: List[str], market: str = "international") -> Dict:
    """品牌真空检测（顶层便捷接口）"""
    analyzer = TrendAnalyzer(market=market)
    return analyzer.analyze_brand_vacuum_signals(category_keyword, brand_keywords)


if __name__ == "__main__":
    # 测试代码
    print("=" * 60)
    print("搜索趋势分析脚本测试")
    print("=" * 60)

    # 1. 单关键词趋势分析
    print("\n【测试1】单关键词趋势分析")
    result = analyze_trend("pilates grip socks", market="international", timeframe="5y")
    print(f"关键词: {result['keyword']}")
    print(f"趋势类型: {result['trend_type']['name_zh']}")
    print(f"增长率: {result['growth_rate']['period_growth_pct']}%")
    print(f"蓝海指数: {result['blue_ocean_score']['total_score']}/100")
    print(f"评级: {result['blue_ocean_score']['grade']}")
    print(f"建议: {result['recommendation']['summary']}")

    # 2. 多品类对比
    print("\n【测试2】多品类对比")
    comparison_result = compare_category_trends(
        ["筋膜枪", "瑜伽垫", "阻力带", "普拉提环"], market="domestic"
    )
    for item in comparison_result["comparison"]:
        print(f"  {item['keyword']}: {item['grade']} (得分{item['blue_ocean_score']})")
    print(f"\n推荐: {comparison_result['recommendation']}")

    # 3. 品牌真空检测
    print("\n【测试3】品牌真空检测")
    vacuum = check_brand_vacuum(
        "yoga pants", ["Lululemon", "Nike", "Adidas"], market="international"
    )
    print(f"品类词: {vacuum['category_keyword']}")
    print(f"品牌词占比: {vacuum['brand_ratio_pct']}%")
    print(f"品牌真空度: {vacuum['vacuum_level']}")
    print(f"结论: {vacuum['conclusion']}")