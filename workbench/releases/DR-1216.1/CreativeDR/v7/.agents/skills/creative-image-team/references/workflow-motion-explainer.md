# 产品演示、动效与知识讲解

工作流ID：`motion-explainer`

脚本→版式/风格帧→时间预演→代码动画→配音字幕→多尺寸成片。

## 选择与真实能力

Remotion或HyperFrames择一主运行时，原生生成补资产，本地FFmpeg合成。

先读 [共享契约](production-contracts.md)。执行时读取相关工具/技能的当前说明。

## 最终交付

脚本、镜头/版式表、风格帧、animatic、工程、配音字幕、成片。

## 阶段、交接与返工

### 1. script · 内容编导

确定讲解逻辑、每段信息量和画面任务。

输入：需求、产品/知识材料。

交付：bible/script.md、shots/shots.json。

进入下一阶段的检查：事实有依据，画面不超过可阅读的信息密度。

不通过时：拆解复杂概念或压缩脚本。

### 2. style · 视觉/动效设计

制定字体、颜色、组件、运动节奏和转场语言。

输入：bible/script.md。

交付：design/styleframes/、design/motion_rules.json。

进入下一阶段的检查：参考有用途；不为特效牺牲信息表达。

不通过时：先修静态版式和层级。

### 3. animatic · 动效导演

按真实旁白或临时节奏拼接风格帧预演。

输入：design/styleframes/、bible/script.md。

交付：previs/animatic.mp4、edit/timeline.json。

进入下一阶段的检查：清楚标静帧或动态图；确认停留时间可读。

不通过时：改镜头时长与信息量。

### 4. animate · 代码动画执行

实现可寻址时间、组件与媒体，锁定一个运行时。

输入：edit/timeline.json、design/motion_rules.json。

交付：app/、renders/preview.mp4。

进入下一阶段的检查：不要把CSS实时循环误当可定位时间的确定性渲染。

不通过时：修单个场景/组件，复用已通过素材。

### 5. audio-captions · 声音/字幕

加入可用配音、音乐和字幕并校同步。

输入：renders/preview.mp4、bible/script.md。

交付：exports/review.mp4、edit/captions.srt。

进入下一阶段的检查：素材来源与可用性真实，音量不遮盖旁白。

不通过时：修音轨与字幕时间码。

### 6. qa · 审稿

检查事实、可读性、时间、动画和实际导出。

输入：exports/review.mp4、app/。

交付：exports/master.mp4、reviews/qc.json。

进入下一阶段的检查：看成片，核分辨率/时长；不同画幅重新排版后检查。

不通过时：只改失败场景或画幅。

## 执行与结束

按实际任务填入项目文件，使用 `scripts/workflow_project.py init` 建立目录和计划；有真实资产后使用 `check` 验证结构与当前阶段依赖。脚本不代替创作或视觉审查。任务授权充分时直接推进，不把此阶段表变成反复确认问卷。

交付真实产物、可编辑源（任务要求且工具支持时）、实际检查与未完成依赖。研究报告、提示词包、静帧预演、AI生成镜头、最终成片各自标清，不能相互冒充。
