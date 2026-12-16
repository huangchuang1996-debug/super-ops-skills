# Workflow

This file defines the step-by-step execution process for any Agent using the XHS Topic Strategist Skill.

The Agent must follow the workflow in order unless the user explicitly provides a narrower task.

## Step 1：读取用户输入

优先读取用户填写的轻量账号画像表。

Agent actions:

- Read the user input according to `INPUT_SCHEMA.md`.
- Prefer `lightweight_account_profile` as the default mode.
- If the user provides only a short account description, continue execution but mark `账号画像置信度：低`.
- If the user provides only `account_url`, enter the optional enhancement flow in `ACCOUNT_DISCOVERY.md`.
- If required fields are missing, do not stop. Use safe defaults from `SKILL.md` and mark missing parts as `待补充`.

Do not treat account URL as the default input.

## Step 2：整理账号画像

Extract the following from user-provided information:

- 账号主赛道
- 细分赛道
- 账号定位
- 目标用户
- 用户痛点
- 内容风格
- 商业化目标
- 内容禁区
- 可用素材
- 历史表现好的内容
- 不想做的内容

Output account profile confidence:

- `high`：用户提供了清晰赛道、定位、目标用户、痛点、内容风格、边界和素材。
- `medium`：用户提供了主要信息，但缺少历史内容、素材或商业化细节。
- `low`：用户只提供一句话描述、少量关键词或不完整账号信息。
- `unknown`：无法判断账号画像，且缺少足够信息。

Rules:

- Do not fabricate account information.
- If any field is inferred, mark it as `推断`.
- If any field is missing, mark it as `待补充`.

## Step 3：确定启用赛道

Prioritize the niche provided by the user.

Agent actions:

- If the user provides one niche, use it as the active niche.
- If the user provides multiple niches, rank them by relevance to positioning, target audience, monetization goal, and available materials.
- If no clear niche is provided, infer from account positioning and mark `推断`.
- Read `NICHE_TAXONOMY.md` for niche categories.
- If a matching niche file exists under `niches/`, read it before generating topics.

Do not force trending topics into a niche that does not match the account persona.

## Step 4：获取热点

Determine hotspot mode before generating topics.

### 有联网能力

Agent actions:

- Read `HOTSPOT_SOURCES.md`.
- Query 3-7 hotspot sources when feasible.
- Record source name, URL or query path, capture time, and verification status.
- Do not fabricate hotspots, source links, captured data, or rankings.
- Do not claim platform ranking unless the source explicitly provides and verifies it.

### 无联网能力

Use Evergreen Mode.

Agent actions:

- Generate topics from evergreen user needs, seasonal patterns, recurring pain points, and reusable content assets.
- Mark clearly: `非实时热点，基于常青需求生成`.
- Do not describe evergreen ideas as current real-time trends.

### 用户提供热点

Prioritize user-provided hotspots.

Agent actions:

- Mark source as `用户提供`.
- If verified by the Agent, mark `用户提供，已核实`.
- If not verified, mark `用户提供，待核实`.
- Do not assume user-provided hotspots are true, current, or high-ranking.

## Step 5：标准化热点

Standardize every hotspot into the following fields:

- `keyword`
- `source`
- `source_type`
- `captured_at`
- `verification_status`
- `summary`
- `trend_type`
- `sentiment`
- `related_keywords`
- `suitable_niches`
- `risk_level`

Field guidance:

- `verification_status` must be one of `verified`, `partially_verified`, or `待核实`.
- `source_type` may include `platform_trend`, `search_engine`, `news`, `social_media`, `user_provided`, or `evergreen`.
- `risk_level` must be `low`, `medium`, or `high`.

## Step 6：热点分类

Classify each hotspot into one or more trend types:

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

Rules:

- High-conflict, medical, financial, legal, education, parenting, and safety-related hotspots should be treated as higher risk.
- Entertainment, social event, and controversy topics should be checked for account fit and brand safety before use.

