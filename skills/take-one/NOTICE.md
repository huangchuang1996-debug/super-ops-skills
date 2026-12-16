# NOTICE — take-one

- 来源仓：https://github.com/talsiach/take-one（作者 Tal Siach）
- 许可证：MIT（LICENSE 原文随附；另有 LICENSES/ 与 THIRD_PARTY.md 说明第三方内容）
- 安装内容：SKILL.md、LICENSE、LICENSES/、THIRD_PARTY.md、package.json、references/（32 个方法文档，含 launch-film.md、music-video.md、brand-brief.md 等）、scripts/（全部本地脚本）、assets/（风格画廊、预览图、logo）、examples/INDEX.md。原文照搬，未改写。
- 脚本审查结论：全部本地无害。渲染用 headless Chrome + ffmpeg；vo.py 用本地 whisper-cli + 本地 ggml 模型 + ffmpeg；review-room 服务默认只监听 127.0.0.1；new-canvas-project.sh 会在新建项目目录内执行 `npm install playwright-core`（一次性本地工具安装）；无 API 调用、无凭证读取、无联网上传、无自动发布。
- 限制：
  - 付费路线（Seedance / Kling / Suno / ElevenLabs / Higgsfield 等）只在用户明确同意报价后才可使用，默认走免费代码渲染路线；绝不代付费、绝不代登录。
  - 品牌事实、卖点、数字、价格等参数一律须用户提供真实数；外部数字禁用，不得编造；成片交付前须按 skill 要求做评审与自查。
  - 不自动发布任何内容；成片只交付文件，由用户自行发布。
- 目录名：take-one
