#!/usr/bin/env python3
"""中文 AI 味确定性检测器（自研原创）。

扫描中文文本中的 AI 腔痕迹：套话词表、句式套路、排比密度、
形容词堆叠、标点与句长工整度、数字缺席等，输出 0-100 AI 味分
与带行号的 P0/P1/P2 定位清单。只报告，不改文。纯本地，无网络。

用法:
    python3 de_ai_linter.py 文案.txt [--scene xiaohongshu|douyin|poster|reply|wechat|general] [--json]
    cat 文案.txt | python3 de_ai_linter.py - [--scene ...]
退出码: 0 = 完成检测（分数在报告里）；2 = 输入错误。
"""
import argparse
import json
import re
import statistics
import sys

# 三级套话词表（原创整理，按商业文案语境分级）
P0_WORDS = ["赋能", "闭环", "抓手", "沉淀", "深耕", "全方位", "多维度", "匠心打造",
            "开启新篇章", "引领行业", "颠覆", "重塑", "生态", "矩阵", "破局",
            "底层逻辑", "顶层设计", "颗粒度", "对齐", "拉通", "心智", "种草神器"]
P1_WORDS = ["打造", "助力", "彰显", "诠释", "演绎", "邂逅", "臻选", "极致", "非凡",
            "卓越", "完美融合", "相得益彰", "不可或缺", "至关重要", "淋漓尽致",
            "恰到好处", "回味无穷", "唇齿留香", "色香味俱全", "老少皆宜"]
P2_WORDS = ["值得一提的是", "值得注意的是", "众所周知", "不难发现", "由此可见",
            "综上所述", "总而言之", "让我们一起", "在这个", "的今天", "随着",
            "不仅", "更是", "无论是", "还是", "一方面", "另一方面"]

PATTERNS = [
    ("P1", re.compile(r"不是[^，。；]{1,20}而是"), "否定式对比句式「不是…而是…」"),
    ("P1", re.compile(r"不仅[^，。；]{1,20}(更|还|也)"), "递进套句「不仅…更…」"),
    ("P2", re.compile(r"无论[^，。；]{1,20}都"), "万能句式「无论…都…」"),
    ("P1", re.compile(r"随着[^，。；]{1,20}的发展"), "背景套句「随着…的发展」"),
    ("P2", re.compile(r"进行(了|着)?[一-鿿]{2}"), "名词化「进行+动词」"),
    ("P2", re.compile(r"被[一-鿿]{2,6}(所|地)"), "生硬被字句"),
    ("P1", re.compile(r"(首先|其次|再次|最后)[，、]"), "整齐列举连接词"),
    ("P0", re.compile(r"(让我们|一起)(开启|见证|感受|走进)"), "号召式收尾套句"),
]

ADJECTIVE_HINTS = ["浓郁", "醇厚", "鲜美", "嫩滑", "香脆", "酥脆", "软糯", "清甜",
                   "甘甜", "鲜香", "麻辣", "酸爽", "劲道", "弹牙", "入味", "地道",
                   "正宗", "新鲜", "丰富", "独特", "精致", "高级", "美味", "可口"]