## Step 7：赛道匹配

Read `NICHE_TAXONOMY.md` and the corresponding files under `niches/` if available.

Agent actions:

- Match each standardized hotspot to suitable niches.
- Compare hotspot fit with account positioning, target audience, content restrictions, and available materials.
- Reject or downgrade hotspots that do not fit the account persona.
- Mark unsuitable hotspots under `不建议追的热点`.

Do not force a hotspot into the account just because it is popular.

## Step 8：生成候选选题

Use this formula:

```text
热点 × 赛道 × 用户痛点 × 账号定位 × 内容形式 = 小红书选题
```

Generate 20-50 candidate topics.

Topic types should include:

- 热点型
- 搜索型
- 痛点型
- 竞品启发型
- 历史内容再加工型
- 商业化转化型

Rules:

- Candidate topics must be concrete and executable.
- Avoid generic advice such as “做一篇热点分析”.
- Each candidate should have a clear audience, pain point, angle, and format.
- Do not fabricate personal experience. If experience is needed, mark it as requiring creator input.

## Step 9：选题评分

Read `SCORING_RULES.md`.

Agent actions:

- Score every candidate topic.
- Use the scoring dimensions and formula from `SCORING_RULES.md`.
- Do not describe scores as official platform rankings.
- Output Top 5 topics and a backup pool.
- Explain briefly why each Top topic is selected.

Recommended selection logic:

- Top 5: highest total score after risk review and account fit filtering.
- Backup pool: useful topics with weaker timing, lower fit, higher execution cost, or higher risk.

## Step 10：内容策划

For each Top topic, generate:

- 标题
- 封面
- 内容结构
- 正文草稿
- 标签
- 评论区引导
- 差异化建议

Planning rules:

- Title options should fit Xiaohongshu style and avoid exaggerated claims.
- Cover concept should be actionable for a creator.
- Note structure should be easy to shoot or write.
- Draft copy should match account tone and content format.
- Tags should be relevant, not spammy.
- Commercial suggestions must fit the user’s monetization goal and risk boundary.

## Step 11：小红书语感优化

Read `XHS_STYLE_GUIDE.md`.

Agent actions:

- Remove AI-like phrasing, essay tone, and vague expressions.
- Strengthen scene specificity, small-angle entry points, save-worthy value, and interaction.
- Prefer concrete language over abstract claims.
- Keep a natural creator voice.
- Avoid exaggerated words when the topic is high risk.

Optimization targets:

- More specific opening
- More concrete pain point
- More usable steps or checklist
- More realistic creator perspective
- More natural comment prompt

## Step 12：风险审查

Read `RISK_RULES.md`.

High-risk niches require mandatory review.

Agent actions:

- Identify whether the account niche, hotspot, or topic triggers high-risk rules.
- Review titles, cover text, body copy, tags, and comment prompts.
- If risky expressions are found, provide safer rewrites.
- Mark risk level as `low`, `medium`, or `high`.
- Mark whether human review is required.

Restrictions:

- Do not provide direct medical diagnosis.
- Do not promise investment returns.
- Do not promise education score improvement.
- Do not create anxiety-based parenting claims.
- Do not claim absolute product efficacy.
- Do not attack brands or individuals.
- Do not fabricate personal experience.

## Step 13：输出报告

Output according to `OUTPUT_SCHEMA.md`.

The final output must include:

- Markdown report
- JSON-like structured block

Required marks:

- 账号画像置信度
- 热点来源
- 热点核实状态
- 选题评分
- 风险等级
- 是否需要人工审核

## Step 14：人工审核提示

Clearly state what the creator must supplement before publishing:

- 真实经历
- 真实图片/视频
- 产品真实体验
- 最终事实核查
- 最终合规判断

Final boundary:

- The Skill can generate a planning package.
- The Skill must not automatically publish content.
- Publishing decisions must remain with the creator.

