#!/usr/bin/env python3
"""创作专家团 V8 进化账本。

记录用户裁决、真实表现和独立批评；按 ACE 方式把教训写成带 helpful/harmful 计数的
增量条目；维护正例、反例和回归集；每次策展前备份，可回滚。

只用标准库，不调用模型或网络。反思内容由 Codex 或 Devin 在会话中填写。
"""
import argparse
import difflib
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

TZ = timezone(timedelta(hours=8))
SKILL_DIR = Path(__file__).resolve().parent.parent
GLOBAL_DIR = SKILL_DIR / "playbooks"
SIGNALS = {"user_reject": 3, "user_accept": 3, "user_edit": 3, "performance": 2, "critic": 1}
SECTIONS = {"do": "do", "avoid": "av", "check": "ck"}
SECTION_TITLES = {"do": "这样做", "avoid": "不要这样", "check": "交付前自查"}
KNOWN_TEAMS = ["cover", "image", "copy", "xhs-note", "video", "critic", "research"]
SIMILARITY = 0.88
AUTO_RETIRE_MARGIN = 2


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def fail(msg):
    print(f"错误：{msg}", file=sys.stderr)
    sys.exit(2)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path, default):
    p = Path(path)
    if not p.exists():
        return default
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def save_json(path, data):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    tmp.replace(p)


def read_jsonl(path):
    p = Path(path)
    if not p.exists():
        return []
    rows = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append(json.loads(line))
    return rows


def append_jsonl(path, row):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def paths(root):
    r = Path(root)
    return {
        "root": r,
        "ledger": r / "ledger.jsonl",
        "playbooks": r / "playbooks",
        "history": r / "playbooks" / "history",
        "gold": r / "gold.jsonl",
        "evals": r / "evals.jsonl",
        "eval_results": r / "eval_results.jsonl",
    }


def playbook_file(root, team, scope):
    if scope == "global":
        return GLOBAL_DIR / f"{team}.json"
    return paths(root)["playbooks"] / f"{team}.json"


def load_playbook(root, team, scope):
    return load_json(playbook_file(root, team, scope),
                     {"team": team, "scope": scope, "version": 0, "updated_at": None,
                      "last_event_id": None, "bullets": []})


def norm(text):
    return re.sub(r"[\s\W_]+", "", text.lower())


def similar(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio() >= SIMILARITY


def next_id(pb, team, section):
    prefix = f"{team}-{SECTIONS[section]}-"
    nums = [int(b["id"][len(prefix):]) for b in pb["bullets"]
            if b["id"].startswith(prefix) and b["id"][len(prefix):].isdigit()]
    return f"{prefix}{(max(nums) + 1 if nums else 1):04d}"


def check_team(team):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,40}", team):
        fail(f"团队名只能用小写字母、数字和连字符：{team}")
    if team not in KNOWN_TEAMS:
        print(f"提示：{team} 不在内置团队 {KNOWN_TEAMS} 中，按新团队处理。", file=sys.stderr)


def render_md(pb):
    lines = [f"# {pb['team']} 手册（{pb['scope']}，v{pb['version']}，更新 {pb['updated_at']}）", ""]
    for sec, title in SECTION_TITLES.items():
        rows = [b for b in pb["bullets"] if b["section"] == sec and b["status"] == "active"]
        if not rows:
            continue
        lines += [f"## {title}", ""]
        for b in rows:
            ev = "；".join(b.get("evidence", [])[-3:])
            lines.append(f"- [{b['id']}] helpful={b['helpful']} harmful={b['harmful']} :: {b['text']}（证据：{ev}）")
        lines.append("")
    retired = [b for b in pb["bullets"] if b["status"] == "retired"]
    if retired:
        lines += ["## 已退役", ""]
        for b in retired:
            lines.append(f"- [{b['id']}] {b['text']}（原因：{b.get('retired_reason', '')}）")
        lines.append("")
    return "\n".join(lines)


def cmd_init(a):
    p = paths(a.root)
    for key in ("playbooks", "history"):
        p[key].mkdir(parents=True, exist_ok=True)
    for key in ("ledger", "gold", "evals", "eval_results"):
        p[key].touch(exist_ok=True)
    print(f"已初始化进化目录：{p['root'].resolve()}")


