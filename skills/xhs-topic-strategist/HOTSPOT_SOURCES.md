# Hotspot Sources Protocol

This file guides Agents to obtain recent hotspots for the XHS Topic Strategist Skill, or to use Evergreen Mode when live web access is unavailable.

## 1. Core Principles

- 不伪造热点。
- 不伪造排名。
- 不声称抓取了没有实际抓取的数据。
- 无法核实时标注“待核实”。
- 不绕过登录、验证码、反爬或访问限制。
- 优先使用公开页面、官方榜单、RSS、授权数据源、用户提供截图或链接。

Agents must clearly distinguish between:

- Actually fetched live hotspot data
- User-provided hotspot information
- Evergreen topics generated without live access
- Inferred or partially verified information

## 2. Default Hotspot Mode

Use one of the following modes:

- `Live Hotspot Mode`：Agent has internet access and can query public or authorized sources.
- `Evergreen Mode`：Agent has no internet access or cannot verify live sources.
- `User-Provided Hotspot Mode`：User provides hotspots, screenshots, keywords, or links.

Default rules:

- 有联网能力的 Agent 默认使用 Live Hotspot Mode。
- 无联网能力的 Agent 自动使用 Evergreen Mode。
- 用户提供热点时，优先使用用户热点。

If live access fails, fall back to Evergreen Mode and mark:

```text
非实时热点，基于常青需求生成
```

## 3. Recommended Sources

Use 3-7 sources when feasible. Choose sources based on the account niche, user goal, and available access.

- 今日热榜 / TopHub：用于快速观察跨平台聚合热点、公共话题和内容趋势。
- 微博热搜：用于观察社会舆论、明星娱乐、公共事件和情绪型话题。
- 百度热搜：用于观察搜索需求、公共事件、生活服务和大众关注问题。
- 知乎热榜：用于观察知识讨论、争议议题、深度问答和观点型内容机会。
- 抖音热点榜：用于观察短视频趋势、流行表达、消费兴趣和娱乐内容方向。
- 小红书创作服务平台：用于观察小红书创作趋势、平台活动、官方任务和内容提示。
- 小红书站内搜索和搜索联想：用于观察站内用户搜索需求、关键词联想和垂类内容机会。
- 微信指数：用于观察公众号生态、品牌词、行业词和长期关注趋势。
- B站热门：用于观察年轻用户、知识内容、二次元、科技、娱乐和视频叙事趋势。
- 巨量算数：用于观察抖音生态、消费趋势、行业关键词和内容兴趣。
- 电商平台榜单：用于观察消费新品、价格波动、购物节、品类趋势和商品需求。
- 节日节点日历：用于观察节日、季节、考试季、开学季、购物节和营销节点。
- 垂类行业网站：用于观察特定行业动态，如美妆、母婴、教育、职场、旅游、汽车、科技、金融等。

Do not use private, login-gated, scraped, or restricted data unless the Agent has explicit authorization and can access it without bypassing restrictions.

## 4. Source Categories

Classify each source into one or more categories:

- 聚合热榜：跨平台热点聚合和快速扫描。
- 社交舆论：微博、社交平台、评论区情绪和公共事件。
- 搜索趋势：百度、微信指数、小红书搜索联想等搜索需求。
- 知识讨论：知乎、B站知识区、行业问答和观点讨论。
- 短视频趋势：抖音、B站、短视频平台热门内容和表达形式。
- 小红书站内趋势：小红书搜索、创作服务平台、站内话题和内容活动。
- 行业动态：垂类网站、行业报告、品牌新闻和品类变化。
- 节日季节节点：节气、节日、购物节、开学季、考试季、季节天气。

## 5. Live Hotspot Mode Steps

When the Agent has internet access:

1. 查询 3-7 个热点源。
2. 记录来源。
3. 记录查询时间。
4. 提取关键词。
5. 摘要热点。
6. 标注可信度。
7. 标注适合赛道。
8. 标注风险等级。
9. 去重。
10. 进入选题转译。

