# 来源与本地适配
- 上游 https://github.com/itsmesujan/universal-ai-filmmaker （MIT，commit f2be8d5，2026-12-14 核查安装子集：SKILL/scripts/schemas/references/templates/evals，未装 examples/model-adapters/docs）
- 增量：版本化 canon ID、SHOT_SPEC 结构化镜头记录、continuity_check 漂移检测、15 项 QC 量化评分、尝试预算。脚本纯标准库无 API。仓库较新，装后先跑 evals 再信任脚本；生成走 Muse 原生。
