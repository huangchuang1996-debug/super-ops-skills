# Input Schema

This file defines how a user should provide input to any Agent using the XHS Topic Strategist Skill.

The default input is not an account homepage URL. The default input is a lightweight account profile filled in by the user. Account homepage URL is only an optional enhancement field.

## 1. Minimal Input，默认推荐

用户最少填写：

- `niche`：账号主赛道
- `positioning`：账号定位
- `target_audience`：目标用户
- `content_style`：内容风格
- `account_stage`：账号阶段
- `monetization_goal`：商业化目标
- `forbidden_topics`：内容禁区

If only the minimal input is provided, the Agent should proceed with safe defaults and mark missing details as `待补充` or `待核实` where needed.

## 2. Supported Input Modes

The Skill supports these input modes:

- `lightweight_account_profile`：默认推荐。用户填写轻量账号画像表。
- `short_account_description`：备用。用户只提供一句话账号描述，Agent 低置信度继续。
- `full_account_profile`：高级。适合 MCN、团队和精细化账号运营。
- `account_url`：可选增强。仅当用户明确提供账号主页链接，且 Agent 可以公开访问时使用。
- `user_provided_hotspots`：可选。用户主动提供热点、截图、链接或关键词。

Default mode is always `lightweight_account_profile`.

## 3. Recommended Lightweight Account Profile

Users are encouraged to fill in the following Markdown profile table.

```markdown
# 小红书账号画像表

## 1. 基础信息
- 账号主赛道：
- 细分赛道：
- 账号定位：
- 账号阶段：
- 更新频率：

## 2. 目标用户
- 用户年龄/身份：
- 用户核心痛点：
- 用户想获得什么：
- 用户害怕什么/避开什么：

## 3. 内容风格
- 语气风格：
- 常用内容形式：
- 喜欢的表达方式：
- 不喜欢的表达方式：

## 4. 账号内容依据
- 最近表现好的 3-5 篇内容：
- 最近表现差的 3-5 篇内容：
- 想继续做的方向：
- 不想再做的方向：
- 可用素材：

## 5. 商业化与边界
- 商业化目标：
- 当前要推广的产品/服务：
- 禁区：
- 高风险表达：
- 风险偏好：

## 6. 本次任务
- 想生成几个选题：
- 是否需要图文/视频：
- 是否有特定节日、活动或产品：
- 是否有用户提供热点：
```

## 4. Optional Enhancement Fields

These fields are optional. Do not require them before starting the task.

- `account_url`：小红书账号主页链接，仅用于可选增强分析。
- `user_provided_hotspots`：用户提供的热点、关键词、事件或话题。
- `competitor_accounts`：用户主动提供的竞品账号或参考账号。
- `product_info`：本次希望推广的产品、服务、课程、咨询或线下门店信息。
- `campaign_context`：特定节日、活动、节点、品牌合作或发布计划。

## 5. Account URL Rule

Account homepage URL is not the default input mode.

Use `account_url` only when:

- The user explicitly provides the account homepage URL.
- The Agent has the ability to access public information.
- The Agent follows `ACCOUNT_DISCOVERY.md`.

If the account homepage cannot be accessed:

- Do not stop the task.
- Ask the user to provide the homepage bio or recent note titles.
- If the user does not provide more information, continue with low confidence.
- Mark: `账号画像置信度：低`.

The Agent must not fabricate account information or claim it read homepage content that was not actually accessed.

## 6. Missing Input Handling

If some fields are missing, use these safe defaults:

```text
output_count: 5
time_range: recent
content_format: mixed
account_stage: growth
hotspot_mode: live_search_or_evergreen
risk_level: cautious
```

If key account details are missing, the Agent may generate a low-confidence profile based on available information, but must clearly mark:

```text
账号画像置信度：低
```

Do not invent missing facts. Use `待补充` for missing user context and `待核实` for unverifiable factual claims.

## 7. Supported Input Examples

### Minimal Input Example

```markdown
- niche：职场成长
- positioning：面向 25-35 岁职场人的效率和职业发展账号
- target_audience：一二线城市职场新人和基层管理者
- content_style：直接、实用、轻吐槽
- account_stage：growth
- monetization_goal：课程、咨询、社群
- forbidden_topics：不做焦虑贩卖，不攻击具体公司或个人
```

### Optional Account URL Enhancement Example

```markdown
- account_url：https://www.xiaohongshu.com/user/profile/xxxx
- 补充说明：如果无法访问主页，请以我填写的账号画像为准。
```

### User Provided Hotspots Example

```markdown
- user_provided_hotspots：
  - 年中绩效复盘
  - AI 工具提效
  - 毕业季求职
```
