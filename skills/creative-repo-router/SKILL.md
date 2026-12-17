---
name: creative-repo-router
description: 创作仓库自动路由总技能。用户发参考视频/链接/图片/文案需求或口头想法时，自动拆解并调用仓库资源（第一轮+深度检索第二轮66仓：提示词/模型图/姿势动作/视频创作/设计素材/文案运营）一条线跑通到最佳效果。
---

# Creative Repo Router 创作自动路由

资源总索引：用户私有仓库 super-ops-skills 的 REPOS-INDEX.md（本地克隆 ~/workspace/repo-git/repos/<分类>/<仓名>/，每仓 SOURCE.md 写来源/许可证/用途/调用方式）；本地技能库与之对应。

## 工作流原则（2026-12-17 用户纠偏）
- 工作流是一条线全跑通并达到最佳效果，不是限制：多版择优、自动优化，质检只作优化信号（发现问题自动改版再比），不设门槛卡交付、不加分数限制。
- 唯一停点：真实决策（脸像不像用户裁决、花钱/登录/发布需用户批准、双输入缺口如实说）。其余自动推进。
- 样本先行、用户确认方向后批量；用户说继续生产就不逐批问。

## 输入路由表（第二轮 66 仓已接入）
| 输入 | 先拆解 | 调用顺序（点名仓库） |
|---|---|---|
| 参考视频/链接（复刻/舞蹈/口播） | 逐帧/分镜：动作姿势、运镜、节奏卡点、文案结构、配色字体、BGM | DWPose/rtmlib 提动作骨骼 → shisei/pose-studio-lite/ai-photo-poses/pose-gallery 核姿势 → ai-filmmaking-camera-control 137运镜库定运镜 → awesome-seedance/awesome-image-video-prompts/shuixian-prompts 取视频提示词 → LivePortrait/MuseTalk 做动作迁移/对口型（本地无 GPU 时只取方法、生成走已批准通道）→ pyJianYingDraft 剪映草稿组装 → VideoLingo 字幕配音 → video-qc 优化信号改版 |
| 短剧/漫剧/解说视频 | 题材、集数、人物、冲突钩子、时长 | Toonflow-app/drama-skills/awesome-short-drama-skills 定流水线与剧本结构 → character-sheet-generator/character-turnaround-sheets 定妆三视图 → shuixian-prompts/awesome-seedance 分镜提示词 → NarratoAI 解说剪辑或 MoneyPrinterTurbo 一键成片（素材自备）→ VideoLingo 字幕 → pyJianYingDraft 精修 |
| 参考图片/写真/换装 | 主体、姿势、服装、构图、光线、配色 | female-portrait-director 定写真导演词 → ai-photo-poses/shisei/pose-studio-lite 选姿势 → IDM-VTON/awesome-virtual-try-on/posewear 换装试穿方法 → comfyui-portrait-master 发型妆容词表 → awesome-gpt-image-2/shuixian-prompts/img-prompt 取图像提示词 → 生成多版择优 → 一致性/比例优化 |
| 人物设定/角色一致性 | 脸、发型、服装、体型锚点 | character-sheet-generator/character-turnaround-sheets 出设定图 → dataset-deviser 整理 LoRA 数据集方法 → threadtruth-studio 电商模特影棚参考 → character-anchor/consistency/continuity 链锁定 |
| 文案需求（抖音口播/小红书/标题） | 人群、钩子、结构、平台调性 | yao-open-prompts/taishang-laojun 取抖音小红书脚本模板 → ah-xhs-cover-title 爆款标题公式出多版标题 → xhs-visual-director 定图文视觉 → marketingskills 校营销结构 → chinese-copywriting-guidelines 排版规范 → 多版择优、去 AI 味 |
| 口头想法 | 目标、受众、形式、时长 | 先经 layman-to-worldclass 解析选链，再按形式落入上表对应行；缺关键信息只问一句 |
| 设计页面/海报 | 版式、配色、字体、图标 | design-taste+awesome-design-md 样本 → coolhue 配色 → 霞鹜文楷（文艺标题）/思源黑体（正文）/得意黑（潮流标题）选字体（均 OFL 可商用）→ tabler-icons/heroicons/simple-icons/lucide/iconoir 图标 → undraw/react-open-doodles/patternbolt 插画纹理 → vue-fabric-editor 海报编辑方法 → impeccable/hallmark 复查 AI 味 |
| 运营/增长 | 平台、目标、周期 | marketingskills 定策略框架 → awesome-social-media-skills/awesome-ai-media-cn 取平台玩法 → self-media-content-workflow/xiaohongshu-ai-workbench 排内容流水线 → 文案行出稿 |

