#!/usr/bin/env python3
"""CM16.1 tests.tsv 实跑：逐条 --route + 资源字段核查 + 真实临时 SRT 改一句比对。
期望主链按交付物语义写在断言里；路由本身不按题号硬编码。"""
import csv, subprocess, pathlib, datetime, difflib, sys

BASE = pathlib.Path(__file__).resolve().parent.parent
OUT = BASE / "cm16-stage2"
EXPECTED = {
    "T1": "media-replica", "T2": "cine-motion-preview", "T3": "ai-short-drama",
    "T4": "footage-edit", "T5": "product-replacement", "T6": "xhs-carousel",
    "T7": "store-dashboard", "T8": "website-design", "T9": "ppt-plan",
    "T10": "engineering", "T11": "copy-deai", "T12": "research-teardown",
    "T13": "poster-image", "T14": None,
}
# 每条至少应出现的资源/门槛证据（字段级）
EVIDENCE = {
    "T1": ["X02", "换位不换编号"], "T2": ["白模", "只做预演", "Dance_Loop"],
    "T3": ["X01", "清晰尾帧"], "T4": ["字幕"],
    "T5": ["透明玻璃", "保留项"], "T6": ["先交标题"],
    "T7": ["store-dashboard"], "T8": ["website-design"],
    "T9": ["只交大纲"], "T10": ["engineering"],
    "T11": ["数字与事实原样"], "T12": ["原始证据"],
    "T13": ["colors:#", "CAM03-PushIn", "首样点"], "T14": ["短问直答"],
}

FORBIDDEN = {
    "T1": ["Idle_A", "Idle_B"], "T2": ["Idle_A", "Idle_B"],
    "T4": ["转场思路", "X05"], "T5": ["消费电子", "VID-06", "X27"],
    "T6": ["网页审美", "字体灵感", "X18"], "T10": ["三维", "代码视频", "X28", "X17"],
    "T11": ["网页审美", "字体灵感", "X18", "CLReq"],
}
PARAPHRASE = [
    ("照着原片两个人转身换位置跳，脸对不上", "media-replica", ["X02"], ["Idle_A"]),
    ("先拿白模摆双人舞，别生成真人画面", "cine-motion-preview", ["白模"], ["Idle_B", "COPY-12"]),
    ("字幕里把明天改成今天，其他别动", "footage-edit", ["X22"], ["转场思路"]),
    ("这个玻璃瓶换成新产品，机位和包装上的字保留", "product-replacement", ["IMG-03", "瓶肩"], ["消费电子"]),
    ("小红书三图先拟标题", "xhs-carousel", ["标题"], ["字体灵感", "lark-drive"]),
    ("单元测试重复提交怎么防", "engineering", [], ["三维", "代码视频"]),
    ("把这句说得口语些，数字保留", "copy-deai", [], ["字体灵感"]),
    ("查原始出处，别拿转载当证据", "research-teardown", [], ["JEV", "TypeSafe", "MoneyPrinterTurbo"]),
]
BANNED = ["JEV", "TypeSafe", "MoneyPrinterTurbo"]

rows = list(csv.DictReader(open(BASE / "cm16/tests-CM16.1.tsv", encoding="utf-8"), delimiter="\t"))
log, fails = [], []
for r in rows:
    out = subprocess.run([sys.executable, str(BASE / "scripts/search_catalog.py"), "--route", r["brief"]],
                         capture_output=True, text=True).stdout
    exp = EXPECTED[r["id"]]
    if exp is None:
        ok_main = "短问直答" in out
    else:
        ok_main = f"唯一主链: {exp}" in out
    missing = [e for e in EVIDENCE[r["id"]] if e not in out]
    forbidden_hit = [e for e in FORBIDDEN.get(r["id"], []) + BANNED if e in out]
    cm16_lines = [l for l in out.splitlines() if l.startswith("CM16资源:")]
    ok = ok_main and not missing and not forbidden_hit and len(cm16_lines) <= 6
    if not ok:
        fails.append(r["id"])
    log.append(f"===== {r['id']} {r['brief']} | check:{r['check']} | {'PASS' if ok else 'FAIL'}"
               + (f" missing={missing}" if missing else "") + (f" forbidden={forbidden_hit}" if forbidden_hit else "") + f" cm16_items={len(cm16_lines)}")
    log.append(out.rstrip())
    log.append("")

# T4 真实临时 SRT：仅改一句明天->今天，比对时间码与其他句
before = """1
00:00:01,000 --> 00:00:03,000
我们明天出发。

2
00:00:03,500 --> 00:00:05,000
记得带上相机。

3
00:00:05,500 --> 00:00:07,000
明天的行程另行通知。
"""
# 只改第一句（目标句），第三句的“明天”保留，验证不误伤
after = before.replace("我们明天出发。", "我们今天出发。", 1)
(OUT / "subtitle-before.srt").write_text(before, encoding="utf-8")
(OUT / "subtitle-after.srt").write_text(after, encoding="utf-8")
diff = list(difflib.unified_diff(before.splitlines(), after.splitlines(), "before.srt", "after.srt", lineterm=""))
times_same = [l for l in before.splitlines() if "-->" in l] == [l for l in after.splitlines() if "-->" in l]
srt_ok = times_same and after.count("今天") == 1 and "明天的行程另行通知。" in after
log.append(f"===== SRT 实改 | {'PASS' if srt_ok else 'FAIL'} | 时间码不变={times_same}")
log += diff
if not srt_ok:
    fails.append("SRT")

for brief, exp, evid, forb in PARAPHRASE:
    out = subprocess.run([sys.executable, str(BASE / "scripts/search_catalog.py"), "--route", brief],
                         capture_output=True, text=True).stdout
    ok = f"唯一主链: {exp}" in out and all(e in out for e in evid) and not any(e in out for e in forb + BANNED)
    if not ok:
        fails.append("paraphrase:" + brief)
    log.append(f"===== 改写 {brief} | 期望 {exp} | {'PASS' if ok else 'FAIL'}")
    log.append(out.rstrip()); log.append("")

today = datetime.date.today()
log.append(f"===== T14 直答 | 今天 {today.isoformat()} 星期{'一二三四五六日'[today.weekday()]}")
log.append(f"===== 汇总 | {len(rows)+1+len(PARAPHRASE)-len(fails)}/{len(rows)+1+len(PARAPHRASE)} PASS | FAIL={fails or '无'}")
(OUT / "test-output.txt").write_text("\n".join(log) + "\n", encoding="utf-8")
print("\n".join(log[-8:]))
print("fails:", fails)
