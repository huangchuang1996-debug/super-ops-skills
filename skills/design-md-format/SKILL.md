---
name: design-md-format
description: "DESIGN.md 格式规范：把一套视觉识别写成一份机器可读（YAML 设计令牌）+ 人可读（设计 rationale 散文）的 DESIGN.md 文件，让不同会话、不同 agent 做出来的界面长得像同一套设计；含令牌 schema、十段顺序、引用写法与 11 条 lint 规则。Use when the user asks to write, check, compare or export a DESIGN.md, or says 设计规范/视觉令牌/设计系统文件/统一外观。"
license: Apache-2.0
metadata:
  author: distillation
  source: google-labs-code/design.md（README.md、PHILOSOPHY.md、docs/spec.md），方法蒸馏版——只学格式与方法，未复制原文；CLI（@google/design.md）与 .agents/skills 未随装；原仓库 LICENSE 为 Apache-2.0 模板，版权年份与持有人栏未填
  version: "1.0.0"
---

# DESIGN.md 格式 · Design Tokens + Prose

一份 DESIGN.md = **设计令牌（YAML，机器读的精确值）+ 散文（Markdown，人读的设计意图）**。令牌是规范值，散文讲这些值为什么存在、怎么用。只给数值不讲意图，agent 会做出“数值都对、气质全错”的界面。

## 核心理念（先懂这三条，再写文件）

1. **散文重于令牌。** 生成质量更多取决于意图写得清不清楚，而不是数值有多精确。令牌是散文的配角、是参考，不是渲染指令。
2. **具体参照胜过形容词堆砌。** “1970 年代老牌大学的研究生讲义”一句话自带纸色、边距、字体与克制感；“现代、干净、可信、高端”什么都唤不起来，模型只会取这些词的平均值、做出平庸设计。
3. **不做什么定义风格。** 明确的参照自带否定约束（讲义不会发光、不会用渐变）；再加一份精炼的 Do's and Don'ts，不要写成长篇大论的禁令清单——禁令越长，越说明参照本身没写清楚。

## 文件结构：两种写法可混用

- **YAML Front Matter**：文件开头 `---` 包起来的块，放元数据（`version`、`name`、`description`）。
- **分段 YAML 代码块**：各 `##` 小节内嵌 ```yaml 代码块，放该节的令牌。
- 多个 YAML 块会合并成一棵令牌树；**同一个顶层 key 只能出现一次**，重复定义是错误。

## 令牌 Schema

```yaml
version: "alpha"          # 可选
name: 设计系统名
description: 一句话说明   # 可选
omitted: [spacing]        # 可选：有意省略的小节
colors:
  primary: "#1A1C1E"      # 任何 CSS 颜色：hex、rgb()、oklch()、命名色
  tertiary: "#B8422E"
typography:
  h1:
    fontFamily: Public Sans
    fontSize: 3rem
    fontWeight: 600
    lineHeight: 1.1
    letterSpacing: -0.02em
rounded:
  sm: 4px
  md: 8px
spacing:
  sm: 8px
  md: 16px
motion:
  feedback:
    duration: 120ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.tertiary}"   # 令牌引用写法 {path.to.token}
    textColor: "{colors.on-tertiary}"
    rounded: "{rounded.sm}"
    padding: 12px
