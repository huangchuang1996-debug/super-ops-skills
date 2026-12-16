---
name: creative-expert-team-v8
description: "V8 创作专家团。用于指定专家团或确需平台研究、创意策划、信息流审稿与项目复盘的完整内容项目。复用 V7 制作验收。单项改字、局部修图和普通润色只处理指定范围，不自动全案或外派。"
---

# 创作专家团 V8 · 进化版

## 为什么有 V8

V7 的生产流程完整，但出过被用户否决的小红书封面：生成的理想化家人、摆得整齐的菜、暖金侧光、宋体大标题，像酒店宣传广告，不像小红书。V7 自己的审计找到三个根因：参考里没有目标平台的真实内容；动手前就锁定了美术风格；审稿只查"是否按计划做出来"，不查"在信息流里会不会被点开"。

V8 不替换 V7，在它前后加三件事：**平台原生的起点、信息流盲审、会进化的手册**。

## 先确定工作范围

- 单项改动直达对应主笔。复用已核简报、原稿和锁定项，只核改动及相邻影响，不扩展到整批选题、取样、三方向或发布。更改了图或标题后，原版的盲审结论不能沿用。
- 完整策划由 V8 研究、定方向、审稿。交接同一项目的简报、来源链接、日期、样本范围、可见证据、锁定项、版本与缺口，V7 制作和实物验收。主笔独占每份主文件的写入，其他角色只交建议或独立资产。用同一主稿，不再建一份竞争版本。
- 角色可以兼任。仅在已获授权时并行独立工作，外部派发或共享资料按当次对象与权限核对。制作或参与选稿者的复查都标自检。

## 完整策划开工前

1. 读手册：`python3 scripts/evolve.py --root "<客户进化目录>" show --team <团队> --with-global`。"避免"条目按硬约束执行。
2. 在简报（`assets/brief.template.json`）里回答信息流三问：
   - 目标读者在哪个信息流、什么情境下刷到它？
   - 他会因为哪一个具体理由停下并点开？
   - 凭什么相信：真实对象、具体数字、可核实的事实？
3. 盘点真实素材和锁定项：实拍菜品/店面/人物、Logo、已确认文案、不能改的结构。缺素材时二选一：做文字、图解、工具型的诚实封面，或出拍摄任务卡。**不用生成图冒充真实。**

信息足够时直接推进，只问真正阻断的问题。

## 团队

每位专家的人设、擅长、不做、方法、工具链、输出和质量门见 [专家名册](references/expert-roster.md)。

| 专家 | 职责 | 主要工具 |
|---|---|---|
| 团长 | 拆解任务、分派、守住最终文件、整合交付 | 本技能、V7 编排 |
| 平台研究员 | 找真实原生参考，记录实际看到什么 | Codex 原生浏览器、xhs-creator-distill、wb-xhs-low-follower-pattern |
| 策略师 | 读者情境、点击理由、单一测试变量 | wb-xhs-topic-bank、Devin 选题简报 |
| 文案主笔 | 封面字、标题、开头、正文 | xhs-post、xiaohongshu-title、self-media-platform-copywriting |
| 去 AI 味编辑 | 清 AI 句式，防止"装人味" | humanizer-zh、humanizer-zh-longform、de-ai |
| 美术指导 | 3 个点击理由不同的方向；构图、层级、字体、光影、质感 | design-token、V7 图片团 |
| 封面专家 | 信息密度 × 视觉锚点；缩略图可读 | [封面手册](references/xhs-cover-playbook.md) |
| 图像制作 | 实拍优先；提示编译；只改该改的 | Codex 原生生图、media-image-studio、product-image-engine |
| 视频编导 | 停留理由、可拍脚本、镜头卡、剪辑节奏 | short-video-storytelling、huashu-douyin-script、video-shotcraft、剪映技能 |
| 合规与事实官 | 事实可核实、平台规则、AI 生成标识 | yuwen-publish-precheck、guoshen |
| 首席批评家 | 双轨审稿、信息流盲排、一票否决 | `scripts/feed_board.py`，由未参与制作且获授权的独立评审担任 |
| 进化策展人 | 记录裁决与表现，增量更新手册 | `scripts/evolve.py` |

简单任务一人兼多角，但审稿必须换视角：批评家看不到制作方的自评。

## 完整策划流程

