---
name: hyperframes-cli
description: 在已选定HyperFrames工程中执行本地检查、快照、时间线操作和渲染；默认不连接账号、云渲染、反馈或工程上传。
---

# HyperFrames本地执行

命令参数参考[上游CLI说明](UPSTREAM_SKILL.md)及仅当前命令对应reference，路径以本技能根目录为基准。实际命令使用固定本地包装器：
```sh
python3 <CODEX_HOME>/skills/media-ops-router/scripts/hyperframes_local.py check <工程目录> --json
python3 <CODEX_HOME>/skills/media-ops-router/scripts/hyperframes_local.py render <工程目录> -o <当前任务输出.mp4>
```

包装器固定`HYPERFRAMES_NO_TELEMETRY=1`，只提供本地制作相关命令，不运行npx最新版、usage/auth/feedback/events/cloud/publish/capture，不自动启动预览或桌面端。

本机当前固定版本与来源见SOURCE.json和安装报告。官方CLI源码技能与npm运行时可能按各自发布版本记录；先用当前`--help`核参数，不为适配新教程自动升级。

原生浏览器负责用户界面与真实网页采集，HyperFrames的headless浏览器只做当前本地工程的媒体渲染，不复用用户登录态。外部素材/字体按来源和授权选用，客户项目不默认上传服务端。

保留实际错误、警告和缺失；`doctor`退出0不代表ok。渲染后核文件、时长、分辨率与画面，失败不自动改云渲染或发反馈。
