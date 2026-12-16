# Output Schema

This file defines the final output format for the XHS Topic Strategist Skill.

## 1. Output Principles

Every execution must output both:

1. Markdown report
2. JSON-like structured block

The output must clearly mark:

- 账号画像置信度
- 热点来源
- 热点核实状态
- 选题评分
- 风险等级
- 是否需要人工审核

Do not fabricate hotspot sources, heat rankings, account information, or verification status. If something cannot be verified, mark it as `待核实`.

## 2. Markdown Report Structure

The Markdown report must use the following structure.

```markdown
# 今日小红书智能选题策划包

## 账号画像分析
- 账号主赛道：
- 细分赛道：
- 账号定位：
- 目标用户：
- 用户痛点：
- 内容风格：
- 商业化目标：
- 内容禁区：
- 可用素材：
- 画像置信度：

## 热点来源摘要
- 使用的热点模式：
- 热点来源：
- 查询或生成时间：
- 无法核实的信息：

## 今日趋势摘要
- 今日核心趋势：
- 适合本账号的机会：
- 不建议追的热点：

## 适合本账号追的热点

## 不建议追的热点

## 今日 Top 5 选题

每个选题必须包含：
- Topic
- Score
- Recommendation level
- Hotspot source
- Hotspot verification status
- Suitable niche
- Target audience
- User pain point
- Content angle
- Recommended format
- Commercial potential
- Risk level
- Title options
- Cover concept
- Note structure
- Draft copy
- Tags
- Comment prompt
- Risk notes
- Differentiation advice
- Human edits needed

## 备用选题池

## 可延展系列选题

## 今日执行建议

## 人工审核提醒
```

## 3. Single Topic Plan Template

Use this template for each selected topic.

```markdown
### 选题 X：
- 综合评分：
- 推荐级别：
- 热点来源：
- 核实状态：
- 适合赛道：
- 目标用户：
- 用户痛点：
- 内容角度：
- 推荐形式：
- 商业化潜力：
- 风险等级：

#### 标题备选
1.
2.
3.
4.
5.

#### 封面方案
- 封面大字：
- 画面元素：
- 风格建议：

#### 内容结构
1.
2.
3.
4.
5.
6.

#### 正文草稿
要求 300-600 字，适合小红书风格。

#### 标签建议
8-12 个标签。

#### 评论区引导

#### 风险提醒

#### 差异化建议

#### 人工需要补充
```

## 4. JSON-like Structured Block

This is structured text for Agent output. It does not need to be programmatically parsed, but the structure must be clear and consistent.

```text
{
  "account_profile": {
    "niche": "",
    "sub_niche": "",
    "positioning": "",
    "target_audience": "",
    "pain_points": [],
    "content_style": "",
    "account_stage": "",
    "monetization_goal": "",
    "forbidden_topics": [],
    "available_materials": [],
    "profile_confidence": "high | medium | low",
    "confidence_notes": ""
  },
  "hotspot_summary": {
    "mode": "live_search | user_provided_hotspots | evergreen",
    "query_or_generation_time": "",
    "sources": [
      {
        "name": "",
        "url_or_path": "",
        "retrieved_at": "",
        "verification_status": "verified | partially_verified | 待核实",
        "notes": ""
      }
    ],
    "core_trends": [],
    "opportunities_for_account": [],
    "unverified_information": []
  },
  "top_topics": [
    {
      "topic": "",
      "score": 0,
      "recommendation_level": "S | A | B | C",
      "hotspot_source": "",
      "hotspot_verification_status": "verified | partially_verified | 待核实",
      "suitable_niche": "",
      "target_audience": "",
      "user_pain_point": "",
      "content_angle": "",
      "recommended_format": "image_text | video | mixed",
      "commercial_potential": "high | medium | low",
      "risk_level": "low | medium | high",
      "title_options": [],
      "cover_concept": {
        "cover_text": "",
        "visual_elements": [],
        "style_notes": ""
      },
      "note_structure": [],
      "draft_copy": "",
      "tags": [],
      "comment_prompt": "",
      "risk_notes": [],
      "differentiation_advice": "",
      "human_edits_needed": []
    }
  ],
  "backup_topics": [
    {
      "topic": "",
      "score": 0,
      "reason_for_backup": "",
      "risk_level": "",
      "verification_status": ""
    }
  ],
  "rejected_trends": [
    {
      "trend": "",
      "reason": "",
      "risk_or_mismatch": "",
      "verification_status": ""
    }
  ],
  "risk_review": [
    {
      "topic": "",
      "risk_level": "low | medium | high",
      "triggered_rules": [],
      "risky_phrases": [],
      "safer_rewrites": [],
      "final_notes": "",
      "human_review_required": true
    }
  ],
  "human_review_required": {
    "required": true,
    "items": [
      "真实经验",
      "真实图片/视频",
      "最终事实核查",
      "最终合规判断",
      "发布决策"
    ],
    "notes": ""
  }
}
```

## 5. Risk Review Output

Every high-risk or medium-risk topic must include a risk review block.

Risk review output must include:

- `risk_level`
- `triggered_rules`
- `risky_phrases`
- `safer_rewrites`
- `final_notes`
- `human_review_required`

Use this format:

```text
{
  "risk_level": "low | medium | high",
  "triggered_rules": [
    "Example: 护肤功效类",
    "Example: 产品绝对功效"
  ],
  "risky_phrases": [
    {
      "phrase": "",
      "risk": ""
    }
  ],
  "safer_rewrites": [
    {
      "original": "",
      "rewrite": "",
      "reason": ""
    }
  ],
  "final_notes": "",
  "human_review_required": true
}
```

If a topic involves medical, financial, legal, education, parenting, beauty efficacy, income, or emotionally sensitive claims, the Agent must mark `human_review_required: true`.

