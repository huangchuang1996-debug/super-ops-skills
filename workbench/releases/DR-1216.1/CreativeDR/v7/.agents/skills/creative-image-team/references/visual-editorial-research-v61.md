# 小红书图文与商业视觉：定向源码深读

观察日期：**2026-12-08（Asia/Shanghai）**  
研究范围：5 个项目，针对“图片与笔记无关、依赖大色块模板、结构校验被误当成成品验收”的具体缺口。  
执行边界：本轮审读官方仓库文档、源文件和 GitHub API；**未安装、未实跑这些项目的生图或渲染后端**。本文描述可核对的方法与实现，不能替代真实成品测试。

## 一、结论

本次发现的可迁移方法，是让每页文案先明确命题，再规定图片需要表达的可见关系，最后对实际成图独立审阅。qiaomu 把提示词审查标记为尚未完成成图验证；xuanqing 则要求分开检查图片自身表达与整页解释。两者都可以补强图文交接，但其具体风格不应成为所有品牌的默认审美。[qiaomu 方法](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/references/design-system/agent-guide.md)；[xuanqing 审阅要求](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/qa-checklist.md)。

FJ 的具体实现呈现了一个反例：结构产物已完成、视觉审阅仍待完成时，输出里已写入通过状态。这是可研究的同类错误，**没有证据证明当前用户技能包采用过这个项目**。[生成器](https://github.com/FJ900817/xiaohongshu-skills/blob/main/scripts/render_visual.py)；[校验器](https://github.com/FJ900817/xiaohongshu-skills/blob/main/validators/visual_output_validator.py)。

## 二、项目快照与使用判断

以下星数、许可证与活跃状态是本日读取仓库 API 的快照，不能证明商业效果。小项目保留为方法研究和反例，并未包装成高星成熟方案。

| 项目 | Stars 快照 | 许可证 | 本轮建议角色 | 元数据依据 |
|---|---:|---|---|---|
| JimLiu/baoyu-skills | 28,278 | MIT | 内容拆解、逐页大纲、后端路由参考 | [API](https://api.github.com/repos/JimLiu/baoyu-skills) |
| joeseesun/qiaomu-codex-imagegen | 142 | MIT | 视觉机制、参考分工与成图验收参考 | [API](https://api.github.com/repos/joeseesun/qiaomu-codex-imagegen) |
| xuanqing-lab/xuanqing-visual-explainer-cards | 1 | AGPL-3.0 | 逐页语义、槽位绑定与双重审图参考 | [API](https://api.github.com/repos/xuanqing-lab/xuanqing-visual-explainer-cards) |
| threerocks/article2media | 652 | MIT | 确定性排版与技术检查参考 | [API](https://api.github.com/repos/threerocks/article2media) |
| FJ900817/xiaohongshu-skills | 2 | MIT | 交接和验收状态反例 | [API](https://api.github.com/repos/FJ900817/xiaohongshu-skills) |

### 1. baoyu：吸收结构，不能照搬默认审美

当前小红书主技能先分析内容、规划逐页大纲、保存提示词，再生成系列图；宿主原生 Codex imagegen 可用时优先使用。其参考链服务系列一致性，不能单独证明图文相关或美术合格。[主技能](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md)。

文章插图流程把每张图的所在位置、用途和可见内容分开记录，并排除泛泛装饰图；这一点能约束“看到茶室就随便配杯子”的选图方式。[插图流程](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/references/workflow.md)。

小红书基础提示词却仍带有手绘、非摄影、手绘文字等明确偏向，并残留指定某模型的结尾；换调色板不会取消这些渲染规则。该默认模板不应成为门店摄影、产品大片和全部品牌内容的统一上游。[组装模板](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/references/workflows/prompt-assembly.md)。

分析框架含未就地提供依据的互动比例断言和夸张钩子示例。它们不应变成平台事实、效果承诺或用户默认口吻；可迁移的是内容类型与视觉机会的分析方式。[分析框架](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/references/workflows/analysis-framework.md)。

封面技能的构图类型、文字量、情绪与参考用途分开配置，以及 image-gen 对身份参考的说明，可作为输入约束。免自配 Key 路径采用宿主生图或已有 Codex 登录；列出的其他 API 后端仍需要分别判断。[封面技能](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md)；[生图路由与身份约束](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-image-gen/SKILL.md)。

### 2. qiaomu：把审美要求转换成可见关系

该项目先按用途选择不同视觉机制，再将主题落成主体、动作、轮廓或空间关系；参考图分别承担身份、产品、风格和布局作用。错误应落实到具体关系后返工，单纯增加“高级、精致”等形容词没有可核对目标。[方法指南](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/references/design-system/agent-guide.md)。

实际代码会生成验收条件，但状态仍写为 `prompt_review_only`；生成验收条目不等于已经看图。这里应采用“计划审查”和“实际成图审查”分离的设计。[模板实现](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/scripts/lib/templates.mjs)。

中转实现启动 Codex app-server 并处理 imageGeneration 结果，使用现有 Codex 能力。当前宿主已经有原生 imagegen 时，可以只迁移方法，避免添加无必要中转；本轮没有验证用户设备上的 CLI 可用性。[Codex 调用实现](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/scripts/lib/codex.mjs)。

项目说明提及的 689 条原始参考提示词和预览图不随开源仓库分发。本轮未取得、打包、验证这批原始资料，也不能声称已获商用许可。[项目说明](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/SKILL.md)。

### 3. xuanqing：逐页语义和实际素材绑定

该项目要求生成之前先写 storyboard、逐页 message、视觉作用与 image_slot，并把每张生成图对应到独立提示词、文件和页面位置。原生 imagegen 生成后导入属于免自配 Key 路径，仍需本地渲染依赖。[主技能](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/SKILL.md)。

校验实现核对计划和 HTML 中的图片 ID、文件、槽位、来源记录、哈希与尺寸。这能减少错图、漏图和计划不一致，无法单独判定画面含义和美感。[校验实现](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/scripts/validate.mjs)。

其审图规则让图片单独接受解释检查，再恢复文字检查整页含义；同时要求查看完整 PNG 和手机缩略图。这是本轮最值得迁移的审核方法。[QA 清单](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/qa-checklist.md)。

该项目默认知识解释卡片与固定编辑风格，不能把蓝黄配色、线稿外观或固定封面照搬给所有商业品牌。它也明确允许在数据、清单或真实截图更有用时不生成装饰插图，避免用“每页必须配图”替代内容判断。[主技能](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/SKILL.md)；[视觉路由](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/visual-routing.md)。

### 4. article2media：排版与语义审核分工

卡片技能区分总结与全文保留，要求查看总览后检查单页，并修改输入后重新渲染；仅运行检查脚本不算完成视觉修订。它可以承担有明确内容输入后的排版工作。[卡片技能](https://github.com/threerocks/article2media/blob/main/skills/image-cards/SKILL.md)。

指南允许逐节选择图片、在内容不适合挤入时拆页，并要求数字与标题对应。可采用这些结构判断；其中平台上限、发布时间或增长经验应另行核验，不能作为本轮已验证事实。[卡片指南](https://github.com/threerocks/article2media/blob/main/skills/image-cards/references/xhs-guide.md)。

实际 QA 检查溢出、字体加载、图片丢失和图片过小等问题。它没有证明一张杯子图可以支持停车说明，必须保留额外的语义与美术审稿。[QA 实现](https://github.com/threerocks/article2media/blob/main/skills/article2media/engine/scripts/lib/qa.mjs)。

### 5. FJ：结构通过被误标为最终通过的反例

Visual 文档描述从批准正文到页面计划、SVG 与 Manifest，并要求最终视觉审阅。实际渲染器固定输出 8 页，P5 是通用几何占位图，不是模型生成的商业图片。[Visual 技能](https://github.com/FJ900817/xiaohongshu-skills/blob/main/skills/visual/SKILL.md)；[渲染器](https://github.com/FJ900817/xiaohongshu-skills/blob/main/scripts/render_visual.py)。

渲染器同时写入 QA 通过与视觉审阅 pending；校验器关注文件、哈希、尺寸、文本节点和状态，没有把 pending 审阅拦住。迁移时必须避免这种状态合并方式。[渲染器](https://github.com/FJ900817/xiaohongshu-skills/blob/main/scripts/render_visual.py)；[校验器](https://github.com/FJ900817/xiaohongshu-skills/blob/main/validators/visual_output_validator.py)。

**此处只是同类失败对照，没有证据证明旧技能包或用户截图由该项目生成。**

## 三、对当前工作流的迁移建议

以下是本轮提出的实现建议，**不是已经安装或验证完成的能力声明**。

1. 每页先记录唯一命题、读者问题、图片任务、预期可见关系、素材来源，以及哪句文案由哪处画面支撑。借鉴逐图用途说明与可见关系的方法，自行形成统一交接，不复制整套固定审美。[baoyu 插图流程](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/references/workflow.md)；[qiaomu 方法](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/references/design-system/agent-guide.md)。
2. 给参考素材分配角色：事实证明、产品或身份、构图、光线材质、字体排版。只取风格的参考不能被当成门店事实。需要实际地点信息时，由真实资料支撑。[qiaomu 参考分工](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/references/design-system/agent-guide.md)。
3. 分离技术、语义、事实与视觉审查状态；缺少实际审图时保留 pending。技术检查和图片内容检查承担不同工作。[xuanqing 校验代码](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/scripts/validate.mjs)；[FJ 状态反例](https://github.com/FJ900817/xiaohongshu-skills/blob/main/scripts/render_visual.py)。
4. 实际输出接受图片单看与图文合看检查。审核须指出具体对象与关系，不能仅对提示词打分。[xuanqing QA](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/qa-checklist.md)。
5. 返工先修改失败原因，再决定局部修改或重做；系列中合格页面不因另一页失败而全部重抽。以明确关系与文件记录支持复现，不能承诺一次生图必定达到商业效果。[qiaomu 主技能](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/SKILL.md)；[baoyu 主技能](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md)。

## 四、源文件与版本定位

下列 SHA 是 **Git blob SHA**，用于标识本轮实际读取的文件内容，并非仓库 commit SHA。更多逐源结论、是否采用、免 Key 路径与限制见同目录 `visual_editorial_sources.json`。

| 证据 ID | 所读文件 | Blob SHA |
|---|---|---|
| BY01 | [JimLiu/baoyu-skills/skills/baoyu-xhs-images/SKILL.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/SKILL.md) | `e51d4e9c49668be54d896d0e1cb37026e333231f` |
| BY02 | [JimLiu/baoyu-skills/skills/baoyu-xhs-images/references/workflows/prompt-assembly.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/references/workflows/prompt-assembly.md) | `1e275d5cac5e9dea7bde798dd9ea3e292feb020a` |
| BY03 | [JimLiu/baoyu-skills/skills/baoyu-xhs-images/references/workflows/analysis-framework.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-xhs-images/references/workflows/analysis-framework.md) | `cf81bf57e4b9c4b9a6b69be1fae748eec3f6eb7a` |
| BY04 | [JimLiu/baoyu-skills/skills/baoyu-article-illustrator/references/workflow.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-article-illustrator/references/workflow.md) | `aa75683c37130f50e4a6419142b093115925887e` |
| BY05 | [JimLiu/baoyu-skills/skills/baoyu-cover-image/SKILL.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-cover-image/SKILL.md) | `e8df53dd0fb32098bb89cee60755e266f043bd27` |
| BY06 | [JimLiu/baoyu-skills/skills/baoyu-image-gen/SKILL.md](https://github.com/JimLiu/baoyu-skills/blob/main/skills/baoyu-image-gen/SKILL.md) | `006987b19926d67c2b03bcbd00b99f95a889a897` |
| QM01 | [joeseesun/qiaomu-codex-imagegen/SKILL.md](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/SKILL.md) | `d8b89fdfcef64896bf31f0fcb59385124282c99d` |
| QM02 | [joeseesun/qiaomu-codex-imagegen/references/design-system/agent-guide.md](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/references/design-system/agent-guide.md) | `59fbd550175352141e9dfab87347fbdd33460106` |
| QM03 | [joeseesun/qiaomu-codex-imagegen/scripts/lib/templates.mjs](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/scripts/lib/templates.mjs) | `2d269b819d3c70ac85b225f77011cee6c9dc3039` |
| QM04 | [joeseesun/qiaomu-codex-imagegen/scripts/lib/codex.mjs](https://github.com/joeseesun/qiaomu-codex-imagegen/blob/main/scripts/lib/codex.mjs) | `c226e3bd794b7cdb8cfd5d4ff20365f58af74c96` |
| XQ01 | [xuanqing-lab/xuanqing-visual-explainer-cards/SKILL.md](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/SKILL.md) | `6ab3fcdbf78613dfc32efad5f827bc5c0b64b2f7` |
| XQ02 | [xuanqing-lab/xuanqing-visual-explainer-cards/references/qa-checklist.md](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/qa-checklist.md) | `48d2d656e1f9c02067f939e69f4cdefe4d96b782` |
| XQ03 | [xuanqing-lab/xuanqing-visual-explainer-cards/references/visual-routing.md](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/references/visual-routing.md) | `5687c49a33160be5903c757d92e27a96b229a1ee` |
| XQ04 | [xuanqing-lab/xuanqing-visual-explainer-cards/scripts/validate.mjs](https://github.com/xuanqing-lab/xuanqing-visual-explainer-cards/blob/main/scripts/validate.mjs) | `d3362d86784b4a1b35f2401e4af33df6f53d70c5` |
| A201 | [threerocks/article2media/skills/image-cards/SKILL.md](https://github.com/threerocks/article2media/blob/main/skills/image-cards/SKILL.md) | `37fbf4891e5f7502119014c879d468a7ab5297bf` |
| A202 | [threerocks/article2media/skills/image-cards/references/xhs-guide.md](https://github.com/threerocks/article2media/blob/main/skills/image-cards/references/xhs-guide.md) | `9459acf5e6b396b4685a448dbb3b5f7a5b293dae` |
| A203 | [threerocks/article2media/skills/article2media/engine/scripts/lib/qa.mjs](https://github.com/threerocks/article2media/blob/main/skills/article2media/engine/scripts/lib/qa.mjs) | `9fe07d0e04439f3efb972c0c7e6d1f86c49d7afb` |
| FJ01 | [FJ900817/xiaohongshu-skills/skills/visual/SKILL.md](https://github.com/FJ900817/xiaohongshu-skills/blob/main/skills/visual/SKILL.md) | `0e897dba1ca8ec45471fce06430c4b47c8ee472b` |
| FJ02 | [FJ900817/xiaohongshu-skills/scripts/render_visual.py](https://github.com/FJ900817/xiaohongshu-skills/blob/main/scripts/render_visual.py) | `8b16e659dbc7c6742054fbfdae0bebeb7bcce34f` |
| FJ03 | [FJ900817/xiaohongshu-skills/validators/visual_output_validator.py](https://github.com/FJ900817/xiaohongshu-skills/blob/main/validators/visual_output_validator.py) | `f36fe8efe903e051939bd3042e6c33f556587ddd` |

## 五、没有完成或不能证明的事项

- 没有安装这 5 个项目，没有实测其后端、生成速度、成品质量或在用户设备的兼容性。
- 没有获取完整社媒平台的点赞数据，也没有从星数推断商业创作效果。
- 没有从这些文件推断原技能包使用了某一外部项目。
- 没有取得或内置 689 条原始第三方参考图和提示词。
- 没有把某一个项目的固定风格升级为用户全局偏好。
- 本研究只能指导本轮修订；修订是否有效必须由新的实际产物和独立审稿验证。

