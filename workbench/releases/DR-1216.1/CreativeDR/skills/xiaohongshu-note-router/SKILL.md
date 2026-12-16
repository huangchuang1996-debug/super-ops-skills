---
name: xiaohongshu-note-router
description: "小红书图文笔记智能路由。按用户当前交付自动选择站内取证、对标拆解、商业选题、正文、标题、视觉、评论、转化、复盘或发布能力。"
---

# 小红书笔记智能路由

按用户本轮想要的结果判断阶段。创作前先区分已定题、现有原帖、已有稿和可用实物等材料。用户的最新修订、明确的平台、浏览器、阶段与已确认事实优先。

执行 `python3 <Codex主目录>/skills/media-ops-router/scripts/route.py xhs-plan --intent <阶段>`，用 `--have topic`、`--have samples`、`--have materials`、`--have draft` 表示已有条件，需要更新站内样本时传 `--refresh`，仅使用已有材料时传 `--local-only`。只有主题已经明确确认才传 `--have topic`。命令只返回按顺序可读的技能路径；据此读取并实际应用技能。查看 `xhs-plan --help` 获取阶段选项。旧命令继续服务其他平台和短视频。

- 只查近期原帖/热评走 `research`；已有多篇做拆解走 `compare`；出候选题走 `topics`；写一篇完整笔记走 `note`。选题重热度时按小红书实际可见数据筛选，已有可用样本按用户指示复用。相近样本不足也交付有效观察。
- 只写或改正文走 `body`、`rewrite`；明确去 AI 味走 `humanize`；只改标题走 `titles`。明确沿用原稿选题、只补齐正文与标题走 `complete-draft --have draft`，不重采样。主题未定、要求重选或更新样本仍走 `note` 或 `topics`。只写顾客视角正文走 `customer-body`，完整顾客视角种草用 `customer-note`；商业品牌默认走 `note`。只做封面走 `cover`，明确知识卡图组走 `cards`。图片按当前用户指定工具或原生路径制作。
- 评论回复稿用 `comment-draft`，市场内容的转化承接用 `conversion`，复盘用 `metrics`，内容诊断用 `diagnose`，发布前检查用 `review`，生成本地待发稿用 `publish-pack`。用户明确授权发布或实际发评论时走 `publish` 或 `interact`，查看已发布结果用 `readback`，由现有平台技能核对对象和权限。成稿、动作回执和经营效果分别确认。
- 浏览器使用 Codex 原生；用户指定 Safari 时接同一入口。发布时只给用户所要求的交付和实际状态。用户询问调用过程时，可提供实跑命令、已读技能路径和阶段，按实际证据说明。
