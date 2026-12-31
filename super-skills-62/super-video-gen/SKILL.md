---
name: super-video-gen
description: 写图生视频/文生视频提示词、镜头设计、菜品动态镜头、多模型适配、长片连续性、纯代码视频（GSAP/Remotion/Lottie/Manim/Three.js/Blender动效与代码动画）时使用；只产提示词与镜头方案，付费模型调用另批，不剪实拍素材（去super-video-assemble）、不写拍摄脚本分镜本身（去super-script）、拟真UGC生成另守super-ugc披露红线。
---
# 视频生成 纯代码视频 GSAP Remotion 数字滚动 菜单动效 图生视频提示词 菜品动起来 拆竞品爆款 这条视频怎么做的 是不是AI做的 解说动画 团单解说 线条动画 墨线小人 竖屏故事短片 风格配方 HyperFrames 30种运镜 横移跟拍 前景揭示 螺旋运镜 Explainer133模板 readcheck文字重叠QA 热舞五锚点构图锁 真人感十配方 单次30秒明说时长 Wan2.2本地生视频 Motion动效库 FramerMotion迁移 运镜逐条执行表 Explainer133逐个选模板 edge-tts禁商用 热舞翻车阈值 Wan22五档权重

## 子模块路由表
| 子模块 | 何时进入 | 产出 |
|---|---|---|
| 菜品动态镜头 | 夹面/浇汁/勺起等菜品动起来 | 提示词公式+可动/易变形清单+抽帧验收 |
| Seedance导演 | 15/30秒创意提案与可复现提示词 | 模式化提示词（TVC/精炼/丰富） |
| 镜头设计 | 首尾帧/多模态/延展/编辑 | 逐镜提示词+素材声明 |
| 多模型适配 | 同一分镜换Veo/Kling/Runway/Seedance | 各模型公式适配稿（默认内置路线） |
| 去AI感 | 生成视频太假 | 真实摄影块+后期三件套+抽帧查痕 |
| 长片连续性 | 多段拼接/同角色多镜头/超10秒 | 场记台账+接缝质检+漂移审计 |
| 步骤转视频 | 菜谱步骤拆段生成 | 按模型时长上限分段提示词+连续性圣经 |

## 核心步骤
1. 先从真实照片出发：菜品/门店主体用实拍参考锁身份，无参考图先说明生成只是示意不冒充实拍。
2. 按模型选公式：默认走已有内置路线，第三方模型只在机主明确选择并批费用后产适配稿；先查模型当前时长/分辨率上限不凭记忆。
3. 镜头写清主体、运动、场景、光线、时长与负面约束；菜品只选易动不易变形的动作（液体、蒸汽、夹起），形态复杂菜品降级为微动。
4. 真实感三档先选档再写提示词，生成端加真实摄影块，后期微晃/颗粒/环境声按需，抽帧逐0.5秒查变形与AI痕迹，不过就重生成或降级实拍。
5. 长片建场记台账锁人物服装道具场景状态，接缝查末帧首帧一致性，漂移审计对照 canon 拼图评分。
6. 交付提示词包+参考图清单+验收帧；实际调用付费模型、发布成片分别报批确认。

## 积木来源
- 现有技能（核心模块，亲读）：seedance-video-director（模式化创意与提示词）、seedance-shot-design（逐镜设计与素材声明）、food-shot-director（菜品动态公式与变形清单）、video-prompt-model-adapter（多模型公式，默认内置）、video-de-ai-realism（真实感三档+后期三件套）、ai-long-video-continuity（场记台账/接缝质检/漂移审计）。
- 现有技能（核心候选，亲读）：cookcut（参考图+步骤源拆段，连续性圣经）。
- GitHub只摘增量：seedance-2.0-superprompt 的LINT/FIX提示词自检规则、yy-fox 的Kling多镜语法核对、storyboard-scavenger 场景建立帧（均为片段级参考，与本地seedance族大面积重复不整仓引入，parts/03）。
- 自建：六店菜品真实锁、付费模型报批闸。
- 亲读证据口径：上列现有技能均已亲读 ~/workspace/custom-skills/<dir>/SKILL.md（frontmatter+正文关键段）后重写拼装，禁止整段复制原文；GitHub项目只摘机制不运行其代码、不安装、不接账号，推广/引流链接一律剔除。
- 许可证只登记不淘汰（个人用途口径）：禁商用件恢复使用并在对应条目标注，如 lieflat-less-ai-tone、太上老君（CC BY-NC 4.0）、xxd-brand-system（GPL登记）、MMAudio权重（CC-BY-NC 4.0）。
- 八戒30种AI视频运镜（无仓库、三图信息图，2026-12-31亲读任务转述清单；无许可证只登记）：只摘通用运镜术语与三档分级、按本队写法重写进 references/01 §3.1，不复制信息图版式与文案、不摘其商用表达；实拍运镜执行仍归 super-shooting。
- doorlessai/explainer-video（MIT，2026-12-31亲读README复核，commit 204b6be、8,100星，与 references/21 §2已融合件为同一仓库同一版本）：133模板/物理世界导演法/双画幅readcheck此前已补透，本轮只补 edge-tts+FFmpeg本地混音链命名与H1触发词；不装本体、不运行代码，赞助段剔除。

