# GSAP 深度库（super-video-gen references/16）

> 来源：greensock/GSAP 仓库 README（33,443 星，2026-12-31 核）、gsap.com 官方文档（Plugins 总览、gsap.ticker）、Standard "No Charge" 许可原文要点、本地旧技能 gsap-core/timeline/scrolltrigger/plugins/react/frameworks/utils/performance/explainer 共 9 件逐个亲读后提炼。上一轮 15 号文件 §2 只有口径摘要，本件为深度版。许可证只登记；不安装、不运行外部代码的结论在此，装机/引包前先确认。

## 1. 定位与选型判据

- GSAP 是框架无关的 JS 属性动画引擎：CSS、SVG、canvas、React/Vue、WebGL、颜色、字符串、路径、任意 JS 对象都能补间，零依赖。核心是高精度属性操纵器，不是组件库。
- 选 GSAP 的判据（任一命中）：多元素编排要一条可 seek/反转/暂停的时间线；滚动驱动叙事；SVG 描边/变形/沿路径；文字逐字逐行；布局 FLIP 过渡；拖拽+惯性；要把同一动画逐帧渲成视频。
- 不选 GSAP：简单 hover/淡入淡出用 CSS transition；纯字幕烧录、团单卡批量出片默认 HyperFrames（本机既有路线，不因 GSAP 改道）；React 组件级声明式动画已用其他库且够用时不迁移。
- 与 CSS 分工：CSS 管静态样式与极简过渡，GSAP 管时序、缓动、运行时控制、动态计算值。同一元素同一属性只许一个主人（CSS keyframe 动画 transform 时 GSAP 不能再叠 x/y/rotation，运行中的 CSS 动画会覆盖内联样式）。

## 2. 许可证与免费口径（登记，2026-12-31）

- Webflow 收购 GreenSock 后，GSAP 100% 免费含全部原 Club 插件（SplitText、MorphSVG、ScrollSmoother、DrawSVG、ScrambleText 等），含商用；3.13 起（2025-04 前后）全插件进公开 npm 包。
- 许可性质：Standard "No Charge" 专有许可，非 MIT/开源，知识产权归 Webflow。允许在网站、应用、游戏、组件中免费商用；禁止用它做与 Webflow 视觉动画搭建能力竞争的无代码可视化动画工具（Prohibited Uses），禁止为做竞品逆向、禁止移除专有声明。AI 工具生成 GSAP 代码在许可 FAQ 中明确允许。
- 旧口径作废：不需要 Club 会员、不需要 .npmrc 私有 registry、不需要 auth token；任何让你配 npm.greensock.com 的教程都是过期信息。
- 本队用法（门店视频包装、H5、团单图动效）属普通商用，登记即可；若未来做对外可视化动画编辑器，须先复核许可原文 gsap.com/standard-license。

## 3. 安装与环境

- npm：`npm install gsap`，插件按需 `import { SplitText } from "gsap/SplitText"`，或 `gsap/all` 一次导入全部；NPM 包为 ESM，另有 dist/ UMD 兼容构建。React 另装 `@gsap/react` 得 useGSAP。
- CDN：jsDelivr `gsap@3.15/dist/gsap.min.js`（README 示例口径）；离线/交付环境禁止默认引 CDN，自包含 HTML 须把库内联（explainer 的 inline-gsap.py 模式：vendor/ 备齐后注入标记处）。
- 本机现状（登记）：旧技能目录不带库文件本体；gsap-explainer/vendor/ 有本地补齐的 12 个文件（core + CustomBounce/CustomEase/CustomWiggle/DrawSVG/Flip/MorphSVG/MotionPath/Physics2D/PhysicsProps/ScrambleText/SplitText，源自本机 bang-motion 的 gsap 3.15.1 dist，未联网）。ScrollTrigger/Draggable/Inertia/Observer/ScrollSmoother 等不在该 vendor 内，要用须项目自备或经授权引包，不擅自 npm install。
- 动手前三查：目标项目 package.json/node_modules 已有无 gsap 及版本；新 API（SplitText autoSplit 需 3.13+、MorphSVG smooth 需 3.14+、matchMedia 需 3.11+、ScrollTrigger clamp() 需 3.12+）与现装版本是否匹配；字体/图片是否可本地预载（出视频时决定确定性）。
- 插件必须先 `gsap.registerPlugin(...)` 再用，只注册一次（应用顶层，不要在每次渲染的组件体内）；注册同时防打包工具 tree-shaking 误删。重复注册无害但无益。