Execution details:

- Record the source name and URL or query path for every hotspot.
- Record `captured_at` using the Agent's current date and time when available.
- If the source gives a ranking, record the ranking only with source attribution.
- If the ranking cannot be verified, do not include it or mark it as `待核实`.
- If two sources refer to the same topic, merge them into one standardized hotspot item and list multiple sources.
- If a hotspot is high-conflict, medically sensitive, financial, legal, education-related, parenting-related, or safety-related, mark higher risk and send it to risk review.

## 6. User-Provided Hotspot Mode

When the user provides hotspots:

1. 优先使用用户热点。
2. 但必须判断是否适合账号。
3. 无法核实的来源标注“用户提供，待核实”。

Agent actions:

- Preserve the user's original wording.
- Ask for links or screenshots only if verification would materially change the output.
- If the Agent can verify the user-provided hotspot, mark `用户提供，已核实`.
- If the Agent cannot verify it, mark `用户提供，待核实`.
- Do not assume the user-provided hotspot is current, high-ranking, or suitable for the account.
- Reject or downgrade user-provided hotspots that conflict with account positioning or content restrictions.

## 7. Evergreen Mode

Use Evergreen Mode when the Agent has no internet access or cannot verify live hotspot sources.

Generate non-real-time topics based on:

- 季节
- 天气
- 节日
- 购物节
- 开学季
- 考试季
- 长期搜索需求
- 典型用户痛点
- 账号历史内容方向

Every Evergreen Mode output must mark:

```text
非实时热点，基于常青需求生成
```

Evergreen Mode rules:

- Do not call evergreen topics “今日热榜” or “实时热点”.
- Do not fabricate source URLs or rankings.
- Use `source_type: evergreen`.
- Use `verification_status: 非实时热点，基于常青需求生成` or `待核实`.
- Prefer stable user needs, recurring seasonal concerns, and account-specific content assets.

## 8. Hotspot Standardization Template

Every hotspot must be standardized into this structure:

```text
{
  "keyword": "",
  "source": "",
  "source_type": "platform_trend | search_trend | social_discussion | short_video | xhs_internal | industry | calendar | user_provided | evergreen",
  "captured_at": "",
  "verification_status": "verified | partially_verified | 用户提供，已核实 | 用户提供，待核实 | 待核实 | 非实时热点，基于常青需求生成",
  "summary": "",
  "trend_type": "",
  "sentiment": "positive | neutral | negative | mixed | unknown",
  "related_keywords": [],
  "suitable_niches": [],
  "risk_level": "low | medium | high"
}
```

Field rules:

- `keyword` should be concise and usable for topic generation.
- `source` must name the actual source or state `用户提供` / `Evergreen Mode`.
- `captured_at` must be the actual query time if live data was queried.
- `summary` should explain the topic, not exaggerate heat.
- `suitable_niches` should reflect content fit, not general popularity.
- `risk_level` should be conservative when the topic involves health, money, education, minors, conflict, or safety.

## 9. Trend Types

Use one or more of the following trend types:

- 季节天气型
- 节日节点型
- 社会事件型
- 娱乐明星型
- 消费新品型
- 政策变化型
- 价格波动型
- 情绪共鸣型
- 技术工具型
- 教育考试型
- 健康安全型
- 争议舆论型

If no type fits, use `unknown` and mark the classification as `待核实`.

## 10. Example Hotspot Items

The following are example data only. They are not real today's hot list, not live ranking data, and must not be presented as actually fetched hotspots.

