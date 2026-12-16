# NOTICE — remotion-mashup-video（蒸馏版）

- 来源仓：clawgeek/remotion-mashup-video（分支 main，2026-12-11 读取）
- 许可：MIT（LICENSE 原文随附）
- 安装内容：SKILL.md 蒸馏版 + LICENSE 原文。脚本未随装。
- 蒸馏说明（剔除内容）：原文两节已整节删除——①「YouTube 嗅探下载（yt-dlp，含 403 破解）」（含 `--extractor-args youtube:player_client=tv_android` 破解 403 与 `--cookies-from-browser` 浏览器 cookie 读取）；②「VLM 自动标重点（aiping Qwen3-VL）」（含 `AIPING_API_KEY` 环境变量调用的 OpenAI 兼容接口）。另删触发词中的 VLM/嗅探下载表述，30 秒模板一节的素材表述改为“自有/已授权本地片段”。其余内容（Remotion 混剪结构、fade 渐变转场、关键词聚焦标记、双语字幕、数据驱动改片、30 秒讲解模板、交付与边界）为原文照搬。合规守卫（仅 CC/授权/自有内容、附出处）保留。
- 脚本审查：`skills/remotion-mashup-video/scripts/extract_frames.py`（本地 ffmpeg 抽帧）仅服务于已剔除的 VLM 环节，未随装；`pipeline_template.py` 未审查。Remotion 工程依赖经 npm 安装（本地渲染包，无账号、无密钥）。
- 定位：Remotion 代码化混剪方法（零碎片段→fade 转场+关键词聚焦+双语字幕），区别于已装 editing-montage（通用剪辑）与 ugc-montage（UGC 蒙太奇）。
## 使用限制（大脑统一纪律）
- 参数须用户给真实数：涉及价格、时长、数量、效果等数字一律以用户提供的真实数为准，禁止编造、禁止引用外部数字。
- 外部数字禁用：不得把网上案例的 GMV/播放量/转化率当作本店数据或承诺。
- 不代登、不自动发布：不代用户登录任何账号，不自动向任何平台发布内容；发布动作一律由用户本人执行。
- 素材合规：只用自有或已获授权的素材；引用他人素材须附出处与授权声明。
