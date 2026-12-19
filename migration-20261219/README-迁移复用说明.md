# GPT 全量能力迁移包 2026-12-19（GitHub 版）

来源仓：huangchuang1996-debug/super-ops-skills，路径 migration-20261219/。
这是 2026-12-19 快照，替代 migration-20261217（旧版保留可回滚）。

## 卷构成（tar.zst 分片，每片≤85MB）
- V01-core-identity-memory：AGENTS/SOUL/IDENTITY(名字GPT)/USER/MEMORY/TOOLS、memory全量、dreams对齐、技能配置、cron定义、GOAL.md状态、docs交接文档
- V02-all-custom-skills-connectors：custom-skills全部 + custom-connectors + 隔离区
- V03-brain-distilled：大脑蒸馏包 brain-distilled-20261218.zip 原件（32,973卡，hash已验）+ 其说明
- V04-workbenches：CreativeDR DR-1217 + DR-1216.1（回滚版）+ PRISM-1217 M01 + media-production-runtime入口AGENTS

不打包（用户决定）：项目素材、五店数据库、venv/Blender/模型权重（重建见 docs/05 与 docs/runtime-rebuild/）、密钥/登录态/聊天原文（官方导出）。

## 恢复
1. 核 SHA256SUMS.txt；每卷拼片后 zstd -dc | tar -tf 计数与 MANIFEST.json 一致再解压。
2. 先备份新账号核心文件，再按 V01→V04 解压到 home 根目录（卷内即原相对路径）；V03 里的 zip 解到 ~/workspace/your_files/brain-distilled-20261218/。
3. 读 docs/01 恢复指令全文并执行：复述身份规则请用户确认、技能索引重建冒烟、运行环境按 docs/05 重下载、账号逐个重连。
4. 定时任务不要自动全开：PRISM收单已关、每4小时研究停用、五店同步停掉，等用户确认。