## 4. 核心 API 与参数表

### 4.1 四个补间入口

| 方法 | 语义 | 典型用途 |
|---|---|---|
| gsap.to(targets, vars) | 当前值 → vars | 最常用 |
| gsap.from(targets, vars) | vars → 当前值 | 入场；注意 immediateRender 默认 true |
| gsap.fromTo(t, fromVars, toVars) | 显式起止，不读当前值 | 出视频/可重演场景首选，确定性最强 |
| gsap.set(targets, vars) | 立即应用（duration 0） | 每场/每帧重置状态 |

- targets：选择器字符串、元素、数组、NodeList 均可；组件内必须用 scope 限定（见 §7）。
- vars 属性名一律 camelCase（backgroundColor、rotationX）；相对值 `"+=20"`、`"-=30"`、`"*="、"/="`；函数值 `(i, target, targets) => ...` 每目标首次渲染时求值一次。
- 常用 vars：duration（秒，默认 0.5）、delay、ease、stagger、overwrite（false/true/"auto" 只杀重叠属性）、repeat（-1 无限）、yoyo、onStart/onUpdate/onComplete、immediateRender、clearProps（完成时移除内联样式，清除任一 transform 属性等于清整个 transform）。
- immediateRender 陷阱：多个 from/fromTo 作用同一元素同一属性时，后者须设 false，否则先者的终态在开跑前被覆盖、动画看不见。
- 全局默认：`gsap.defaults({duration, ease})`；时间线级 defaults 继承给所有子补间。

### 4.2 Transform 别名（优先于原始 transform 字符串）

| 属性 | 说明 |
|---|---|
| x / y / z | 平移，默认 px |
| xPercent / yPercent | 百分比平移，SVG 也可用 |
| scale / scaleX / scaleY | 缩放 |
| rotation / rotationX / rotationY | 旋转，默认 deg，可加方向后缀 _short/_cw/_ccw |
| skewX / skewY | 倾斜 |
| transformOrigin | 变换原点，如 "50% 100%"（落地压扁用底边） |
| svgOrigin | SVG 全局坐标原点，与 transformOrigin 二选一，无百分比 |
| autoAlpha | 淡入淡出首选：到 0 时同时 visibility:hidden，不挡点击 |

- 别名应用顺序固定（平移→缩放→3D 旋转→倾斜→旋转），跨浏览器一致且性能好；不要动画 width/height/top/left/margin（触发布局），用 x/y/scale 替代。
- CSS 变量可直接补间（"--hue": 180）；SVG 元素旋转/缩放绕共同点用 svgOrigin。
- px 型 transformOrigin 在 SVG 组上是包围盒相对而非用户坐标，资产重建会悄悄移轴；固定轴心一律 svgOrigin。

### 4.3 缓动（ease）

- 内置族：none（linear）、power1–power4、back、bounce、circ、elastic、expo、sine，各有 .in/.out/.inOut（裸名 = .out）；power 数字越大曲线越陡，默认 power1.out。
- 带参：back.out(1.7) 过冲量、elastic.out(1, 0.3) 振幅/周期；steps(n) 分步（打字/翻牌感）。
- CustomEase：cubic-bezier 串或任意控制点 SVG 路径定义品牌曲线，一处定义全片复用；EasePack 提供 SlowMo/RoughEase/ExpoScaleEase；CustomWiggle（摆动回原位，相对值不累积）、CustomBounce（带 squash 配对缓动，落地重量感优于 bounce.out）。
- 纪律：空间位移禁 linear（仅 spinner/进度/横向假滚动的 containerAnimation 必须 none）；入场 ease-out、出场 ease-in、屏内 ease-in-out、循环氛围 sine（与 17 号动效规矩一致）。

### 4.4 Stagger（错峰）

