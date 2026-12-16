#!/usr/bin/env python3
"""CM16.3 留出测试：从索引自动抽没见过的不同类条目，
自然描述(不带ID，用标题/词组)与精确名/ID各测一轮，报分母/失败/耗时。"""
import importlib.util, json, pathlib, time
BASE = pathlib.Path.home() / "workspace/custom-skills/kavi-all-workbench"
spec = importlib.util.spec_from_file_location("sc", BASE / "scripts/search_catalog.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
entries = [json.loads(l) for l in (BASE / "cm16/index.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
cats = {}
for e in entries:
    cats.setdefault(e["cat"], []).append(e)
log, nat_fail, exact_fail, nat_n, exact_n = [], [], [], 0, 0
t0 = time.time()
for cat in sorted(cats):
    pool = cats[cat]
    # 自动留出：每类取步长抽样 3 条（非固定题目，索引更新则样本随之变）
    step = max(1, len(pool) // 3)
    samples = [pool[i] for i in range(step // 2, len(pool), step)][:3]
    for e in samples:
        natural = (e["title"] + " " + " ".join(e["terms"].split()[:4])).strip()
        natural = natural.replace(e["id"], "").strip()
        got = m.cm16_search(natural, "", limit=3)
        nat_n += 1
        ok = any(g["id"] == e["id"] and g["cat"] == cat for g in got)
        if not ok:
            nat_fail.append(f"{cat}/{e['id']} q={natural[:40]} got={[g['id'] for g in got]}")
        got2 = m.cm16_search(e["id"], "", limit=3)
        exact_n += 1
        ok2 = any(g["id"] == e["id"] for g in got2)
        if not ok2:
            exact_fail.append(f"{cat}/{e['id']} got={[g['id'] for g in got2]}")
        log.append(f"{cat} | {e['id']} | 自然:{'PASS' if ok else 'FAIL'} | 精确ID:{'PASS' if ok2 else 'FAIL'} | q={natural[:50]}")
elapsed = time.time() - t0
log.append(f"汇总 自然描述 {nat_n-len(nat_fail)}/{nat_n} 精确ID {exact_n-len(exact_fail)}/{exact_n} 耗时{elapsed:.1f}s 类别{len(cats)} 索引{len(entries)}")
log.append("自然失败: " + ("; ".join(nat_fail) or "无"))
log.append("精确失败: " + ("; ".join(exact_fail) or "无"))
out = BASE / "cm16-stage2/holdout-output.txt"
out.write_text("\n".join(log) + "\n", encoding="utf-8")
print("\n".join(log[-3:]))
