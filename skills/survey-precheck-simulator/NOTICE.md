# NOTICE — survey-precheck-simulator

来源 zhguichen/Sim-Persona-Skill，MIT License 实读（Copyright (c) 2026 design-flow contributors），LICENSE 随附。工作流与参考文件为原仓方法文档随装；主 SKILL.md 为中文蒸馏改写。

窄增量：问卷预调研全链——问卷设计/规范化（每题补 construct_measured）→ 从问卷反推人群 → 行为机制映射（TAM/TPB/损失厌恶等机制库，含证伪探针）→ 任务摩擦映射（十维）→ 合成受访者生成 → 隔离模拟作答 → 结果分析；与已装 survey-design（只做问卷设计）、prospect-panel-simulator（测对外内容）、customer-simulation（通用合成面板）分工不同。

脚本已审：scripts/analyze.py、select_respondents.py、validate_run.py 仅用 Python 标准库（argparse/json/statistics/collections/pathlib/random），本地 JSON/JSONL 处理，无联网、无凭证、无 API；py_compile 通过。安装不等于运行，只在用户提供的本地 run 目录上运行。

纪律：全部输出必须标注合成样本/合成记录数/场景覆盖质量/仅供预调研；simulation_n 是计算预算、scenario_weight 是场景分配权重，二者都不代表真实总体、抽样精度或现实比例；结果变量（满意度/使用意愿/推荐意愿/付费意愿）不得作为 persona 背景、不得以预期方向传入模拟；不得生成逐题预测方向、答案阈值或分数查表；模拟结果绝不作为五店参数、绝不替代真实用户研究；外部数字禁用；门店数据只作参考。
