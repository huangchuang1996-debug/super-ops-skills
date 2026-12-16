# NOTICE — review-triage-queue

- 来源：方法源自 reputemap-com/review-skills 的 `review-triage`（MIT，Copyright (c) 2026 ReputeMap），本件为自建改写版，非原文照搬。
- 许可：MIT License；LICENSE 原文随装。
- 随装文件：SKILL.md 单件；无脚本，未运行任何代码。
- 剔除面：上游的 ReputeMap MCP 数据调用（`list_locations` / `list_reviews` / `get_review_stats`）、ReputeMap 收件箱发布、campaign engine 全部未随装；本件重建为无 API 人工方法，数据源一律用户提供的导出/粘贴/截图。
- 改写点：单平台（Google）改为多平台分账（美团/大众点评/抖音/小红书/视频号），美团点评星级独立计算、跨平台已回复不互认；增加日扫/周扫/月汇总三档节奏与去重、抽样口径声明。
- 数字禁令：cap ~10 条为方法建议非标准；“最新 1–2★数小时内处理”等时效表述为方法要求，须按自家人力校准。
- 红线：不登录商家后台、不自动抓取、不自动发布；不编造评价内容；不刷评、不索评绑利益、不筛选邀评。详见 SKILL.md 硬规则与 reputation-ops-playbook。
- 分工：与已装 review-response / dianping-review-skill（逐条起草回复）分工，本件只定“先处理哪条”；与 reputation-ops-playbook（差评挽回 SOP）分工，本件是待办队列、该件是修复动作；与 review-manager（抽样分析）分工，本件是日常清扫、该件是抽样诊断；与 local-review-velocity（Google  stall 诊断）分工，本件覆盖五平台日常分诊。
- 安装：2026-12-11 交叉并行线 1nw GitHub 口碑二十轮。
