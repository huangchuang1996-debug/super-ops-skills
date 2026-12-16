#!/usr/bin/env python3
"""真实项目反馈可复用步骤：写入/撤销/隔离/迟到重复回包/未决不重投。
基于现有 records 入口；仅显式确认记认可；项目隔离；重复回包幂等；未决不重投。"""
import json, pathlib
K = pathlib.Path.home() / "workspace/custom-skills/kavi-all-workbench"
REC = K / "cm16/records"

def load(name):
    p = REC / name
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()] if p.exists() else []

def save(name, rows):
    with (REC / name).open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

def write_feedback(fname, record, explicit_confirm=False):
    rows = load(fname)
    if any(r["id"] == record["id"] for r in rows):
        return "duplicate: 迟到/重复回包幂等忽略，不覆盖"
    if record.get("status") == "confirmed" and not explicit_confirm:
        record["status"] = "candidate"  # 仅显式确认才记认可
    rows.append(record); save(fname, rows)
    return "written"

def revoke(fname, rid):
    rows = load(fname)
    for r in rows:
        if r["id"] == rid:
            r["status"] = "rejected"  # 撤销后不复用，检索层硬排除
    save(fname, rows); return "revoked"

def isolate(fname, rid):
    rows = load(fname)
    for r in rows:
        if r["id"] == rid:
            r["status"] = "isolated"
    save(fname, rows); return "isolated"

def pending_no_resubmit(fname, rid):
    rows = load(fname)
    r = next((x for x in rows if x["id"] == rid), None)
    if r and r.get("status") in ("candidate", "pending"):
        return "未决: 不重投，等待显式确认"
    return "可继续"
