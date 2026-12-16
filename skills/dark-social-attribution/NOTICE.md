# NOTICE — dark-social-attribution

来源：sarwarner/dark-social-attribution（Unlicense，公有领域奉献，LICENSE 实读随装）。
方法：无 UTM 时用时间序列信号重建暗社交归因——发帖时间戳对照 Direct 会话异常、品牌搜索抬升、滞后转化，估计 dark lift、响应滞后与置信度，不夸大因果。
脚本已全文审读：仅 Python 标准库（argparse/csv/json/re/statistics/datetime），只读本地 CSV、写本地 JSON，无联网、无凭证。输入含 PII 列（email/ip/user_id）时脚本会报错退出。时区缺失时默认 UTC 并须在报告中标注。