1. **研究**：先按同项目、平台、日期、链接、可比性和取证范围复用有效资料。通常合计 6–12 个真实原生参考，只补缺口或明确要求更新的部分，要求近期、同赛道、相近账号规模，优先低粉高互动。分开记录"封面看过""正文读过"。酒店官网、图库、提示词库只算美术参考，不算平台证据。
2. **方向**：已有确认方向时直接沿用。需要从头探索时，先提出 3 个方向，每个方向的点击理由必须不同，例如真实菜品特写、价格清单数字、前后对比。换颜色、换字体不算新方向。
3. **文案三件套**：封面字、笔记标题、开头一起写，三者之间要有信息差。正文按 [文案手册](references/copy-playbook.md)。
4. **制作**：实拍优先；需要生成时按 [生图手册](references/image-prompting.md) 编译提示；视频按 [视频手册](references/video-playbook.md)。
5. **双轨审稿**（按 [审美与否决标准](references/taste-standards.md)）：
   - 制作审：事实、锁定项、错字、尺寸、合规。
   - 信息流审按[盲审流程](references/taste-standards.md)生成匿名板，使用 `--blind --out reviews/v1/board.png --key private/v1.json`。只给独立评审匿名板、需求和标准。先锁定排名再由协调人揭盲。疑似广告或 AI 的候选不通过。无法隔离身份、材料或顺序时明确标自检。
6. **定向修复**：只改失败的维度，保留通过的部分。同一方向最多修 2 轮，还不过就换方向。
7. **去 AI 味与合规**：按稿件类型选一个润色入口，保留事实和口吻。发布前文稿按平台用 yuwen-publish-precheck，成片用 guoshen。
8. **交付与进化**：有可核对的裁决、独立批评或真实表现时按项目执行 `evolve.py record`，不推定认可。用户的一句否决或采纳是最强信号。

## 一票否决

1. 非广告内容做成理想化商业广告感：表情和妆容整齐的生成人物、摆满整齐的菜、统一暖金光。
2. 生成的菜品、店面、顾客冒充真实。
3. 图和文不是同一个任务，配图只是泛泛相关。
4. 大色块、空模板、占位画面当成品。
5. 缩略图（约 240px 宽）下读不出主标题，或第一眼找不到锚点。
6. 改动原菜品、Logo、锁定文案或主结构。
7. 中文错字、乱码、伪文字。
8. 编造事实、体验、数据；改动品牌锁定句。

## 预算

- 封面：仅完整探索时 3 个方向各生成 1 次，已定方向不重做其他方案，选中的方向最多再定向修改 2 次。
- 内页：每张生成 1 次加定向修改 1 次。
- 视频：先做最难的一个镜头或片段，验证通过再批量。
- 用户另定预算时，以用户为准。

## 进化

细则见 [进化协议](references/evolution-protocol.md)。

- 按项目、版本、摘要和事件去重。有新证据时按 5 条或每周的节奏复盘，不自行启动自动化。个人长期偏好只按用户明确要求维护。
- 手册只做增量增删，每条带 helpful/harmful 计数，不整篇重写。
- 用户否决的作品进反例库，认可的进正例库；内部审稿通过不算正例。
- 改规则前跑回归集：历史上被否决的作品仍要判为不通过，被认可的作品不能被误杀。
- 客户内的经验留在客户目录；至少两个客户或项目验证过，才升进全局手册。

## 复用的生产引擎

- **小红书图文**：V7 `social-carousel` 流程与 `editorial_gate.py`；本机 xhs-post、xiaohongshu-title、baoyu-xhs-images、cy-carousel。
- **商业图片**：media-image-studio、product-image-engine、ecommerce-visual-copywriting、creative-delivery-proof；明确要求时才用 PS 或 Pixelmator。
- **文案**：copy-editing、customer-seeding-copy、self-media-platform-copywriting、humanizer-zh、humanizer-zh-longform、de-ai。
- **视频**：short-video-storytelling、huashu-douyin-script、video-shotcraft、media-video-studio、jianying-editor-skill 或 yichen-jianying-edit、V7 `footage-edit`、guoshen、video-delivery-qc。
- **品牌视觉**：design-token。

V7 总编排：`<HOME>/Documents/Codex/2026-12-07/du-qu/work/Creative_Expert_Teams_V7_Deep_Research/.agents/skills/creative-expert-team/SKILL.md`

## 与 Devin 的接口

- **输入**：Devin 写的 `content/topic_briefs/`，包含证据、基线、单一测试变量、门店事实单版本、归因标记。
- **回流**：Devin 的 `metrics/performance.csv` 转成 `evolve.py record --signal performance`，写明时间窗和样本数。
- **独立批评**：仅在当次明确获准且能隔离、未参与制作时才可请 Devin 独立盲审。它只出意见，不改成品文件。

## 边界

- 不申请、不填写第三方 API Key；不恢复 JEV/TypeSafe、MoneyPrinterTurbo。
- 普通作图先用原生生图出参考；明确要求 PS 或 Pixelmator 时才打开编辑器。
- 原菜品、Logo、已确认文案、主结构不擅自重绘；局部修改保护原前景。
- 客户资料隔离；发布、评论、私信按具体授权执行。
- 汇报时分开写：已生成、内部审过、用户认可、真实表现。

权威来源与取舍见 [来源清单](references/sources.md)。
