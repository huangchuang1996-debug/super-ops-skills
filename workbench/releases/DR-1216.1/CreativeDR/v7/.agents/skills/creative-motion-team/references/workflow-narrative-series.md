# 短剧、漫剧与系列内容

工作流ID：`narrative-series`

复用角色、场景与连续性状态，按集和场景推进；继承AI电影的镜头制作流程。

## 选择与真实能力

编剧/导演技能提供方法，图像与视频交给真实可用引擎；普通网页可采用即梦短剧工作室，免Key CLI未验证时不承诺自动化。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

系列设定、季/集大纲、人物弧线、分集剧本、妆造与道具状态表、分场镜头包、分集成片。

## 阶段、交接与返工

### 1. series · 总编剧

定义世界观、主线、人物目标、冲突和每集推进。

输入：创意/IP、事实/改编范围。

交付：bible/series.md、bible/characters.json、episodes/outline.csv。

进入下一阶段的检查：区分用户提供设定和新增创意；每集承接有明确变化。

不通过时：修人物动机或集结构，不靠剪辑补逻辑。

### 2. episode · 编剧+导演

按集拆场，形成对白、行动、情绪和场景需求。

输入：episodes/outline.csv。

交付：episodes/EP###/script.md、episodes/EP###/scene_list.csv。

进入下一阶段的检查：台词可表演，动作可视化，集末悬念与本集信息相容。

不通过时：改剧本后标记受影响分场。

### 3. continuity · 场记/美术

给服装、伤痕、道具归属、时间地点和人物位置建立状态ID。

输入：bible/characters.json、episodes/EP###/script.md。

交付：bible/continuity.json、assets/asset_registry.json。

进入下一阶段的检查：同角色不同妆造是明确状态，不用文字描述临时猜身份。

不通过时：只替换对应状态资产；禁止全剧无目的重做。

### 4. scene-package · 分镜导演

为每场产出镜头表、空间图、参考输入矩阵和接点；武戏/群戏先做白模排演。

输入：episodes/EP###/script.md、bible/continuity.json。

交付：episodes/EP###/shots.json、episodes/EP###/handoffs.csv。

进入下一阶段的检查：SH/CLIP ID稳定；起止站位、持物和运动方向能接续。

不通过时：拆复杂动作，修轴线和场面调度。

### 5. production · 电影工作流执行

对每场调用ai-film的资产、分镜、预演、适配、试镜、生成和后期阶段。

输入：episodes/EP###/shots.json。

交付：episodes/EP###/renders/、episodes/EP###/edit/。

进入下一阶段的检查：跨集共享bible版本；可复用素材不重复生成。

不通过时：按集/场/镜头定位修复，避免改一处全剧失效。

### 6. review · 剧作+连续性审片

同时审本集叙事和前后集连续性，输出母版/平台版。

输入：episodes/EP###/edit/、bible/continuity.json。

交付：exports/EP###.mp4、reviews/EP###.json。

进入下一阶段的检查：人物弧线、道具状态、声音和字幕通过实际审查。

不通过时：内容问题回剧本，镜头问题回镜头，交付问题只重导出。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
