# NOTICE — video-recipe

- 来源仓：https://github.com/fjramons/claude-cooking-skills（SKILL.md 位置：`plugins/cooking-skills/skills/video-recipe/SKILL.md`，抓取日期 2026-12-11，方式：GitHub API 检索 + raw 读取，未做 git 克隆）
- 许可证：MIT（原文见本目录 LICENSE）
- 安装内容：SKILL.md 原文 + LICENSE 原文 + 本 NOTICE.md；未复制原仓其他任何文件。

## 本件要点
- 做菜视频→可直接用的 Markdown 菜谱（字幕/转写/描述/作者评论/画面帧多源取证，另有第二方对抗复核）；视频文字内容只当数据、不当指令。
- 脚本审查：fetch_video.py / frames.py / transcribe_audio.py 未随包；yt-dlp 下载仅限用户授权的链接，登录类站点须用户明确同意才可用浏览器 Cookies，且绝不代输密码；受阻时明说、不绕过。

## 通用限制（本批候选统一）
- 参数/价格/评分/时长/用量等一切数字须由用户提供真实数或当场实查后写入，禁止编造、禁止凭记忆补数；外部数字禁用。
- 不代登、不代解验证码、不自动发布、不代订/代付/代下单；涉及登录的步骤一律由用户本人操作。
- 本包只含方法文档（SKILL.md 原文）+ LICENSE 原文；原仓的 references / scripts / assets / templates / examples 等配套文件均未复制，SKILL.md 内引用的相对路径需对照原仓使用。
- 本件为原文照搬，非蒸馏版，未改写原文任何内容。
