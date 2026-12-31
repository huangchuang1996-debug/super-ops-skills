# Manim 深度库（super-3d references/08）

> 来源：github.com/ManimCommunity/manim（45,230星，MIT双版权登记，2026-12-31核）+ docs.manim.community（0.22.0更新日志、ValueTracker、配置、插件）+ 本地 manim / manim-skill 两旧技能正文亲读提炼。不照抄原文；未安装、未运行外部代码。上一轮 02 只扩十余行，本件为融合透版本。

## 0. 本体状态与版本门槛（先核再动手）

- 本机实查（2026-12-31）：`import manim` 失败、manim/latex/pdflatex/typst 均不在 PATH，ffmpeg 在，Python 3.12.3。**本体未装**：未授权前只交 Scene 代码+分镜并明说未渲染验证，或改 HyperFrames/Canvas 做同类解释动画；装机须机主确认，不自装。
- 版本靶：ManimCE 0.22.x（0.22.0 于2026-10-08，稳定文档已到0.22.1）、Python 3.11+。旧技能 `manim` 写 Python 3.9+/ffmpeg/LaTeX 口径已过时，以 0.22 口径为准（见§3迁移）。
- 认准社区版 ManimCE（`from manim import *`），不是 3b1b 的 manimgl/manimlib；两版安装与 API 不互通，存量项目保留其引擎与依赖约束，迁移是单独决策不顺手升。
- 上游正处大重构期（README 明示）：新功能贡献暂停、内部架构在变；生产代码只用公开 Scene API，不摸 renderer/file-writer 内脏。
- 原生依赖：Cairo/Pango+字体是底座；Tex/MathTex 需 TeX 工具链（含 dvisvgm）；Typst 通道需可选依赖 `manim[typst]`；OpenGL 需可用图形环境。0.19 起 PyAV 负责普通编码，独立 ffmpeg 非核心必需（外部转换/探针仍有用）。
- 许可证只登记：MIT（3Blue1Brown LLC 与 Manim Community Developers 双版权文件）；插件各自许可另登记。

## 1. 选型判据：什么时候用 Manim，什么时候不用

| 需求 | 用 Manim | 不用/换工具 |
|---|---|---|
| 价格构成/克重/份量/优惠规则讲清 | ✅ 数字滚动、条形生长、公式变形 | — |
| 套餐「含什么、省多少」推导动画 | ✅ TransformMatchingTex 逐项变形 | 价格未核实先占位，不编造 |
| 几何/流程/算法/因果链解释 | ✅ 矢量对象精确变形 | — |
| 门店氛围、菜品食欲、人物 | ❌ | 生成式视频/实拍 |
| 社媒营销动效、UI 动效、CSV 业务图表 | ❌ 非其主场 | Remotion/HyperFrames/GSAP |
| 静态图、普通图表、交互网页 | ❌ | 出图工具/前端 |
| 3D 空间/门头/产品转台 | ❌ 弱 | Blender（见07） |
| 同模板批量换六店数字出片 | ✅ 参数化 Scene 批量渲 | 数字须一店一档核实后注入 |

判据口诀：**要「数字与关系动起来讲清」才上 Manim；要「好看好馋」走生成式；要「空间与质感」走 Blender；要「品牌动效批量」走 Remotion/HyperFrames。**

## 2. 三构件心智模型

一切 = **Scene（编排）× Mobject（对象）× Animation（ timed 变化）**，确定性渲染：同代码同帧。

```python
from manim import *   # 生产代码建议显式导入所需名，少用星号

class PriceBreakdown(Scene):
    def construct(self):            # 全部动画代码只放 construct()
        title = Text("套餐构成（价格待一店一档核实）", font_size=36)
        bar = Rectangle(width=4, height=0.6).set_fill(BLUE, opacity=0.6)
        self.play(Write(title))
        self.play(Create(bar), run_time=1.2)
        self.wait(0.5)              # 关键状态停留
```

