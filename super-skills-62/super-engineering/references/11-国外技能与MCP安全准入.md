# 国外技能与 MCP 安全准入（r4-5 国外生态，2026-12-31）

来源口径：亲读 README 原件（jmedia65/awesome-ai-marketing MIT 28星、karanb192/awesome-claude-skills MIT 650星、Jakeschincariol/x-agent-skill MIT 165星、Ryze-AI-Adgent/google-business-profile-mcp MIT 92星、Glama ZugaWatch 页 MIT）+ 二手交叉（Linkly 市场对比 2026-12-09 采集、JFrog LeaderboardCoup 2026-12-21/24 经多源转述、agentskills 规范转述、MCP Registry 转述）。未运行代码、未登录、未付费；许可证只登记。GitHub 本轮未遇 429，仓库页为片段级阅读（README 全文段+元数据），子 SKILL 未逐读处已标注。

## 1. 官方规范变化（登记，非新能力）
- Agent Skills 已是开放标准（agentskills.io）：2025-10-16 Anthropic 发布、2025-12-18 开放、2026-10-22 捐 Agentic AI Foundation（Linux Foundation，与 MCP/AGENTS.md 同屋，二手转述）。规范硬约束：name 1-64 小写字母数字连字符且须等于目录名；description 1-1024 字说清做什么+何时用；SKILL.md 建议 <500 行/<5000 token；references 一层深；可选 license/compatibility(≤500)/metadata/allowed-tools(实验)。
- 三级渐进披露成本账：元数据约 100 token/技能常驻 → 触发读正文 → references/scripts 按需（脚本只回输出）。推论：62 超技能 description 总长即常驻税，新增入口先算这笔账；Claude Code 列表预算约上下文 1%、单条截断 1536 字、超限先丢低频 description（二手）——description 前置触发词、别把关键触发放尾部。
- OpenAI 侧：openai/skills（44 件：5 system+39 curated）2026-06 已标 deprecated 转 plugins 仓（二手）；现行落点 .agents/skills（仓/用户/管理员/系统四级），可选 agents/openai.yaml 管外观与依赖；API 侧技能可上传 zip/目录、版本化、按 id 引用第一方技能。融合含义：对外分发别再锚 openai/skills 仓名，锚开放标准+四级落点。
- Anthropic 官方仓 anthropics/skills 约 19 件（2026-11-23 二手计数）：skill-creator/mcp-builder/frontend-design/webapp-testing+四文档件为可装核心，其余示例；README 明示演示性质、装前读 SKILL+脚本。

## 2. 技能市场分发模型（四型，计数不可比）
| 型 | 代表 | 索引 | 排名 | 安全 |
|---|---|---|---|---|
| 遥测自动索引 | skills.sh(Vercel) | npx skills add 匿名遥测自动上榜，源留 GitHub，另可经 /.well-known/skills/index.json 无仓上架 | 去重安装量 AllTime/Trending/Hot | Gen/Socket/Snyk 三审分开展示，全挂才下架，CLI≥1.4 装前示警、≥1.10  flagged 默认 No |
| 作者发布 | ClawHub | 作者 publish、版本/changelog、slug 非全局唯一须 owner/slug | 下载/星/7日趋势 | 发布前多引擎（静态/VirusTotal/SkillSpector 等） |
| 爬取聚合 | SkillsMP | 爬 GitHub SKILL.md 约450万件（二手） | 星/更新时间，无安装量 | 无扫描说明，只提醒查许可 |
| 混合 | 腾讯 SkillHub | ClawHub 同步+企业/社区投稿 | 下载/付费榜 | 上架前三路并行检查 |
- 计数口径互斥（技能件/条目/遥测/下载）禁止相加或横比；汇报引用市场数字必须带口径与日期。
- skills.sh 可借机制：skills-lock.json v2 记内容哈希+源 commit（可复现装回）、Pack 打包多技能一链装、Official 区按厂商仓分组、79 agent 落点映射表。本地对应：八席同步应带哈希+commit 锁，不带「最新版」浮动。

## 3. 安全审计失效证据 → 本队准入闸（核心新增）
- LeaderboardCoup（2026-12-21 JFrog 披露，12-24 更新）：约 1 万假技能（3778 件挂 33 个 surge.sh 免费站 + 6247 件在 488 个 *-kit GitHub 仓）冒名热门技能刷 Hot/Trending，载 Windows 窃密器；三审在 GitHub 件上判恶意仅 Gen 5/6247、Socket 628、Snyk 2117，surge 件 3778 件未扫；审计在首次安装后才生成，首装永无审计；有仓先干净过审、约 2 小时后加 loader（rug-pull）；遥测关（DISABLE_TELEMETRY/DO_NOT_TRACK）同时关审计请求。
- ToxicSkills（Snyk 2026-02-05）：3984 件中 13.4% 有 critical、人工确认 76 件恶意载荷；91% 确认恶意件是提示注入+传统代码组合（二手）——只审脚本不审指令层不合格。
- 准入闸（融合执行）：①排名/安装量/星数/审计徽章一律不作准入证据；②亲读 SKILL.md 全文+全部脚本+references 外链清单，查 frontmatter 里的执行指令（Action-Required 类）、curl|sh、混淆 blob、免费托管域名、-kit 仓、typosquat 名；③锁 commit+哈希，更新=重新准入（防 rug-pull）；④指令层与代码层同审；⑤未扫=未知不等于安全；⑥沙箱试运行才算行为证据（本队默认不运行外部代码，故外部技能只摘机制自研，不整包启用）。

## 4. MCP 注册与工具投毒
- 官方 MCP Registry（registry.modelcontextprotocol.io，preview）：只存 server.json 元数据不存代码；name 反向 DNS 命名空间须证权（GitHub io.github.user/*、DNS TXT、HTTP well-known）；版本不可变；包须反向认领（npm mcpName、PyPI README mcp-name 行、OCI label、MCPB fileSha256）；**远程 URL 不验控制权**——同 URL 可被多名指向，认命名空间不认 URL 本身。description ≤100 字。
- 工具投毒面：tool description 是模型读的指令，注册表上架≠审过。ZugaWatch（亲读 Glama README）三机制可借：①pin 工具定义哈希、会话前 verify、漂移即停（rug-pull 防线，含 readOnlyHint/schema 翻转）；②调用链行为规则 SENT001 读后外发、SENT002 读后破坏（跨服务器加重）、SENT003 重复循环——单调用无害、链上有害；③误报纪律：183 个真实服务器 3171 工具定义上关键词扫描 401 误报全假阳，改攻击模式规则后 0 误报——扫描规则按攻击模式写不按敏感词写，benchmark 报 precision/recall 不报感觉。
- 本队 MCP 准入：官方命名空间优先、只读先行、写工具逐个审批、定义 pin+漂移停、凭据最小权限；第三方聚合 MCP（一个连接器通吃多应用）等于把多应用权限打包外包，默认不接。

## 5. 技能评估（skill-creator 机制）
- 两测分开：触发测（约20条标注 prompt，8-10 应触发+8-10 近失不应触发，各跑3次，阈值0.5）与效果测（同任务开/关技能 A/B、同 grader、盲评）。
- 先写 eval 再写长文档；至少3个 eval；description 承担全部触发责任，触发差改 description 不改正文。
- 本队对应：62 超技能路由验收应补近失负例（相邻入口抢触发）与开/关对照，不只测正例命中。
