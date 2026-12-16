# 抖音直播带货贴片制作 Skill

[![简体中文](docs/language-zh.svg)](README.md)
[![切换到 English](docs/language-en.svg)](README.en.md)

上传商品卖点文档，一句话生成抖音直播间的透明贴片。可指定风格，也可让 Skill 根据商品抽四个方向。每套至少包含一条顶通和四个可独立摆放的小贴片。

## 安装

- **WorkBuddy**：下载 [v1.2.0 的 WorkBuddy ZIP](https://github.com/w2968066/douyin-livestream-overlay-skill/releases/tag/v1.2.0)，在「技能 → 添加技能 → 上传技能」导入。
- **Codex**：克隆或下载仓库，把整个 [`livestream-overlay-design/`](livestream-overlay-design/) 目录放进你的 Codex 技能目录。对话中可用 `$livestream-overlay-design` 调用。

## 一句话开始

上传卖点文档。也可以一并附上直播原图，用于试摆。

**指定风格**

> 根据这份卖点文档，帮我生成直播间贴片，做成复古织标风格。

**直接抽卡**

> 根据这份卖点文档，帮我生成直播间贴片。

省略风格时，默认根据商品选择四个参考方向。指定风格时，四版在同一风格内探索不同版式和轮廓。

## 交付效果

- **独立透明组件**：每组至少五个 RGBA PNG，小贴片可分别缩放和摆放。顶通可见本体宽高比默认不超过 3:1，长条小贴片不超过 5.7:1。
- **有参考可核对**：使用实际查看过的视觉参考，保留参考图及来源记录。按参考核对版式、配色、质感与中文字距。
- **有原图可试摆**：在用户提供的原图上合成整组贴片并输出对比图。只有卖点文档时，先交付透明组件与组件对比图。

贴片的造型和文字由当前环境可用的生图工具生成。可选的去底与透明检查脚本使用 Python、Pillow 和 NumPy。详细规则见 [SKILL.md](livestream-overlay-design/SKILL.md)。

## 开源许可证

[MIT](LICENSE)
