---
name: product-mockup
description: "产品样机与展示：实物商品/包装的写实场景图（生活化布景、包装、卖点标注、前后对比、电商主图），以及用 HTML/CSS 给真实截图套上像素级精确的设备框（手机、笔记本、浏览器窗口），不重绘截图本身，文字、图标、版式原样保留。覆盖 3D CSS 透视、生活化布景、卖点标注、前后对比、多设备组合。Use when the user says create a product mockup, device mockup, phone mockup, laptop mockup, product showcase, screenshot mockup, app preview, product presentation, mockup design, 样机, 设备框, 产品展示, 效果图."
license: MIT
metadata:
  author: ArnavPuri
  source: ArnavPuri/designskills (skills/product-mockup)，蒸馏改编版
  version: "1.0.0"
---

# 产品样机设计 · Product Mockup Design

做专业的产品样机与展示。两条路：

- **实物商品**：商品照片 + 提示词 → 写实布景、包装、生活化镜头（用用户已授权的作图工具出图，不走任何厂商 API）。
- **App / 网页截图**：绝不用生成式重绘截图（重绘会改文字、图标和版式），而是把**真实截图**套进 CSS 设备框里，再渲染成 PNG；要做写实设备场景时，先生成一块空白屏幕的场景，再用代码把截图合成进去。

> 上游原版默认走 Gemini 3.1 Flash 图片编辑与 `image-generation` 命令行、`graphic-design` 姊妹技能及 `render.mjs` 渲染脚本，**均未随装**。本技能保留方法与 CSS，执行只用 Muse 内置作图能力与用户自己的 HTML→PNG 工具。

## 步骤 1：读设计上下文

1. 先读项目里的品牌上下文文件（如 `.agents/design-context.md`）——品牌色（hex）、字体、风格原型。
2. 没有就用默认回退值，并告诉用户用了默认值。
3. 样机要匹配品牌的设计风格（极简、粗犷、奢华等）。

## 实物商品布景路径

1. 传商品照片并写明「keep the product's shape, colors, label text, and logo exactly as in the reference」。
2. 比例：电商与社媒用 1:1 或 4:5，网页主视觉用 16:9 或 3:2；按精确像素裁切。
3. 读出图并与原商品照片逐项比对：标签文字、Logo、比例、颜色、部件数量必须一致；AI 对商品的「美化」是缺陷，一次只修一个问题。
4. 电商主图一般要求纯白 #FFFFFF 背景、商品占画面约 85%、长边 ≥1000px（放大查看建议 1600+），以上架平台的现行规则为准。

### 示例提示词

- **商品照：** "Place this [product] on a [background description]. Professional product photography style. [lighting]. [additional elements]."
- **设备样机：** "Create a [device type] mockup showing [app/website screenshot]. [angle/perspective] view on a [surface/background]. Soft shadows, [lighting style]. Clean, realistic presentation."
- **包装样机：** "Create a product packaging mockup for [brand]. [box/bottle/bag] with [label design description] on a [background]. Studio lighting, [additional props]. Premium, shelf-ready look."

## 步骤 2：定样机类型

| 类型 | 适合 | 关键技法 |
|------|----------|---------------|
| **设备框** | App / 网页截图 | CSS 设备外壳 |
| **生活化 / 场景** | 商品在环境中 | 背景 + 阴影 |
| **3D 透视** | 动态展示 | CSS perspective / transform |
| **前后对比** | 改造效果 | 分屏对比 |
| **卖点标注** | 突出卖点 | 引线 + 标签 |
| **包装** | 实物包装盒 | CSS 3D 盒体 |
| **多设备** | 响应式展示 | 多框组合 |
| **截图框** | 干净的截图展示 | 窗口铬 + 阴影 |

## 步骤 3：设备样机框

### iPhone / 智能手机框

```css
.phone-mockup {
  position: relative; width: 280px; height: 572px; background: #1a1a1a;
  border-radius: 40px; padding: 12px;
  box-shadow: 0 0 0 2px #333, 0 0 0 4px #1a1a1a, 0 20px 60px rgba(0,0,0,0.4);
}
.phone-mockup .screen { width: 100%; height: 100%; border-radius: 30px; overflow: hidden; background: #fff; position: relative; }
.phone-mockup .dynamic-island {
  position: absolute; top: 10px; left: 50%; transform: translateX(-50%);
  width: 100px; height: 28px; background: #000; border-radius: 20px; z-index: 10;
}
.phone-mockup .screen img { width: 100%; height: 100%; object-fit: cover; border-radius: 30px; }
```

### 笔记本 / MacBook 框