### Scene 家族

| 类 | 用途 | 注意 |
|---|---|---|
| Scene | 2D 解释动画默认 | construct/setup/tear_down 钩子 |
| ThreeDScene | 3D 曲面/参数曲线/相机环绕 | set_camera_orientation(phi,theta)、begin_ambient_camera_rotation；标签防遮挡 |
| MovingCameraScene | 2D 相机推近/跟随 | self.camera.frame.animate 改框 |
| ZoomedScene 等 | 局部放大 | 用前查当前版本文档 |

Scene 方法：`add/remove`（瞬时出现/消失，后加在上层）、`play(*anims, run_time, rate_func)`、`wait(t)`、`next_section(name)` 分段（配合分段导出）、`add_sound`/`add_subcaption`。0.22 起这些委托给 `scene.manager`，公开方法不变、内脏别碰。

### Mobject 家族

- 几何：Circle/Square/Rectangle/Line/Dot/Polygon/Arc/Arrow/Brace；坐标：Axes/NumberPlane/NumberLine/BarChart；文字：Text/MarkupText/Tex/MathTex/Typst/MathTypst/Code；容器：VGroup/Group；图片：ImageMobject/SVGMobject；3D：ThreeDAxes/Surface/参数曲面。
- 定位靠相对关系不靠手猜坐标：`shift`（相对）/`move_to`（绝对）/`next_to(other, RIGHT, buff=)`/`align_to`/`arrange(DOWN)`；方向常量 UP/DOWN/LEFT/RIGHT/ORIGIN/UL/UR/DL/DR。
- 样式：set_fill(color,opacity)/set_stroke(color,width)/set_color；颜色常量+深浅后缀（如 BLUE_E）；状态不只靠颜色区分，配显式标签。
- 坐标系：场景单位≠像素；`config.frame_width/frame_height` 内留边距排版，箭头/标签/运动极值全算进去；竖屏是另一套构图单独排，不等比裁横屏。
- 恒等纪律：被追踪对象全程保持视觉身份（同色同形），转移/聚合动画移动的是「同一个东西」，不是淡出旧的淡入新的。

### Animation 家族

| 类别 | 代表 | 用法 |
|---|---|---|
| 构建 | Create/Write/DrawBorderThenFill/FadeIn/GrowFromCenter | Write 给文字公式，Create 给几何 |
| 变形 | Transform/ReplacementTransform/TransformMatchingTex | 见下方恒等坑 |
| 强调 | Indicate/Circumscribe/Wiggle/Flash | 指出关键项，不滥用 |
| 运动 | Rotate/MoveAlongPath/.animate 链 | 路径重要时用专用动画 |
| 编排 | LaggedStart(lag_ratio)/AnimationGroup/Succession | 组内错峰不齐步 |

- `.animate` 把任意方法调用变动画（`mob.animate.shift(UP).set_fill(RED)` 链式同播）；它插值起止状态，旋转等路径可能怪，路径重要换 Rotate 等专用类。
- 时长 `run_time`、缓动 `rate_func`（smooth 默认 ease-in-out；linear 只给循环；rush_into/rush_from/there_and_back/ease_out_bounce 按语义选）；时钟与运动曲线分开想：先定每拍时长与停留，再选缓动。
- 同一 mobject 不同时挂两个互相改它的动画；多动画同播在一次 play 里列。

## 3. 配置与渲染质量（0.22 口径）

```bash
python -m manim render -ql scene.py MyScene          # 低清迭代
python -m manim render -qh --format mp4 scene.py MyScene
python -m manim render -qm --format gif scene.py MyScene
python -m manim render -ql --format png scene.py MyScene   # 只末帧
manim -sql scene.py MyScene                          # 末帧 PNG 快速验（-s 仍可用）
manim -sql scene.py MyScene -n 0,3                   # 只跑前3个动画看中途帧
python -m manim --version && python -m manim checkhealth
```

