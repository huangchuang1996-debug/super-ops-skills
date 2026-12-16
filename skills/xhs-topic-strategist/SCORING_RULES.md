# Topic Scoring Rules

## 1. Scoring Goal

This file defines how an Agent should score 20-50 candidate topics and select the most valuable Top topics for Xiaohongshu content planning.

The score is an internal planning score. It is not an official Xiaohongshu ranking, not platform heat, and not a guaranteed performance prediction.

## 2. Total Score Formula

```text
Total Score =
trend_heat × 15%
+ pain_point_strength × 20%
+ account_fit × 20%
+ search_value × 15%
+ differentiation × 10%
+ monetization × 10%
+ execution_cost_inverse × 5%
+ risk_inverse × 5%
```

All dimensions are scored from 0 to 100 before weighting.

## 3. Dimensions

### 1. trend_heat

Measures hotspot heat, source quantity, timeliness, and verification status.

Scoring guide:

- `90-100`：Multiple credible sources confirm the topic, it is current, clearly rising, and highly relevant to public discussion or platform content.
- `75-89`：At least one credible source verifies the topic, timing is recent, and there are clear signs of user attention.
- `60-74`：Topic is plausible and timely, but only partially verified or supported by limited sources.
- `40-59`：Topic is weakly related to current timing, old, vague, or mostly inferred.
- `0-39`：No verifiable source, likely fabricated, irrelevant to current context, or only claimed without evidence.

Rules:

- If live sources were not actually queried, do not score as real-time heat.
- If the topic comes from Evergreen Mode, score based on seasonal or recurring demand, not live heat.
- If the source is user-provided but unverified, mark `用户提供，待核实` and reduce trend heat.
- If a ranking cannot be verified, ignore the ranking or mark it as `待核实`.

### 2. pain_point_strength

Measures how strongly the topic addresses a real user pain point.

Scoring guide:

- `90-100`：Pain point is urgent, frequent, emotionally strong, and directly tied to a user decision or action.
- `75-89`：Pain point is clear, common, and likely to drive saves, comments, or shares.
- `60-74`：Pain point exists but is broad, mild, or not sharply framed.
- `40-59`：Pain point is vague, generic, or only weakly connected to the target audience.
- `0-39`：No clear user pain point or mostly creator-centered rather than audience-centered.

Signals:

- User says “不知道怎么选 / 怕踩坑 / 没时间 / 花冤枉钱 / 做不好 / 不敢做”.
- The topic solves a decision problem, comparison problem, planning problem, emotional conflict, or execution obstacle.

### 3. account_fit

Measures fit with account niche, persona, target audience, style, and boundaries.

Scoring guide:

- `90-100`：Strong fit with niche, persona, target user, tone, commercial goal, available materials, and past strong content.
- `75-89`：Good fit with the account, with minor adaptation needed.
- `60-74`：Usable, but some mismatch in angle, format, material, or audience.
- `40-59`：Weak fit; would require major repositioning or may confuse followers.
- `0-39`：Conflicts with account positioning, content restrictions, credibility, or user-provided forbidden topics.

Use the detailed Account Fit Rules in section 6.

### 4. search_value

Measures long-term search, save, and revisit value.

Scoring guide:

- `90-100`：Strong evergreen search value; likely users search repeatedly and save for future reference.
- `75-89`：Clear search intent and practical value beyond the current moment.
- `60-74`：Some search value, but depends on timing or wording.
- `40-59`：Mostly short-lived, weak search intent, or hard to index with clear keywords.
- `0-39`：Little search value; mainly fleeting curiosity or entertainment with no durable utility.

High search value often appears in:

- Comparison guides
- Checklists
- Avoidance guides
- Tutorials
- Templates
- Seasonal preparation
- Product selection
- City/local guides

### 5. differentiation

Measures whether the topic can avoid generic repetition and create a distinctive angle.

Scoring guide:

- `90-100`：Angle is specific, credible, and meaningfully different from common posts.
- `75-89`：Has a clear twist, audience-specific framing, or under-discussed perspective.
- `60-74`：Some differentiation, but still close to common content.
- `40-59`：Mostly generic, needs a stronger hook or narrower audience.
- `0-39`：Highly repetitive, template-like, or indistinguishable from existing generic content.

Ways to increase differentiation:

- Narrow the target audience.
- Use a specific scene.
- Add a comparison framework.
- Use creator-owned experience or materials.
- Turn broad advice into a checklist, route, decision tree, or mistake list.

### 6. monetization

Measures commercial potential and fit with the user's monetization goal.

Scoring guide:

- `90-100`：Directly supports product, service, course, consulting, shop, local business, affiliate, or brand collaboration goals.
- `75-89`：Clear commercial bridge, but needs soft integration.
- `60-74`：Possible commercial value, but conversion path is indirect.
- `40-59`：Weak commercial relationship or requires unrelated monetization.
- `0-39`：No clear commercial value or conflicts with commercial goals.

Rules:

- Commercial potential must not override user trust or risk constraints.
- High-risk claims cannot be used to boost monetization.
- If product or service information is missing, mark commercial assumptions as `待补充`.

### 7. execution_cost_inverse

Measures ease of execution. The easier the topic is to execute, the higher the score.

Scoring guide:

