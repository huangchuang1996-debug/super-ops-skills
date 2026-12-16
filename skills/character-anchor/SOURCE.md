# 来源与本地适配
- 上游：https://github.com/hechucaixuanzhi/character-anchor-skill （MIT，commit ad91076，2026-12-14 核查安装）
- 未装：agents/openai.yaml、Makefile、characters/mira-vale 演示人物库（只留 examples 说明）
- 本地适配：原文默认 Codex 生图与外部 golden 候选生成；在本机改走 Muse 自身生图，不接外部 API。真人素材须用户确认自有或已授权，consent 未填不晋级 golden 参考。脚本为本地 Python，无网络/API 调用，运行前先审。
