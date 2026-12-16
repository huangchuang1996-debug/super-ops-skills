# NOTICE — editable-design

- 来源：yejy53/editable-design（skills.sh 收录），skills/editable-design 目录，2026-12-12 经 GitHub 连接器只读取回文本件 43 个。
- 许可：Apache License 2.0（LICENSE 原文随装，可商用，保留许可与声明）。第三方：puppeteer-core Apache-2.0；Fontsource 字体包 SIL OFL 1.1；Pillow HPND（见 THIRD_PARTY_NOTICES.md）。
- 未随装：assets/replay/icons/ 7 张 PNG（连接器不回传二进制，replay 图标缺失）；agents/openai.yaml、tests/、pack.sh、scripts/install-font-kit.sh（内含 npm 下载字体步骤，未取用、勿自行联网安装）。
- 依赖未装：scripts 需 Node >=22.12 + puppeteer-core 25.9.0，font-kit 字体包未下载；本轮未运行任何脚本。启用渲染/验证脚本前须先审并经批准装依赖；字体只用 OFL 包内字体，中文物料字体许可仍以 material-license-check 为准。
- 安全核查：SKILL.md 与 scripts 全文扫描无 API Key、无凭据读取、无网络回传（fetch/curl 0 命中）；env 仅浏览器路径类变量。无 API、无账号、无付费。
- 与 exact-layout-poster 分工：本件增量为鼠标可编辑 editor.html、图层爆炸图与 Design Replay 证据页；中文零错字与二维码验真仍走 exact-layout-poster 纪律。
