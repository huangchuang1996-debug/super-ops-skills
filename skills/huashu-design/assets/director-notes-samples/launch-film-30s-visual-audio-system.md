# Launch film 30s — visual & audio system (detail)

> Detail file for `launch-film-30s-sample.md` (v5 · "Markdown is the new typewriter.", huashu-md-html v2.0, 30s · 1920×1080 · 25fps · no voiceover). Open when implementing or checking a shot against the system; the main sample carries the summary.


## 2.1 完整色板

不是 3 色，是 10 色。每一色都有**功能定义**（不是「好看就用」）。

```
名称            HEX        作用                           占画面比例上限
─────────────────────────────────────────────────────────────────────
Ivory paper    #FAFAF6    主底色（象牙白，一抹温度）         60-70%
Mist           #F2EDE4    次级背景层（card 阴影下的微暗）    < 15%
Mica           #E6E1D6    细线 / 分隔符 / 卡片边框          < 5%
Smoke          #6B6B6B    次级文本 / metadata             < 5%
Cinder         #3D3530    次级深色（深褐黑，不是纯黑）       < 10%
Ink            #1A1A1A    主黑 / 主文本                    20-25%
Charred        #2A2620    极深褐黑（封面卡专用）            < 5%
Terracotta     #C2410C    主 accent（Anthropic 调）         5-8%
Terra Hot      #E55D21    高光 variant（仅 NEW 标签亮起一瞬）< 1%
Terra Deep     #8B2D08    阴影 variant（赤陶橙投影）         < 1%
```

**铁律**：
- 任何一镜不出现以上 10 色之外的颜色。**没有「这一镜临时加点冷灰」**。
- 赤陶橙系（Terracotta + variants）三色合计占画面 < 10%，否则视觉过载。
- 任何文本只能用 4 色之一：Ink / Cinder / Smoke / Terracotta。

## 2.2 字体系统

```
字号层级        字体                  weight    用途                       字距 (em)
────────────────────────────────────────────────────────────────────────────────────
Display XXL    Newsreader            700       slogan 双行（168px，见 SHOT 11/12）         -0.035
Display L      Newsreader            600       hero md 字符（480px 诞生，之后 220/300/180/56/88）   -0.040
Display M      Newsreader            600       chapter title (32-44px)     -0.015
Body L         Newsreader            400       essay 正文 (18-22px)         0
Body M (zh)    Noto Serif SC         500       中文 sub-line (20-26px)     +0.04
Italic         Newsreader italic     400       引语、副标                   +0.01
Mono S         JetBrains Mono        500       标签 / capability counter   +0.18
Mono XS        JetBrains Mono        700       NEW / version chip (11-14px) +0.22
Caret          (block 3px wide)      —         typing cursor               —
```

**字体加载策略**：
- Google Fonts 预连接 `<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>`
- 单一 `<link>` 请求合并所有 weights，减少 round-trip
- 录制 MP4 前必须 `document.fonts.ready` 完成才开始计时（Stage 已实现）

## 2.3 网格系统

**主画布**：1920 × 1080

**外边距（safe zone）**：80px 上下左右

**主内容区**：1760 × 920

**12-column grid**：column-width = 132px，gutter = 16px

**Baseline grid**：8px 基础律。所有 vertical position 必须是 8 的倍数（除非有特殊视觉理由）。

**黄金分割锚点**：
- 上 1/3 线：y = 360
- 下 1/3 线：y = 720
- 中线：y = 540（hero md 默认 anchor）
- 黄金分割上：y = 412
- 黄金分割下：y = 668

**关键安全区**：
- 顶部 60px 内：chrome 元素区（capability counter, version chip）
- 底部 60px 内：watermark / metadata 区
- 中央 800×600 区域：hero 区（每一镜的 hero 元素必须落在此区域内）

## 2.4 动画系统

**Easing 库**（共 4 条，禁用其他）：