- 数值式 `stagger: 0.1`（秒/个）；对象式 `{each, amount, from, grid, axis, ease}`：amount 是总摊开时长、each 是固定间隔，二选一；from 可为 start/center/end/edges/random/索引/[0.25,0.75] 比例点；grid [行,列] 或 "auto" 按网格距离错峰。
- 视频口径换算（30fps）：微级间隔 2–3 帧、标准 3–5 帧，总入场不超 15 帧（500ms 硬上限），细则见 17 号。
- 随机错峰出视频时禁用真随机：用索引播种（如角度 (i*53)%140）保证重渲逐帧一致。

### 4.5 Timeline（时间线）

- `gsap.timeline({defaults, paused, repeat, yoyo, onComplete})`，子补间默认首尾相接；位置参数（第三参）控制落点：绝对秒数、"+=0.5"/"-=0.2" 相对末尾、label 与 "label+=0.3"、"<" 与上一条同始、">" 上一条结束、"<0.2" 上一条开始后 0.2s。
- 标签：addLabel 命名段落（intro/outro），play("outro") 跳段、tweenFromTo(a,b) 段间播放；嵌套时间线 master.add(child, 0) 做总控。
- 播放控制：play/pause/reverse/restart/time(t)/progress(0–1)/seek/ kill；timeScale 调速。补间与时间线同为 Animation 实例，控制方法一致。
- 纪律：多步编排用时间线不用 delay 链；ScrollTrigger 只挂顶层时间线/补间，永不挂时间线内子补间、不嵌套带 ScrollTrigger 的动画进父时间线。
- 确定性重演契约（explainer 原子）：每场动画开头先 gsap.set 重置它触碰的全部元素（杀掉的补间会留内联样式残留）；morph 过的 path 保留变异 d，重置须 set 回原始 d；wiggle 中途被切会留偏移，重置含 rotation:0；yoyo 哪怕 1px 也要在重置里带上该轴。

## 5. 插件全清单（24 个，全部免费）

| 类 | 插件 | 干什么 | 门店/视频用法 |
|---|---|---|---|
| 滚动 | ScrollTrigger | 滚动触发/scrub/pin/snap | 菜品 H5 pin+揭示、长图叙事 |
| 滚动 | ScrollSmoother | 平滑滚动+视差（需 ScrollTrigger 与 wrapper 结构） | 品牌 H5 |
| 滚动 | ScrollToPlugin | 程序化滚动到锚点（x/y/element/offset） | H5 目录跳转 |
| 交互 | Flip | FLIP 布局过渡：getState→改 DOM→Flip.from | 菜单分类切换、卡片重排 |
| 交互 | Draggable | 拖拽/旋转/抛掷（type/bounds/edgeResistance） | 转盘、滑卡 |
| 交互 | InertiaPlugin | 惯性动量、属性速度追踪 track() | 转盘甩停、拖拽滑行 |
| 交互 | Observer | 统一 wheel/touch/pointer 手势（onUp/Down/Left/Right、tolerance） | 上滑翻页、滑动切菜 |
| 文字 | SplitText | 拆 chars/words/lines/masks 错峰 | 标题逐字、价格牌 |
| 文字 | ScrambleText | 乱码揭示（chars/revealDelay/speed） | 数字/定义锁定瞬间 |
| 文字 | TextPlugin | 文字内容补间（打字机式替换） | 标语轮换 |
| SVG | DrawSVGPlugin | 描边生长 "0% 100%"，需可见 stroke | logo 描线、路线/勾选绘制 |
| SVG | MorphSVGPlugin | 形状变形，点数不必一致，convertToPath 转基本形 | 图标/菜品轮廓互变 |
| SVG | MotionPathPlugin | 沿路径运动（align/autoRotate/curviness） | 食材飞入、吉祥物飞行 |
| SVG | MotionPathHelper | 路径可视编辑（开发期） | 不上生产 |
| 物理 | Physics2DPlugin | velocity/angle/gravity 二维物理 | 庆祝粒子、掉落 |
| 物理 | PhysicsPropsPlugin | 物理驱动任意属性 | 弹性数值 |
| 缓动 | CustomEase / EasePack / CustomWiggle / CustomBounce | 自定义曲线/慢动作/摆动/压扁弹跳 | 品牌曲线、落地重量 |
| 其他 | CSSRulePlugin / EaselPlugin / PixiPlugin | CSS 规则、CreateJS、PixiJS 对象补间 | 按宿主选 |
| 开发 | GSDevTools | 时间线 scrub 调试 UI | 开发期，禁止上生产 |

