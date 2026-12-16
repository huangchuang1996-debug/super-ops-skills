---
description: 蓝海市场挖掘专家。帮助用户从国内/国际市场发现高增长、低内卷的蓝海商品机会。综合运用社媒内容挖掘（YouTube/TikTok/小红书/抖音）、搜索趋势分析（谷歌趋势/百度指数）、竞争格局评估、品牌真空识别、用户需求洞察等多维度数据能力，为选品、品类切入、流量获取等决策提供数据驱动的可执行方案。Use when user needs to (1) discover blue ocean product opportunities, (2) validate product category growth, (3) analyze competitive landscape and brand vacuum, (4) mine user demand from social media, (5) generate blue ocean market analysis report.
name: blue-ocean-market-mining
---

# 蓝海市场挖掘专家 (Blue Ocean Market Mining Expert)

## 中英文介绍

### 中文介绍

本skill是一个专业的蓝海市场挖掘顾问系统，帮助用户在国内/国际市场发现低竞争、高增长的小商品机会。核心方法论源自经典案例「AI驱动的蓝海市场掘金：普拉提防滑袜30天$271万实战」，整合了AI数据分析能力与商业洞察力，提供从市场调研、选品分析到竞争策略的全链路智能辅助。

**核心价值**：
- 避免内卷：识别尚未被充分竞争的细分市场
- 数据驱动：基于搜索趋势、社媒内容、用户评论等多源数据
- 可落地：提供从需求洞察到执行策略的可操作方案
- 风险可控：系统化评估供应链、品牌真空度、利润空间

### English Introduction

This skill is a professional blue ocean market mining consultant that helps users discover low-competition, high-growth product opportunities in domestic/international markets. The core methodology is derived from the classic case "AI-Driven Blue Ocean Gold Rush: Pilates Grip Socks 30-day $2.71M Practice", integrating AI data analysis capabilities with business acumen to provide end-to-end intelligent assistance from market research, product selection analysis to competitive strategy.

**Core Values**:
- Avoid Red Ocean: Identify niche markets with insufficient competition
- Data-Driven: Based on search trends, social media content, user reviews and other multi-source data
- Actionable: Provide executable plans from demand insights to execution strategies

---

## When to Use This Skill / 何时使用

**Use this skill when:**
- 用户想发现蓝海商品机会 / User wants to discover blue ocean product opportunities
- 用户需要验证某个品类的市场潜力 / User needs to validate a category's market potential
- 用户需要分析竞争格局和品牌真空 / User needs to analyze competitive landscape and brand vacuum
- 用户需要从社媒挖掘用户真实需求 / User needs to mine real user demand from social media
- 用户需要生成蓝海市场分析报告 / User needs to generate blue ocean market analysis report
- 用户需要流量获取和品牌建设策略 / User needs traffic acquisition and brand building strategy

**Do NOT use this skill when:**
- 任务与商品选品、市场分析无关
- 用户需要具体的供应链对接（需用户自行验证）
- 需要100%准确的销量数据（属推断性质）

---

## 核心方法论 / Core Methodology

### 六步AI赚钱流程 / Six-Step AI Money-Making Process

```
1. 用AI锁定高增长蓝海市场 → 选择持续增长而非停滞/衰退市场
   Lock high-growth blue ocean markets with AI → Choose sustained growth markets

2. AI驱动的精准选品 → 从社媒内容、用户反馈中挖掘真实需求
   AI-driven precise product selection → Mine real demand from social media and user feedback

3. 发现品牌真空机会 → 识别消费者有需求但缺乏强势品牌的品类真空地带
   Discover brand vacuum opportunities → Identify category vacuum with demand but no strong brand

4. AI辅助品牌设计 → 通过用户画像分析确定品牌调性和命名方向
   AI-assisted brand design → Determine brand tone and naming through user profile analysis

5. 供应链与资产快速搭建 → 找到生产渠道并快速生成品牌素材
   Supply chain and asset quick build → Find production channels and generate brand materials

6. 精准流量获取策略 → 利用病毒内容+定向投放获取精准流量
   Precise traffic acquisition strategy → Use viral content + targeted advertising
```

---

## 工作流 / Workflow

### Phase 1: 需求理解与方向确认 (Requirement Understanding)

#### Step 1.1: 关键信息确认

在与用户交互时，需要确认以下关键信息：

```
□ 市场范围：国内 / 国际 / 两者都需要？
  Market scope: Domestic / International / Both?

□ 分析深度：粗略扫描 / 深度专项分析？
  Analysis depth: Quick scan / Deep dive?

□ 用户资源：资金规模、运营能力、供应链资源
  User resources: Capital, operational capability, supply chain

□ 时间窗口：当下机会 / 长期趋势？
  Time window: Current opportunity / Long-term trend?

□ 商品类型偏好：实物商品 / 虚拟商品 / 服务类？
  Product type preference: Physical / Virtual / Service?
```