| 预设 | 规格 | 用途 |
|---|---|---|
| -ql low | 480p15 | 迭代/验帧 |
| -qm medium | 720p30 | 预览/GIF |
| -qh high | 1080p60 | 交付默认 |
| -qk 4k | 2160p60 | 大屏/裁切余量 |
| production | 1440p60 | 登记备查 |

- `-p` 渲完打开成品（无头环境省略）；`-l/--live-preview` OpenGL 实时窗；`-o name` 输出名（多场景渲染时禁用，须分开渲）；`--media_dir` 写死输出根保可预测。
- 配置优先级：CLI > 项目 manim.cfg > 全局配置 > 默认；`[CLI]` 段放 quality/format/目录，`[video_encoder]` 段（0.22新）管编码，`--video-codec/--pixel-format/--encoder-option KEY=VALUE`（可重复，如 crf=18）调编码。
- 程序化渲染：配置在**建 Scene 之前**定（CLI/tempconfig），构造后改分辨率太晚；输出路径读 `scene.renderer.file_writer.final_file_path`，不靠猜目录。
- 渲染器：Cairo 默认可移植（2D 精确矢量）；OpenGL 需图形环境、相机 API 有别，明确需要才测；0.22 起 OpenGL 默认也写文件（不再只是预览窗）。
- 竖屏：改 pixel_width/height 与 frame 尺寸成套改（如1080×1920），构图按竖屏重排并单独验帧。

### 0.22 大重构迁移表（旧代码/旧技能口径对照）

| 旧 | 0.22 新 | 说明 |
|---|---|---|
| --write_to_movie / write_to_movie=True | format=auto 或显式 mp4/mov/webm/gif | 单一 format 选唯一主产物 |
| write_to_movie=False | format=none | 只求值不写媒体 |
| -g/--save_pngs | --format png-sequence | 逐帧 PNG |
| -i/--save_as_gif | --format gif | GIF 不支持音频 |
| save_last_frame（配置文件） | format=png | CLI -s 与 config.save_last_frame 仍可用 |
| --force_window | -l/--live-preview | 要录制再加具体 format |
| --custom_folders 及 [custom_folders] | [CLI] 下逐个目录项 | media_dir/video_dir/images_dir 等分开设 |
| --flush_cache | manim cache clear scene.py SceneName | 缓存键含编码设置，旧缓存重渲一次 |
| [ffmpeg] 配置段 / config.ffmpeg_loglevel | [media] / config.media_loglevel | 改名 |
| config.movie_file_extension | config.format | 透明输出须 auto/mov/webm |
| -f（旧义） | --show_in_file_browser | 语义变更注意 |

- Manager 引入：render/play/next_section/add_sound 等委托 scene.manager；普通 construct 场景零改动，魔改过 renderer/file-writer 的代码改走公开方法。
- 显式视频 format 要求场景有 play/wait，否则报错；auto 对无动画场景出 PNG。`-o movie.mov --format mp4` 会产出 movie.mov.mp4，后缀由 format 定。
- 分段视频文件名带段名，读 section JSON 的 video 字段不自己拼名。
- 0.20/0.21 前置变化：MathTex 分组重写（依赖子对象下标的代码复查）、Mobject.always 与 --seed、Code 颜色由 Pygments 定版、Typst 可选通道、并行编码控制；性能宣称是基准特定，先减几何/updater 再调编码并行。
- 0.22 之后（latest 文档预告，登记不预用）：Mobject 渲染属性字段描述符化、数组属性不可变、OpenGL 专有 mobject 类移除、灯光归场景。锁版本渲染，升级先读 upgrading 页再动。

## 4. 文字双通道（+Typst 第三通道）

