# NOTICE — zach-search-term-analyzer

- 来源：zach22-1999/amazon-skills（MIT License，LICENSE 随附），2026-12-11 电商二十二轮线 1qo 安装。只取其中 `skills/zach-search-term-analyzer` 一件。
- 内容：SKILL.md + references/（3 篇）+ scripts/analyze_search_terms.py + scripts/requirements.txt。脚本已审过：只读用户提供的 Brand Analytics Top Search Terms 报告做本地计算，无网络、无凭证、无 API；`--help` 实测通过。依赖 pandas/numpy/matplotlib/seaborn/openpyxl（本机已验证齐全），缺失时用户自行 pip 安装。
- 使用纪律：只分析用户提供的 BA 报告原始文件；缺失≠零，转化份额缺失单列 B0 不参与象限判定；场景阈值（集中度/满足度/垄断红线/成交系数）为作者实战默认值，须按类目校准；否定词不由本报告自动生成；结论为先验判断，最终以 SQP 与 PPC 数据验证；外部数字禁用。
