# AI电影与广告片

工作流ID：`ai-film`

从需求和创意到专业分镜、参考资产、白模、镜头生成、剪辑和成片。

## 选择与真实能力

优先现有原生图像能力；视频选择已连接插件，或有普通OAuth的官方服务；复杂空间用Blender/即梦导演台；本地控制模型仅在运行环境确实满足时使用。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

制作简报、剧本与导演阐述、角色/场景/风格设定、镜头表、独立分镜帧、白模工程与动态预演、逐镜头提示词和引用矩阵、生成镜头、剪辑工程、母版/平台版、审片与返工记录。

## 阶段、交接与返工

### 1. brief · 制片/总导演

定义目标、受众、叙事承诺、长度、画幅、版本、预算和实际执行环境。

输入：需求、用户资产。

交付：brief.json、capability_snapshot.json。

进入下一阶段的检查：已有授权继续执行；明确哪些产物要生成、哪些只是策划。

不通过时：缺少品牌身份等必要资产则补资产；不为非关键风格细节阻塞。

### 2. research · 参考研究员

检索影视、摄影、广告、平台案例；实际看参考并按构图/光线/节奏标用途。

输入：brief.json。

交付：research/reference_board.md、research/sources.json。

进入下一阶段的检查：只引用实际看到的内容；作者公开提示词与重构词分开。

不通过时：替换低相关参考，保留证据时间；不扩成无边界搜索。

### 3. script · 编剧+导演

确定一句话创意、段落节拍、画面能兑现的台词与声音，锁定叙事版本。

输入：brief.json、research/reference_board.md。

交付：bible/treatment.md、bible/script.md、bible/beats.csv。

进入下一阶段的检查：每一段有叙事目的，动作和对话能在给定时长表达。

不通过时：先修脚本和节奏，再返工画面；不让提示词补造剧情。

### 4. bible · 美术+连续性监督

建立角色、妆造、道具、场景、光线、色彩与跨镜头状态规则。

输入：bible/script.md。

交付：bible/characters.json、bible/scenes.json、bible/style.md、bible/continuity.json。

进入下一阶段的检查：同一ID指同一资产；角色设定变化有版本；状态随剧情推进。

不通过时：修错的设定或引用，标记依赖镜头失效；保留无关镜头。

### 5. shots · 导演+摄影指导

把节拍变成shot_id，确定景别、机位、轴线、视线、动作起止、镜头衔接和声音。

输入：bible/beats.csv、bible/continuity.json。

交付：shots/shot_list.csv、shots/shots.json。

进入下一阶段的检查：镜头有目的、动作预算可行；一镜到底与剪切方案明确。

不通过时：拆长动作、简化同时动作，补连接镜头或调整景别。

### 6. design-assets · 角色/场景设计

使用原生生图生成或整理角色/场景/产品参考；选定身份锚点并登记。

输入：bible/characters.json、bible/scenes.json、bible/style.md。

交付：assets/asset_registry.json、assets/characters/、assets/scenes/、assets/products/。

进入下一阶段的检查：实际查看、身份及比例一致；参考角色多视图不冒充精确3D几何。

不通过时：局部修资产；先替换源资产，再明确哪些镜头需更新。

### 7. storyboard · 分镜师

逐镜头先做低成本粗分镜，验证景别、叙事信息和接点；提供整组故事板供节奏阅读。复杂运镜先通过白模，再定稿摄影级关键帧。

输入：shots/shots.json、assets/asset_registry.json。

交付：storyboard/contact_sheet.png、storyboard/SH###/frame.png。

进入下一阶段的检查：故事板整页与独立镜头帧分开；不得把九宫格直接当单镜头首帧。

不通过时：改单镜头构图并更新接点，不整组重抽。

### 8. previs · 白模/预演师+摄影指导

对空间、多人站位或运镜重要的段落建3D灰模，做相机/角色运动与低成本animatic。

输入：shots/shots.json、storyboard/SH###/frame.png。

交付：previs/scene.blend、previs/camera_tracks.json、previs/animatic.mp4、previs/controls/。

进入下一阶段的检查：统一单位、坐标、时间基准；真的移动相机或明确为静帧预演；深度等控制只输出给能消费它的适配器。

不通过时：先修站位、相机与动作，再生成昂贵镜头。简单静态镜头可说明原因后跳过3D白模。

### 9. prompt-package · 提示词导演/模型适配+美术

依据已验收预演与身份锚点定稿单镜摄影关键帧，再将镜头契约编译为所选工具支持的首尾帧/多参考/控制视频/纯首帧请求。

输入：shots/shots.json、assets/asset_registry.json、previs/animatic.mp4。

交付：storyboard/SH###/approved_keyframe.png、prompts/SH###.md、prompts/reference_matrix.csv、runs/generation_plan.json。

进入下一阶段的检查：内容提示词与真实接口参数分开；不虚构seed、负向词、尾帧、depth支持；画面初态与首帧一致。

不通过时：改适配器或明确控制降级；不得偷偷丢掉关键控制资产。

### 10. pilot · 导演+生成执行

选择最能暴露身份、运动和空间风险的一个短镜头试跑，验证后再批量。

输入：runs/generation_plan.json。

交付：runs/pilot.json、renders/pilot/、reviews/pilot.md。

进入下一阶段的检查：按实际结果核身份、运动、技术参数；报价/计费遵循宿主工具；不反复要求已授权内容确认。

不通过时：定位失败属于设定、控制、提示、模型还是后期；只改对应层。

### 11. generate · 镜头执行

按shot_id与run_id生成独立镜头，保存任务绑定、输入版本和成功资产；独立镜头可有界并发。

输入：reviews/pilot.md、runs/generation_plan.json。

交付：renders/SH###/take_##.mp4、runs/job_ledger.json。

进入下一阶段的检查：每镜头预算和重试上限明确；超时查原任务，不重复扣费提交。

不通过时：只重做失败镜头/片段；成功镜头先保留。

### 12. edit · 剪辑师+声音

组接镜头，完成旁白/对白、音乐、音效、字幕、调色和平台节奏。

输入：renders/、bible/script.md。

交付：edit/project/、edit/timeline.json、edit/captions.srt、edit/mix.wav、exports/review.mp4。

进入下一阶段的检查：声音与画面有意图；台词字幕逐字检查；时间线使用实际媒体时长。

不通过时：按时间码改剪辑/字幕/声音；无需生成模型时不重生镜头。

### 13. qc · 独立审片+技术验收

看实际成片并检查连续性、表演、物理/几何、闪烁、黑帧、音画同步、字幕、画幅与导出。

输入：exports/review.mp4、brief.json。

交付：reviews/qc.json、reviews/change_log.md。

进入下一阶段的检查：视觉审查与ffprobe检查分开记录，不能以命令成功代替看成片。

不通过时：给出时间码、缺陷类别、最小改动和保留项；回到对应阶段。

### 14. deliver · 制片/归档

导出母版和所需平台版，交付可编辑工程、资产映射、来源与实际未满足项。

输入：reviews/qc.json、edit/project/。

交付：exports/master.mp4、exports/platform/、delivery_manifest.json。

进入下一阶段的检查：真实文件可打开，版本和尺寸有记录；发布仅在具体授权下执行。

不通过时：只重导出有问题版本；保留已验收母版。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
