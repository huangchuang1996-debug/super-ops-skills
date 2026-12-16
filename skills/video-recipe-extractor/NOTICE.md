# NOTICE — video-recipe-extractor

- 来源仓：https://github.com/cloudwallker/video-recipe-extractor-skill（SKILL.md 位置：`SKILL.md`，抓取日期 2026-12-11，方式：GitHub API 检索 + raw 读取，未做 git 克隆）
- 许可证：MIT（原文见本目录 LICENSE）
- 安装内容：SKILL.md 原文 + LICENSE 原文 + 本 NOTICE.md；未复制原仓其他任何文件。

## 本件要点
- 做菜视频→证据驱动的菜谱长图：主图须为真实视频帧，用量沿用视频原话，无具体用量时省略、不补克数/人数/时长。
- 脚本审查：原仓脚本 prepare_video.py / render_recipe.py 未随包；SKILL.md 明确不需要额外模型 API 密钥，不默认读浏览器 Cookies、不绕过访问限制；yt-dlp 仅处理用户有权处理的自有/授权视频。

## 通用限制（本批候选统一）
- 参数/价格/评分/时长/用量等一切数字须由用户提供真实数或当场实查后写入，禁止编造、禁止凭记忆补数；外部数字禁用。
- 不代登、不代解验证码、不自动发布、不代订/代付/代下单；涉及登录的步骤一律由用户本人操作。
- 本包只含方法文档（SKILL.md 原文）+ LICENSE 原文；原仓的 references / scripts / assets / templates / examples 等配套文件均未复制，SKILL.md 内引用的相对路径需对照原仓使用。
- 本件为原文照搬，非蒸馏版，未改写原文任何内容。
