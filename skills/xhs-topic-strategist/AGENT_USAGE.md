# Agent Usage

This file explains how any Agent can invoke the XHS Topic Strategist Skill.

This is a pure Markdown Skill package. It is not a code project, not a CLI tool, and does not require dependencies.

## 1. 默认调用方式，推荐

Recommended default input:

```text
用户提供轻量账号画像表。
```

Agent should automatically:

- 读取 `SKILL.md`
- 读取用户账号画像
- 获取近期热点
- 生成 Top 5 选题策划包

Execution order:

1. Read `SKILL.md`.
2. Read `INPUT_SCHEMA.md`.
3. Parse the user's lightweight account profile.
4. Read `WORKFLOW.md`.
5. Read `HOTSPOT_SOURCES.md` and fetch recent hotspots if possible.
6. Read `NICHE_TAXONOMY.md` and the relevant file under `niches/`.
7. Read `SCORING_RULES.md`, `RISK_RULES.md`, and `XHS_STYLE_GUIDE.md`.
8. Output according to `OUTPUT_SCHEMA.md`.

Do not automatically publish content. Only generate a planning package for creator review.

## 2. Codex 调用方式

Place the Skill folder inside the current project directory.

Recommended Codex instruction:

```text
请先读取当前目录下 XHS Topic Strategist Skill 的 SKILL.md，然后按其中协议执行。默认使用我填写的轻量账号画像表，不要默认依赖账号主页链接。
```

Codex should:

- Read `SKILL.md` first.
- Follow `WORKFLOW.md`.
- Use the user's lightweight account profile as the default input.
- Use internet access for hotspot lookup only when available and allowed.
- Mark unverified information as `待核实`.

## 3. Claude 调用方式

Upload or attach the entire Skill folder as project knowledge or conversation attachments.

Recommended Claude instruction:

```text
请优先读取 SKILL.md，并把这个文件夹作为 XHS Topic Strategist Skill 使用。按轻量账号画像表生成小红书选题策划包。
```

Claude should:

- Treat `SKILL.md` as the entry protocol.
- Use `INPUT_SCHEMA.md` to interpret user input.
- Use `OUTPUT_SCHEMA.md` for final formatting.
- Avoid fabricating hotspots, rankings, account information, and source data.

## 4. Cursor Agent 调用方式

Place the Skill folder inside the project directory.

Recommended Cursor instruction:

```text
请读取本目录中的 SKILL.md，并根据相关 Markdown 规则文件执行小红书选题策划。不要创建代码或依赖文件。
```

Cursor Agent should read:

- `SKILL.md`
- `WORKFLOW.md`
- `INPUT_SCHEMA.md`
- `OUTPUT_SCHEMA.md`
- Relevant niche files under `niches/`
- Risk and style rules when generating final content

## 5. OpenClaw / Manus / 其他 Agent 调用方式

Any Agent that can read Markdown can use this Skill.

General rule:

1. Read `SKILL.md` first.
2. Read the user input.
3. Read the relevant rule files.
4. Execute the workflow.
5. Output Markdown report + JSON-like structured block.

The Agent does not need Python, Node, shell scripts, or package installation.

## 6. 有联网能力的 Agent 调用方式

If the Agent has internet access, use Live Hotspot Mode.

Required behavior:

- Refer to `HOTSPOT_SOURCES.md`.
- Query 3-7 public or authorized hotspot sources when feasible.
- Record source name, URL or query path, query time, and verification status.
- Do not bypass login, CAPTCHA, anti-crawling, or access restrictions.
- Do not fabricate hotspots.
- Do not fabricate rankings.
- Do not claim to have fetched data that was not actually fetched.
- Mark unverifiable information as `待核实`.

## 7. 无联网能力的 Agent 调用方式

If the Agent has no internet access, use Evergreen Mode.

Required mark:

```text
非实时热点，基于常青需求生成
```

Evergreen Mode may use:

- 季节
- 天气
- 节日
- 购物节
- 开学季
- 考试季
- 长期搜索需求
- 典型用户痛点
- 账号历史内容方向

Do not describe Evergreen Mode output as real-time hotspot data.

## 8. 用户只提供一句话描述时

Use `short_account_description` mode.

Agent should:

- Continue the task.
- Infer a minimal profile from the sentence.
- Mark `账号画像置信度：低` or `账号画像置信度：中低`.
- Avoid over-personalized claims.
- Ask for missing details only if the task cannot proceed safely.

Do not fabricate account information.

## 9. 用户只提供账号主页链接时

Use `account_url` optional enhancement mode.

Agent should:

- Read `ACCOUNT_DISCOVERY.md`.
- Try to access only public information if available.
- Do not bypass login, CAPTCHA, anti-crawling, or access restrictions.
- If the homepage cannot be accessed, request the user to fill in the lightweight account profile.
- If the user does not provide more information, continue with low confidence.

Required mark when information is insufficient:

```text
账号画像置信度：低
```

Do not fabricate account nickname, follower count, note titles, comments, or homepage content.

## 10. 最小调用 Prompt

Copy and use this prompt:

```markdown
请使用 XHS Topic Strategist Skill。请先读取 SKILL.md，并按轻量账号画像模式执行。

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

## 11. 完整调用 Prompt

Copy and use this prompt:

```markdown
请使用 XHS Topic Strategist Skill，并严格按 SKILL.md、WORKFLOW.md、SCORING_RULES.md、RISK_RULES.md、XHS_STYLE_GUIDE.md 和 OUTPUT_SCHEMA.md 执行。

默认输入模式：lightweight_account_profile。

要求：
- 优先使用我填写的轻量账号画像。
- 自动获取近期热点；如果无法联网，请进入 Evergreen Mode。
- 无联网时必须标注“非实时热点，基于常青需求生成”。
- 如果我提供热点，优先使用，但无法核实时标注“用户提供，待核实”。
- 不要伪造热点、来源、平台排名或账号信息。
- 不要自动发布内容。
- 高风险赛道必须做风险审查。
- 输出必须包含 Markdown report 和 JSON-like structured block。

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

可选热点：
- 

可选账号主页链接：
- account_url：
```