### 5.1 ScrollTrigger 要点

- 配置核心：trigger、start/end（"top center" 式触发位+视口位、"+=300" 相对、"max"、clamp() 防越界、函数式动态值）、scrub（true 直连/数字=追赶秒数）、toggleActions（onEnter/onLeave/onEnterBack/onLeaveBack 四动作，默认 play none none none）、pin（钉住，动画其子元素不要动画被钉元素本身）、pinSpacing、horizontal、scroller、markers（开发期，上线必删）、once、id、refreshPriority、toggleClass、snap（增量/数组/"labels"/对象）、containerAnimation（假横滚）、回调 onEnter/onUpdate/onToggle/onRefresh 等（入参含 progress/direction/getVelocity()）。
- scrub 与 toggleActions 二选一，同挂时 scrub 赢；假横滚的横向补间必须 ease:"none" 且 pin 父容器，containerAnimation 模式下 pin/snap 不可用。
- batch()：批量触发器回调合并（interval/batchMax），列表入场错峰的利器，替代 IntersectionObserver；回调签名是 (targets, triggers) 双参。
- scrollerProxy()：接第三方平滑滚动时覆写 scrollTop 读写，须把 ScrollTrigger.update 注册为滚动监听，否则位置过期；pinType fixed/transform 按抖动症状选。
- refresh()：布局变化（字体/图片/动态内容加载完）后重算；resize 自动防抖 200ms 触发。创建顺序按页面自上而下，否则用 refreshPriority 排队。
- 清理：SPA 换页 kill 全部或按 id kill；React 用 useGSAP 自动回收。

### 5.2 文字与 SVG 插件要点

- SplitText：只拆需要的粒度（type 默认 chars,words,lines 全拆浪费）；charsClass 等加 "++" 得递增类名；aria 默认 auto 保无障碍；autoSplit+onSplit（3.13+）在尺寸/字体变化时自动重拆，动画必须建在 onSplit 内并 return；mask 做逐行遮罩揭示；字体加载完再拆或用 autoSplit，font-kerning:none 防字距跳动，避开 text-wrap:balance，不支持 SVG text。重演场景 splitOnce 注册表缓存，只拆一次，revert() 还原。
- ScrambleText：字符集要主题化（数学符号/数字），长串随机大写像加载故障；符号在 JS 串里用 \u 转义。
- DrawSVG：只动描边不动填充，覆盖 stroke-dasharray（虚线在绘制中变实线，设计时预判）；单段 path 优先；getLength/getPosition 工具方法。
- MorphSVG：shape 必填，type linear/rotational、map size/position/complexity、shapeIndex（含 "log"）、smooth（3.14+）、precision/precompile；基本形先 convertToPath。
- MotionPath：path 可为坐标点数组+curviness 弧度；align 对齐目标、alignOrigin 默认 [0.5,0.5]、autoRotate 沿切线转向。
- Flip 边界：固定坐标舞台里已知位移量时不要用 Flip（运行时测量破坏冻结帧 scrub、回调在抑制 seek 时不触发），用确定性 y/x 补间；Flip 只在真重排布局（DOM 列表、响应式容器）挣回票价。vars：absolute/nested/scale/simple。
- Draggable+Inertia：inertia:true 须同时注册 InertiaPlugin；转盘类用 type:"rotation" + 惯性甩停，落点结果必须由业务预定再反推停角，不许真随机决定奖项（事实与合规，待各店活动规则核）。

## 6. 工具函数 gsap.utils

- 范围：clamp(min,max,v?)、mapRange(inMin,inMax,outMin,outMax,v?)、normalize(min,max,v?)、interpolate(start,end,p?)（数字/颜色/同键对象）；省略末参返回可复用函数。
- 随机与吸附：random(min,max,snap?,returnFunction?)（函数式须末参传 true，是唯一例外；也可 random(array)；补间里可用字符串 "random(-100,100,5)"）；snap(步长或允许值数组)；shuffle 返回新数组；distribute({base,amount/each,from,grid,axis,ease}) 返回逐目标赋值函数，是高级 stagger 的底层。
- 单位与颜色：getUnit、unitize（本机纠正：它是包装函数 unitize(fn,unit)(v)，对返回值直接拼单位，不做已有单位保留，旧技能示例错误勿照抄）、splitColor（RGB/HSL 数组）。
- 集合：selector(scope) 作用域选择器、toArray(value, scope?)、pipe(...fns) 函数组合、wrap/wrapYoyo 循环取值（无缝轮播/跑马灯）。
- utils 无需注册；mapRange/normalize 只算数字不带单位，单位问题用 getUnit/unitize 处理。

