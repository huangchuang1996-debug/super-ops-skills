#!/usr/bin/env python3
"""CM16 第一阶段对账：1668 已装入口 -> 业务链映射（主用/补位/未映射）、别名去重、三处旧计数核对。
只读 catalog/installed.tsv、catalog/routing-catalog.tsv、chains/chains.jsonl、teams/teams.json、
manifest.json、catalog/stats.json；只写 cm16-stage1/ 下对账表与汇总。不联网、不激活/安装任何登记条目。
8942（codex catalog）与后增至 8960 的登记仅作检索面引用，不整包加载。
"""
import csv, json, re, collections, pathlib

BASE = pathlib.Path(__file__).resolve().parent.parent
OUT = BASE / "cm16-stage1"
OUT.mkdir(exist_ok=True)

def rows(p):
    with p.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))

inst = rows(BASE / "catalog/installed.tsv")
rout = rows(BASE / "catalog/routing-catalog.tsv")
chains = [json.loads(l) for l in (BASE / "chains/chains.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
teams = json.loads((BASE / "teams/teams.json").read_text(encoding="utf-8"))
manifest = json.loads((BASE / "manifest.json").read_text(encoding="utf-8"))
stats = json.loads((BASE / "catalog/stats.json").read_text(encoding="utf-8"))

def norm_path(p):
    p = p.strip()
    p = re.sub(r"^~/", "", p)
    p = re.sub(r"^workspace/", "", p)
    return p

def norm_name(s):
    return re.sub(r"[-_\s]", "", s.lower())

# routing 索引：路径 / name / dir-as-name
by_path, by_name = collections.defaultdict(list), collections.defaultdict(list)
for r in rout:
    if r["relative_path"]:
        by_path[norm_path(r["relative_path"])].append(r)
    by_name[r["name"]].append(r)

# 链步骤主用技能 -> 链
step_chains = collections.defaultdict(list)
for c in chains:
    for s in c["steps"]:
        if c["id"] not in step_chains[s["skill"]]:
            step_chains[s["skill"]].append(c["id"])

# 别名组：规范化 name 或 dir 碰撞
alias_groups = collections.defaultdict(list)
for r in inst:
    alias_groups[norm_name(r["name"])].append(r)
alias_of = {}
for key, grp in alias_groups.items():
    if len(grp) > 1:
        for r in grp:
            alias_of[r["relative_path"]] = key

out_rows, unmatched, multi = [], [], []
for r in inst:
    methods, hits = [], []
    for cand in [norm_path(r["relative_path"]), "custom-skills/" + r["dir"] + "/SKILL.md"]:
        if cand in by_path:
            methods.append("path"); hits += by_path[cand]; break
    if not hits and r["name"] in by_name:
        methods.append("name"); hits += by_name[r["name"]]
    if not hits and r["dir"] in by_name:
        methods.append("dir-alias"); hits += by_name[r["dir"]]
    # 去重 routing 行（同 id）
    seen, uniq = set(), []
    for h in hits:
        if h["id"] not in seen:
            seen.add(h["id"]); uniq.append(h)
    hits = sorted(uniq, key=lambda h: {"实际跑通":0,"已安装":1}.get(h["status"],2))
    if len(hits) > 1:
        multi.append((r, hits))
    # 主用判定：name 或 dir 出现在任一链 steps
    sc = step_chains.get(r["name"]) or step_chains.get(r["dir"]) or []
    routing_chain = hits[0]["chain"] if hits else ""
    team = hits[0]["team"] if hits else ""
    if sc:
        role = "主用"
    elif routing_chain:
        role = "补位"
    else:
        role = "未映射"
    covered = bool(sc or routing_chain)
    if not covered:
        unmatched.append(r)
    out_rows.append({
        "dir": r["dir"], "name": r["name"], "kind": r["kind"], "status": r["status"],
        "domain": r["domain"], "canonical_path": r["relative_path"],
        "alias_group": alias_of.get(r["relative_path"], ""),
        "match_method": "+".join(methods) or "none",
        "routing_ids": ",".join(h["id"] for h in hits),
        "team": team, "routing_chain": routing_chain,
        "step_chains": ",".join(sc), "role": role,
        "covered": "yes" if covered else "no",
    })

fields = list(out_rows[0].keys())
with (OUT / "CM16-第一阶段对账表.tsv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n"); w.writeheader(); w.writerows(out_rows)

# 别名/多命中/未映射清单
with (OUT / "CM16-未映射与别名.tsv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, delimiter="\t", lineterminator="\n")
    w.writerow(["type", "key", "dir", "name", "kind", "canonical_path", "detail"])
    for key, grp in sorted(alias_groups.items()):
        if len(grp) > 1:
            for r in grp:
                w.writerow(["alias-collision", key, r["dir"], r["name"], r["kind"], r["relative_path"],
                            "同规范化名多入口，canonical 以 relative_path 区分，不合并删除"])
    for r, hits in multi:
        w.writerow(["multi-routing-hit", r["name"], r["dir"], r["name"], r["kind"], r["relative_path"],
                    "; ".join(f"id={h['id']} status={h['status']} chain={h['chain']}" for h in hits)])
    for r in unmatched:
        w.writerow(["unmapped", r["dir"], r["dir"], r["name"], r["kind"], r["relative_path"], "无 routing 链且不在任何链 steps"])

role_c = collections.Counter(r["role"] for r in out_rows)
covered_n = sum(1 for r in out_rows if r["covered"] == "yes")
# 每链主用/补位（补位按 routing_chain 计；主用按 step_chains 计，一技能多链重复计入各链）
chain_primary = collections.Counter()
for r in out_rows:
    for cid in filter(None, r["step_chains"].split(",")):
        chain_primary[cid] += 1
chain_backup = collections.Counter(r["routing_chain"] for r in out_rows if r["role"] == "补位")
routing_chains_used = sorted({r["chain"] for r in rout})
domain_c = collections.Counter(r["domain"] or "(空)" for r in inst)
team_c = collections.Counter(r["team"] or "(无团)" for r in out_rows)

lines = []
lines.append("# CM16 第一阶段对账汇总（2026-12-16）")
lines.append("")
lines.append(f"- 已装入口总数：{len(inst)}（自定义 {sum(1 for r in inst if '自定义' in r['kind'])} + 系统 {sum(1 for r in inst if '系统' in r['kind'])}；状态 已安装 {sum(1 for r in inst if r['status']=='已安装')} + 实际跑通 {sum(1 for r in inst if r['status']=='实际跑通')}）")
lines.append(f"- 已覆盖（有链归属）：{covered_n}；未覆盖：{len(inst)-covered_n}")
lines.append(f"- 角色：主用（在链 steps 中）{role_c['主用']}；补位（仅 routing 分链）{role_c['补位']}；未映射 {role_c['未映射']}")
lines.append(f"- 匹配方式：{dict(collections.Counter(r['match_method'] for r in out_rows))}")
lines.append(f"- 别名碰撞组：{sum(1 for g in alias_groups.values() if len(g)>1)} 组；多 routing 命中：{len(multi)} 个入口")
lines.append(f"- 登记面：routing/all-catalog {len(rout)} 条，仅检索引用，未激活/安装；routing 实际用到的链 {len(routing_chains_used)} 条：{', '.join(routing_chains_used)}")
lines.append("")
lines.append("## 26 条真实链 ID 与覆盖")
lines.append("")
lines.append("| chain_id | 名称 | 主用技能数 | 补位技能数 |")
lines.append("|---|---|---:|---:|")
for c in chains:
    lines.append(f"| {c['id']} | {c['name']} | {chain_primary.get(c['id'],0)} | {chain_backup.get(c['id'],0)} |")
lines.append("")
lines.append("注：routing-catalog 只粗分到 16 条链，其余 10 条链只有 steps 主用技能、无补位池；这是第二阶段融合要补的映射缺口，不是技能缺失。")
lines.append("")
lines.append("## 按团分组（routing team）")
lines.append("")
for t, n in team_c.most_common():
    lines.append(f"- {t}: {n}")
lines.append("")
lines.append("## 按 installed domain 分组（实际数据，前 20）")
lines.append("")
for d, n in domain_c.most_common(20):
    lines.append(f"- {d}: {n}")
lines.append(f"- 其余 {len(domain_c)-20} 个 domain 共 {sum(n for _,n in domain_c.most_common()[20:])} 个入口")
lines.append("")
lines.append("## 三处旧计数核对")
lines.append("")
lines.append(f"- manifest.json（2026-12-14 快照）：catalog_total={manifest['counts']['catalog_total']}，installed={manifest['counts']['installed_skills']}（custom {manifest['counts']['custom']}+system {manifest['counts']['system']}），chains={manifest['counts']['chains']}，verified={manifest['counts']['verified']}")
lines.append(f"- catalog/stats.json：installed_total={stats['installed_total']}（custom {stats['custom']}+system {stats['system']}），verified_skills={stats['verified_skills']}")
lines.append("- SKILL.md 正文快照：8,960 登记 / 1,666 已装 / 25 链；search_catalog.py --help 仍写 8,942（最初登记数，codex-workbench/catalog.tsv 亦为 8,942 行）")
lines.append(f"- 磁盘实数（本表）：已装入口 {len(inst)}（custom 1611+system 57，另两个 workbench 入口本身不在 installed 内），链 {len(chains)}，登记 {len(rout)}")
lines.append("- 差额来源：manifest 后新增自定义技能 2 个（含 cine-motion-workbench）使 1666->1668，stats 后新增 1 个使 1667->1668；链新增 cine-motion-preview 使 25->26；verified 21 是登记面口径（含插件/连接器/项目等非技能条目），installed 技能口径实际跑通为 19，stats 的 18 为更早快照。三处旧计数均未在本阶段改写，待第二阶段融合后统一重建。")
lines.append("")
lines.append("## 多项命中选主链规则（现行 search_catalog.py --route）")
lines.append("")
lines.append("1. 硬规则优先：只改字幕->footage-edit；遮挡/交换站位->media-replica+ai-short-drama；整盘揭贴->product-replacement；白模/motion-v1->cine-motion-preview；复刻/指定真人->media-replica（+ai-short-drama），排除 video-film；品牌网页->website-design+brand-delivery；光学海报->poster-image。")
lines.append("2. 无硬规则时：触发词命中链中，取最长触发词（最具体）者为唯一主链，其余命中为辅链，同长按 chain_id 字典序。")
lines.append("3. 无命中：不裁决，走目录检索，不硬凑主链。")
(OUT / "CM16-第一阶段汇总.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"total={len(inst)} covered={covered_n} uncovered={len(inst)-covered_n} roles={dict(role_c)}")
print("match", dict(collections.Counter(r['match_method'] for r in out_rows)))
print("alias groups", sum(1 for g in alias_groups.values() if len(g) > 1), "multi", len(multi), "unmatched", len(unmatched))
print("chains", len(chains), "routing chains used", len(routing_chains_used))
for c in chains:
    print(c["id"], chain_primary.get(c["id"], 0), chain_backup.get(c["id"], 0))
