---
name: baoyu-markdown-to-html
description: 用本地Bun将Markdown转为公众号友好的内联HTML；处理主题与阅读排版，不创建公众号草稿或发布账号内容。
---

# 长文排版：Codex适配

参考[上游格式/主题/参数](UPSTREAM_SKILL.md)，路径以本技能根目录为基准。默认以当前任务文稿输出同目录的新HTML；保护原稿和已有输出。

```sh
bun <本技能>/scripts/main.ts <当前任务文稿.md> --theme simple --no-mermaid
```

当前已安装脚本依赖并保留bun.lock。默认`--no-mermaid`，不让此排版器通过CDP控制Chrome；需图表时用当前选定的原生/本地可视化能力先生成图片再插入。主题/字号按客户品牌和阅读目标选择，资料足够时不重复确认。不要读取其他客户或其他工具的EXTEND配置。

核对最终HTML中的文字、图片、标题、链接、内联样式与手机可读性。HTML生成只证明本地排版；用户另行授权写公众号草稿或正式发布时转入平台流程并回读。
