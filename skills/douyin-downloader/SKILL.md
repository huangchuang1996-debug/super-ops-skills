---
name: douyin-downloader
description: 从用户提供的抖音分享链接/分享文本解析并下载视频到本地，用于动作拆解、复刻参考与素材分析。Use when the user shares a Douyin link (v.douyin.com) and wants the video extracted/downloaded. Python + requests，无 API key、无登录。
---

# Douyin Video Downloader（本地适配版）

来源：OpenMinis/MinisSkills `douyin-downloader`（MIT，见本目录 LICENSE），2026-12-14 按用户指令安装。
本地适配：只保留链接解析与下载两步；上游的火山引擎 ASR 转写需付费 API，未安装、不用。

## 依赖

- Python 3 + `requests`（本机已装 2.31.0）

## 用法

1. 解析分享链接（跟随短链重定向 → iesdouyin 分享页 `window._ROUTER_DATA` → 播放地址）：

```bash
python3 ~/workspace/custom-skills/douyin-downloader/scripts/parse_douyin.py "<分享文本或链接>"
```

输出 JSON：`video_id`、`title`、`download_url`（`playwm`→`play`）、`raw_url`、分享页地址。

2. 下载：

```bash
python3 ~/workspace/custom-skills/douyin-downloader/scripts/download_video.py "<download_url>" "<输出路径.mp4>"
```

3. 下载后用 `ffprobe` 核时长/画幅/帧率，再抽帧拆解；不要只凭解析成功就报完成。

## 实测与兜底（2026-12-14）

- 2026-12-14 实测链接 `v.douyin.com/zNCKbjofgyk`（视频 7705675226579247089）：分享页 SSR 已不含 `videoInfoRes`，本技能解析失败；`yt-dlp`（已装 `~/workspace/tools/ytdlp-venv`，2026.12.12）报需 fresh cookies。两条本地路线当前都拿不到时，经用户同意可用在线解析网站（如 DownForge 抖音下载页）粘贴链接提取，只发公开链接、不登录不付费不装软件。
- yt-dlp 兜底命令：`~/workspace/tools/ytdlp-venv/bin/yt-dlp --no-playlist -o "source.%(ext)s" "<链接>"`。
- 在线解析站实测（2026-12-14，同一链接，用户已确认权利）：Tiklo（tikloapp.com/douyin-downloader）免注册解析成功并下载 MP4（1024×576、21.08s、3.9MB）；DownForge 解析时强制登录；抖虫 dousnap 免登录次数上限（云 IP 额度已用完）；SnapVidBox 源站宕机（Cloudflare 522）。优先顺序：本地技能 → yt-dlp → Tiklo；其余三家当时不可用，状态会变，用前现测。

## 边界

- 只处理用户明确提供的链接，下载件用于本人的分析/复刻参考，不对外再分发、不冒充原创发布。
- 页面结构变化时解析会失败（找不到 `_ROUTER_DATA` / `videoInfoRes`），如实报告，不换不明来源的解析网站把链接发给第三方。
- 批量抓取、绕过登录/付费/私密内容不在本技能范围。