```

- 令牌类型：颜色（CSS 颜色）、尺寸（数字+单位 px/em/rem）、时长（数字+ms）、令牌引用 `{colors.primary}`、字体对象（fontFamily/fontSize/fontWeight/lineHeight/letterSpacing/fontFeature/fontVariation）、动效对象（duration/delay/timingFunction）。
- 组件属性只认：`backgroundColor`、`textColor`、`typography`、`rounded`、`padding`、`size`、`height`、`width`。hover/active 等变体写成独立组件条目（如 `button-primary-hover`）。
- 令牌名可分组嵌套（`colors.light.surface`），分组会展平成点分路径；扁平名与分组名冲突是错误。
- 未知段落、未知令牌名、未知组件属性：保留并警告，不报错；自定义扩展 key 保持静默。

## 十段顺序（出现的小节必须按此顺序）

| # | 小节 | 别名 |
|---|------|------|
| 1 | Overview | Brand & Style |
| 2 | Colors | |
| 3 | Typography | |
| 4 | Layout | Layout & Spacing |
| 5 | Elevation & Depth | Elevation |
| 6 | Shapes | |
| 7 | Motion & Micro-interaction | Motion |
| 8 | Voice & Content Strategy | |
| 9 | Components | |
| 10 | Do's and Don'ts | |

小节可省略，但出现顺序不能乱；重复的小节标题是错误。组件小节可用 `@路径` 行内引用指向组件模板等外部文件（如 `@components/button.html`），引用按需解析。

## 散文写法

- 每节先写一段“这是什么感觉、为谁服务”，再列令牌：颜色要写“这个色用在哪、绝不用在哪”（如某强调色只出现在图表标注里，绝不上标题与页码）。
- 每个颜色、字体、动效都要配一句用途与禁区；只列色值不写用途的 DESIGN.md 等于没写。
- 动效给上限（如“任何动效不超过 300ms；反馈 120ms、内容切换 250ms；尊重 prefers-reduced-motion，全部归零”），不要只列曲线。
- Do's and Don'ts 写 8–12 条、每条一句话，专挑最容易走样的点（如“不要加 hero 大标题”“不要用粗体”“不要给页码上色”）。

## 自查：11 条 lint 规则（写完逐条过）

| 规则 | 级别 | 查什么 |
|---|---|---|
| broken-ref | error | 未解析的令牌引用 `{…}`、未知组件子令牌、越界的 `@` 外部引用 |
| missing-primary | warning | 定义了颜色却没有 primary 色（agent 会自行补一个） |
| contrast-ratio | warning | 组件背景色/文字色对比度低于 WCAG AA（4.5:1） |
| orphaned-tokens | warning | 定义了却没有任何组件引用的颜色令牌 |
| token-summary | info | 各小节令牌数量汇总 |
| missing-sections | info | 有令牌却缺了 spacing、rounded 等可选小节 |
| missing-typography | warning | 有颜色无字体（agent 会用默认字体） |
| section-order | warning | 小节顺序不符合上表 |
| unknown-key | warning | 顶层 key 疑似拼写错误（如 `colours:`） |
| token-like-ignored | warning | 未知顶层 key 的值像令牌（十六进制色、字体名、尺寸），疑似被丢弃 |
| omitted-rules | info | `omitted` 配置本身是否合法、无冗余 |

另有两条硬错：重复的小节标题、重复的顶层 YAML key。

## 对照与导出（方法，不依赖原 CLI 也能手工做）

- **diff（版本对照）**：逐项列出令牌的增/删/改（颜色、字体、圆角、间距、组件分开列），并比较前后 lint 结果；错误或警告变多即判定为回归。
- **export（导出）**：同一套令牌可导出为 Tailwind v3 配置（JSON）、Tailwind v4 `@theme` CSS、W3C DTCG `tokens.json`；导出前先 lint，通过后再导出。
- **spec（取规范）**：需要把规范本身喂给 agent 时，只给“规则表+schema 摘要”，不要全文粘贴。

## 与已装技能的分工

- `brand-contract-design-md`：给五店每店写一份可测量的品牌契约（九段、每店一份、防串味）；本技能是**契约文件的底层格式**——令牌怎么写、顺序、引用、lint 规则。写契约时用本技能的格式自查，用它做交付前漂移检查。
- `design-system`：从 HTML 模板产出一份可分享的单文件设计系统；本技能产出的是**文本格式的 DESIGN.md 规范文件**，两者互补：先有 DESIGN.md，再去套 design-system 出 HTML。
- `brand-visual-system`：从 Logo/包装提炼品牌视觉规范（brand.json + 风格锁）；本技能不管提炼，只管把定下来的规范写成标准 DESIGN.md。
- 本技能不产生任何图片、不调用任何外部工具；DESIGN.md 是纯文本文件，可直接落盘、进版本库、跨会话复用。