| 通道 | 类 | 依赖 | 适合 |
|---|---|---|---|
| Pango | Text/MarkupText | 已装字体 | 中文标签、说明、简单数字；不用 TeX |
| LaTeX | Tex/MathTex | TeX 工具链+dvisvgm | 公式排版、逐项变形 |
| Typst | Typst/MathTypst | manim[typst] | 无 TeX 时的公式；Typst 语法非 LaTeX 语法 |

- 中文一律 Text 通道：先查字体字形覆盖，渲帧看缺字方框；小字号 0.22 已修 ManimPango 字距，仍须在交付宽度下验可读（不只放大看）。
- Tex/MathTex 恒用 raw 字符串 r"..."；子串着色三法：多参数分段、substrings_to_isolate、`{{ }}` 分组（配 TransformMatchingTex 最稳）；set_color_by_tex 按子串上色。
- 公式变形：TransformMatchingTex 让相同项飞过去、新项淡入；分组切分决定匹配质量，先设计切分再写动画。
- 数字标签：DecimalNumber/Integer 等便利对象默认可能走 TeX，无 TeX 环境改 Text 手工格式化；活数字用 updater 每帧重排 Text 注意性能。
- Code 对象：`Code(code_string=, language=, formatter_style=)`，颜色归 Pygments，不靠 paragraph_config 改色。
- 缺字/方框/空白 = 字体或 TeX 没装好或字符串写错，先分通道定位，不硬凑。

## 5. ValueTracker 与 updater（活值系统）

```python
tracker = ValueTracker(0)
dot = always_redraw(lambda: Dot(ax.c2p(tracker.get_value(), f(tracker.get_value()))))
label = always_redraw(lambda: Text(f"{tracker.get_value():.1f}").next_to(dot, UP))
self.add(ax, curve, dot, label, tracker)
self.play(tracker.animate.set_value(5), run_time=3, rate_func=smooth)
```

- ValueTracker 是不显示的数值 mobject：值编码在位置里，可用 .animate.set_value/increment_value 动画驱动；链 updater 时须 self.add(tracker) 进场景。
- 两条活值路：`always_redraw(lambda: ...)` 每帧重建依赖对象（简单、稍贵）；`add_updater(fn)` 原地改（快、须自己清理）。updater 不清会与后续动画打架：用完 clear_updaters/remove_updater。
- 连续状态一值驱动全帧：价格滚动、克重增减、曲线上点、切线、面积填充、计数器，全部由一个 tracker 派生，禁止各对象各算各的导致对不齐。
- Axes 坐标变换：ax.c2p(x,y) 数学→屏幕、ax.p2c 反之；ax.plot(lambda x:...) 画函数、get_area 填面积；对数轴标签与坐标换算查版本文档。
- 随机与时间：construct 只脚本化时间线、无实时循环；不用墙钟，随机必设种子（--seed）保确定性。

## 6. 叙事与视觉方向（解释动画工艺）

- 先定解释：什么随时间变、观众该懂什么、交付规格（视频/GIF/静帧、时长、画幅、语言）；分镜四拍：问题→可见动作→洞见→停留，变化的几何承载解释、字幕只辅助。
- 焦点唯一：每拍一个焦点对象，稳定身份色，标签+颜色双编码状态；三状态设计法：先设计起/中/终三帧静态构图，再想过渡。
- 因果编排：路线→行进→到达→反应分开演，不一步到位；离散物转移移动恒等不淡入淡出；聚合动画让「记录变计数」可见（数据变汇总）。
- 时序：延迟与时长分开（LaggedStart 的 lag_ratio 是延迟编排）；关键状态 wait 停留够读；组错峰不齐步；缓动按语义（进入 rush_into、强调 there_and_back、循环 linear）。
- 连续性交接：同一视觉锚跨表示法保留（圆变波、条变数），观众追得上「还是它」。
- 审美：先选方向再上样式，排版承载精确主张（数字大而准），交付宽度下看标签，不在放大帧里自欺。
- 模式库登记：流程图/状态机/排序/波叠加/面积比/阻尼等解释模式，套用时换门店语义不换结构。

