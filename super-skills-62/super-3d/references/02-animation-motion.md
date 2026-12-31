# 动画原理、运动调校与图解动画（super-3d references）

> 深度融合分片10（2026-12-30）：逐个亲读源技能全部SKILL.md后提炼原子，去重合并而成；不整段复制原文。推广/付费订阅/外部API/凭据段已剔除只登记；脚本未审未运行，使用前须单独审查。缺数不填零、口径先于结论。

## 统一方法（融合后）
1. 手感三支柱先于数字：时机/间距/缓动；三层运动（主/次级/细节）；预备与跟随、过冲回弹、弹簧vs时长、节拍同步；飘则减时长30%锐化曲线等诊断给参数理由。
2. 词汇反查：模糊描述→准确术语（pop in/rubber-banding等）再沟通参数。
3. 图解动画渐进披露：节点边逐个揭示、流动连接线、图表生长计数，SVG+GSAP或构建工具选型，独立HTML交付验证。
4. 等距2.5D：轴向先对、堆叠Z层、挤出块面着色、等距网格、爆炸图，Three正交相机备选。
5. 白板：SVG描边draw-on、标记手跟随笔尖、揭示序、艺术转可绘路径、旁白节奏。
6. Manim：数学/算法动画三构件、公式变形、3D移动相机，帧PNG先验（公式轴标签重叠LaTeX）再编码；本体未装登记。
7. 代码动画QA量化：文字≥2.6%min(W,H)、安全区4%、重叠>15%持续0.2s判错、主角时刻尺寸预算、多画幅一时间线非裁切。
8. 动画审计只读：侦察→并行审计→筛选优先级确认→自包含实施计划，不直接改源码。

## 能力原子索引（源技能→原子）

| 源技能 | 独有能力原子 | 合并说明 |
|---|---|---|
| `animation-principles` | 三支柱三层运动、缓动杠杆、时机重量、诊断常见失败 | 核心，脚本3未审 |
| `animation-vocabulary` | 动画术语反查词表：进出场/时序/变换/滚动/反馈/缓动/弹簧/性能 | 词表保留 |
| `improve-animations` | 动画代码审计与优先级实施计划（只读） | 与principles合并诊断 |
| `diagram-animation` | 图解渐进披露、流动连接、图表动画、独立HTML验证 | 脚本2未审 |
| `isometric-animation` | 等距投影/堆叠层/挤出块/网格/爆炸图运动 | 脚本3未审 |
| `whiteboard-animation` | 白板描边动画、标记手、揭示序、旁白节奏 | 脚本2未审 |
| `manim` | Manim数学动画、帧验证环、LaTeX与3D相机 | 与manim-skill合并，本体未装，脚本2未审 |
| `manim-skill` | Manim CE解释动画工作流与示例场景可靠性 | 与manim合并，脚本22未审 |
| `code-animations` | 代码逐帧动画合同、编辑元素、多画幅一时间线、程序音频、量化QA lint | 脚本29未审 |
| `viral-animation-prompting` | 让编码代理产病毒级代码动画的提示词：人格/参考堆叠/场景阻挡/迭代环 | 文字代码渲染，方向微调迭代 |
| `excalidraw-diagram` | Excalidraw三模式输出与动画序order、设计规则字号≥14 | 与documents excalidraw合并 |

## 使用纪律

- 先按本库方法做，再按需回源技能目录查细节；源目录不删不移。
- 未装依赖/未接入工具/未核模型名一律明说，不自装、不登录、不付费、不外发数据。
- 脚本仅登记未审：运行前审代码、确认输入输出与副作用，自动装依赖/联网/外发脚本禁止默认触发。

## Manim 本体机制补强（2026-12-31 深挖 ManimCommunity/manim 45,230星 MIT，版本0.22.1）

- 版本锁定：对齐 ManimCE 0.22.x、Python ≥3.11（旧 manim 技能登记 3.9+ 已过时作废）；与 3b1b 原版 manimgl 两条线，安装/教程不混用；上游大重构期 API 可能变动，锁版本不追新。本体未装，装前确认：pip manim 或 Docker 镜像，系统层需 FFmpeg/Cairo/Pango，LaTeX 可选（0.22 起可 manim[typst]），无 GPU 要求。
- 三构件：Scene.construct() 编排、Mobject/VMobject 矢量对象、self.play(Animation) 播放。原语选用：Create（描绘生长）/Write（文字书写）/Transform 与 ReplacementTransform（形态/公式变形）/FadeIn-Out（进出场）；TransformMatchingTex 做公式逐项变形（价格拆解等式）。
- 时间参数法：run_time 定时长、rate_func 定缓动、LaggedStart(lag_ratio) 错峰逐条揭示、wait 给讲解停顿——旁白说到哪动画演到哪，不抢话。
- ValueTracker + always_redraw/updater：从属对象逐帧重算，计数器/占比条/曲线滑动点联动——门店价格计数、份量对比、一锅出几份的核心机制。
- 文字双通道：Text/MarkupText 走 Pango（中文标签走这条，先验字体缺字）；Tex/MathTex 走 LaTeX（公式）；Typst 为可选后端。Axes.plot + c2p 做坐标换算；ThreeDScene 相机 phi/theta、MovingCameraScene 推镜。
- 渲染验证环：-ql 低清全片→抽首/中/末帧→-s 只出末帧 PNG 验版式→-qh 交付（-qk 4K）；画幅/帧率 config 先于 Scene 构造；-n 跳到第 n 个动画定位问题。
- 门店用法：辣度/份量/热量对比、食材配比面积图、套餐包含项逐条揭示、原价→团购价→人均等式变形（数字对回真实团单）、排队取号流程图。无食欲感不做菜品主体，只做科普/规则段与生成段拼接。
