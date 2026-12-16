# 创作专家团 V8 · 进化版

在 V7 生产引擎前后加三件事：平台原生的起点、信息流盲审、会进化的手册。解决 2026-12-08 封面被否决暴露的根因——参考里没有目标平台内容、动手前锁定美术、审稿只查"是否按计划做出来"。

- 团长入口与流程：`.agents/skills/creative-expert-team-v8/SKILL.md`
- 专家名册（12 位）：`references/expert-roster.md`
- 方法手册：封面 / 生图 / 文案 / 视频 / 审美与否决标准 / 进化协议 / 来源清单
- 初始手册：`playbooks/*.json`（7 个团队，种子全部来自用户真实纠正和 V7 审计）
- 工具：`scripts/feed_board.py`（信息流对比板、盲审）、`scripts/evolve.py`（进化账本）
- 模板：`assets/brief.template.json`、`assets/review.template.json`

## 用法

以下是完整探索流程。轻改沿用简报、已核来源和锁定项，只复核变更及相邻影响。已选 V8 的完整任务由 V8 策划、补证与审稿，V7 负责制作和实物验收。链接、日期、版本及样本范围随稿交接。每个主文件一位写入者，只有互不依赖且获授权的任务才能并行。 运行脚本与读取参考时路径基于技能目录。盲审使用目录外的 --key 私有文件，按 references/taste-standards.md 先锁定排名再揭盲。

1. 简报填写 `assets/brief.template.json`：信息流三问、真实素材、锁定项、单一测试变量。
2. 先复用已有样本，缺口补到合计 6–12 个真实原生参考（封面截图存 `research/refs/`）。
3. 3 个方向 → 制作 → 信息流盲审 → 定向修复（≤2 轮）→ humanizer-zh → yuwen 预审 → 交付。
4. 有确切信号时按项目与版本 `scripts/evolve.py record`；每 5 条事件或每周 `reflect` → `curate` → 回归复核。

详见 `references/evolution-protocol.md`。已验证结果见 2026-12-10 会话交付记录。