```css
.laptop-mockup { position: relative; width: 680px; }
.laptop-screen { background: #222; border-radius: 12px 12px 0 0; padding: 16px 16px 0; position: relative; }
.laptop-screen .screen { width: 100%; aspect-ratio: 16/10; background: #fff; border-radius: 4px 4px 0 0; overflow: hidden; }
.laptop-screen::before { content: ''; position: absolute; top: 6px; left: 50%; transform: translateX(-50%); width: 6px; height: 6px; background: #444; border-radius: 50%; }
.laptop-base { height: 14px; background: linear-gradient(180deg, #ccc 0%, #aaa 100%); border-radius: 0 0 8px 8px; }
```

### 浏览器窗口框

```css
.browser-mockup { width: 800px; border-radius: 8px; overflow: hidden; box-shadow: 0 20px 60px rgba(0,0,0,0.3); }
.browser-chrome { background: #E5E7EB; padding: 10px 16px; display: flex; align-items: center; gap: 8px; }
.browser-dots { display: flex; gap: 6px; }
.browser-dots span { width: 10px; height: 10px; border-radius: 50%; }
.browser-dots span:nth-child(1) { background: #EF4444; }
.browser-dots span:nth-child(2) { background: #F59E0B; }
.browser-dots span:nth-child(3) { background: #22C55E; }
.browser-url { flex: 1; background: #fff; border-radius: 4px; padding: 4px 12px; font-size: 12px; color: #666; }
.browser-content { background: #fff; width: 100%; aspect-ratio: 16/10; overflow: hidden; }
```

## 步骤 4：3D 透视变换

### 等距视角

```css
.isometric-container { perspective: 1200px; display: flex; justify-content: center; align-items: center; padding: 80px; }
.isometric-device { transform: rotateX(12deg) rotateY(-8deg) rotateZ(2deg); transform-style: preserve-3d; transition: transform 0.4s ease; }
.isometric-device:hover { transform: rotateX(5deg) rotateY(-3deg) rotateZ(0deg); }
```

### 悬浮透视

```css
.float-device {
  transform: rotateY(-15deg) rotateX(5deg) translateZ(20px);
  transform-style: preserve-3d; animation: gentleFloat 6s ease-in-out infinite;
}
@keyframes gentleFloat {
  0%, 100% { transform: rotateY(-15deg) rotateX(5deg) translateZ(20px) translateY(0); }
  50% { transform: rotateY(-15deg) rotateX(5deg) translateZ(20px) translateY(-12px); }
}
```

### 多设备堆叠

```css
.device-stack { position: relative; perspective: 1200px; width: 800px; height: 600px; }
.device-stack .phone  { position: absolute; right: 10%; bottom: 5%; z-index: 3; transform: rotateY(-5deg) translateZ(40px); }
.device-stack .laptop { position: absolute; left: 5%; top: 10%; z-index: 1; transform: rotateY(5deg); }
.device-stack .tablet { position: absolute; right: 25%; top: 5%; z-index: 2; transform: rotateY(-3deg) translateZ(20px) scale(0.8); }
```

### 扇形展开

```css
.fan-layout { display: flex; align-items: flex-end; justify-content: center; perspective: 1500px; }
.fan-layout .screen:nth-child(1) { transform: rotateY(25deg) translateX(-30px); }
.fan-layout .screen:nth-child(2) { transform: rotateY(0deg) translateZ(30px); z-index: 2; }
.fan-layout .screen:nth-child(3) { transform: rotateY(-25deg) translateX(30px); }
```

## 步骤 5：生活化背景展示

### 渐变舞台

```css
.product-stage {
  display: flex; align-items: center; justify-content: center; min-height: 600px; padding: 80px;
  background: radial-gradient(ellipse at 50% 120%, rgba(var(--primary-rgb), 0.15) 0%, transparent 60%),
              linear-gradient(180deg, #0F172A 0%, #1E293B 100%);
}
```

### 桌面 / 台面场景

```css
.desk-scene {
  position: relative; background: linear-gradient(180deg, #F8FAFC 0%, #E2E8F0 100%);
  min-height: 600px; display: flex; align-items: flex-end; justify-content: center; padding-bottom: 40px;
}
.desk-scene::before {
  content: ''; position: absolute; bottom: 0; left: 0; right: 0; height: 40%;
  background: linear-gradient(180deg, #E2E8F0, #CBD5E1);
}
.desk-scene .device { position: relative; z-index: 2; filter: drop-shadow(0 20px 40px rgba(0,0,0,0.15)); }
```

## 步骤 6：前后对比

### 滑杆式

```css
.comparison { position: relative; width: 800px; aspect-ratio: 16/9; overflow: hidden; border-radius: 12px; box-shadow: 0 20px 60px rgba(0,0,0,0.2); }
.comparison .before, .comparison .after { position: absolute; inset: 0; }
.comparison .before { z-index: 1; filter: grayscale(50%) brightness(0.9); }
.comparison .after  { z-index: 2; clip-path: inset(0 50% 0 0); }
.comparison .divider { position: absolute; left: 50%; top: 0; bottom: 0; width: 3px; background: #fff; z-index: 3; }
```

### 并排式

