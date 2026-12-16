# NOTICE — travel-vlog-pipeline

- 来源仓：`yufeiyufei888/vlogforge-ai-video-skill`（GitHub），技能名 `travel-vlog-pipeline`
- 许可：Apache License 2.0，LICENSE 原文随附。
- 本件内容：SKILL.md 为来源仓 `skills/travel-vlog-pipeline/SKILL.md` 原文照搬，未蒸馏、未改写。仓内 `references/`（8 篇参考文档）、`scripts/` 未随装，SKILL.md 内指向 references/ 的链接在单文件形态下不可达，使用时以 SKILL.md 正文为准。
- 方法层可用，无需云端 API、无需账号、无需付费、不自动发布、不抓取。覆盖旅行 / city-walk / 探店点评 / 美食 Vlog 的素材审查、叙事、节奏与镜头选择，核心是“到店—离店”故事线与证据化审查（逐段核查、不编造台词、用户审片后才进入下一步）。
- 脚本审查结论：脚本部分未装。仓内 `scripts/` 仅含 `bootstrap-workspace.ps1`（含 curl 联网下载 pin 源压缩包）与 `validate_release.py`（发布校验工具），均未随装、未作为技能一部分引入；SKILL.md 渲染分支引用的 `scripts/run_pipeline.ps1` 不在本仓 `scripts/` 内，属既有锁定工作流外部件，本件不含。剪映原生草稿分支依赖另一仓库的 `jianying-local` MCP/CLI（本地剪映操作），本件不含该 MCP，须另行评估安装；未安装时只用本件的方法审查与叙事规划部分。
- 与已装件分工：`vlog-autocut` 是通用自动粗剪（旅行/训练素材→剪映草稿）；本件专精探店/美食 Vlog 的叙事审查（用餐事件恢复、语音核查、审片门）与剪映原生草稿分支。`travel-vlog-format` 是照片→卡通路线 vlog 的格式法，与本件实拍素材剪辑不重复。
- 使用限制（硬）：
  - 参数须用户给真实数：时长、地点、菜品、价格、行程等一律以用户提供的真实素材与口述为准，不得编造台词、地点、菜品信息；听不清/无转写的段落标注“未核实”，不得臆造。
  - 外部数字禁用：不得引用未经核实的播放量、评分、排名等外部数字。
  - 不代登、不自动发布：成片导出与发布一律由用户本人执行；剪映草稿的保存/打开须经用户确认，不得擅自操作用户剪映工程。
  - 原素材只读：不修改、不删除用户原始素材；渲染/导出须经用户明确授权。
  - 运行环境注意：渲染分支为 Windows PowerShell 锁定工作流，在 Linux/Mac 下不直接可用；剪映原生草稿分支须本地剪映环境。