```
名称           曲线公式                            用途
──────────────────────────────────────────────────────────────────
expoOut       1 - 2^(-10t)                       默认 ease（90% 的入场用这个）
overshoot     cubic-bezier(0.34, 1.56, 0.64, 1)  NEW 标签弹出 / 按钮浮现
linear        t                                   底色 fade / paper texture 移动
expoIn        2^(10(t-1))                        退场 ease（10% 的出场用这个）
```

**Duration 字典**：

```
事件类型                  持续时间      备注
────────────────────────────────────────────────────────
字符 stagger              30-50ms       打字效果 / slogan 字符依次出现
小元素入场                300ms         file card / pill / chip
中元素入场                500ms         destination card / capability number
hero 元素入场             700-900ms     md 字符 morph
slogan 字符入场           ~560ms        10 字符 × 30ms stagger + 260ms/字
scene 之间过渡            300ms 重叠    cross-dissolve + scale
退场                      200-300ms     出场永远快于入场
```

**Stagger 法则**：
- 多元素同时进场时，相邻元素 delay 30-80ms（不是 0，也不超过 100ms）
- 6 个 pill 进场：每个 delay 80ms（SHOT 12，累计 400ms）
- slogan 字符进场：累计 stagger 280ms（每个 ~30ms × 10 字符）

**Scene 之间过渡**：
- 永远是 **cross-dissolve + soft scale**（不切换硬切）
- 上一镜在末尾 300ms 内：opacity 1 → 0, scale 1 → 0.96
- 下一镜在开头 300ms 内：opacity 0 → 1, scale 1.04 → 1
- 两镜重叠 300ms（在时间轴上 Sprite end 比下一镜 start 大 0.3s）

## 2.5 Chrome 元素（贯穿全片）

这些是 **持续在画面里的小东西**，提供「这是一支完整的片子」的感觉。

**Chrome A · top-left · capability counter（05.3-22.5s，SHOT 04 入场、SHOT 10 退场）**

```
   ┌─────────────┐
   │  ●  CAPABILITY·01  │     pulse dot (terracotta) + label
   │  ●○○○○○     │     6-dot progress (filled = current)
   └─────────────┘
```

- 字体：JetBrains Mono 12px，letter-spacing 0.24em
- 颜色：Ink for label, Terracotta for current dot, Mica for upcoming dots
- 动画：每次切 scene 时，下一个 dot 从空心 → 实心（500ms expoOut）

**Chrome B · top-right · version chip（04.5-30s，SHOT 03 中浮现）**

```
   ╔═════════════════════════╗
   ║ ● HUASHU-MD-HTML · v2.0 ║
   ╚═════════════════════════╝
```

- 字体：JetBrains Mono 13px Bold，letter-spacing 0.22em
- 颜色：Terracotta dot + Ink label
- 入场：04.5s 时整体 fade-in 600ms
- pulse dot：每 4 秒做一次极弱呼吸（opacity 1 → 0.6 → 1, 1500ms ease-in-out）

**Chrome C · bottom-center · timeline ticker（09.8-22.5s，SHOT 05 入场、SHOT 10 退场）**

```
   any→md  ━━━━●━━━━━━━━━━━━  md→html  ─  html→md  ─  md→docx  ─  md→pdf  ─  md→epub
```

- 字体：JetBrains Mono 11px，letter-spacing 0.18em
- 当前 capability 用 Terracotta + bold，其他用 Smoke
- 一条横线连接 6 个名字，进度点（●）随时间从左滑到右
- 入场：09.8s 时整条 fade-in 500ms

**Chrome D · bottom-right · watermark（SHOT 04 起持续；SHOT 01-02 全部 chrome 隐藏）**

```
   CREATED BY HUASHU-DESIGN
```

- 字体：JetBrains Mono 10px，letter-spacing 0.24em
- 颜色：rgba(26,26,26,0.32)
- 完全静态，不动

**Chrome E · 极淡 paper texture（0-30s，从 SHOT 01 起）**

- SVG 噪点 + 极慢的 0.3% scale 呼吸
- opacity ≤ 0.04
- 录像时几乎看不见，但能让画面有「呼吸」

## 2.6 音频系统

### BGM 走向（30 秒分段曲线）

