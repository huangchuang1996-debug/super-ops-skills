"""
端到端集成测试 (End-to-End Test)
================================

验证整个 skill 的所有组件协同工作。
运行：python3 scripts/e2e_test.py
"""

import sys
import os

# 添加脚本目录到路径
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRIPT_DIR)

# 导入所有子脚本
from trend_analyzer import analyze_trend, compare_category_trends, check_brand_vacuum
from competitor_analyzer import analyze_competitors, extract_pain_points
from social_media_miner import mine_youtube_demands, extract_buyer_intent
from opportunity_evaluator import (
    evaluate_category,
    run_full_blue_ocean_analysis,
    compare_blue_ocean_opportunities,
)
from report_generator import generate_blue_ocean_report, generate_comparison_report
from international_market_analyzer import analyze_international_market, generate_international_market_report
from domestic_market_analyzer import analyze_domestic_market, generate_domestic_market_report
from product_selector import deep_evaluate_product
from utils import format_score, format_percentage, save_json


def test_all_modules():
    """测试所有模块"""

    results = {"total": 0, "passed": 0, "failed": 0, "details": []}

    def run_test(name: str, test_func):
        results["total"] += 1
        try:
            test_func()
            results["passed"] += 1
            results["details"].append({"name": name, "status": "✅ PASS"})
            print(f"✅ {name}")
        except Exception as e:
            results["failed"] += 1
            results["details"].append(
                {"name": name, "status": f"❌ FAIL: {str(e)}"}
            )
            print(f"❌ {name}: {e}")

    # 1. trend_analyzer
    def test_trend():
        result = analyze_trend("pilates grip socks", market="international")
        assert result["success"], "趋势分析失败"
        assert "trend_type" in result

    def test_compare_trends():
        comp = compare_category_trends(
            ["pilates grip socks", "yoga mat", "resistance bands"],
            market="international"
        )
        assert "comparison" in comp
        assert len(comp["comparison"]) == 3

    def test_brand_vacuum():
        vac = check_brand_vacuum(
            "yoga pants", ["Lululemon", "Nike"], market="international"
        )
        assert "vacuum_level" in vac
        assert "brand_ratio_pct" in vac

    # 2. competitor_analyzer
    def test_competitor():
        comp = analyze_competitors("yoga pants", market="international")
        assert "opportunity_score" in comp
        assert "market_concentration" in comp

    def test_pain_points():
        reviews = [
            "质量太差了", "尺寸偏大", "颜色有色差", "价格偏贵",
        ]
        pain = extract_pain_points(reviews)
        assert "pain_points" in pain
        assert len(pain["pain_points"]) > 0

    # 3. social_media_miner
    def test_youtube_mining():
        contents = [
            {"text": "推荐购买防滑袜grip socks，普拉提必备",
             "creator_followers": 80000,
             "engagement": {"views": 150000, "likes": 5000, "comments": 320}}
        ]
        result = mine_youtube_demands(contents, target_category="fitness")
        assert "platform_name" in result
        assert "category_signals" in result

    def test_intent():
        comments = ["求链接！！！", "终于找到了", "等等"]
        intent = extract_buyer_intent(comments)
        assert "high_value_count" in intent

    # 4. opportunity_evaluator
    def test_evaluate():
        result = evaluate_category("pilates grip socks", market="international")
        assert "overall_score" in result
        assert "grade" in result
        assert "recommendation" in result

    def test_full_flow():
        result = run_full_blue_ocean_analysis(
            market="international",
            category_hint="pilates grip socks",
            capital_budget="low"
        )
        assert "step4_opportunity_evaluation" in result
        assert "final_recommendation" in result

    def test_compare_opps():
        opps = [evaluate_category("a"), evaluate_category("b")]
        comp = compare_blue_ocean_opportunities(opps)
        assert "comparison_table" in comp
        assert len(comp["comparison_table"]) == 2

    # 5. report_generator
    def test_report():
        full_result = run_full_blue_ocean_analysis(
            market="international",
            category_hint="test",
            capital_budget="low"
        )
        report = generate_blue_ocean_report(full_result)
        assert "蓝海市场分析报告" in report
        assert len(report) > 1000

    # 6. 子代理脚本
    def test_intl_analyzer():
        result = analyze_international_market("pilates grip socks")
        assert "blue_ocean_score" in result
        assert result["market"] == "international"

    def test_dom_analyzer():
        result = analyze_domestic_market("瑜伽裤")
        assert "blue_ocean_score" in result
        assert result["market"] == "domestic"

    def test_product_selector():
        result = deep_evaluate_product(
            "pilates grip socks",
            user_reviews=["test review"],
            budget="low",
            market="international",
        )
        assert "final_decision" in result

    # 7. 端到端综合测试
    def test_e2e():
        # 完整端到端流程
        # Step 1: 趋势分析
        trend = analyze_trend("pilates grip socks")
        assert trend["success"]

        # Step 2: 竞品分析
        comp = analyze_competitors("pilates grip socks")
        assert comp["opportunity_score"]["score"] > 0

        # Step 3: 社媒挖掘
        contents = [{
            "text": "Looking for grip socks",
            "creator_followers": 50000,
            "engagement": {"views": 100000, "likes": 3000, "comments": 200}
        }]
        social = mine_youtube_demands(contents)
        assert "category_signals" in social

        # Step 4: 综合评估
        opp = evaluate_category("pilates grip socks")
        assert opp["overall_score"] > 0

        # Step 5: 报告生成
        full_result = run_full_blue_ocean_analysis(
            market="international",
            category_hint="pilates grip socks",
        )
        report = generate_blue_ocean_report(full_result)
        assert "蓝海" in report

    # 运行所有测试
    print("=" * 70)
    print("蓝海市场挖掘 Skill 端到端测试")
    print("=" * 70)

    run_test("趋势分析-单关键词", test_trend)
    run_test("趋势分析-多品类对比", test_compare_trends)
    run_test("趋势分析-品牌真空检测", test_brand_vacuum)
    run_test("竞品分析-完整流程", test_competitor)
    run_test("竞品分析-痛点提取", test_pain_points)
    run_test("社媒挖掘-YouTube", test_youtube_mining)
    run_test("社媒挖掘-评论意图", test_intent)
    run_test("机会评估-单品类", test_evaluate)
    run_test("机会评估-完整6步", test_full_flow)
    run_test("机会评估-多品类对比", test_compare_opps)
    run_test("报告生成-完整", test_report)
    run_test("子代理-国际市场", test_intl_analyzer)
    run_test("子代理-国内市场", test_dom_analyzer)
    run_test("子代理-选品评估", test_product_selector)
    run_test("端到端综合测试", test_e2e)

    # 输出结果
    print("\n" + "=" * 70)
    print(f"测试结果：{results['passed']}/{results['total']} 通过")
    print("=" * 70)

    if results["failed"] == 0:
        print("\n🎉 全部测试通过！Skill 运行正常。\n")
        return True
    else:
        print(f"\n⚠️  {results['failed']} 个测试失败\n")
        return False


if __name__ == "__main__":
    success = test_all_modules()
    sys.exit(0 if success else 1)