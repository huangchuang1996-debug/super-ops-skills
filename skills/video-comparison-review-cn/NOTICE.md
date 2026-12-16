# NOTICE — video-comparison-review-cn

- 来源：zhengzhentao86/doubao-video-comparison（多视频对比复盘 S6），MIT License，Copyright (c) 2026 郑镇涛 (Zheng Zhentao)，LICENSE 原文随附（GitHub API 实读）。
- 安装内容：自写中文蒸馏版（未逐字复制原文与代码）：SKILL.md + references/comparison-framework.md（标签体系与报告结构）。
- 已剔除的面：cmm_collect.py / cmm_decompose.py（蝉妈妈 API，需 CMM_API_KEY 与额度）与 compass_normalize.py 所依赖的抖店罗盘浏览器采集（需用户扫码登录抖店）；usage_counter.py（使用计数）与 report-template.html / chanmama-collection.md / doudian-compass-collection.md 均未随装。本件数据源一律为用户自备的文件/表格/链接与本地抽帧（ffmpeg，本地工具）。
- 安装方式：GitHub API + raw 拉取，未做克隆；2026-12-11 交叉并行线 1qk（GitHub 技能二十二轮——电商）。
- 使用注意：区间值（销售额/销量区间）禁止算术，只排序；样本好组 ≥5、差组 ≥5，不足时先提示补样本；结论必须有“好组 X% vs 差组 Y%”数字。
- 与已装件分工：analyze-qianchuan-videos 管单条视频成交模型拆解，本件管多视频好坏分组对比与模板沉淀。
- 外部数字禁用；门店数据只作参考。
