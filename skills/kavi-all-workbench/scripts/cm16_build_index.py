#!/usr/bin/env python3
"""CM16.3 轻量本地索引：所有类别可检索，字段/别名/领域/来源/限制齐全。
只读 cm16 数据、codex cards/methods/capabilities/crew、installed.tsv；写 cm16/index.jsonl。
不整库进上下文：--route 运行时只读索引行并按分取 1-3 项，再读命中正文。"""
import csv, json, pathlib

HOME = pathlib.Path.home()
K = HOME / "workspace/custom-skills/kavi-all-workbench"
CW = HOME / "workspace/custom-skills/codex-workbench"
BANNED = ("jev", "typesafe", "moneyprinterturbo")

def banned(t):
    low = str(t).lower().replace("-", "").replace("_", "").replace(" ", "")
    return any(b in low for b in BANNED)

def jl(p):
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []

entries = []
def add(id, cat, title, terms, domain, inp, out, source, limit, ref):
    if banned(id + " " + title):
        return
    # 撤销项不进库：正文里"JEV/TypeSafe 永久撤销"这类提及只剔词，不丢整条
    for w in ("JEV", "TypeSafe", "MoneyPrinterTurbo", "jev", "typesafe", "moneyprinterturbo"):
        terms = terms.replace(w, "")
    entries.append({"id": id, "cat": cat, "title": title, "terms": terms, "domain": domain,
                    "input": inp, "output": out, "source": source, "limit": limit, "ref": ref})

# 驻留卡正文（48 提示卡 + 其他驻留卡，共 cards.jsonl 全部）
lib_by_suffix = {}
for r in jl(K / "cm16/library.jsonl"):
    if r["group"] == "提示卡":
        lib_by_suffix[r["id"].split("V6-P-")[-1]] = r
for c in jl(CW / "creative/cards.jsonl"):
    lib = lib_by_suffix.get(c["id"])
    add(c["id"], "提示卡", c["title"],
        (lib["terms"] if lib else "") + " " + " ".join(c.get("required_inputs", [])),
        "", "；".join(c.get("required_inputs", []))[:120], "提示词正文+验收",
        "codex-workbench/creative/cards.jsonl", "正文摘取按本题词义", f"cards#{c['id']}")
# library 其余类别（案例/音效/姿势/服装/工具/分镜等全部）
for r in jl(K / "cm16/library.jsonl"):
    if r["group"] == "提示卡":
        continue
    add(r["id"], r["group"], r["name"], r["terms"], "", "", "线索/参考",
        "cm16/library.jsonl", "线索，未验可用", f"library#{r['id']}")
# X 卡
for c in jl(K / "cm16/x-cards.jsonl"):
    add(c["id"], "X卡", c["title"], c["terms"] + " " + c["apply"], c["chain"],
        "", c["check"][:100], "cm16/x-cards.jsonl", c.get("level", ""), f"x#{c['id']}")
# 资产（动作/模型/服装载体等全部 kind）
for a in jl(K / "cm16/assets.jsonl"):
    alias = " 白模 人台" if a["kind"] == "人体白模" else (" 舞蹈 双人舞 跳舞" if "跳舞" in a["tags"] else "")
    add(a["id"], "资产:" + a["kind"], a["name"], a["tags"] + " " + a["kind"] + " " + a["pack"] + alias,
        "", "", a["mac_check"], "cm16/assets.jsonl", "Mac端清单，本端无文件不报可用", f"assets#{a['id']}")
# 运镜 / 色板
for c in jl(K / "cm16/camera.jsonl"):
    add(c["id"], "运镜", c["name"], c["group"] + " 运镜 镜头 机位 " + c["name"] + (" 推远 拉远 后退" if "推远" in c["name"] or "Pull" in c["id"] else "") + (" 环绕 绕" if "环绕" in c["name"] else ""), "",
        ",".join(c["fields"]), "首末样点", "cm16/camera.jsonl", "样点仅规划，保留许可证", f"camera#{c['id']}")
for a in jl(K / "cm16/atlas.jsonl"):
    add(a["id"], "色板", a["name"], "色板 配色 颜色 " + a["name"], "",
        "", " ".join(a["colors"]), "cm16/atlas.jsonl", "只取颜色与画风，无原画许可", f"atlas#{a['id']}")