强度随层级叠加单调爬升：room tone 打底 → piano 单音累积 → arpeggio 拾起节奏 → cello 给重量 → sub-kick 建立 pulse → 弦乐 swell 到 27.2s 全片最响 → sustain → 29s 起 decay 到静默。climax 不在最后一秒，最后一秒是残响。

**层级（强度变化由 envelope 控制，入场时间与分镜 AUDIO 字段一致）**：

- **L0 · Room tone**（00-30s）：极弱 background noise，给画面「不死寂」的呼吸感
- **L1 · Piano single note**（01.5s 起）：单一钢琴音逐个敲击累积（01.5 / 03.0 / 04.2s…）
- **L2 · Piano arpeggio**（05.0s 起）：钢琴琶音入场，给「拾起节奏」的感觉
- **L3 · Cello drone**（09.0s 起）：低频弦乐铺底，给「重量」
- **L4 · Pulse**（18.0s 起）：极弱 sub-kick，4/4 节奏（不是 dance beat，是 cinematic pulse）；23.5s 停一拍制造 sudden silence
- **L5 · String swell**（22.0s 起 swell）：整组弦乐 swell up，24.5s 到 -6dB、27.2s 全片最响 -4dB 后 sustain
- **L6 · Decay + reverb tail**（29.0-30.0s）：所有层级 decay，留下钢琴 + reverb

**风格目标**：Max Richter 的 *On the Nature of Daylight* + Ólafur Arnalds 的 *Re:member* + Jóhann Jóhannsson 的 *Orphée*

### SFX 字典

```
Cue                          时间        类型               音量
────────────────────────────────────────────────────────────────────
keyboard click               02.20-02.85 keypress × 13     -18dB（每次 30ms）
cursor blink                 01.50-03.00   subtle tick        -28dB
md morph swell               03.00-03.20   soft whoosh + bloom -16dB
file card whoosh × 6         05.60-07.60   short whoosh       -20dB（每次 200ms）
absorb / ink drop             07.60   "absorb" splash    -16dB
paper rustle                 07.60-09.40（tagline / card 入场）   paper turn         -22dB
chime: capability 02 →        09.0       single chime tone  -18dB
chime: capability 03 →        12.0       single chime tone  -18dB
chime: capability 04 →        15.0       single chime tone  -18dB
chime: NEW (05)               17.70       double chime + glow -14dB
chime: NEW (06)               20.70       double chime + glow -14dB
build sweep                  23.50-24.00   ascending sweep    -10dB
impact (slogan ONE)          24.20        deep impact         -8dB
impact (slogan SIX)          26.50        deep impact         -8dB
pen flourish                 26.00 / 27.80   pen on paper        -22dB
final stamp / sign-off       29.40   ink stamp           -14dB
```

**SFX 频段隔离**（防止互相打架）：
- BGM 占低频 (40Hz-2kHz)
- SFX whooshes / chimes 占中高频 (2kHz-8kHz)
- SFX impacts 占低频 sub (40Hz-120Hz) — 与 BGM cello 重叠但 BGM 同时 duck -3dB

## 2.7 反 AI slop 自检表（per-shot）

每一镜在执行前必须过这个 checklist：

```
□  没有紫色（任何饱和度）
□  没有圆角卡片 + 左 border accent 的组合（除了 destination card 的诚实 mica border）
□  没有 emoji 作为图标
□  没有 SVG 画的人物 / 抽象人形
□  没有未在 §2.1 色板里的颜色
□  没有 Inter / Roboto / Arial 作为 display
□  字距、行高、字号都来自 §2.2 字体系统（没有「凭手感」加的值）
□  vertical position 是 8 的倍数（除了刻意的视觉理由）
□  赤陶橙在本镜占画面 < 10%
□  这一镜有至少一处「pause 暂停时值得截图」的细节（120% 签名）
□  上一镜到这一镜的过渡是 cross-dissolve + scale，不是硬切
□  本镜结束时为下一镜做了视觉「让位」（不是「全画面填满到最后」）
```

---