## 7. 标准流水线（验证环）

1. **定解释与分镜**：四拍分镜+焦点+规格；价格菜品数据来源标注（待一店一档核实占位）。
2. **写 Scene**：一文件一 Scene 一片段；配置先于构造；显式导入；布局靠相对关系。
3. **低清视频先行**：-ql 渲完整视频（不只末帧 PNG），看开场/中途/终帧与过渡节奏语义；末帧对≠动画对。
4. **帧验证环**：-sql 末帧 + -n a,b 中途帧，逐帧查公式正确、标签在框内、无重叠、无缺字、LaTeX 真编译；接触表拼帧并排看。
5. **修**：裁切/不可读/重叠/状态错/跳变先修，再升质量；同问题两轮不过换表达法。
6. **交付渲染**：-qh（或规格档）出 MP4，ffprobe 断言尺寸/帧率/时长可解码；交付源路径+产物路径+确切命令+环境版本+验证限度，不把语法通过说成视觉验收。
7. **批量**：六店同 Scene 参数注入（店名/数字/色板），逐店渲、逐店验帧，不整批盲出。

## 8. 插件生态（登记，不默认装）

- 机制：插件以 manim- 前缀命名，pip 安装后 `manim plugins -l` 列出；启用靠 manim.cfg 或 `--plugins=模块名`（写模块名非 PyPI 名）；插件系统仍在活跃演进，接口可能变。
- 登记候选：manim-slides（幻灯式分段演示）、manim-chemistry（分子/元素周期表，与门店无关仅登记）、manim-rubikscube 等社区件；装任何插件前核与 0.22 兼容与许可，须确认不自装。
- 自研插件走 manim-plugintemplate 入口点规范；门店场景优先把模板做成参数化 Scene 库，不轻易造插件。

## 9. 常见坑排查表

| 症状 | 先查 | 修法 |
|---|---|---|
| import manim 失败 | 本体未装/环境错 | 明说未装；确认后隔离环境装锁定版+checkhealth |
| Tex 报错/空白 | TeX/dvisvgm 缺失或非 raw 字符串 | 装 TeX 或切 Text/Typst 通道；r"..." |
| 中文方框 | 字体缺字形 | 换覆盖中文字体，渲帧验 |
| Transform 后对象「没了」 | Transform 改源对象、目标未入场 | 后续引用源变量；要换人用 ReplacementTransform |
| .animate 旋转路径怪 | 起止插值 | 用 Rotate 等专用动画 |
| updater 与动画打架 | 未清 updater | clear_updaters 后再 play |
| 改配置不生效 | Scene 已构造 | tempconfig 包住构造；CLI 优先 |
| 旧脚本参数报错 | 0.22 移除旧开关 | 按§3迁移表改 format/cache |
| OpenGL 起不来/相机 API 异 | 图形环境 | 回 Cairo；OpenGL 单独测 |
| 标签出框/重叠 | 手猜坐标 | next_to/arrange/VGroup 重排，frame 内留边 |
| 数字对不齐 | 多处各算 | 单 ValueTracker 派生全帧 |
| GIF 无声/过大 | GIF 不支持音频 | 交付 MP4，GIF 只作预览 |

## 10. 质检清单（交付前逐项）

- [ ] 版本实查（python/manim --version）与锁定范围记录；旧项目不静默升级
- [ ] 低清完整视频看过开场/中途/终帧与过渡，不只末帧
- [ ] 公式/数字正确且在框内，标签交付宽度可读，无缺字方框
- [ ] 无重叠、无跳变、恒等连续、焦点唯一、关键状态有停留
- [ ] run_time/rate_func 有意选择，组错峰，wait 够读
- [ ] 产物存在可解码，尺寸/时长/格式与规格一致（ffprobe 断言）
- [ ] 交付含源码+产物+命令+版本+验证限度；未渲染验证明说
- [ ] 价格/菜品/克重来源标注，未核实占位不编造