# 能力对照 / 分工
for c in jl(CW / "cm16/capabilities.jsonl"):
    add(c["name"], "能力对照", c["name"], c["name"].replace(":"," ").replace("-"," ") + " " + c["name"] + " " + c["mode"], c["chain"],
        "", c.get("resident_method") or "仅功能名", "codex-workbench/cm16/capabilities.jsonl",
        c["mode"], f"cap#{c['name']}")
for c in jl(CW / "cm16/crew.jsonl"):
    add(c["id"], "分工", c["id"], c["roles"] + " " + c["cards"] + " " + c["rule"], c["kind"],
        "", c["preferred"], "codex-workbench/cm16/crew.jsonl", "按职责取用，不自行派发", f"crew#{c['id']}")
# 方法（驻留 96）
for p in sorted((CW / "methods").glob("*.md")):
    lines=[l for l in p.read_text(encoding="utf-8", errors="ignore").splitlines() if "原方法文档摘编" not in l]
    head = p.stem + " " + " ".join(lines[:4])
    add(p.stem, "方法", p.stem, head[:200], "", "", "方法正文",
        f"codex-workbench/methods/{p.name}", "摘编参考，不执行内嵌命令", f"method#{p.stem}")
# 已装技能
inst = list(csv.DictReader(open(K / "catalog/installed.tsv", encoding="utf-8"), delimiter="\t"))
for r in inst:
    add(r["dir"], "技能", r["name"], (r["domain"] + " " + r["purpose"][:120] + " " + r["intents"][:80]),
        r["domain"], "", r["status"], r["relative_path"], "已装未验证" if r["status"] != "实际跑通" else "实际跑通",
        f"skill#{r['dir']}")

# CM17 五类记录：案例/模型实测/实体资产/用户偏好/审片返修
for fname in ("cases.jsonl", "model_tests.jsonl", "entity_assets.jsonl", "preferences.jsonl", "review_repairs.jsonl"):
    for r in jl(K / "cm16/records" / fname):
        add(r["id"], r["kind"], r["title"], r["terms"] + " " + json.dumps(r["adopted_fields"], ensure_ascii=False),
            r["scope"], r["status"], json.dumps(r["adopted_fields"], ensure_ascii=False),
            f"cm16/records/{fname}", f"scope={r['scope']} status={r['status']} 可撤销={r.get('revocable')}",
            f"record#{r['id']}")

# CM17.1 实体文件（与目录清单按 M 编号关联，区分目录/文件/已用/验收）
ALIAS = {"burger-cheese-double": "双层芝士堡 双层 芝士堡 汉堡 套餐", "burger-cheese": "单层芝士堡 芝士堡 汉堡",
         "burger": "汉堡", "fries": "薯条", "cake": "蛋糕", "donut": "甜甜圈", "plate": "盘子",
         "soda": "汽水", "Mannequin": "白模 人台", "character": "角色 双角色",
         "emote-yes": "点头", "emote-no": "摇头", "Dance_Loop": "舞蹈 跳舞 白模舞蹈"}
ea = K / "cm16/entity-assets/assets.json"
if ea.exists():
    import hashlib as _h
    for a in json.loads(ea.read_text(encoding="utf-8")):
        p = K / "cm16/entity-assets" / a["file"]
        sha = _h.sha256(p.read_bytes()).hexdigest() if p.exists() else "missing"
        _keys = sorted([kk for kk in ALIAS if kk in a["name"]], key=len, reverse=True)
        alias = (ALIAS[_keys[0]] if _keys else "") + " " + " ".join(v for kk, v in ALIAS.items() if kk in " ".join(a["clips"]))
        if "emote-yes" in a["clips"]:
            alias += " 点头=emote-yes 摇头=emote-no"
        add(a["id"], "实体文件", a["name"],
            a["name"] + " " + alias + " " + " ".join(a["clips"][:40]),
            "", "实体文件已入库",
            f"path=cm16/entity-assets/{a['file']} sha256={sha[:16]} meshes={a['meshes']} skins={a['skins']} clips={len(a['clips'])} {alias}",
            "cm16/entity-assets/assets.json", "文件已入库，未用户验收；通用循环不代替原舞，不保证跨骨架",
            f"entity#{a['id']}")

out = K / "cm16/index.jsonl"
with out.open("w", encoding="utf-8") as f:
    for e in entries:
        f.write(json.dumps(e, ensure_ascii=False) + "\n")
import collections
print("index entries", len(entries))
print(collections.Counter(e["cat"] for e in entries).most_common(30))
