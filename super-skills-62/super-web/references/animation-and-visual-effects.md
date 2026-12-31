# 动效与视觉特效库

## 动效决策（先问该不该动）
- 高频/键盘操作不动画；动效须有目的（空间一致、状态指示、解释功能）；UI 时长一般 ≤300ms，入场 stagger 30-80ms；缓动 ease-out 入场、不用 ease-in 做 UI、不用 scale(0) 起步；尊重 prefers-reduced-motion。
- 评审标准与拦截级见 super-uiux 动效评审库。

## GSAP 全家（合并为一库）
- 核心：to/from/fromTo、easing、stagger、defaults、matchMedia 响应式与减动效；何时用 GSAP 胜 CSS（复杂编排/中断/物理感）。
- 时间线：position 参数（绝对/相对 +=-= /标签）、嵌套、播放控制、默认时长缓动统一。
- ScrollTrigger：trigger/start/end、scrub（小值减负）、pin 只钉必要、batch、横滚 containerAnimation、refresh 与清理、开发标记不上线。
- React：useGSAP 钩子、ref 目标、context 作用域与 revertOnUpdate、SSR 注意；Vue/Svelte：挂载后建、卸载 kill/revert、选择器限组件根。
- 性能：只动 transform/opacity、will-change 克制、读写批处理防布局抖动、大量元素 stagger 分批、鼠标跟随用 quickTo 类高频更新法。
- 插件登记：Flip/Draggable/Observer/SplitText/ScrambleText/ScrollSmoother/CustomEase 等；注意许可（部分插件历史付费/现免费政策须现查，不假设），注册后才用。
- utils 原子保留：clamp/mapRange/normalize/interpolate/random/snap/wrap/pipe/distribute，数值映射与吸附常用。

## 特效配方（登记借法）
- 粒子：积分循环、力场/curl noise、爆发 vs 持续发射、连线网络避 O(n²)、千级以上 GPU Points+shader、种子随机可复现；交付验画布非空无报错。
- GLSL shader：片段骨架、噪声/渐变/等离子、图像转场（溶解/位移/故障）、SDF 形状、Three ShaderMaterial 接线、移动性能。
- 抖动背景：近黑单色、Bayer 有序抖动、cell 5-10px、有机波浪、克制高光。
- CSS alpha 遮罩：linear-gradient 边缘淡出、-webkit 前缀、横竖两式与参数。
- Sakuga VFX：动漫感控件（弹簧挤压过冲、手绘烟雾/冲击/拟声字）、共享时钟 later()、双色调加描边无渐变模糊；脚本未审。
- Pretext：DOM-free 文本测量布局、measure-then-render 与自绘两式、比例字体排版演示。
- 截图验收脚本（contact-sheet/seek-shot）未审登记，运行前先读。

## 来源技能索引（14，亲读 SKILL.md 后融合，账本 09-design-eng.tsv）

- `css-alpha-masking`（参考融合）
- `dither-background`（参考融合）
- `gsap-core`（参考融合）
- `gsap-frameworks`（参考融合）
- `gsap-performance`（参考融合）
- `gsap-plugins`（参考融合）
- `gsap-react`（参考融合）
- `gsap-scrolltrigger`（参考融合）
- `gsap-timeline`（参考融合）
- `gsap-utils`（参考融合（v2淘汰候选救回））
- `particle-system`（参考融合）
- `pretext`（参考融合）
- `sakuga-vfx`（参考融合）
- `shader-glsl`（参考融合）
