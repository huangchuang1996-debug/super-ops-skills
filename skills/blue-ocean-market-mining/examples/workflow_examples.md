
# 蓝海市场挖掘工作流示例

本文件展示了如何使用 `blue-ocean-market-mining` skill 完成各种蓝海市场分析任务。

## 目录

1. [完整6步流程](#完整6步流程)
2. [国际市场分析](#国际市场分析)
3. [国内市场分析](#国内市场分析)
4. [单品类深度评估](#单品类深度评估)
5. [多品类对比](#多品类对比)
6. [报告生成](#报告生成)
7. [进阶用法](#进阶用法)

---

## 完整6步流程

最快的使用方式是直接调用完整分析函数。

```python
import sys
sys.path.insert(0, "scripts")

from opportunity_evaluator import run_full_blue_ocean_analysis

# 完整6步分析
result = run_full_blue_ocean_analysis(
    market="international",       # 'international' or 'domestic'
    category_hint="pilates grip socks",
    capital_budget="low",          # 'low' / 'medium' / 'high'
    product_type="physical"        # 'physical' / 'virtual' / 'service'
)

print(f"蓝海评分: {result['step4_opportunity_evaluation']['overall_score']}")
print(f"评级: {result['step4_opportunity_evaluation']['grade']}")
print(f"建议: {result['final_recommendation']}")
```

---

## 国际市场分析

使用 `international_market_analyzer` 脚本挖掘YouTube/TikTok/Amazon的蓝海机会。

```python
from international_market_analyzer import (
    analyze_international_market,
    generate_international_market_report,
)

# 完整分析
result = analyze_international_market(
    niche="pilates grip socks",
    region="US",          # US / GB / DE / FR / JP / KR / AU / CA
    budget="low",
)

# 查看关键数据
print(f"趋势: {result['steps']['trend_analysis']['trend_type']['name_zh']}")
print(f"品牌真空: {result['steps']['brand_vacuum']['vacuum_level']}")
print(f"综合评分: {result['blue_ocean_score']}")

# 生成完整报告
report_md = generate_international_market_report(
    niche="pilates grip socks",
    region="US",
)
# print(report_md)
# 或者保存到文件
with open("blue_ocean_report_us.md", "w") as f:
    f.write(report_md)
```

---

## 国内市场分析

使用 `domestic_market_analyzer` 脚本挖掘小红书/抖音/淘宝的蓝海机会。

```python
from domestic_market_analyzer import (
    analyze_domestic_market,
    generate_domestic_market_report,
)

# 完整分析
result = analyze_domestic_market(
    niche="瑜伽裤",
    target_region="一线城市",      # 全国 / 一线城市 / 新一线 / 二三线城市 / 下沉市场
    target_price_tier="性价比",    # 极致性价比 / 性价比 / 中端 / 高端
    budget="low",
)

print(f"蓝海评分: {result['blue_ocean_score']}")
print(f"评级: {result['grade']}")

# 生成报告
report_md = generate_domestic_market_report(
    niche="瑜伽裤",
    target_region="一线城市",
)
```

---

## 单品类深度评估

使用 `product_selector` 脚本对特定品类做深度可行性分析。

```python
from product_selector import deep_evaluate_product

# 深度评估
result = deep_evaluate_product(
    category="pilates grip socks",
    user_reviews=[
        "质量太差，穿两天就坏了",
        "尺寸偏大，建议买小一号",
        "颜色有色差，实物比图片深",
    ],
    budget="low",
    market="international",
    target_audience="25-35岁都市女性",
)

# 查看决策
decision = result["final_decision"]
print(f"决策: {decision['decision_label']}")
print(f"理由: {decision['rationale']}")

# 查看预算分配建议
print("\n预算分配建议:")
for k, v in result["budget_feasibility"]["budget_allocation"].items():
    print(f"  {k}: {v}")

# 查看实施路径
print("\n实施路径:")
for phase, tasks in result["implementation_roadmap"].items():
    print(f"\n{phase}:")
    for t in tasks:
        print(f"  - {t}")
```

---

## 多品类对比

```python
from opportunity_evaluator import evaluate_category, compare_blue_ocean_opportunities

# 评估多个候选品类
opportunities = [
    evaluate_category("pilates grip socks", market="international"),
    evaluate_category("yoga pants", market="international"),
    evaluate_category("resistance bands", market="international"),
    evaluate_category("yoga mat", market="international"),
]

# 对比
comparison = compare_blue_ocean_opportunities(opportunities)
print(f"最佳品类: {comparison['best_choice']['category']}")

# 打印对比表
print("\n对比表:")
print(f"{'品类':<25} {'评分':<8} {'评级':<6}")
print("-" * 40)
for item in comparison["comparison_table"]:
    print(f"{item['category']:<25} {item['overall_score']:<8} {item['grade']:<6}")
```

---

## 报告生成

### 生成完整Markdown报告

```python
from opportunity_evaluator import run_full_blue_ocean_analysis
from report_generator import generate_blue_ocean_report

# 1. 运行分析
result = run_full_blue_ocean_analysis(
    market="international",
    category_hint="pilates grip socks",
    capital_budget="low",
)

# 2. 生成报告
report_md = generate_blue_ocean_report(result)

# 3. 保存到文件
with open("blue_ocean_report.md", "w", encoding="utf-8") as f:
    f.write(report_md)

print("报告已保存到 blue_ocean_report.md")
```

### 生成对比报告

```python
from opportunity_evaluator import evaluate_category, compare_blue_ocean_opportunities
from report_generator import generate_comparison_report

opportunities = [evaluate_category(c) for c in ["pilates grip socks", "yoga pants"]]
comparison = compare_blue_ocean_opportunities(opportunities)
report = generate_comparison_report(comparison)

with open("comparison_report.md", "w") as f:
    f.write(report)
```

---

## 进阶用法

### Step 1: 仅做趋势分析

```python
from trend_analyzer import analyze_trend, compare_category_trends, check_brand_vacuum

# 单关键词趋势
trend = analyze_trend("pilates grip socks", market="international")
print(f"趋势类型: {trend['trend_type']['name_zh']}")
print(f"蓝海指数: {trend['blue_ocean_score']['total_score']}/100")

# 多品类对比
comparison = compare_category_trends(
    ["pilates grip socks", "yoga mat", "resistance bands"],
    market="international"
)

# 品牌真空检测
vacuum = check_brand_vacuum(
    category_keyword="yoga pants",
    brand_keywords=["Lululemon", "Nike", "Adidas"],
    market="international"
)
print(f"品牌词占比: {vacuum['brand_ratio_pct']}%")
print(f"机会等级: {vacuum['opportunity_level']}")
```

### Step 2: 仅做竞品分析

```python
from competitor_analyzer import analyze_competitors, extract_pain_points

# 完整竞品分析
comp = analyze_competitors("yoga pants", market="international", depth="deep")
print(f"CR3: {comp['market_concentration']['cr3_pct']}%")
print(f"竞争类型: {comp['competition_type']['name_zh']}")

# 评论痛点提取
reviews = [
    "质量太差，穿两天就坏了",
    "尺寸偏大，建议买小一号",
]
pain = extract_pain_points(reviews)
for p in pain["pain_points"][:5]:
    print(f"  {p['keyword']}: {p['count']}次")
```

### Step 3: 仅做社媒挖掘

```python
from social_media_miner import (
    mine_youtube_demands,
    mine_xhs_demands,
    extract_buyer_intent,
    SocialMediaMiner,
)

# YouTube内容挖掘
contents = [
    {"text": "推荐购买防滑袜grip socks", "creator_followers": 80000,
     "engagement": {"views": 150000, "likes": 5000, "comments": 320}},
    # ...
]
result = mine_youtube_demands(contents, target_category="fitness")
print(f"品牌真空: {result['brand_vacuum_indicators'][0]['conclusion']}")

# 评论购买意图提取
comments = ["求链接！！！", "求同款防滑袜", "终于找到了"]
intent = extract_buyer_intent(comments)
for c in intent["top_high_value_comments"]:
    print(f"  - {c['comment']}")

# 跨平台验证
miner = SocialMediaMiner()
validation = miner.cross_platform_validation(
    "grip socks",
    {
        "youtube": {"success": True, "demand_signals": {"strong": {"weighted_score": 9}}},
        "tiktok": {"success": True, "demand_signals": {"strong": {"weighted_score": 6}}},
    }
)
print(f"一致性: {validation['consistency_score']}/100")
```

---

## 实战案例：普拉提防滑袜

参考经典案例「AI驱动的蓝海市场掘金：普拉提防滑袜30天$271万实战」。

```python
from international_market_analyzer import analyze_international_market
from report_generator import generate_blue_ocean_report

# 完整流程
result = analyze_international_market(
    niche="pilates grip socks",
    region="US",
    budget="low",
)

# 验证关键发现
assert result["steps"]["trend_analysis"]["success"]
assert result["steps"]["trend_analysis"]["blue_ocean_score"]["total_score"] > 70
assert result["steps"]["brand_vacuum"]["vacuum_level"] in ["extreme", "high"]

# 输出报告
report = generate_blue_ocean_report({
    "input_params": {
        "market": "international",
        "category_hint": "pilates grip socks",
        "capital_budget": "low",
        "product_type": "physical",
    },
    "step1_market_lock": {"primary_category": "pilates grip socks"},
    "step2_product_selection": {
        "trend_data": result["steps"]["trend_analysis"],
        "competitor_data": result["steps"]["competitor_analysis"],
    },
    "step3_brand_vacuum": result["steps"]["brand_vacuum"],
    "step4_opportunity_evaluation": result["steps"]["opportunity_evaluation"],
    "step6_traffic_strategy": result["steps"]["traffic_strategy"],
})

print(report[:1500])  # 打印报告开头
```

---

## 注意事项

1. **数据时效性**: 蓝海机会有时效性，建议定期重新分析
2. **样本代表性**: 不同平台的样本可能有偏差
3. **市场动态**: 市场是变化的，今天的机会可能是明天的红海
4. **决策辅助**: 本skill提供的是数据驱动的辅助，最终决策需结合用户自身资源
5. **供应链**: 具体的供应链对接需要用户自行验证

## 故障排查

如遇问题，可检查：

1. **Python版本**: 需要Python 3.7+
2. **依赖**: 仅使用标准库，无需安装其他包
3. **导入路径**: `sys.path.insert(0, "scripts")` 确保脚本路径正确
4. **数据获取**: 部分脚本使用占位数据，生产部署需对接真实API

---

更多内容请参考 `SKILL.md` 主文件。