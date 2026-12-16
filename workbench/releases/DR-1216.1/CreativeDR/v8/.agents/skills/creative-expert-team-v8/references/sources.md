# 来源清单（2026-12-10 核对）

星数是当天的公开快照。"采用"指吸收方法、用自己的话写进本团手册，不等于安装了上游项目。

| 来源 | 规模 | 采用 | 没有采用 |
|---|---|---|---|
| 腾讯 WorkBuddy 专家与专家团文档（workbuddy.cn、腾讯云） | 官方文档 | 专家 = 人设 + 方法论 + 工具链；专家团 = 团长拆解、并行执行、整合交付；专家卡字段：人设、擅长与不做、工作流程、输出格式 | 它的云端专家市场和连接器 |
| OpenAI 图像提示指南与 Cookbook 提示指南 | 官方文档 | 结果和用途先行；场景 → 主体 → 细节 → 约束；准确文字加引号；修改只改一处并列出保留项；尺寸规则 | 只适用于 API 的参数 |
| blader/humanizer | 7.9 万星，MIT | 依据 Wikipedia "Signs of AI writing" 的句式清单和声音校准 | 英文专属规则 |
| op7418/Humanizer-zh | 2.5 万星，MIT | 31 个中文检查点（本机 humanizer-zh 已是 2026-09-23 修订版） | — |
| jiji262/humanizer-chinese | 54 星，MIT | 三问审计、防止改过头（"装人味是新的 AI 味"）、单个特征不定罪 | 模型指纹速查（证据弱） |
| coreyhaines31/marketingskills | 6.5 万星，MIT | copywriting：主张必须有依据，做不到就写明缺什么证据；避免典型 AI 句式（本机 copy-editing 已装） | 英文落地页结构 |
| dontbesilent2025/dbskill | 1.2 万星，许可为 Other | 标题、封面字、开头一起设计；文字洁癖 | 不安装、不转抄（许可不明确） |
| jackbauerxu/workbuddy-xhs-skills | 58 星 | 视觉路由、完成封面专家、账号档案、发布前预审的分工方式（本机已装其中 2 个） | — |
| ponyodong2026/ponyo-cover-anchor-system | 233 星 | 信息密度 × 视觉锚点；按内容类型选封面结构；封面字与标题的信息差 | 固定模板配色；把模板当点击保证 |
| Leonxlnx/taste-skill | 12.8 万星，MIT | 参考图驱动的艺术指导，加上对实际渲染结果的自检回路 | 网页专属规则 |
| pbakaus/impeccable | 12.4 万星（V7 已深读） | 把空泛审美转成具体的结构、字体、焦点问题 | — |
| YouMind awesome-gpt-image-2 / nano-banana-pro 提示词库 | 1.0 万 / 1.4 万星，CC BY 4.0 | 按任务检索带样图的提示，改写成具体简报 | 样图不当可商用素材 |
| ACE（ace-agent/ace，arXiv 2510.04618） | 论文与开源实现 | 生成、反思、策展三角色；增量条目带 helpful/harmful 计数；防止上下文坍缩 | 依赖第三方 API 的运行代码 |
| GEPA（gepa-ai/gepa） | 7768 星，MIT | 读完整轨迹做反思，用评测集挑出更好的变体 | 库本身（需要 API） |
| Anthropic skill-creator | 官方 | 用评测集检查技能、发现退步、迭代改进 | — |
| NousResearch Hermes Agent | 官方文档 | 用户纠正是最强的学习触发；任务后修补技能 | 自动后台写技能（这里由策展人显式执行） |
| V7 创作专家团（本机，2026-12-08） | 本机 | 封面决策合同、审稿记录、用户否决记录、生产流程 | 被否决封面的美术配方 |
