#!/usr/bin/env python3
"""重建 catalog/installed.tsv 与 catalog/stats.json（只读扫描，不联网）。

扫描自定义技能与系统技能，排除 codex-workbench（2026-12-14 那批）
与本包 kavi-all-workbench 自身，避免递归计数。
领域与中文意图取自 skill-router/catalog.yaml；实际跑通标记取自 catalog/all-catalog.tsv。
"""
import csv
import json
import os
import re

HOME = os.path.expanduser("~")
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXCLUDE = {"codex-workbench", "kavi-all-workbench"}


def frontmatter(path):
    name, desc = "", ""
    try:
        text = open(path, encoding="utf-8", errors="ignore").read(4000)
    except OSError:
        return name, desc
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    block = m.group(1) if m else text[:1000]
    for line in block.splitlines():
        if line.startswith("name:") and not name:
            name = line[5:].strip().strip("'\"")
        elif line.startswith("description:") and not desc:
            desc = line[12:].strip().strip("'\"")
    return name, desc


def catalog_meta():
    """dir/name -> (domain, desc_zh, intents) from skill-router catalog.yaml."""
    meta = {}
    path = os.path.join(HOME, "workspace/custom-skills/skill-router/catalog.yaml")
    try:
        import yaml

        y = yaml.safe_load(open(path, encoding="utf-8"))
    except Exception:
        return meta
    for dom in y.get("domains", []):
        for s in dom.get("skills", []):
            key = s.get("dir") or s.get("name")
            if key:
                meta[key] = (
                    s.get("domain") or dom.get("name", ""),
                    s.get("desc_zh", ""),
                    "；".join(s.get("intents", []) or []),
                )
    return meta


def verified_names():
    path = os.path.join(BASE, "catalog", "all-catalog.tsv")
    names = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r.get("status") == "实际跑通":
                    names.add(r.get("name", ""))
    return names


def scan(root, kind, rel_prefix):
    rows = []
    if not os.path.isdir(root):
        return rows
    for d in sorted(os.listdir(root)):
        if d in EXCLUDE:
            continue
        skill = os.path.join(root, d, "SKILL.md")
        if not os.path.isfile(skill):
            continue
        name, desc = frontmatter(skill)
        rows.append(
            {
                "dir": d,
                "name": name or d,
                "kind": kind,
                "relative_path": f"{rel_prefix}/{d}/SKILL.md",
                "description": desc,
            }
        )
    return rows


def main():
    meta = catalog_meta()
    verified = verified_names()
    rows = scan(
        os.path.join(HOME, "workspace/custom-skills"),
        "Skill（自定义）",
        "workspace/custom-skills",
    ) + scan("/opt/muse/skills", "Skill（系统内置）", "/opt/muse/skills")
    for r in rows:
        domain, desc_zh, intents = meta.get(r["dir"], ("", "", ""))
        r["domain"] = domain
        r["purpose"] = desc_zh or r.pop("description")
        r["intents"] = intents
        r["status"] = "实际跑通" if r["dir"] in verified or r["name"] in verified else "已安装"
    rows.sort(key=lambda r: (r["kind"], r["dir"]))
    fields = ["dir", "name", "kind", "status", "domain", "purpose", "intents", "relative_path"]
    out = os.path.join(BASE, "catalog", "installed.tsv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(
                {
                    k: str(r.get(k, "")).replace("\t", " ").replace("\r", " ").replace("\n", " ")
                    for k in fields
                }
            )
    stats = {
        "installed_total": len(rows),
        "custom": sum(1 for r in rows if r["kind"] == "Skill（自定义）"),
        "system": sum(1 for r in rows if r["kind"] == "Skill（系统内置）"),
        "verified_skills": sum(1 for r in rows if r["status"] == "实际跑通"),
        "excluded": sorted(EXCLUDE),
    }
    with open(os.path.join(BASE, "catalog", "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(json.dumps(stats, ensure_ascii=False))


if __name__ == "__main__":
    main()