def cmd_record(a):
    check_team(a.team)
    p = paths(a.root)
    if not p["root"].exists():
        fail(f"进化目录不存在，请先 init：{p['root']}")
    digest = None
    if a.artifact:
        art = Path(a.artifact)
        if art.is_file():
            digest = sha256(art)
        else:
            print(f"提示：找不到文件 {a.artifact}，只记录路径。", file=sys.stderr)
    metrics = {}
    for kv in a.metric or []:
        if "=" not in kv:
            fail(f"指标格式应为 key=value：{kv}")
        k, v = kv.split("=", 1)
        metrics[k] = v
    if a.signal == "performance" and (not a.window or not a.sample):
        print("提示：表现数据最好写明 --window（时间窗）和 --sample（样本数），否则只作方向参考。",
              file=sys.stderr)
    if not a.note.strip():
        fail("请填写实际反馈或观察")
    # Serialize retries and sequence allocation, without touching any other project.
    import os
    if os.name == "nt":
        import msvcrt
    else:
        import fcntl
    with p["ledger"].open("a+", encoding="utf-8") as lock:
        lock.seek(0)
        if os.name == "nt":
            msvcrt.locking(lock.fileno(), msvcrt.LK_LOCK, 1)
        else:
            fcntl.flock(lock, fcntl.LOCK_EX)
        record_locked(a, p, digest, metrics, lock)