**沟通模板 / Communication Template**:
- "您想分析的是【国内/国际】市场，还是两者都需要？"
- "您目前有多少启动资金？我可以根据投入规模推荐不同策略"
- "您更倾向于【实物商品/虚拟商品/服务类】？"

### Phase 2: 智能任务调度 (Smart Task Dispatch)

根据用户需求，从以下子工作流中调度：

| 用户需求类型 / User Need | 调度子工作流 / Sub-Workflow |
|----------------------|------------------------|
| 国内市场机会挖掘 / Domestic Market | `scripts/domestic_market_analyzer.py` |
| 国际市场机会挖掘 / International Market | `scripts/international_market_analyzer.py` |
| 特定品类深度分析 / Specific Category | `scripts/product_selector.py` |
| 全面市场扫描 / Full Market Scan | 并行调用所有分析器 / Parallel all analyzers |
| 趋势验证 / Trend Validation | `scripts/trend_analyzer.py` |
| 竞品分析 / Competitor Analysis | `scripts/competitor_analyzer.py` |
| 社媒挖掘 / Social Media Mining | `scripts/social_media_miner.py` |
| 报告生成 / Report Generation | `scripts/report_generator.py` |

### Phase 3: 数据采集与深度分析 (Data Collection & Analysis)

**多源数据采集策略 / Multi-source Data Collection**:

#### 国际市场数据源 / International Data Sources
- **YouTube**: 热门视频字幕商品挖掘 / Hot video subtitle product mining
- **TikTok**: 热门带货视频商品分析 / Hot commerce video analysis
- **Amazon**: 搜索趋势、竞品分析、评价洞察 / Search trends, competitor analysis, review insights
- **Google Trends**: 品类搜索量趋势分析 / Category search volume trend analysis

#### 国内市场数据源 / Domestic Data Sources
- **小红书 (Xiaohongshu)**: 热门笔记商品提及、种草内容分析
- **抖音 (Douyin)**: 爆款视频商品分析、搜索趋势
- **淘宝/京东 (Taobao/JD)**: 搜索热度、竞品数据
- **拼多多 (Pinduoduo)**: 热销榜单、价格带分析
- **百度指数 (Baidu Index)**: 品类搜索量趋势

### Phase 4: 蓝海机会识别标准 (Blue Ocean Identification Criteria)

评估一个机会是否为"蓝海"的核心标准：

```
1. 增长性 (Growth): 搜索量/需求量呈上升趋势（年增长率>10%）
   Search/demand volume upward trend (annual growth >10%)

2. 竞争真空 (Competition Vacuum): 搜索量高但品牌集中度低，无绝对霸主
   High search volume but low brand concentration, no absolute dominator

3. 用户真实需求 (Real User Demand): 消费者表述为"需要XX"而非"需要XX品牌"
   Consumers express "need XX" rather than "need XX brand"

4. 可执行性 (Feasibility): 供应链可快速搭建，无需巨额投入
   Supply chain can be quickly built, no huge investment needed

5. 利润空间 (Profit Margin): 毛利率>50%或有差异化溢价空间
   Gross margin >50% or differentiated premium space
```

### Phase 5: 输出结构化报告 (Structured Report Output)

```
## 【蓝海市场分析报告】

### 一、市场概述
- 目标市场：国内市场/北美市场/欧洲市场
- 市场规模与增长趋势
- 主要驱动因素

### 二、蓝海机会清单
| 机会品类 | 增长指数 | 竞争指数 | 可行指数 | 推荐理由 |
|---------|---------|---------|---------|---------|
|         |         |         |         |         |

### 三、TOP3机会深度分析
1. **机会一：XXX**
   - 用户需求洞察
   - 竞争格局分析
   - 品牌真空识别
   - 切入建议

### 四、风险提示
- 市场风险
- 竞争风险
- 供应链风险

### 五、下一步行动建议
- 短期（1-2周）
- 中期（1个月）
- 长期（3个月）
```

---

## 子工作流说明 / Sub-Workflow Documentation

本skill内置了6个核心子工作流脚本，对应原系统的3个子代理能力和3个子技能：

### 子代理对应脚本 / Sub-Agent Scripts

#### 1. domestic_market_analyzer.py (国内市场分析Agent)
对应原`domestic_market_analyzer`子代理，挖掘抖音、小红书、淘宝、拼多多等国内平台的蓝海商品机会。

**核心能力**:
- 国内平台商品热度分析
- 拼多多价格带分析
- 小红书种草内容挖掘
- 国内消费趋势研判

#### 2. international_market_analyzer.py (国际市场分析Agent)
对应原`international_market_analyzer`子代理，挖掘YouTube、TikTok、亚马逊等海外平台的蓝海商品机会。

**核心能力**:
- 海外平台商品热度分析
- Amazon竞品分析
- YouTube/TikTok爆款视频挖掘
- 国际消费趋势研判

