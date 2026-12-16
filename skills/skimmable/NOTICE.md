# NOTICE

来源 weiwenlan/skimmable v0.5.1（2026-12-12 逐文件审查后原版安装，报告 goals/no-api-skills-and-agent-workflow/hidden_files/round-2026-12-12-1409-skimmable.md），MIT（LICENSE 原文随附）。

- scripts/emph.py：Python 3.10+ 纯标准库，无网络、无凭据、无 API/账号/付费；只写 --out 指定文件；taste 规则读 $SKIMMABLE_TASTE 或 ~/.config/skimmable/taste.md，缺省用 references/taste.example.md。
- scripts/render_check.cjs：可选的渲染自查，需 Playwright（未随装、未运行）；只打开本地 file:// 页面截图，删除自己建的临时文件。页面自带外链资源会在浏览器中加载，敏感页面慎用 --base。
- 仓库 assets/ 演示图、evals/、examples/、.claude-plugin/ 未装（非技能本体）。
- 作者盲测分数不作效果证据；强调占比等阈值是该技能的编辑预算，不作五店经营参数。