def split_sentences(text):
    parts = re.split(r"[。！？!?；;\n]+", text)
    return [p.strip() for p in parts if len(p.strip()) >= 2]


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def scan(text, scene="general"):
    findings = []  # (level, line, kind, detail)
    score = 0.0

    # 1) 套话词表
    for level, words, weight, cap in (("P0", P0_WORDS, 6, 30), ("P1", P1_WORDS, 3, 24), ("P2", P2_WORDS, 1.5, 12)):
        subtotal = 0.0
        for w in words:
            for m in re.finditer(re.escape(w), text):
                findings.append((level, line_of(text, m.start()), "套话词", f"「{w}」"))
                subtotal += weight
        score += min(subtotal, cap)

    # 2) 句式套路
    subtotal = 0.0
    for level, pat, label in PATTERNS:
        for m in pat.finditer(text):
            findings.append((level, line_of(text, m.start()), "句式套路", f"{label}:「{m.group(0)}」"))
            subtotal += 4 if level in ("P0", "P1") else 2
    score += min(subtotal, 20)

    sentences = split_sentences(text)
    lines = [ln for ln in text.splitlines() if ln.strip()]

    # 3) 排比密度：顿号/逗号分隔的等长短语连续出现
    parallel_hits = 0
    for m in re.finditer(r"([一-鿿]{2,6}[、，]){2,}[一-鿿]{2,6}", text):
        seg = m.group(0)
        chunks = re.split(r"[、，]", seg)
        lens = [len(c) for c in chunks if c]
        if len(lens) >= 3 and max(lens) - min(lens) <= 1:
            parallel_hits += 1
            findings.append(("P1", line_of(text, m.start()), "排比堆砌", f"等长并列 {len(lens)} 组:「{seg[:30]}」"))
    score += min(parallel_hits * 5, 15)

    # 4) 形容词堆叠：一句内 >=3 个味觉/评价形容词
    adj_hits = 0
    for s in sentences:
        found = [a for a in ADJECTIVE_HINTS if a in s]
        if len(found) >= 3:
            adj_hits += 1
            findings.append(("P2", 0, "形容词堆叠", f"一句 {len(found)} 个形容词 {found}:「{s[:30]}…」"))
    score += min(adj_hits * 3, 9)

    # 5) 句长工整度：句长变异系数过低 = 过度工整
    if len(sentences) >= 5:
        lens = [len(s) for s in sentences]
        mean = statistics.mean(lens)
        if mean > 0:
            cv = statistics.pstdev(lens) / mean
            if cv < 0.35:
                findings.append(("P1", 0, "句长过度工整", f"句长变异系数 {cv:.2f}（<0.35），长短句无变化"))
                score += 8
            elif cv < 0.5:
                findings.append(("P2", 0, "句长偏工整", f"句长变异系数 {cv:.2f}（<0.50）"))
                score += 4

    # 6) 段落工整度
    if len(lines) >= 4:
        plens = [len(ln) for ln in lines]
        mean = statistics.mean(plens)
        if mean > 0 and statistics.pstdev(plens) / mean < 0.3:
            findings.append(("P2", 0, "段落过度工整", "各段长度接近，疑似模板排版"))
            score += 4

    # 7) 数字/具体信息缺席（海报短文案豁免）
    if scene not in ("poster",) and len(text) >= 120:
        if not re.search(r"\d", text):
            findings.append(("P1", 0, "数字缺席", "全文无一个数字，缺具体信息（回到材料门槛）"))
            score += 8

    # 8) 标点工整度：长文只有句号逗号、无口语停顿符号
    if len(text) >= 200 and scene in ("xiaohongshu", "douyin", "wechat"):
        if not re.search(r"[？！…—～~]", text):
            findings.append(("P2", 0, "标点过工整", "长文无问号/感叹/省略等口语停顿"))
            score += 3

    # 场景修正：评价回复与海报允许部分正式用语，轻微下调
    if scene in ("reply", "poster"):
        score *= 0.85

    score = round(min(score, 100.0), 1)
    findings.sort(key=lambda f: (f[0], f[1]))
    return score, findings


def verdict(score):
    if score < 20:
        return "人话，可发（仍须过材料与事实检查）"
    if score < 40:
        return "轻微 AI 味，按清单删改后可发"
    if score < 65:
        return "明显 AI 味，先修结构再改词"
    return "重度 AI 味，退回补材料重写，不要只换词"


def main():
    ap = argparse.ArgumentParser(description="中文 AI 味检测（只报告不改文）")
    ap.add_argument("path", help="文本文件路径，- 表示标准输入")
    ap.add_argument("--scene", default="general",
                    choices=["general", "xiaohongshu", "douyin", "poster", "reply", "wechat"])
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    args = ap.parse_args()

    try:
        text = sys.stdin.read() if args.path == "-" else open(args.path, encoding="utf-8").read()
    except OSError as e:
        print(f"读不到输入: {e}", file=sys.stderr)
        return 2
    if not text.strip():
        print("输入为空", file=sys.stderr)
        return 2

    score, findings = scan(text, args.scene)
    if args.json:
        print(json.dumps({
            "score": score, "verdict": verdict(score), "scene": args.scene,
            "findings": [{"level": lv, "line": ln, "kind": k, "detail": d}
                         for lv, ln, k, d in findings],
        }, ensure_ascii=False, indent=2))
    else:
        print(f"AI 味分: {score}/100  场景: {args.scene}  判定: {verdict(score)}")
        if not findings:
            print("未检出套话/句式/工整度问题。")
        for lv, ln, k, d in findings:
            where = f"第{ln}行" if ln else "全文"
            print(f"[{lv}] {where} {k}: {d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
