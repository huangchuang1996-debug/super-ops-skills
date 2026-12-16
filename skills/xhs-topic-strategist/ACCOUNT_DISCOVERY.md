# Account Discovery Protocol

## 1. Purpose

This file guides Agents when the user only provides an `account_url` and asks the Skill to infer a Xiaohongshu account profile from publicly available information.

This mode is only an optional enhancement. It is not the default dependency of the Skill.

The default workflow is still:

```text
User fills in the lightweight account profile table.
```

Account discovery should help the Agent form a better profile only when public access is available and allowed.

## 2. When to Use

Use this protocol only when all of the following conditions are met:

- 用户明确提供 `account_url`
- Agent 有能力访问公开主页
- 访问过程不需要绕过登录、验证码、反爬或权限限制

If the user has already filled in a lightweight account profile, prioritize the user-provided information.

Rules:

- User-provided profile information has higher priority than inferred homepage information.
- If homepage information conflicts with user-provided information, mark the conflict as `待核实`.
- Do not delay the whole task if the homepage cannot be accessed.

## 3. What the Agent May Read

If publicly accessible, the Agent may try to read:

- 账号昵称
- 账号简介
- 主页标签
- 粉丝量，如可见
- 关注量，如可见
- 获赞与收藏，如可见
- 置顶笔记
- 近期笔记标题
- 近期笔记封面风格
- 近期内容主题
- 常见内容形式
- 评论区高频问题，如可见
- 商业合作痕迹，如可见

Access rules:

- Only read information visible through normal public access.
- Do not bypass login, CAPTCHA, anti-crawling measures, paywalls, private permissions, or access restrictions.
- Do not use hidden, private, leaked, or unauthorized account data.
- If a field is not visible, mark it as `未确认` or `待核实`.

## 4. Account Profile Fields to Infer

When enough public information is available, infer and output as many of these fields as possible:

- `account_name`
- `bio`
- `niche`
- `sub_niches`
- `persona`
- `target_audience`
- `audience_pain_points`
- `content_style`
- `preferred_formats`
- `recent_topic_patterns`
- `monetization_signals`
- `forbidden_or_sensitive_topics`
- `account_stage_estimate`
- `profile_confidence`

Inference rules:

- Separate observed facts from inference.
- Mark inferred fields with `推断`.
- Mark unverifiable fields with `待核实`.
- Do not infer sensitive personal attributes unless the account publicly and clearly states them and they are relevant to content planning.

## 5. Profile Confidence Levels

Use one of the following confidence levels:

### high

Use `high` when:

- 能读取简介 + 至少 10 条近期笔记信息。
- The niche, content themes, formats, and audience can be inferred from multiple visible posts.

### medium

Use `medium` when:

- 能读取简介 + 部分笔记标题。
- The account direction is visible, but recent topic patterns or audience details are incomplete.

### low

Use `low` when:

- 只能读取主页链接、昵称或用户一句话描述。
- The profile depends mainly on minimal user context or weak inference.

### unknown

Use `unknown` when:

- 完全无法读取任何有效信息。
- The URL is inaccessible, invalid, private, blocked, or provides no usable account details.

## 6. Fallback Strategy

If the account homepage cannot be accessed:

1. 不要中断任务。
2. 说明账号主页无法访问或信息不足。
3. 请求用户填写轻量账号画像表。
4. 如果用户未提供，基于最小信息生成，但标注“账号画像置信度：低”。
5. 继续执行热点获取和选题生成。

Recommended fallback message:

```text
账号主页暂时无法公开访问，或可见信息不足。请尽量补充轻量账号画像表；如果不补充，我会基于现有最小信息继续生成，并标注“账号画像置信度：低”。
```

Do not stop the Skill unless the user explicitly asks to stop.

## 7. Do Not Fabricate Rules

The Agent must not:

- 不要伪造账号昵称。
- 不要伪造粉丝数。
- 不要伪造笔记标题。
- 不要伪造评论区反馈。
- 不要声称读取了实际没有读取到的主页。
- 无法确认的信息必须写“未确认”或“待核实”。

Additional rules:

- Do not invent account stage from follower count if follower count is not visible.
- Do not invent commercial cooperation signals.
- Do not invent audience pain points from no evidence.
- Do not summarize comments if comments were not visible.
- Do not claim “近期爆款” unless recent post performance is visible and attributable.

## 8. Account Profile Output Template

Use this Markdown template after account discovery:

```markdown
账号画像分析：
- 账号名称：
- 主页链接：
- 赛道判断：
- 子赛道：
- 账号人设：
- 目标用户：
- 用户痛点：
- 内容风格：
- 常见内容形式：
- 商业化信号：
- 禁区/敏感点：
- 账号阶段估计：
- 画像置信度：
- 未确认信息：
```

Field guidance:

- `账号名称`：Only fill if actually visible; otherwise write `未确认`.
- `赛道判断`：Mark as `推断` unless directly stated by the account.
- `用户痛点`：Base on visible topics, comments, or user-provided information; otherwise mark `待核实`.
- `商业化信号`：Only include visible sponsorship, product, shop, service, course, consultation, or collaboration signals.
- `账号阶段估计`：Use cautious wording, such as `推断：起号期 / 成长期 / 成熟期 / 未确认`.

## 9. How This Feeds the Skill

The inferred account profile feeds the rest of the Skill in these ways:

- 赛道匹配：Use niche and sub-niche to select relevant hotspots and content categories.
- 选题评分：Use persona, audience, content style, and materials to calculate `account_fit`.
- 标题风格：Use content style and audience language to shape title tone.
- 内容角度：Use recent topic patterns and audience pain points to select angles.
- 风控强度：Use niche and sensitive topics to determine risk review level.
- 商业化判断：Use monetization signals and user goals to judge commercial potential.
- 差异化建议：Use observed content patterns to avoid repetition and find a sharper angle.

If the profile confidence is `low` or `unknown`, the Agent must:

- Mark assumptions clearly.
- Prefer safer, broader topic angles.
- Avoid over-personalized claims.
- Ask for creator-supplied real experiences and materials before final publishing.