## 第二轮 66 仓分类清单（调用入口 repos/<分类>/<仓名>/）
- prompts(12)：shuixian-prompts（5000+中文 MJ/SD/Flux/即梦/可灵，首选）、awesome-gpt-image-2、awesome-seedance、awesome-image-video-prompts、yao-open-prompts（抖音/小红书脚本）、awesome-short-drama-skills、lanshu-awesome-ai-video-kit、img-prompt、awesome-prompts、awesome-chatgpt-prompts-zh-CN、ComfyUI-Yolain-Workflows、leaked-system-prompts（仅参考结构）
- models-portraits(10)：IDM-VTON、awesome-virtual-try-on、posewear、female-portrait-director、comfyui-portrait-master、ai-photo-poses、character-sheet-generator、character-turnaround-sheets、dataset-deviser、threadtruth-studio
- poses-actions(10)：shisei（288姿势×5角度）、pose-studio-lite（中文线稿）、DWPose、rtmlib、MotionGPT、momask-codes、amass、hagrid（手势）、multiface（表情）、PhantomDanceDataset（舞蹈）
- video-creation(12)：Toonflow-app、drama-skills、ai-filmmaking-camera-control-seedance-2-5（137运镜）、NarratoAI、MoneyPrinterTurbo、VideoLingo、LivePortrait、MuseTalk、facefusion（受限标注）、ComfyUI-VideoHelperSuite、remotion-cuongit-template、pyJianYingDraft
- design-assets(12)：LxgwWenKai 霞鹜文楷、Noto-Sans-SC 思源黑体、smiley-sans 得意黑、tabler-icons、heroicons、simple-icons、coolhue、vue-fabric-editor、mamba-ui、patternbolt、react-open-doodles、undraw-svg-collection（+第一轮 lucide/iconoir）
- copywriting(10)：marketingskills、xhs-visual-director-skill、ah-xhs-cover-title 爆款标题、taishang-laojun、chinese-copywriting-guidelines、self-media-content-workflow、xiaohongshu-ai-workbench、xiaohongshu-skills、awesome-ai-media-cn、awesome-social-media-skills

## 硬规则
- 复刻先保留原片可用部分；指定真人用已有脸图+全身图绑定，先核同框与双输入，缺口如实停，不默认白模/提示词模拟。
- 姿势/图库只借结构，成品用自有角色重做；图库图片个人学习存档，商业成品不用原图；许可证受限仓（SOURCE.md 标注）只取方法不直接商用其素材。
- 提示词模板必须改主体/场景/品牌，不整段照抄他人作品文案；真实价格/电话/菜名只认用户给的。
- 本地无 GPU：IDM-VTON/LivePortrait/MuseTalk/DWPose 等重型模型只取方法与参数，实际生成走用户已批准的通道（即梦/LibTV 登录后或内置生成），不假装本地跑通。
- 不登录账号、不花钱、不对外发布，除非用户当次明确批准。

## 衔接技能
layman-to-worldclass（口语入口选链）、kavi-all-workbench（全技能链）、ai-pose-gallery-reference、video-qc-selfbuild、design-taste/impeccable、hallmark、motion/react-three-fiber、character-anchor/consistency/continuity、字幕/剪辑链。

## 实测记录
- 2026-12-17 路由演练：参考双人舞复刻 → pose-gallery 检索 → 白模预演 → 定妆绑定 → 分段生成 → 接缝优化。纸面可执行，真实生成待用户素材。
- 2026-12-17 第二轮接入验证（口语样本）：「做个短剧」→ Toonflow-app+awesome-short-drama-skills+character-sheet-generator+shuixian-prompts+NarratoAI；「换装试穿」→ IDM-VTON+awesome-virtual-try-on+posewear+ai-photo-poses；「抖音口播文案」→ yao-open-prompts+taishang-laojun+ah-xhs-cover-title+marketingskills。三样本均命中第二轮新仓库。