- `90-100`：Can be produced quickly with existing materials, simple shooting, or text-only planning.
- `75-89`：Requires moderate preparation but is realistic for the creator.
- `60-74`：Requires some research, filming, screenshots, examples, or product testing.
- `40-59`：Requires difficult filming, multiple locations, expert input, or many assets.
- `0-39`：Not feasible with current materials, requires unavailable proof, risky demonstrations, or expensive production.

Rules:

- If real experience, product proof, or before/after evidence is needed but unavailable, lower this score.
- If the creator already has suitable assets, raise this score.

### 8. risk_inverse

Measures risk control. The lower the risk, the higher the score.

Scoring guide:

- `90-100`：Low-risk topic with factual, lifestyle, or experience-based content and no sensitive claims.
- `75-89`：Mostly low risk; minor wording caution needed.
- `60-74`：Medium risk; requires careful wording and human review.
- `40-59`：High risk; needs significant rewriting and strict human review.
- `0-39`：Not suitable without expert verification, legal/compliance review, or removal of risky claims.

High-risk topics include medical, financial, legal, education promises, minors, parenting safety, beauty efficacy, income claims, conflict, and public accusations.

## 4. Score Bands

- `85-100`：今日优先
- `70-84`：备用选题
- `60-69`：需要重构角度
- `60 以下`：不建议做

Band rules:

- A topic with strong total score but high risk should not automatically enter Top 5. Review and rewrite first.
- A topic that conflicts with user forbidden topics should be downgraded or removed regardless of total score.
- A topic based on unverified hotspots must clearly show verification limits.

## 5. Risk Penalty Rules

Apply these risk penalties before final selection:

- 高风险赛道默认降低 `risk_inverse`。
- 含医疗、理财、教育承诺、母婴安全、医美术后等表达时降低风险分。
- 含绝对化表达时降低风险分。
- 无法核实热点时降低 `trend_heat`。
- 与用户禁区冲突时直接降级或剔除。

Specific guidance:

- Medical diagnosis, treatment claims, medication advice, and disease conclusions: set `risk_inverse` to `0-39` unless rewritten as general information with human review.
- Investment returns, guaranteed income, loan/insurance promises, or “稳赚” wording: set `risk_inverse` to `0-39`.
- Education score promises, guaranteed admission, or “一定提分” wording: set `risk_inverse` to `0-39`.
- Parenting safety, infant health, pregnancy, or child development claims: usually set `risk_inverse` to `40-74` and require human review.
- Beauty efficacy claims such as “根治”, “永久”, “100%有效”, “秒变”, “术后必看” without qualification: lower `risk_inverse` sharply.
- Attacks on brands or individuals: downgrade or remove unless reframed as neutral consumer decision guidance.
- Fabricated personal experience: remove or mark as requiring creator-supplied real experience.

## 6. Account Fit Rules

Score `account_fit` using these factors:

- 赛道一致性：Does the topic match the user's main niche and sub-niche?
- 目标用户一致性：Does the topic serve the user's stated audience?
- 人设可信度：Can this account credibly talk about this topic?
- 内容风格一致性：Does the topic fit the account's tone and format?
- 商业化目标一致性：Can the topic support the user's monetization path without forcing a hard sell?
- 历史表现好内容相似度：Is the topic similar to past strong content themes, angles, or formats?
- 可用素材匹配度：Can the creator produce it with available photos, videos, screenshots, cases, or products?
- 禁区冲突：Does it conflict with topics the user refuses to make?

Suggested account_fit scoring:

- Start from `70`.
- Add `+10` if it strongly matches the main niche.
- Add `+5` if it matches the sub-niche.
- Add `+10` if it directly solves the target audience's pain point.
- Add `+5` if it fits the content style.
- Add `+5` if it supports monetization naturally.
- Add `+5` if it resembles historically strong content.
- Add `+5` if current materials are enough to execute.
- Subtract `-20` to `-50` if it conflicts with positioning or persona credibility.
- Subtract `-50` or remove if it conflicts with forbidden topics.

Clamp the final `account_fit` score to `0-100`.

## 7. Selection Process

Follow this process:

1. 先剔除明显违规选题。
2. 再评分。
3. 对高潜力但高风险选题进行安全重构。
4. 输出 Top 5。
5. 输出备用池。
6. 输出不建议追的热点。

Execution details:

- First remove topics that require fabricated experience, illegal advice, unsafe claims, or prohibited content.
- Score all remaining candidate topics across the eight dimensions.
- For topics with total score above 80 but `risk_inverse` below 60, attempt safer rewriting before final ranking.
- If safer rewriting changes the topic substantially, rescore it.
- Select Top 5 based on total score, account fit, risk level, and execution feasibility.
- Put useful but lower-priority topics into the backup pool.
- Put mismatched, risky, or unverified trend-chasing ideas into `不建议追的热点`.

## 8. Scoring Output Table Template

Use this table for candidate scoring.

```markdown
| Rank | Topic | Total Score | trend_heat | pain_point_strength | account_fit | search_value | differentiation | monetization | execution_cost_inverse | risk_inverse | Recommendation | Notes |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 |  |  |  |  |  |  |  |  |  |  | 今日优先 / 备用选题 / 需要重构角度 / 不建议做 |  |
```

For each Top topic, also include a short reason:

```markdown
### Scoring Reason
- 为什么适合本账号：
- 为什么现在值得做：
- 最大风险：
- 是否需要重构：
- 人工审核重点：
```