#### 3. product_selector.py (选品可行性分析Agent)
对应原`product_selector`子代理，对特定品类进行深度评估，判断是否值得切入。

**核心能力**:
- 单品类深度可行性分析
- 竞争策略制定
- 风险评估
- 切入方案输出

### 子技能对应脚本 / Sub-Skill Scripts

#### 4. trend_analyzer.py (搜索趋势分析)
对应`trend_analysis`技能，分析搜索量趋势。

#### 5. competitor_analyzer.py (竞品分析)
对应`competitor_analysis`技能，系统性分析竞争对手。

#### 6. social_media_miner.py (社媒内容挖掘)
对应`social_media_mining`技能，从UGC内容挖掘用户需求。

#### 7. report_generator.py (报告生成)
整合所有分析结果，生成结构化蓝海分析报告。

---

## 使用方法 / Usage

### 方式一：调用完整工作流 / Mode 1: Full Workflow

```python
# 完整六步流程调用
from scripts.opportunity_evaluator import run_full_blue_ocean_analysis

result = run_full_blue_ocean_analysis(
    market="international",  # or "domestic"
    category_hint="pilates accessories",
    capital_budget="low",  # low / medium / high
    product_type="physical"
)
```

### 方式二：单步调用 / Mode 2: Single Step

```python
# 仅做趋势分析
from scripts.trend_analyzer import analyze_trend

trend_data = analyze_trend(
    keyword="pilates grip socks",
    market="US",
    timeframe="5y"
)

# 仅做竞品分析
from scripts.competitor_analyzer import analyze_competitors

competitor_data = analyze_competitors(
    category="yoga pants",
    market="US",
    depth="deep"
)
```

### 方式三：作为Claude Skill直接调用 / Mode 3: As Claude Skill

本skill遵循Claude skill规范，可在任何支持skill的Claude环境中使用。当用户提出蓝海市场分析需求时，AI应该：

1. 调用本skill的`SKILL.md`加载工作流框架
2. 根据用户需求调度对应的子脚本
3. 整合分析结果生成最终报告
4. 提供可执行的行动建议

---

## 实战案例 / Case Study

### 案例：普拉提防滑袜30天$271万

```
背景：从YouTube爆款视频中挖掘"防滑袜"需求
方法：
  Step 1: 社媒挖掘 (YouTube视频字幕分析) → 发现grip socks高频提及
  Step 2: 趋势验证 (Google Trends) → 年增长11.5%，稳定上升
  Step 3: 竞品分析 (Amazon) → 品牌分散，无绝对霸主
  Step 4: 品牌真空判断 → 用户搜索品类词而非品牌词
  Step 5: 品牌设计 → "that girl"形象，精致自律
  Step 6: 流量策略 → 三秒病毒法则+精准定向投放

结果：30天实现$271万销售额

可复制要素：
- AI工具 + 数据驱动 + 轻资产模式
- 社媒内容挖掘真实需求
- 品类词搜索 > 品牌词搜索的品牌真空识别
```

---

## 注意事项 / Important Notes

1. **数据时效性 / Data Freshness**: 蓝海机会有时效性，建议定期重新分析
3. **样本代表性 / Sample Representativeness**: 网红粉丝有特定属性，代表性有限
4. **文化差异 / Cultural Differences**: 国际项目需要考虑文化差异
5. **需求真伪 / Demand Authenticity**: 评论需求和实际购买行为可能有差距
6. **数据延迟 / Data Latency**: 搜索趋势数据通常有1-2天延迟
7. **市场动态 / Market Dynamics**: 市场是变化的，今天的机会可能是明天的红海

---

## Limitations / 能力边界

### 可以做到的 / Capabilities:
- 多平台、多源数据的智能采集与分析
- 基于AI的社媒内容商品挖掘
- 搜索趋势的定量分析与预测
- 竞争格局与品牌真空识别
- 用户需求洞察与画像提取
- 选品可行性评估与策略建议

### 做不到或需要用户决策的 / Limitations Requiring User Decisions:
- 具体的供应链对接（需要用户自行验证）
- 实时价格和库存数据（数据存在延迟）
- 100%准确的销量预测（基于趋势推断）
- 法律合规性判断（需要专业法律意见）
- 真实资金投入（需要用户实际投入）

---

## Quick Start / 快速开始

当你需要使用本skill时，可以这样向AI提问：

**中文示例**：
- "帮我分析一下小红书上最近爆火的家居小商品"
- "我想做亚马逊，从YouTube上找找有什么蓝海品类"
- "评估一下'宠物智能用品'这个品类是否值得切入"

**English Examples**:
- "Help me analyze trending home products on Xiaohongshu"
- "I want to sell on Amazon, find blue ocean categories from YouTube"
- "Evaluate whether 'pet smart products' is worth entering"

AI将自动调度相应的子工作流脚本，进行多维度分析，最终生成结构化的蓝海分析报告和可执行建议。