## 验收标准
- [ ] 主体身份与参考图一致，抽帧无明显变形/AI痕。
- [ ] 提示词含模型/时长/负面约束，可复现。
- [ ] AI生成已标注，付费调用已另行报批。
- [ ] 事实核对：菜品/价格/活动/地址逐项对回事实表，无编造、无过期口径。
- [ ] 状态分开汇报：已制作≠已审核≠已认可≠已上线≠有效果，交付时逐项标明。

## 禁区与报批闸
- 发布须机主确认：本技能只产出稿件/素材/成片文件，制作、审核、认可、上线、效果分开说，未经确认不发布、不投放、不改价。
- 付费生成模型另批：第三方生图/生视频/TTS/数据API、托管服务、新增订阅一律先报批，默认走已有通道与本地工具。
- 不编造菜品、价格、套餐内容、销量、榜位、顾客评价；事实只出自门店事实表/机主提供材料，缺失标「待核」不用占位数字冒充。
- 拟真UGC/AI生成内容按平台规则打AI标识，不伪造顾客证言、不冒充真实探店体验、不冒充真人身份。
- 借机制不抄原文：竞品/爆款只拆结构与机制，实体词换本店真实菜品场景；相似度过高判洗稿重写。
- 凭据、密码、验证码、密钥永不写入稿件、文件名与交付说明。
- 不生成冒充真实顾客/达人探店的拟真视频；确需拟真UGC走super-ugc并打AI标识。

## references 深度库（2026-12-30 分片3融合：133旧技能亲读）
| 文件 | 何时读 |
|---|---|
| references/01-镜头语言库.md | 选景别/机位/运镜（含30种三档对照）/动作节拍/光线构图，镜头 lint |
| references/02-提示词结构与模板库.md | 六段式、图生/文生/编号分镜结构、场景模板、LINT/FIX、案例库用法 |
| references/03-角色与产品一致性.md | Brief展开、单张身份资产、canon、参考图分工、漂移防控 |
| references/04-长片连续性与接缝质检.md | 分段规划、场记台账、接续类型、接缝/漂移审计、失败恢复 |
| references/05-模型参数与适配表.md | 多模型公式换轨与参数登记（付费只登记不接入，交付前复核当期上限） |
| references/06-菜品与门店动态镜头.md | 菜品公式、可动/易变形、ASMR、步骤转视频、去AI感、六店配方 |
| references/07-代码动画与解说视频.md | Remotion/GSAP/Three 代码动画、解说/演示/风格短片配方（脚本未审不推荐运行） |
| references/08-拆片反推与成片QC检查表.md | 拆片反推方法、成片QC程序、交付规格、发布前检查 |

融合账本：~/workspace/super-skills/build/fusion-parts/03-content-videogen.tsv（133行：核心融合11/合并融合67/参考登记50/淘汰只登记5）。淘汰件：cinematic-video-skill、repo2video（与保留件重复）、cn-video-comment-reply、content-digestion、video-transcribe（非本域，建议转对应超技能）。脚本一律未审登记不推荐运行；推广/凭据已剔；禁商用只登记（本批未检出明确NC标注）。