## 11. 与生成式视频分工（六店口径）

- 生成式：食欲、人物、氛围、实景感；Manim 不模拟这些。
- Manim：价格构成、优惠规则、克重份量、套餐推导、流程因果——数字必须准、变形必须对。
- 混合：生成式底片+Manim 透明底（auto/mov/webm）数字层叠加，或 Manim 片段作科普插段进 assemble；字幕配音在 assemble 统一，不在 Manim 里硬做。
- 同模板六店批量：只换参数（店名/色板/已核实数字），结构与时序锁死，逐店验帧。

## 12. 五品牌六店可套用配方（参数化 Scene）

通用骨架：一个 Scene 类+参数表（店名/主色/数字占位）+四拍分镜（问题→动作→洞见→停留）；数字字段标「待一店一档核实」，核实后注入批量渲。

| 店 | 配方 | 做法要点 |
|---|---|---|
| 苏杭汇 | 套餐价格构成推导 | 条形分段生长+ValueTracker 总价滚动+TransformMatchingTex 逐项合并；省额用 Indicate 强调 |
| 江南公社 | 份量/克重科普 | 天平/条形对比动画，tracker 驱动克重数字与填充同步，标签 Text 中文 |
| 海屿季 | 时价/称重规则讲解 | 流程四拍（选品→称重→计价→确认）状态机动画，规则数字占位待核 |
| 芝小官（太仓华发广场） | 优惠规则拆解 | 条件分支动画（满减/折扣二选一可视化），竖屏构图单独排 |
| PARTYKING 星悦里 | 包厢时段/套餐含项讲解 | 时间轴条带+含项逐项 Create 入场，时段价格占位待核 |
| PARTYKING 钜潮荟 | 同模板换参数版 | 与星悦里共 Scene，换店名/色板/数字批量，逐店验帧 |

- 每配方交付：scene.py+参数表+低清验帧接触表+交付 MP4+命令与版本记录。
- 批量纪律：改结构升模板版本；数字变更只改参数表并留核实来源。

## 13. 来源原子清单（旧技能独有原子并入对照）

| 源技能 | 并入原子 | 落点 |
|---|---|---|
| manim（0.1.0） | 三构件模型、Mobject 定位/样式、Animation 分类与 .animate、rate_func/LaggedStart、Text/Tex 双通道与 TransformMatchingTex、Axes/plot/c2p、ValueTracker+always_redraw/add_updater、ThreeDScene/MovingCameraScene、帧验证环（-sql/-n/接触表/ffprobe 断言）、输出契约、六条 gotchas、本机未装补记 | §2/§4/§5/§7/§9 |
| manim-skill（2.2.0） | 0.22.x+Python3.11 靶、CE 非 manimgl、五步工作流（解释→视觉方向→写码→低清视频验→交付断言）、format 语义与预设规格、Typst 第三通道、Code/Pygments、配置先于构造、Cairo/OpenGL 分工、references 路由（视觉方向/动画配方/美学/故事模式）与 examples 登记、setup-and-migration 全表、本机不可执行补记 | §0/§3/§4/§6/§7 |

上游新增（旧技能没有或已过时）：0.22 format 统一与编码配置、Manager 架构、cache clear、ManimPango 小字修复、0.20 MathTex 分组与 --seed、0.21 Code 定版、插件机制细节、0.22 后字段描述符预告；旧技能 Python3.9+/ffmpeg 必需口径已纠正。

## 14. 仍缺口

- 本体+TeX+Typst 未装：本库命令未实渲验证，装机须机主确认后按§7验证环复测（含中文活数字性能）。
- 插件与 0.22 兼容未逐个核（manim-slides 等只登记）；OpenGL 本机图形环境未测。
- 六店价格/克重/规则未接入一店一档，配方只到模板层；字体选型待实机字形核查。