## 7. 框架接入与清理

- React：@gsap/react 的 useGSAP 替代 useEffect，自动清理、支持 scope 与 contextSafe（事件回调里建的动画须 contextSafe 包裹才会被回收）；registerPlugin(useGSAP) 先行；dependencies/revertOnUpdate 控制重跑。无 useGSAP 时 gsap.context(fn, scope) + cleanup 里 ctx.revert()，缺一不可。
- Vue/Nuxt、Svelte：DOM 就绪后建（onMounted/onMount），卸载时 ctx.revert()；选择器一律 scope 到组件根；插件在应用层注册一次，Nuxt 可用 composable 懒加载不常用插件减包体。本地旧技能提到的 examples/ 工程本机不存在，不声称跑过。
- SSR（Next/Nuxt）：GSAP 只在客户端跑，useGSAP/useEffect 内执行或动态 import，禁止服务端调用 gsap/ScrollTrigger。
- 响应式与无障碍：gsap.matchMedia()（3.11+）按媒体查询建/回收动画，条件对象式 {isDesktop, reduceMotion} 一次判定；prefers-reduced-motion 时 duration 0 或跳过；matchMedia 内部已建 context，不要再嵌 gsap.context，用 mm.revert()；gsap.matchMediaRefresh() 立即重跑匹配处理。
- Webflow 关联：Webflow Interactions 底层即 GSAP，其动画异常可按 GSAP 思路排查。

## 8. 性能

- 只动画 transform 与 opacity（合成器层）；color/clip-path 次之；width/height/margin/box-shadow/filter 贵，少量用。
- will-change 只给真要动的元素，禁止全员 force3D/will-change「以防万一」。
- 高频更新（鼠标跟随）用 gsap.quickTo 复用单补间，不逐事件新建；长列表用 stagger 而非手动 delay 的成百补间，必要时虚拟化/只动可见项。
- 读写分离防布局抖动：先批量读后批量写，或交给 GSAP 批处理；ScrollTrigger pin 只钉必需、scrub 小数值减负、refresh 防抖且只在布局真变时调。
- 离屏/非激活动画 pause 或 kill；清理不留野补间与野 ScrollTrigger；低端机实测，不假设桌面帧率。

## 9. 标准流水线 A：网页/H5 动效

1. 定人格与三常量（17 号：标志缓动/三档时长/统一入场式），先规矩后代码。
2. 查项目已有 gsap 版本与插件，缺件报缺口不擅装；顶层 registerPlugin。
3. 结构：一条主时间线 + label 分段；文字入场 SplitText（字体就绪后拆），滚动段 ScrollTrigger 挂顶层，布局切换 Flip，拖拽 Draggable+Inertia。
4. matchMedia 分桌面/移动/reduced-motion 三档；移动端减属性、减 stagger 预算。
5. 质检：markers 删净、GSDevTools 不上生产、console 无报错、低端机滚动不掉帧、reduced-motion 可用。

## 10. 标准流水线 B：逐帧 seek 出视频（确定性渲染）

原理：GSAP 动画状态是其本地时间的函数，timeline 可 pause 后任意 seek/totalTime/progress 定位并同步渲染该时刻画面；不用真实时钟录屏，逐帧定位截图再合成，帧帧可复现、改字改价只改 DOM 重渲。

