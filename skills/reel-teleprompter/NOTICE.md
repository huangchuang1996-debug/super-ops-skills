# NOTICE — reel-teleprompter

- 来源：Umlahelp/reel-teleprompter（MIT OR Apache-2.0 双许可），2026-12-11 内容创作重点加强线 C2 第四批安装。
- LICENSE 原文见本目录 LICENSE（MIT）与 LICENSE-APACHE（Apache-2.0）；第三方组件许可见 THIRD_PARTY_NOTICES.md 与 app/vendor/ 下各 LICENSE。
- 只装无 API、无账号、无付费的方法与本地应用；应用为纯浏览器本地运行，不上传、不联网。
- 安装范围：SKILL.md、THIRD_PARTY_NOTICES.md、app/（单页录制器：提词器 + 摄像头/屏幕录制 + 抠像 + 降噪 + 绘图 + 悬浮预览，及 vendor/ 下 mediapipe、noise、pdfjs  bundle）。
- 运行方式：python3 -m http.server 绑 127.0.0.1 本地起服，浏览器开 http://127.0.0.1:8777/app.html；摄像头与麦克风只在 localhost/HTTPS 下可用。手机遥控须走托管版 Cloudflare 中继，本地版默认隐藏——src/worker.js 与 wrangler.jsonc 未装。
- 未装：package.json、package-lock.json、根 README.md、src/worker.js、wrangler.jsonc。
- 用途：口播提词录制一体机——边看提词边录 Reels/Shorts/TikTok（9:16 默认），支持屏幕+人脸、抠像、PDF 讲稿背景。