## 内容二轮合并落盘 references（分片04/05/06，2026-12-30）
- `references/09-延时航拍访谈感生成与MV动画.md`：延时航拍感生成提示词/MV舞蹈/动画MG（分片04）。
- `references/10-AI探店流水线.md`：AI探店专用流水线（四类照片素材库/修图对照/30秒分镜模板/一致性QC/合规闸：AI标识、菜品对照、虚拟人物、限频防同质、费用与佣金报批；卡尔法提炼，2026-12-31）。

## 缺口融合轮3 references（2026-12-31）
- `references/11-数字人接段声音锁定与beat拆解.md`：数字人接段/声音锁定/beat表（B亲读）。
- `references/12-数字人专属分身实拍混剪与自切片授权.md`：数字人探店补强：专属分身+实拍混剪、自切片授权（R4-6）（R4-6登记表清仓+内容深挖融合）。

## 挖穿融合round5 references（2026-12-31，分片4）
- `references/13-round5-AI短剧漫剧模型2026与首尾帧.md`：AI漫剧/短剧管线与备案闸、2026模型现状登记（Seedance2.0/2.5/可灵4.0-4.5/Veo3.1/Runway Gen-4.5/Wan/H3/Sora停用）、三控一致性与首尾帧接段、AI标识国标口径。付费只登记不询价。
- `references/14-round5-虚拟人互动空间与AI音乐MV.md`：数字人三形态与直播合规、VTuber/虚拟偶像、互动视频/影游、空间/沉浸视频、AI音乐MV管线。

## 纯代码视频10件第二轮深度融合 references（2026-12-31，融合透）
- `references/15-纯代码视频工具链10件.md`：10件选型总表与第一轮落点（总览，先读它定工具）。
- `references/16-gsap深度库.md`：GSAP插件全清单/ScrollTrigger/Flip/SplitText/seek逐帧出视频/六店动效配方。
- `references/17-motion-design动效规矩深度库.md`：动效人格/时长缓动/编排预算/情绪映射/六店人格卡，定规矩先读它再选引擎。
- `references/18-lottie深度库.md`：Lottie/dotLottie导出链/segments多状态/入视频桥/轻动效配方。
- `references/19-remotion深度库.md`：Remotion API/参数化批量/渲染与Lambda/许可证报批闸（六店商用前先判定）。
- `references/20-remotion-skills官方14技能深度库.md`：官方14技能逐个用法与串联流水线。
- 分流：Blender/Manim/Three.js去 super-3d 07/08/09；WhisperX去 super-video-subtitle 05；FFmpeg滤镜编码去 super-video-assemble。
- `references/99-20261231上游缺口核查.md`：HyperFrames创作契约/CLI工作环/版本钉版与Remotion 4.0.551-552增量（2026-12-31上游核查）。
- `references/21-新五件拆片动画风格短片.md`：新五件深挖融合（2026-12-31 B1）：Rea逐镜制作方式取证与VIDEO.md拆片包、Explainer 133模板物理世界导演法与双画幅readcheck、C++ 630风格配方与对照迁移、Line Art墨线步态昼夜场景、Shorts竖屏故事公式绿幕字幕与QA金牌环；拆竞品/团单解说/风格小样/治愈日常/竖屏故事先读它定件。

## 五帖深挖融合 references（2026-12-31）
- `references/22-C组denis-Muse热舞真人感与六段式增量.md`：热舞构图锁五锚点/真人感十配方/六段式v2增量（hot-dance-director、real-person-skill、video-prompt-skill 均 MIT 亲读README；muse-swap 无许可证只登记）。
- `references/23-Wan22本地生成与Motion动效选型.md`：Wan2.2本地生视频选型/Motion动效库与GSAP分工（Wan-Video/Wan2.2 Apache-2.0、motiondivision/motion MIT，2026-12-31亲读）。

## 融合透第二轮 references（2026-12-31亲读账本G1/G2/G4）
- `references/24-运镜30种逐条执行表.md`：30种逐条槽位/参数/六店适用/失败返工/判例。
- `references/25-Explainer133模板逐个分类登记.md`：133模板逐行分类（六店37/半个同事48/不用48），edge-tts按禁商用登记。
- `references/26-denis八件子文件亲读增量.md`：热舞翻车阈值/真人感母版/六段式判例。
- `references/27-kira新面孔生成与动效子文件增量.md`：Wan2.2五档Apache-2.0/Motion+价格钉死。