1. 舞台固定画幅（如 1080×1920 竖版/1920×1080 横版），内容层与相机层分离（推拉镜头 scale 在内容 wrapper，不动舞台缩放）；场景以 opacity/autoAlpha 隐藏不用 display:none（保证 SplitText 初始化安全）。
2. 分镜脚本先行：每场时长、画面、屏上文字、口播行、事实核对清单；时长数组与编排数组平行维护，改一处同步全部。
3. 一条主时间线（或每场一条、主控切换）；所有 hero 编排进时间线，CSS 入场原语只管廉价文字/标签且与 GSAP 元素分开所有权（g-hero 类标记）。
4. 确定性四禁：禁 Date.now/真实时钟驱动、禁未播种 Math.random（索引播种）、禁依赖回调在 seek 时触发（抑制 seek 不跑回调，状态靠 set 重置+补间本身）、禁字体/图片未就绪就开渲（预载完成再建时间线/refresh）。
5. ticker 认知：gsap.ticker 是 rAF 心跳，lagSmoothing 默认阈值 500ms/修正 33ms 防卡顿跳帧；逐帧渲染不依赖 ticker 实时推进，靠 pause+seek 定位；与平滑滚动库同跑时 lagSmoothing(0) 并单循环驱动（ticker 时间秒、对方要毫秒须 ×1000）。
6. 逐帧出图：fps 定版（常用 30），总帧数=时长×fps；逐帧 tl.seek(frame/fps) 后截图（无头浏览器/页面截图工具，属浏览器任务另行派单）；或先 seek 冻结抽查关键帧（每场 2–3 个 beat 时刻）再全量渲。
7. 合成：帧序列交 FFmpeg 编码（参数见 15 号 §7 探针与 assemble 参数表），口播分场录制逐段对时长、超长先扩场时长再微调 beat 绝对秒数；主版保持无声视觉轨，带声版为副本重建。
8. 改版：只改 DOM 文案/价格/图片后重跑逐帧，零重生成成本；命名含店/日期/画幅，渲染清单留痕，失败重试不覆盖已交付。

## 11. 编排模式库（explainer 原子，门店化转述）

- 宿主/吉祥物飞行：航点数组 [时刻比例,x,y,指向]，长腿 MotionPath 自动弧线，首航点=上一场末航点保切镜无缝；指向目标时停在目标右上方，避开标题带与字幕带（身体边缘距文字 ≥24px），飞行路径绕开文字带不只看停点。
- 掉落重量：set 到上方+透明 → bounce/CustomBounce 落地 + stagger，压扁配对缓动（scaleX 1.45/scaleY 0.55、原点底边）才是重量感；入场前一帧反向蓄力（scale 0.975/0.86）卖重量。
- 印章砸落：scale 2.6+旋转 -14° → 0.35s power4.out 到位，落点 CustomWiggle 回正；蓄力相对值、挥击绝对值防累积。
- 倾倒/变形：容器绕壶嘴原点旋转，内容物 MotionPath 弧线逐个飞出落排，交叉淡入 DrawSVG 画出的新形；MorphSVG 让 N 个物件「变成」概念图形（同物新形）。
- 诱惑-粉碎：答案先发光脉动再熄灭（透明度/缩小/倾斜），正确答案随后砸入；✓ 先弹入摇晃再被 ✗ 砸换+背景闪。
- 数量即角色：计数不用圆点用小角色群像，环境层 3 个角色长周期漂移；数量可视化是解说片最强一招，门店版对应「份数/人数/天数」具象化（事实数字待核，不编造）。
- 电影层：暗角+颗粒叠层、每场 payoff 推镜 1.02–1.05、payoff 光晕（screen 混合径向光）、三层视差环境（远/中/近不同漂移速与切镜位移量）、时段色温漂移（先 seed 初始 filter 防跳变）。
- 资产工艺：贴纸感靠分层 box-shadow（硬投影+顶部高光+底部暗边+描边），全片一个光源方向、一套圆角刻度；平涂改双色渐变；装饰伪元素骑时间线 transform 零编排成本，但文字芯片的高光须 inset 阴影垫在文字下，覆盖式伪元素会压暗字。
- VO 同步契约：说到什么动什么，逐句核对 beat 在 ±1.5s 内；枚举随点名逐个揭示不提前全亮；payoff 不早于论证说完；硬概念给专属小图解。留存：首 beat ≤0.5s、开场钩子由高潮场道具提问、每场 60% 后有 B-beat。

## 12. 常见坑排查