```text
[
  {
    "keyword": "夏季通勤穿搭",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "夏季高温下的通勤穿搭需求，适合做清爽、显瘦、防晒和办公室场景内容。",
    "trend_type": "季节天气型",
    "sentiment": "neutral",
    "related_keywords": ["通勤穿搭", "防晒", "显瘦", "办公室穿搭"],
    "suitable_niches": ["穿搭时尚", "职场成长"],
    "risk_level": "low"
  },
  {
    "keyword": "毕业季租房避坑",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "毕业季和入职季常见租房问题，适合做清单、避坑和经验型内容。",
    "trend_type": "节日节点型",
    "sentiment": "mixed",
    "related_keywords": ["毕业季", "租房", "避坑", "通勤"],
    "suitable_niches": ["生活方式", "职场成长", "本地生活"],
    "risk_level": "medium"
  },
  {
    "keyword": "AI 工具提效",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "用户持续关注用 AI 工具提升工作、学习和内容生产效率。",
    "trend_type": "技术工具型",
    "sentiment": "positive",
    "related_keywords": ["AI工具", "效率", "职场", "学习"],
    "suitable_niches": ["职场成长", "教育学习", "科技数码"],
    "risk_level": "low"
  },
  {
    "keyword": "开学季学习用品",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "开学前用户会集中搜索文具、收纳、学习设备和学习计划。",
    "trend_type": "教育考试型",
    "sentiment": "neutral",
    "related_keywords": ["开学季", "学习用品", "书桌收纳", "学习计划"],
    "suitable_niches": ["教育学习", "家居生活", "母婴育儿"],
    "risk_level": "medium"
  },
  {
    "keyword": "618 后理性消费复盘",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "购物节后用户关注买贵、闲置、退货和消费复盘。",
    "trend_type": "价格波动型",
    "sentiment": "mixed",
    "related_keywords": ["618", "理性消费", "购物复盘", "省钱"],
    "suitable_niches": ["家居生活", "美妆护肤", "财商理财"],
    "risk_level": "medium"
  },
  {
    "keyword": "敏感肌换季护肤",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "换季时用户关注皮肤不稳定、保湿、精简护肤和产品选择。",
    "trend_type": "季节天气型",
    "sentiment": "mixed",
    "related_keywords": ["敏感肌", "换季护肤", "保湿", "精简护肤"],
    "suitable_niches": ["美妆护肤", "健康生活"],
    "risk_level": "high"
  },
  {
    "keyword": "暑期亲子出行",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "暑期家庭关注亲子旅行、避暑、路线规划和儿童安全。",
    "trend_type": "节日节点型",
    "sentiment": "positive",
    "related_keywords": ["暑期", "亲子出行", "避暑", "带娃旅行"],
    "suitable_niches": ["旅行本地", "母婴育儿", "家居生活"],
    "risk_level": "medium"
  },
  {
    "keyword": "年中绩效复盘",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "年中节点职场用户关注汇报、绩效、升职和职业规划。",
    "trend_type": "节日节点型",
    "sentiment": "mixed",
    "related_keywords": ["年中复盘", "绩效", "汇报", "升职"],
    "suitable_niches": ["职场成长", "教育学习"],
    "risk_level": "medium"
  },
  {
    "keyword": "高温天气饮食",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "夏季高温下用户关注清爽饮食、补水、便当和厨房少开火。",
    "trend_type": "季节天气型",
    "sentiment": "neutral",
    "related_keywords": ["高温", "夏季饮食", "补水", "轻食"],
    "suitable_niches": ["美食探店", "健康生活", "家居生活"],
    "risk_level": "medium"
  },
  {
    "keyword": "旅行拍照姿势",
    "source": "Example Only",
    "source_type": "evergreen",
    "captured_at": "示例数据，非实际抓取",
    "verification_status": "非实时热点，基于常青需求生成",
    "summary": "旅行和假期场景下用户持续关注好看、自然、易模仿的拍照方式。",
    "trend_type": "节日节点型",
    "sentiment": "positive",
    "related_keywords": ["旅行拍照", "拍照姿势", "出片", "假期"],
    "suitable_niches": ["旅行本地", "穿搭时尚", "生活方式"],
    "risk_level": "low"
  }
]
```

