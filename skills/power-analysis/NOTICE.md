NOTICE — power-analysis（2026-12-11 数据实验二十轮新装）

来源：gaasher/Agent-Loop-Skills（loops/power-analysis），MIT License（Copyright (c) 2026 Gabriel Asher），LICENSE 随装。
内容：SKILL.md + tools/power_sim.py + examples/run.example.yaml。
脚本审查：power_sim.py 已审，Python 标准库 only（argparse / json / random / statistics / sys），无联网、无读凭证、无 subprocess；离线冒烟通过。
范围：只做单次两组比较（两均值 / 两比例）的蒙特卡洛功效模拟 + 有效性检查清单 + 预注册；析因、重复测量、聚类/多层、时序、自适应、生存设计不适用，分析已有数据不适用。
纪律：功效与样本量数字只作设计参考，不作效果承诺；外部数字禁用。