def record_locked(a, p, digest, metrics, lock):
    events = read_jsonl(p["ledger"])
    root = p["root"].resolve()
    known = {e["project"] for e in events if e.get("project")}
    project = (a.project or next(iter(known), None) or
               (root.parent.name if root.name == "evolution" else root.name)).strip()
    if not project or known - {project}:
        fail("项目不匹配，请使用本项目独立的 --root")
    version = (a.version or (Path(a.artifact).name if a.artifact else "")).strip()
    source = (a.source_event or "").strip()
    # Preserve distinct remarks, observation windows, samples and later revisions.
    fields = [project, version, digest, a.signal, a.team, a.note.strip(), a.brief,
              a.window, a.sample, metrics, source]
    fingerprint = hashlib.sha256(json.dumps(fields, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    if digest or source:
        for saved in reversed(events):
            if saved.get("fingerprint") == fingerprint:
                print(saved["id"])
                return
    else:
        fingerprint = None
        print("缺少原件摘要和来源编号，不自动合并反馈。", file=sys.stderr)
    day = datetime.now(TZ).strftime("%Y%m%d")
    seq = sum(1 for e in events if e["id"].startswith(f"E-{day}-")) + 1
    event = {"id": f"E-{day}-{seq:02d}", "ts": now(), "team": a.team, "signal": a.signal,
             "weight": SIGNALS[a.signal], "artifact": a.artifact, "sha256": digest,
             "note": a.note, "brief": a.brief, "window": a.window, "sample": a.sample,
             "metrics": metrics, "project": project, "version": version, "source_event": source,
             "fingerprint": fingerprint}
    lock.write(json.dumps(event, ensure_ascii=False) + "\n")
    lock.flush()
    print(event["id"])


def cmd_reflect(a):
    check_team(a.team)
    p = paths(a.root)
    pb = load_playbook(a.root, a.team, "project")
    events = [e for e in read_jsonl(p["ledger"]) if e["team"] == a.team]
    if a.since:
        events = [e for e in events if e["ts"][:10] >= a.since]
    elif pb.get("last_event_id"):
        ids = [e["id"] for e in events]
        if pb["last_event_id"] in ids:
            events = events[ids.index(pb["last_event_id"]) + 1:]
    print(f"# {a.team} 反思材料（{len(events)} 条新事件）\n")
    for e in events:
        extra = ""
        if e.get("metrics"):
            extra = " 指标：" + ", ".join(f"{k}={v}" for k, v in e["metrics"].items())
        if e.get("window") or e.get("sample"):
            extra += f" 时间窗={e.get('window')} 样本={e.get('sample')}"
        print(f"- {e['id']} [{e['signal']} 权重{e['weight']}] {e.get('note') or ''}"
              f" 文件={e.get('artifact')}{extra}")
    print("\n## 当前条目（全局 + 本项目）\n")
    for scope in ("global", "project"):
        for b in load_playbook(a.root, a.team, scope)["bullets"]:
            if b["status"] == "active":
                print(f"- ({scope}) [{b['id']}] h={b['helpful']} m={b['harmful']} :: {b['text']}")
    template = {
        "through_event": events[-1]["id"] if events else None,
        "ops": [
            {"op": "add", "section": "avoid", "text": "具体的新规则", "evidence": ["事件ID"]},
            {"op": "tag", "id": "已有条目ID", "helpful": 1, "harmful": 0, "evidence": ["事件ID"]},
            {"op": "edit", "id": "已有条目ID", "text": "改写后的规则", "evidence": ["事件ID"]},
            {"op": "retire", "id": "已有条目ID", "reason": "原因", "evidence": ["事件ID"]},
        ],
    }
    print("\n## 待填写的增量操作（删掉不用的示例，保存为 ops.json 后执行 curate）\n")
    print(json.dumps(template, ensure_ascii=False, indent=1))


def find(pb, bid):
    for b in pb["bullets"]:
        if b["id"] == bid:
            return b
    fail(f"找不到条目 {bid}")


def cmd_curate(a):
    check_team(a.team)
    scope = a.scope
    if scope == "global":
        projects = {x.strip().casefold() for x in (a.projects or "").split(",") if x.strip()}
        if len(projects) < 2 and not a.user_directed:
            fail("提升到全局手册需要 --projects 列出至少两个已验证过的客户或项目；"
                 "基于用户直接纠正时改用 --user-directed")
    p = paths(a.root)
    data = load_json(a.ops, None)
    if data is None:
        fail(f"找不到操作文件：{a.ops}")
    ops = data["ops"] if isinstance(data, dict) else data
    if scope == "global" and a.user_directed:
        verified = {e["id"] for e in read_jsonl(p["ledger"])
                    if e.get("signal", "").startswith("user_") and e.get("team") == a.team}
        if not ops or any(not verified.intersection(op.get("evidence", [])) for op in ops):
            fail("通用手艺纠正须逐条引用本项目本团队对应的 user_* 事件")
    pb = load_playbook(a.root, a.team, scope)
    hist_dir = (GLOBAL_DIR / "history") if scope == "global" else p["history"]
    if pb["version"] > 0:
        save_json(hist_dir / f"{a.team}-v{pb['version']}.json", pb)
    changes = []
    for op in ops:
        kind = op.get("op")
        ev = op.get("evidence", [])
        if kind == "add":
            sec = op.get("section")
            if sec not in SECTIONS:
                fail(f"section 必须是 {list(SECTIONS)} 之一")
            text = op.get("text", "").strip()
            if not text:
                fail("add 操作缺少 text")
            dup = next((b for b in pb["bullets"] if b["status"] == "active"
                        and b["section"] == sec and similar(b["text"], text)), None)
            if dup:
                dup["helpful"] += 1
                dup["evidence"] += ev
                changes.append(f"合并到 {dup['id']}（helpful+1）")
            else:
                bid = next_id(pb, a.team, sec)
                pb["bullets"].append({"id": bid, "section": sec, "text": text, "helpful": 1,
                                      "harmful": 0, "evidence": ev, "status": "active",
                                      "created_at": now()})
                changes.append(f"新增 {bid}")
        elif kind == "tag":
            b = find(pb, op["id"])
            b["helpful"] += int(op.get("helpful", 0))
            b["harmful"] += int(op.get("harmful", 0))
            b["evidence"] += ev
            changes.append(f"计数 {b['id']} → h={b['helpful']} m={b['harmful']}")
        elif kind == "edit":
            b = find(pb, op["id"])
            b["text"] = op["text"].strip()
            b["evidence"] += ev
            changes.append(f"改写 {b['id']}")
        elif kind == "retire":
            b = find(pb, op["id"])
            b["status"] = "retired"
            b["retired_reason"] = op.get("reason", "")
            b["evidence"] += ev
            changes.append(f"退役 {b['id']}")
        else:
            fail(f"未知操作：{kind}")
    for b in pb["bullets"]:
        if b["status"] == "active" and b["harmful"] >= b["helpful"] + AUTO_RETIRE_MARGIN:
            b["status"] = "retired"
            b["retired_reason"] = f"自动退役：harmful={b['harmful']} 超过 helpful={b['helpful']} {AUTO_RETIRE_MARGIN} 以上"
            changes.append(f"自动退役 {b['id']}")
    pb["version"] += 1
    pb["updated_at"] = now()
    if isinstance(data, dict) and data.get("through_event"):
        pb["last_event_id"] = data["through_event"]
    if scope == "global":
        pb.setdefault("promotions", []).append({"version": pb["version"], "projects": a.projects,
                                                "user_directed": bool(a.user_directed), "ts": now()})
    save_json(playbook_file(a.root, a.team, scope), pb)
    md_dir = GLOBAL_DIR if scope == "global" else p["playbooks"]
    (md_dir / f"{a.team}.md").write_text(render_md(pb), encoding="utf-8")
    print(f"{a.team}（{scope}）已更新到 v{pb['version']}：")
    for c in changes:
        print(f"- {c}")
    print("下一步：用 eval list 列出的回归样本按新手册复核，结果用 eval result 记录；退步就 rollback。")


def cmd_show(a):
    check_team(a.team)
    scopes = ["global", "project"] if a.with_global else ["project"]
    out = []
    for scope in scopes:
        pb = load_playbook(a.root, a.team, scope)
        if a.format == "json":
            out.append(pb)
        else:
            if pb["bullets"]:
                print(render_md(pb))
            else:
                print(f"# {a.team} 手册（{scope}）：暂无条目\n")
    if a.format == "json":
        print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_gold(a):
    p = paths(a.root)
    if a.action == "add":
        check_team(a.team)
        if not a.artifact or not a.verdict or not a.why:
            fail("gold add 需要 --artifact、--verdict、--why")
        art = Path(a.artifact)
        if not art.is_file():
            fail(f"找不到文件：{a.artifact}")
        row = {"ts": now(), "team": a.team, "verdict": a.verdict, "artifact": str(art.resolve()),
               "sha256": sha256(art), "why": a.why, "event": a.event, "content_type": a.content_type}
        append_jsonl(p["gold"], row)
        print(f"已加入{'正例' if a.verdict == 'accept' else '反例'}：{art.name}")
    else:
        rows = [r for r in read_jsonl(p["gold"]) if not a.team or r["team"] == a.team]
        for r in rows:
            label = "正例" if r["verdict"] == "accept" else "反例"
            print(f"- [{label}] {r['team']} {r['artifact']} sha256={r['sha256'][:12]} 原因：{r['why']}")
        if not rows:
            print("暂无正例或反例。")


def cmd_eval(a):
    p = paths(a.root)
    if a.action == "add":
        check_team(a.team)
        if not a.artifact or not a.expected or not a.why:
            fail("eval add 需要 --artifact、--expected、--why")
        cases = read_jsonl(p["evals"])
        cid = f"R-{len(cases) + 1:03d}"
        art = Path(a.artifact)
        row = {"id": cid, "ts": now(), "team": a.team, "artifact": str(art.resolve()) if art.exists() else a.artifact,
               "sha256": sha256(art) if art.is_file() else None, "expected": a.expected,
               "why": a.why, "brief": a.brief}
        append_jsonl(p["evals"], row)
        print(cid)
    elif a.action == "list":
        cases = [c for c in read_jsonl(p["evals"]) if not a.team or c["team"] == a.team]
        for c in cases:
            print(f"- {c['id']} [{c['team']}] 期望={c['expected']} 文件={c['artifact']} 依据：{c['why']}")
        if not cases:
            print("暂无回归样本。")
    elif a.action == "result":
        if not a.case or not a.got:
            fail("eval result 需要 --case 和 --got")
        case = next((c for c in read_jsonl(p["evals"]) if c["id"] == a.case), None)
        if not case:
            fail(f"找不到回归样本 {a.case}")
        pb = load_playbook(a.root, case["team"], "project")
        row = {"ts": now(), "case": a.case, "team": case["team"], "playbook_version": pb["version"],
               "expected": case["expected"], "got": a.got, "ok": case["expected"] == a.got, "note": a.note}
        append_jsonl(p["eval_results"], row)
        print(f"{a.case}：{'符合' if row['ok'] else '不符合'}期望（手册 v{pb['version']}）")
    else:
        results = [r for r in read_jsonl(p["eval_results"]) if not a.team or r["team"] == a.team]
        if not results:
            print("暂无回归结果。")
            return
        by_version = {}
        for r in results:
            by_version.setdefault((r["team"], r["playbook_version"]), {})[r["case"]] = r["ok"]
        for (team, ver), cases in sorted(by_version.items()):
            ok = sum(1 for v in cases.values() if v)
            print(f"- {team} v{ver}：{ok}/{len(cases)} 符合期望")


def cmd_rollback(a):
    check_team(a.team)
    p = paths(a.root)
    hist_dir = (GLOBAL_DIR / "history") if a.scope == "global" else p["history"]
    src = hist_dir / f"{a.team}-v{a.version}.json"
    if not src.exists():
        fail(f"找不到历史版本：{src}")
    current = load_playbook(a.root, a.team, a.scope)
    if current["version"] > 0:
        save_json(hist_dir / f"{a.team}-v{current['version']}.json", current)
    restored = load_json(src, None)
    restored["version"] = current["version"] + 1
    restored["updated_at"] = now()
    restored["restored_from"] = a.version
    save_json(playbook_file(a.root, a.team, a.scope), restored)
    md_dir = GLOBAL_DIR if a.scope == "global" else p["playbooks"]
    (md_dir / f"{a.team}.md").write_text(render_md(restored), encoding="utf-8")
    print(f"{a.team}（{a.scope}）已回滚到 v{a.version} 的内容，记为 v{restored['version']}")


def main():
    ap = argparse.ArgumentParser(description="创作专家团 V8 进化账本")
    ap.add_argument("--root", default="evolution", help="客户或项目的进化目录，默认 ./evolution")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--root", default=argparse.SUPPRESS,
                        help="同全局 --root；写在子命令后面也可以")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", parents=[common], help="创建进化目录")

    r = sub.add_parser("record", parents=[common], help="记录一条裁决、表现或批评")
    r.add_argument("--team", required=True)
    r.add_argument("--signal", required=True, choices=sorted(SIGNALS))
    r.add_argument("--artifact")
    r.add_argument("--project", help="项目标识。首次明确后同账本保持一致")
    r.add_argument("--version", help="当前交付版本。省略时按文件名与内容识别")
    r.add_argument("--source-event", help="独立反馈或观察编号。重试沿用同一编号")
    r.add_argument("--note", required=True, help="用户原话或要点")
    r.add_argument("--brief")
    r.add_argument("--window", help="表现数据的时间窗，如 2026-12-01~2026-12-07")
    r.add_argument("--sample", help="表现数据的样本数")
    r.add_argument("--metric", action="append", help="key=value，可重复")

    f = sub.add_parser("reflect", parents=[common], help="列出新事件和当前条目，输出增量操作模板")
    f.add_argument("--team", required=True)
    f.add_argument("--since", help="YYYY-MM-DD，默认从上次策展之后")

    c = sub.add_parser("curate", parents=[common], help="应用增量操作")
    c.add_argument("--team", required=True)
    c.add_argument("--ops", required=True)
    c.add_argument("--scope", choices=["project", "global"], default="project")
    c.add_argument("--projects", help="提升到全局时，列出至少两个已验证的客户或项目，逗号分隔")
    c.add_argument("--user-directed", action="store_true",
                   help="本次全局提升基于用户直接纠正；ops 的证据应包含 user_* 事件")

    s = sub.add_parser("show", parents=[common], help="显示手册")
    s.add_argument("--team", required=True)
    s.add_argument("--with-global", action="store_true")
    s.add_argument("--format", choices=["md", "json"], default="md")

    g = sub.add_parser("gold", parents=[common], help="正例和反例库")
    g.add_argument("action", choices=["add", "list"])
    g.add_argument("--team")
    g.add_argument("--artifact")
    g.add_argument("--verdict", choices=["accept", "reject"])
    g.add_argument("--why")
    g.add_argument("--event")
    g.add_argument("--content-type")

    e = sub.add_parser("eval", parents=[common], help="回归集")
    e.add_argument("action", choices=["add", "list", "result", "summary"])
    e.add_argument("--team")
    e.add_argument("--artifact")
    e.add_argument("--expected", choices=["pass", "fail"])
    e.add_argument("--why")
    e.add_argument("--brief")
    e.add_argument("--case")
    e.add_argument("--got", choices=["pass", "fail"])
    e.add_argument("--note")

    b = sub.add_parser("rollback", parents=[common], help="回滚到历史版本")
    b.add_argument("--team", required=True)
    b.add_argument("--version", required=True, type=int)
    b.add_argument("--scope", choices=["project", "global"], default="project")

    a = ap.parse_args()
    {"init": cmd_init, "record": cmd_record, "reflect": cmd_reflect, "curate": cmd_curate,
     "show": cmd_show, "gold": cmd_gold, "eval": cmd_eval, "rollback": cmd_rollback}[a.cmd](a)


if __name__ == "__main__":
    main()
