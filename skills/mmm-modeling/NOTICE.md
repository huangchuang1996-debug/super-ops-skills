NOTICE — mmm-modeling（2026-12-11 数据实验二十轮新装）

来源：afelipeg/Anthropic-Skills-for-enterprise-marketing-os，MIT License（Copyright (c) 2026 Andrés Felipe Gutiérrez Henao / Polanyi），LICENSE 随装。
内容：SKILL.md + references 14 件 + scripts 4 件（acid_test.py、context_resolver.py、data_validator.py、report_generator.py）。
已剔除：原文“Digital media data → Adspirer MCP”整节（MCP 取数面）已删，数据只走用户提供的 CSV/Excel 导出；同仓 Agency Growth OS 的跨技能路由名（media-routing-planner / measurement-incrementality / qbr-generator / client-memory-synthesizer 等）为原文引用，库内对应走 incrementality-ledger、google-ads-measure-incrementality、ads-budget 等已装件。
脚本审查：4 件脚本已审，import 仅 pandas / numpy / json / dataclasses / datetime / sys / warnings / base64 / io，无联网、无读凭证、无 subprocess、无 API Key；py_compile 语法检查通过，未执行建模（环境不保证 pandas 可用）。
纪律：context_layer / diagnostics_benchmarks 中的行业先验、ROI 基准只作方法参考，外部数字禁用，不得作为五店参数或经营结论；MMM 结论须以提升测试（incrementality-ledger）校准，模型数不直接作投放决策；脚本只做本地分析，不运行联网步骤。