```css
.side-by-side { display: grid; grid-template-columns: 1fr 1fr; gap: 24px; align-items: start; }
.side-by-side .label { font-size: 14px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 12px; }
```

## 步骤 7：卖点标注

### 引线标注

```css
.feature-showcase { position: relative; display: flex; align-items: center; justify-content: center; padding: 80px; }
.callout { position: absolute; display: flex; align-items: center; gap: 8px; }
.callout .dot { width: 12px; height: 12px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 0 4px rgba(var(--accent-rgb), 0.2); flex-shrink: 0; }
.callout .line { width: 60px; height: 1px; background: rgba(255,255,255,0.3); flex-shrink: 0; }
.callout .text { font-size: 13px; font-weight: 500; background: rgba(0,0,0,0.4); backdrop-filter: blur(8px); padding: 6px 12px; border-radius: 6px; border: 1px solid rgba(255,255,255,0.1); white-space: nowrap; }
```

### 数字卖点列表

```css
.feature-list { display: flex; flex-direction: column; gap: 20px; }
.feature-item { display: flex; align-items: flex-start; gap: 16px; }
.feature-number { width: 32px; height: 32px; border-radius: 50%; background: var(--primary); color: #fff; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; flex-shrink: 0; }
```

## 步骤 8：包装可视化（3D 盒体）

```css
.product-box { width: 200px; height: 280px; position: relative; transform-style: preserve-3d; transform: rotateX(-12deg) rotateY(-25deg); /* negative X tilt shows the top face */ }
.box-front { position: absolute; width: 200px; height: 280px; background: var(--primary); transform: translateZ(30px); display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 24px; border-radius: 4px; }
/* Box is 200w x 280h x 60d, centered on z=0: front at +30, side at x=200, top at y=0 */
.box-side { position: absolute; left: 0; top: 0; width: 60px; height: 280px; background: color-mix(in srgb, var(--primary) 80%, black); transform: rotateY(90deg) translateZ(170px); /* 170 = width - depth/2 */ }
.box-top { position: absolute; left: 0; top: 0; width: 200px; height: 60px; background: color-mix(in srgb, var(--primary) 90%, white); transform: rotateX(90deg) translateZ(30px); /* 30 = depth/2 */ }
/* Wrap .product-box in a parent with `perspective: 1000px` */
```

## 步骤 9：截图展示

### 干净窗口框

```css
.screenshot-frame { border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.05), 0 20px 60px rgba(0,0,0,0.15); background: #fff; }
.screenshot-frame .chrome { height: 36px; background: linear-gradient(180deg, #F9FAFB, #F3F4F6); display: flex; align-items: center; padding: 0 12px; gap: 6px; border-bottom: 1px solid #E5E7EB; }
.screenshot-frame .chrome .dot { width: 10px; height: 10px; border-radius: 50%; background: #D1D5DB; }
.screenshot-frame img { width: 100%; display: block; }
```

### 旋转截图拼贴

```css
.screenshot-collage { display: flex; padding: 40px; justify-content: center; }
.screenshot-collage .shot:nth-child(1) { transform: rotate(-5deg); z-index: 1; }
.screenshot-collage .shot:nth-child(2) { transform: rotate(0deg) translateY(-10px); z-index: 2; }
.screenshot-collage .shot:nth-child(3) { transform: rotate(5deg); z-index: 1; }
.screenshot-collage .shot { border-radius: 8px; overflow: hidden; box-shadow: 0 10px 30px rgba(0,0,0,0.2); border: 4px solid #fff; }
```

## 质量检查清单

- 设备框看起来真实（比例、阴影、细节正确）
- 阴影自然（柔和、有方向，不均匀一片）
- 3D 变换有合适的透视深度
- 截图内容清晰可见、无拉伸变形
- 舞台 / 背景用了品牌色
- 多设备之间相对缩放正确
- 整体构图把注意力引向商品
- 生成式出图已与原商品照片逐项比对（标签、Logo、形状无改动）
- 设备框里的截图是真实、未改动的界面，与屏幕宽高比一致
- 代码自包含（HTML/CSS 在一个文件里）；渲染成 PNG 后交付前先看一眼 PNG

## 与库内件的分工

- `product-shots-main-image`：电商主图与副图制作；本技能是「把成品图/截图放进展示场景」的后一步，不重叠。
- `brand-visual-system`：品牌风格规范；样机布景的配色与字体读它的 brand.json。
- 只做展示用的营销图、且图里只是顺带出现商品时，用海报/广告类技能，不用本技能。

## 来源

- [ArnavPuri/designskills](https://github.com/ArnavPuri/designskills)（MIT，Copyright (c) 2026 Arnav Puri）：`skills/product-mockup`。上游的 Gemini 图片编辑路径、`image-generation` 命令行、`graphic-design` 姊妹技能依赖与 `render.mjs` 渲染脚本未随装；CSS 方法与检查清单保留，执行改为 Muse 内置作图能力与用户自己的 HTML→PNG 工具。