| 症状 | 根因 | 修法 |
|---|---|---|
| from 动画不见/闪跳 | immediateRender 叠加覆盖 | 后者 immediateRender:false 或改 fromTo |
| 插件报错/无效果 | 未 registerPlugin 或版本不支持新 API | 顶层注册；核版本（autoSplit 3.13+/smooth 3.14+） |
| ScrollTrigger 位置错 | 字体/图片晚到、创建顺序乱 | 加载完 refresh()；自上而下创建或 refreshPriority |
| scrub 与点击播放打架 | scrub+toggleActions 同挂 | 二选一 |
| 横滚错位 | 横向补间用了非 none 缓动 | ease:"none"，pin 父容器 |
| SplitText 字距跳/嵌套 span | 字体未就绪就拆、每场重拆 | 字体就绪/autoSplit；splitOnce 缓存只拆一次 |
| 重演残留样式 | 杀补间留内联、morph d 变异、wiggle 半途被切 | 每场开头 set 全量重置，含原始 d 与 rotation:0 |
| SVG 轴心漂移 | px transformOrigin 包围盒相对 | 改 svgOrigin 固定坐标 |
| CSS 与 GSAP 抢 transform | CSS keyframe 动画 shorthand | 一元素一主人，GSAP 只做同步特效 |
| seek 冻结帧不对 | 依赖回调/真随机/真实时钟 | 状态全进补间，索引播种，pause+seek |
| 预览不动 | 嵌入预览 rAF 冻结（假象） | goto+tl.pause(t) 冻结帧截图验，注入冻结样式看 CSS 入场终态 |
| 掉帧 | 动画布局属性、元素过多、野补间 | transform/opacity、stagger、清理、quickTo |
| 乱码符号 | charset 缺失/JS 串符号 | meta charset utf-8；JS 里 \u 转义 |
| 横滚示例报错 | 旧技能 Max.max 笔误（已修 Math.max） | 数值按实际布局核，xPercent 向左为负 |

## 13. 质检清单

- [ ] 脚本语法过 node --check（抽最后 script 块）；选择器清单逐个可解析；console 无报错。
- [ ] 重演重置审计：中途打断→重进→逐属性 getProperty 核对无残留。
- [ ] 重叠审计：0.5s 步长采样（1s 会漏快速飞行穿字），除教学性重叠白名单外零违规；隐藏用 autoAlpha 不用裸 opacity/scale 防幻影盒；入场 delay 与 opacity 在同一元素上。
- [ ] 冻结帧抽查：每场 2–3 个 beat 时刻 pause(t) 截图，终局 hold 帧必查。
- [ ] VO 同步：逐句 SYNCED/MISTIMED/WRONG-OBJECT/DEAD 分类清零后两类。
- [ ] 文字数字逐字对事实表（价格/有效期/店名），生成模型不画字。
- [ ] markers/GSDevTools 已除；reduced-motion 档可用；低端机/移动档不掉帧。
- [ ] 出视频：帧数=时长×fps 对齐、抽帧与时间线时刻一致、合成后音画同步、命名与清单留痕。

## 14. 与生成式视频分工

- 生成模型：食欲感画面、人物、氛围、实拍感运动——不可逐字控的部分。
- GSAP 代码层：标题字、价格数字、团单卡、图表、版式、转场包装、H5 交互——逐字可控、可改版重渲、六店批量换文案。
- 混剪接法：生成/实拍素材作底，GSAP 包装层逐帧 seek 出透明底或整幅帧序列再合成；字幕主线走 super-video-subtitle，不用 GSAP 手排字幕轨。
- 选型边界：批量团单卡默认 HyperFrames；GSAP 挣票价在复杂编排、SVG 变形描线、滚动叙事、拖拽交互、解说型动画；Remotion 须先过许可证规模判定（15 号 §6）。

## 15. 五品牌六店配方（事实不编造，价格/活动一律待核）

> 通则：每店先定人格三常量（17 号人格卡），GSAP 参数全店共用；文案价格逐字对一店一档事实表，未核字段留占位标「待核」，不许动画里先编数。以下为动效配方非事实陈述。

- 苏杭汇（Premium 倾向）：菜单/团购图——菜品图慢推+标题 SplitText 逐行遮罩揭示（零过冲、350–600ms 档），价格数字滚动计数到定格（数字待核）；探店片头——logo DrawSVG 描线+字距展开，慢入长弧；直播切片包装——下三分之一条形缓入、价格牌 fade+微缩放，不抢画面。
- 江南公社（Premium 倾向）：同苏杭汇骨架换品牌曲线与入场方向保持两店可辨；团购图分类切换 Flip 重排（真 DOM 列表场景）；片头 MorphSVG 轮廓互变须有自有图形资产，无资产不硬做（待核）。
- 海屿季（Premium 倾向）：海鲜/时令主题只用真实素材氛围层（蒸汽/光影），禁装饰粒子冒充；价格动画克制版：数字淡入定格不弹跳；H5 菜单 ScrollTrigger pin 菜品图+scrub 揭示。
- 芝小官（Corporate/Playful 之间）：团购图卡片 stagger 标准档（间隔 3–5 帧、过冲 ≤3%），价格牌轻 pop；探店片头标题逐字 cascade 中速；直播切片角标/倒计时条（活动信息待核）直入直出不遮菜品。
- PARTYKING 星悦里（Energetic）：标题字 stamp-slam/逐字 back.out 大过冲（15–30%）、ScrambleText 锁定关键数字（待核）、Physics2D 庆祝粒子（索引播种）；转盘 Draggable rotation+Inertia 甩停，落点预定；切片包装快切花字+印章砸落，节奏快但字幕可读时长不让步。
- PARTYKING 钜潮荟（Energetic，与星悦里同骨架异配色/入场式）：同上配方换三常量细节区分两店；菜单/团购图 Flip 分类切换+价格滚动计数；片头宿主飞行航点避字幕带，终局 hold 帧查两店店名不串（店名事实待核对一店一档）。

## 16. 来源原子清单（本地旧技能独有原子并入对照）

- gsap-core：四入口/camelCase/transform 别名表/autoAlpha/svgOrigin/方向旋转后缀/clearProps/相对与函数值/defaults/matchMedia 条件式与 reduced-motion/overwrite 三档/immediateRender 陷阱；本机补记「先查已有依赖不擅装、字幕默认 HyperFrames」并入 §3/§14。
- gsap-timeline：位置参数全表/label/tweenFromTo/嵌套/defaults 继承/ScrollTrigger 只挂顶层。
- gsap-scrolltrigger：配置全表/batch 双参回调/scrollerProxy/pin/scrub/containerAnimation ease none/refreshPriority/refresh 与清理；本机补记 Max.max 笔误与 vendor 缺 ScrollTrigger 并入 §3/§12。
- gsap-plugins：免费口径与禁 .npmrc、注册纪律、24 插件逐个配置要点（SplitText 全 vars、MorphSVG 全 vars、DrawSVG 限制等）；本机补记「只借选型方法、核版本」并入 §3。
- gsap-react：useGSAP/scope/contextSafe/dependencies/revertOnUpdate/context+revert/SSR 禁令。
- gsap-frameworks：Vue/Svelte 生命周期三原则/Nuxt 懒加载插件表/选择器 scope；本机补记 examples 不存在并入 §7。
- gsap-utils：全部工具函数与函数式省略参/random 传 true 例外/distribute 配置表；本机纠正 unitize 真用法并入 §6。
- gsap-performance：transform/opacity 优先/will-change 纪律/读写批处理/quickTo/离屏清理/ScrollTrigger 性能。
- gsap-explainer：分镜先行/舞台与相机层/一元素一主人/每场 set 重置/splitOnce/Scramble 主题字符集/CustomWiggle 回正/CustomBounce 压扁/Physics2D 索引播种/MorphSVG 原始 d 重置/Flip 固定舞台禁用/资产贴纸工艺/电影层/移动工艺/VO 同步契约/发布六门/重叠审计/布局法则/留存五条/冻结帧 QA/gotchas 全表/分场 VO 与主版无声；其 ElevenLabs VO 管线涉付费与疑似 key 登记不启用（本机补记），YouTube 录屏出片法被 §10 逐帧 seek 法替代并注明。
- 源头新增（旧技能无）：仓库星数与 README 口径、许可 Prohibited Uses 原文要点、ticker lagSmoothing 参数与机制、插件总数 24 的全清单核对。
