#!/usr/bin/env python3
"""Mastery Runbook — Universal Interactive GitBook & Blind Drill Engine.

Zero-dependency Python 3 server that turns any folder of Markdown chapters +
questions.json into an interactive study runbook with blind quizzes, active
recall cards, wrong/flagged retest queues, balanced mock exams, and global search.

Usage:
  python3 runbook_server.py --dir ./my-runbook --port 8742 --open
  python3 runbook_server.py --dir ./my-runbook --validate
  python3 runbook_server.py --init ./my-new-runbook
"""

import argparse
import json
import mimetypes
import os
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

LOCK = threading.Lock()


def default_state() -> dict:
    return {
        "chapters_done": {},
        "attempts": {},
        "flagged": {},
        "mock_history": [],
    }


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load_state(state_file: Path) -> dict:
    if not state_file.exists():
        return default_state()
    try:
        data = load_json(state_file)
        base = default_state()
        base.update({k: v for k, v in data.items() if k in base})
        return base
    except Exception:
        return default_state()


def save_state(state_file: Path, state: dict) -> None:
    tmp = state_file.with_suffix(".tmp")
    tmp.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, state_file)


def discover_local_files(files_dir: Path) -> list:
    if not files_dir.is_dir():
        return []
    items = []
    for p in sorted(files_dir.rglob("*")):
        if p.is_file() and not p.name.startswith("."):
            rel = p.relative_to(files_dir).as_posix()
            items.append({
                "title": p.name,
                "url": "/files/" + urllib.parse.quote(rel),
                "kind": p.suffix.lstrip(".").lower() or "file",
            })
    return items


def load_bundle(runbook_dir: Path) -> dict:
    manifest = load_json(runbook_dir / "manifest.json")
    qpath = runbook_dir / "questions.json"
    qdata = load_json(qpath) if qpath.exists() else {"modules": [], "questions": []}
    chapters_dir = runbook_dir / "chapters"

    chapters = []
    for ch in manifest.get("chapters", []):
        md_path = chapters_dir / ch["file"]
        text = md_path.read_text(encoding="utf-8") if md_path.exists() else f"# Missing chapter: {ch['file']}"
        chapters.append({**ch, "markdown": text})

    resources = list(manifest.get("resources", []))
    seen_urls = {r.get("url") for r in resources}
    for item in discover_local_files(runbook_dir / "files"):
        if item["url"] not in seen_urls:
            resources.append(item)
            seen_urls.add(item["url"])

    return {
        "meta": {
            "id": manifest.get("id", runbook_dir.name),
            "title": manifest.get("title", runbook_dir.name),
            "subtitle": manifest.get("subtitle", "Interactive Mastery Runbook"),
            "goal_label": manifest.get("goal_label", f"Target: ≥{manifest.get('pass_threshold', 80)}%"),
            "pass_threshold": int(manifest.get("pass_threshold", 80)),
            "blueprint_title": manifest.get("blueprint_title", "Mastery Blueprint"),
            "blueprint_banner": manifest.get("blueprint_banner", "<strong>Protocol:</strong> Read one concise chapter first to lock the mental model, <em>then</em> immediately hit that chapter's Blind Quiz with answers hidden."),
            "mock_title": manifest.get("mock_title", "Balanced Mixed Simulation"),
            "mock_count": int(manifest.get("mock_count", 20)),
        },
        "chapters": chapters,
        "modules": qdata.get("modules", []),
        "questions": qdata.get("questions", []),
        "resources": resources,
    }


def validate_runbook(runbook_dir: Path) -> int:
    errors = []
    warnings = []
    mpath = runbook_dir / "manifest.json"
    if not mpath.is_file():
        print(f"ERROR: Missing {mpath}", file=sys.stderr)
        return 1

    try:
        manifest = load_json(mpath)
    except Exception as e:
        print(f"ERROR: Invalid manifest.json: {e}", file=sys.stderr)
        return 1

    chapters_dir = runbook_dir / "chapters"
    figures_dir = runbook_dir / "figures"
    chapters = manifest.get("chapters", [])
    if not chapters:
        errors.append("manifest.json has no chapters")

    qpath = runbook_dir / "questions.json"
    qdata = {"modules": [], "questions": []}
    if qpath.is_file():
        try:
            qdata = load_json(qpath)
        except Exception as e:
            errors.append(f"Invalid questions.json: {e}")
    else:
        warnings.append("questions.json not found (runbook will have 0 quiz questions)")

    module_ids = {m["id"] for m in qdata.get("modules", []) if "id" in m}
    seen_ch_ids = set()
    for ch in chapters:
        cid = ch.get("id")
        if not cid:
            errors.append(f"Chapter missing id: {ch}")
        elif cid in seen_ch_ids:
            errors.append(f"Duplicate chapter id: {cid}")
        seen_ch_ids.add(cid)
        cfile = chapters_dir / ch.get("file", "")
        if not cfile.is_file():
            errors.append(f"Missing chapter file: {cfile}")
        qref = ch.get("quiz")
        if qref and qref not in module_ids:
            errors.append(f"Chapter '{cid}' references unknown quiz module '{qref}'")

    seen_qids = set()
    for q in qdata.get("questions", []):
        qid = q.get("id")
        if not qid:
            errors.append("Question missing id")
            continue
        if qid in seen_qids:
            errors.append(f"Duplicate question id: {qid}")
        seen_qids.add(qid)
        if q.get("module") not in module_ids:
            errors.append(f"Question '{qid}' references unknown module '{q.get('module')}'")
        qtype = q.get("type", "MCQ")
        if qtype not in ("MCQ", "Multiple Answers", "Recall"):
            errors.append(f"Question '{qid}' has unsupported type '{qtype}'")
        if qtype in ("MCQ", "Multiple Answers"):
            opt_keys = {o.get("key") for o in q.get("options", [])}
            if not opt_keys:
                errors.append(f"Question '{qid}' has no options")
            correct = q.get("correct", [])
            if not correct or any(c not in opt_keys for c in correct):
                errors.append(f"Question '{qid}' correct keys {correct} not in options {sorted(opt_keys)}")
        if not (q.get("why") or "").strip():
            warnings.append(f"Question '{qid}' has empty 'why' explanation")
        fig = q.get("figure_img")
        if fig and not (figures_dir / fig).is_file():
            errors.append(f"Question '{qid}' references missing figure: figures/{fig}")

    print(f"Runbook:  {manifest.get('title', runbook_dir.name)} ({runbook_dir})")
    print(f"Chapters: {len(chapters)} | Modules: {len(module_ids)} | Questions: {len(seen_qids)}")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if errors:
        return 1
    print("OK: Runbook validation passed.")
    return 0


def init_runbook(target_dir: Path) -> int:
    (target_dir / "chapters").mkdir(parents=True, exist_ok=True)
    (target_dir / "figures").mkdir(parents=True, exist_ok=True)
    (target_dir / "files").mkdir(parents=True, exist_ok=True)

    manifest = {
        "id": target_dir.name,
        "title": f"{target_dir.name.replace('-', ' ').title()} · Mastery Runbook",
        "subtitle": "Concise Mental Models + Blind Drills + Trap Sheet",
        "goal_label": "Target: ≥80% Mastery",
        "pass_threshold": 80,
        "blueprint_title": "Mastery Blueprint",
        "blueprint_banner": "<strong>Protocol:</strong> Read each chapter completely to lock the mental model and invariants, <em>then</em> hit that chapter's Blind Quiz before moving on.",
        "mock_title": "Balanced Mixed Simulation",
        "mock_count": 10,
        "chapters": [
            {"id": "ch0", "file": "00-roadmap-bridge.md", "title": "Ch 0 · Mental Map & Bridge", "slot": "Block 0 (15m)", "quiz": None},
            {"id": "ch1", "file": "01-core-foundations.md", "title": "Ch 1 · Core Foundations & Invariants", "slot": "Block 1 (30m)", "quiz": "m1"},
            {"id": "ch_traps", "file": "99-trap-sheet.md", "title": "Final · High-Yield Trap Sheet", "slot": "Review (10m)", "quiz": None},
        ],
        "resources": [],
    }
    (target_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    (target_dir / "chapters" / "00-roadmap-bridge.md").write_text(
        "# Ch 0 · Mental Map & Bridge\n\n"
        "> **Goal:** See the whole system on one page before zooming into chapter drills.\n\n"
        "## Big Picture\n"
        "```text\n"
        "[ Input / Constraints ] --> [ Core Mechanism ] --> [ Failure Mode & Trade-off ]\n"
        "```\n\n"
        "Replace this starter bridge with your domain map, study order, and prerequisite anchors.\n",
        encoding="utf-8",
    )
    (target_dir / "chapters" / "01-core-foundations.md").write_text(
        "# Ch 1 · Core Foundations & Invariants\n\n"
        "> **Slot:** 30 min · **Paired Drill:** `m1`\n\n"
        "## 1. Why This Pattern Exists\n"
        "Explain the concrete bottleneck or failure mode that forces this design.\n\n"
        "## 2. Core Invariant & Comparison\n"
        "| Approach | Time / Cost | Failure Mode |\n"
        "|---|---|---|\n"
        "| Naive | $O(N^2)$ | Breaks at scale |\n"
        "| Invariant-Driven | $O(N)$ | Off-by-one boundary if invariant slips |\n",
        encoding="utf-8",
    )
    (target_dir / "chapters" / "99-trap-sheet.md").write_text(
        "# Final · High-Yield Trap Sheet\n\n"
        "1. **Distinction Trap #1:** State what people guess vs. what actually happens.\n"
        "2. **Execution Checklist:** Read constraints first, state the invariant aloud, then code or answer.\n",
        encoding="utf-8",
    )
    questions = {
        "modules": [{"id": "m1", "title": "Ch 1 · Core Foundations & Invariants", "source_url": "", "source_label": ""}],
        "questions": [
            {
                "id": "m1-q1",
                "module": "m1",
                "num": 1,
                "section": "Warmup",
                "type": "MCQ",
                "prompt": "Why does active recall immediately after a concise chapter beat passive rereading?",
                "figure": "",
                "figure_img": None,
                "options": [
                    {"key": "A", "text": "It eliminates the need to understand mechanisms."},
                    {"key": "B", "text": "It exposes hidden gaps and forces retrieval of invariants under pressure."},
                    {"key": "C", "text": "It guarantees zero mistakes on the first try."},
                ],
                "correct": ["B"],
                "why": "Passive reading creates fluency illusion; blind drills expose exact distinctions you missed and automatically queue them for retesting.",
            },
            {
                "id": "m1-q2",
                "module": "m1",
                "num": 2,
                "section": "Self-Check",
                "type": "Recall",
                "prompt": "Closed-book check: What are the three mandatory parts of a Mastery Runbook?",
                "figure": "",
                "figure_img": None,
                "options": [],
                "correct": ["1) Concise mechanism-first chapters, 2) Paired blind quizzes + wrong/flagged retest queue, 3) Final numbered Trap Cheat Sheet."],
                "why": "Chapters build the mental model, blind drills lock retrieval, and the trap sheet compresses last-minute distinctions.",
            },
        ],
    }
    (target_dir / "questions.json").write_text(json.dumps(questions, indent=2) + "\n", encoding="utf-8")
    print(f"Initialized starter runbook at {target_dir}")
    return validate_runbook(target_dir)


HTML_UI = r"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mastery Runbook</title>
<style>
:root {
  --bg: #0c1017; --bg-elev: #121823; --bg-card: #161f2e; --bg-hover: #1d293c;
  --border: #263246; --text: #e6edf5; --muted: #8b9bb2;
  --accent: #3b82f6; --accent-soft: rgba(59,130,246,0.15);
  --green: #22c55e; --green-soft: rgba(34,197,94,0.15);
  --red: #ef4444; --red-soft: rgba(239,68,68,0.16);
  --amber: #f59e0b; --amber-soft: rgba(245,158,11,0.15);
  --mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  --sans: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", sans-serif;
}
html[data-theme="light"] {
  --bg: #ffffff; --bg-elev: #f8fafc; --bg-card: #f1f5f9; --bg-hover: #e2e8f0;
  --border: #cbd5e1; --text: #0f172a; --muted: #475569;
  --accent: #2563eb; --accent-soft: rgba(37,99,235,0.1);
}
* { box-sizing: border-box; }
body { margin: 0; font-family: var(--sans); background: var(--bg); color: var(--text); display: flex; flex-direction: column; height: 100vh; overflow: hidden; }
header.top {
  height: 56px; flex: 0 0 56px; display: flex; align-items: center; gap: 14px; padding: 0 18px;
  border-bottom: 1px solid var(--border); background: var(--bg-elev);
}
.brand { font-weight: 800; font-size: 15px; display: flex; align-items: center; gap: 8px; white-space: nowrap; cursor: pointer; }
.dot { width: 10px; height: 10px; border-radius: 50%; background: var(--amber); box-shadow: 0 0 10px var(--amber); flex-shrink: 0; }
.search { flex: 1; max-width: 520px; margin: 0 auto; position: relative; }
.search input { width: 100%; background: var(--bg); color: var(--text); border: 1px solid var(--border); border-radius: 8px; padding: 8px 46px 8px 13px; font-size: 13.5px; outline: none; }
.search input:focus { border-color: var(--accent); }
.kbd { position: absolute; right: 10px; top: 50%; transform: translateY(-50%); font-family: var(--mono); font-size: 11px; color: var(--muted); border: 1px solid var(--border); border-radius: 4px; padding: 1px 6px; }
.hud-bar { display: flex; align-items: center; gap: 10px; font-size: 12.5px; white-space: nowrap; }
.pill { padding: 4px 10px; border-radius: 999px; border: 1px solid var(--border); background: var(--bg-card); font-weight: 600; }
.pill.pass { background: var(--green-soft); border-color: rgba(34,197,94,0.4); color: var(--green); }
.pill.warn { background: var(--amber-soft); border-color: rgba(245,158,11,0.4); color: var(--amber); }
.btn {
  background: var(--bg-card); color: var(--text); border: 1px solid var(--border); border-radius: 7px;
  padding: 6px 12px; font-size: 12.5px; font-weight: 600; cursor: pointer; display: inline-flex; align-items: center; gap: 6px; text-decoration: none;
}
.btn:hover { background: var(--bg-hover); }
.btn-primary { background: var(--accent); border-color: var(--accent); color: #fff; }
.btn-primary:hover { filter: brightness(1.08); background: var(--accent); }
.btn-good { background: var(--green-soft); border-color: rgba(34,197,94,0.5); color: var(--green); }
.btn-bad { background: var(--red-soft); border-color: rgba(239,68,68,0.5); color: var(--red); }

.wrap { flex: 1; display: flex; min-height: 0; }
aside.nav {
  width: 310px; flex: 0 0 310px; border-right: 1px solid var(--border); background: var(--bg-elev);
  overflow-y: auto; padding: 12px 10px 30px;
}
.nav-sec { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); padding: 12px 10px 5px; }
.nav-item {
  display: flex; align-items: center; justify-content: space-between; gap: 8px; padding: 8px 10px; margin: 2px 0;
  border-radius: 8px; cursor: pointer; font-size: 13px; color: var(--muted); border-left: 3px solid transparent;
}
.nav-item:hover { background: var(--bg-hover); color: var(--text); }
.nav-item.active { background: var(--accent-soft); color: var(--text); font-weight: 600; border-left-color: var(--accent); }
.nav-badge { font-family: var(--mono); font-size: 11px; padding: 1px 6px; border-radius: 999px; background: var(--bg); border: 1px solid var(--border); flex-shrink: 0; }
.nav-badge.done { background: var(--green-soft); color: var(--green); border-color: rgba(34,197,94,0.4); }

main.doc { flex: 1; overflow-y: auto; padding: 28px 42px 90px; min-width: 0; }
.inner { max-width: 880px; margin: 0 auto; }

.md h1 { font-size: 26px; margin: 0 0 12px; letter-spacing: -0.02em; }
.md h2 { font-size: 19px; margin: 28px 0 10px; padding-bottom: 6px; border-bottom: 1px solid var(--border); }
.md h3 { font-size: 15.5px; margin: 20px 0 8px; color: #93c5fd; }
.md h4 { font-size: 14px; margin: 16px 0 6px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }
html[data-theme="light"] .md h3 { color: #1d4ed8; }
.md p, .md li { font-size: 14.5px; line-height: 1.65; }
.md blockquote { margin: 12px 0; padding: 11px 15px; border-left: 3px solid var(--accent); background: var(--bg-card); border-radius: 6px; }
.md table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 13.5px; }
.md th, .md td { border: 1px solid var(--border); padding: 8px 11px; text-align: left; vertical-align: top; }
.md th { background: var(--bg-card); font-weight: 700; }
.md pre { background: #090d14; border: 1px solid var(--border); border-radius: 8px; padding: 13px; overflow-x: auto; font-family: var(--mono); font-size: 12.5px; line-height: 1.5; color: #cbd5e1; }
html[data-theme="light"] .md pre { background: #0f172a; color: #e2e8f0; }
.md code { font-family: var(--mono); background: var(--bg-card); padding: 1px 5px; border-radius: 4px; font-size: 13px; }
.md pre code { background: transparent; padding: 0; }
.md a { color: var(--accent); text-decoration: none; font-weight: 500; }
.md a:hover { text-decoration: underline; }
.md img { max-width: 100%; border-radius: 8px; border: 1px solid var(--border); margin: 10px 0; }
.math-block { margin: 10px 0; padding: 10px 14px; background: var(--bg-card); border-radius: 8px; font-family: var(--mono); font-size: 13.5px; text-align: center; border: 1px solid var(--border); }

.q-toolbar { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin: 14px 0 18px; padding: 12px; background: var(--bg-elev); border: 1px solid var(--border); border-radius: 10px; }
.q-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 12px; padding: 18px 20px; margin-bottom: 16px; }
.q-card.correct { border-color: rgba(34,197,94,0.55); }
.q-card.wrong { border-color: rgba(239,68,68,0.55); }
.q-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; flex-wrap: wrap; }
.q-meta { font-size: 12px; color: var(--muted); display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.q-prompt { font-size: 14.5px; line-height: 1.6; white-space: pre-line; margin-bottom: 14px; }
.q-fig { margin: 12px 0 16px; padding: 10px; background: #fff; border-radius: 8px; text-align: center; border: 1px solid var(--border); }
.q-fig img { max-width: 100%; height: auto; max-height: 360px; border-radius: 4px; display: block; margin: 0 auto; }
.q-fig-cap { margin-top: 6px; font-size: 12px; color: #334155; font-style: italic; }
.opt-list { display: flex; flex-direction: column; gap: 7px; }
.opt { display: flex; align-items: flex-start; gap: 10px; padding: 10px 12px; border-radius: 8px; border: 1px solid var(--border); background: var(--bg); cursor: pointer; font-size: 14px; line-height: 1.45; }
.opt:hover { border-color: var(--accent); }
.opt.selected { border-color: var(--accent); background: var(--accent-soft); }
.opt.is-right { border-color: var(--green); background: var(--green-soft); }
.opt.is-wrong { border-color: var(--red); background: var(--red-soft); }
.q-actions { display: flex; gap: 8px; align-items: center; margin-top: 12px; flex-wrap: wrap; }
.why-box { margin-top: 13px; padding: 12px 14px; border-radius: 8px; border-left: 3px solid var(--green); background: var(--bg-elev); font-size: 13.5px; line-height: 1.55; }
.why-box.bad { border-left-color: var(--red); }
.res-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(270px, 1fr)); gap: 10px; margin-top: 14px; }
.res-card { background: var(--bg-card); border: 1px solid var(--border); border-radius: 9px; padding: 13px; text-decoration: none; color: var(--text); display: block; }
.res-card:hover { border-color: var(--accent); }
.progress-track { height: 6px; background: var(--bg); border-radius: 999px; overflow: hidden; margin: 10px 0 18px; border: 1px solid var(--border); }
.progress-fill { height: 100%; background: var(--green); transition: width 0.25s ease; }

@media (max-width: 860px) { aside.nav { display: none; } main.doc { padding: 18px; } }
</style>
</head>
<body>
<header class="top">
  <div class="brand" onclick="setView('schedule')"><span class="dot"></span><span id="brandTitle">Mastery Runbook</span></div>
  <div class="search">
    <input id="searchBox" type="text" placeholder="Search lessons, traps, or questions..." autocomplete="off">
    <span class="kbd">/</span>
  </div>
  <div class="hud-bar">
    <span id="readinessPill" class="pill">0 / 0 Drilled</span>
    <span id="scorePill" class="pill">Target</span>
    <button id="themeBtn" class="btn">Light</button>
  </div>
</header>

<div class="wrap">
  <aside class="nav" id="sidebar"></aside>
  <main class="doc" id="mainScroll">
    <div class="inner" id="content">Loading Mastery Runbook...</div>
  </main>
</div>

<script>
let BUNDLE = null;
let STATE = null;
let STORAGE_PREFIX = 'mrb_';
let VIEW = 'schedule';
let FILTER = 'all';
let MOCK_IDS = [];
let PENDING_MULTI = {};
let REVEALED_RECALL = {};
let SEARCH_Q = '';
let TIMER_SEC = 0;
let TIMER_HANDLE = null;

function esc(s) {
  return String(s || '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

function cleanMath(s) {
  return s
    .replace(/\\mathbf\{([^}]+)\}/g, '<strong>$1</strong>')
    .replace(/\\text\{([^}]+)\}/g, '$1')
    .replace(/\\frac\{([^}]+)\}\{([^}]+)\}/g, '($1) / ($2)')
    .replace(/\\min\b/g, 'min')
    .replace(/\\max\b/g, 'max')
    .replace(/\\cdot/g, '·')
    .replace(/\\times/g, '×')
    .replace(/\\neq/g, '≠')
    .replace(/\\ge/g, '≥')
    .replace(/\\le/g, '≤')
    .replace(/\\gg/g, '≫')
    .replace(/\\Delta/g, 'Δ')
    .replace(/\\to/g, '→')
    .replace(/\\quad|\\;|\\qquad/g, '  ')
    .replace(/\\_\{?([A-Za-z0-9]+)\}?/g, '_$1');
}

function mdToHtml(md) {
  const lines = md.split('\n');
  let out = [], inPre = false, inTable = false, inList = false;
  const closeList = () => { if (inList) { out.push('</ul>'); inList = false; } };
  const closeTable = () => { if (inTable) { out.push('</tbody></table>'); inTable = false; } };
  const fmt = s => {
    let h = esc(s);
    h = h.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, '<img src="$2" alt="$1">');
    h = h.replace(/\$\$([^$]+)\$\$/g, (_, m) => `<strong>${cleanMath(m)}</strong>`);
    h = h.replace(/\$([^$]+)\$/g, (_, m) => `<code>${cleanMath(m)}</code>`);
    h = h.replace(/`([^`]+)`/g, '<code>$1</code>');
    h = h.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
    h = h.replace(/\*([^*]+)\*/g, '<em>$1</em>');
    h = h.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" rel="noopener">$1 ↗</a>');
    return h;
  };
  for (let raw of lines) {
    if (raw.trim().startsWith('```')) {
      closeList(); closeTable();
      if (!inPre) { out.push('<pre><code>'); inPre = true; } else { out.push('</code></pre>'); inPre = false; }
      continue;
    }
    if (inPre) { out.push(esc(raw) + '\n'); continue; }
    const line = raw.trimEnd();
    if (line.trim().startsWith('$$') && line.trim().endsWith('$$')) {
      closeList(); closeTable();
      out.push(`<div class="math-block">${cleanMath(esc(line.trim().slice(2, -2)))}</div>`);
      continue;
    }
    if (line.startsWith('|') && line.endsWith('|')) {
      closeList();
      const cells = line.slice(1, -1).split('|').map(c => c.trim());
      if (cells.every(c => /^[-: ]+$/.test(c))) continue;
      if (!inTable) { out.push('<table><thead><tr>' + cells.map(c => `<th>${fmt(c)}</th>`).join('') + '</tr></thead><tbody>'); inTable = true; }
      else { out.push('<tr>' + cells.map(c => `<td>${fmt(c)}</td>`).join('') + '</tr>'); }
      continue;
    }
    closeTable();
    if (/^####\s+/.test(line)) { closeList(); out.push(`<h4>${fmt(line.slice(5))}</h4>`); continue; }
    if (/^###\s+/.test(line)) { closeList(); out.push(`<h3>${fmt(line.slice(4))}</h3>`); continue; }
    if (/^##\s+/.test(line)) { closeList(); out.push(`<h2>${fmt(line.slice(3))}</h2>`); continue; }
    if (/^#\s+/.test(line)) { closeList(); out.push(`<h1>${fmt(line.slice(2))}</h1>`); continue; }
    if (/^>\s*/.test(line)) { closeList(); out.push(`<blockquote>${fmt(line.replace(/^>\s*/, ''))}</blockquote>`); continue; }
    if (/^\s*[-*]\s+/.test(line) || /^\s*\d+\.\s+/.test(line)) {
      if (!inList) { out.push('<ul>'); inList = true; }
      const txt = line.replace(/^\s*(?:[-*]|\d+\.)\s+/, '');
      out.push(`<li>${fmt(txt)}</li>`);
      continue;
    }
    closeList();
    if (line.trim() === '---') { out.push('<hr style="border:0;border-top:1px solid var(--border);margin:20px 0">'); continue; }
    if (!line.trim()) continue;
    out.push(`<p>${fmt(line)}</p>`);
  }
  closeList(); closeTable();
  if (inPre) out.push('</code></pre>');
  return `<div class="md">${out.join('\n')}</div>`;
}

async function loadAll() {
  const res = await fetch('/api/bundle');
  const data = await res.json();
  BUNDLE = data.bundle;
  STATE = data.state;
  STORAGE_PREFIX = 'mrb_' + (BUNDLE.meta.id || 'default') + '_';
  VIEW = localStorage.getItem(STORAGE_PREFIX + 'view') || 'schedule';
  MOCK_IDS = JSON.parse(localStorage.getItem(STORAGE_PREFIX + 'mock_ids') || '[]');
  document.title = BUNDLE.meta.title;
  document.getElementById('brandTitle').textContent = BUNDLE.meta.title;
  document.getElementById('searchBox').placeholder = `Search ${BUNDLE.chapters.length} chapters & ${BUNDLE.questions.length} questions...`;
  const savedTheme = localStorage.getItem('mrb_theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);
  document.getElementById('themeBtn').textContent = savedTheme === 'dark' ? 'Light' : 'Dark';
  render();
}

async function api(path, body) {
  const res = await fetch(path, { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(body) });
  const data = await res.json();
  if (data.state) STATE = data.state;
  render();
}

function setView(v) {
  SEARCH_Q = '';
  document.getElementById('searchBox').value = '';
  VIEW = v;
  localStorage.setItem(STORAGE_PREFIX + 'view', v);
  render();
  document.getElementById('mainScroll').scrollTop = 0;
}

function getModuleStats(modId) {
  const qs = BUNDLE.questions.filter(q => q.module === modId);
  let answered = 0, correct = 0;
  for (const q of qs) {
    const a = STATE.attempts[q.id];
    if (a) { answered++; if (a.correct) correct++; }
  }
  return {total: qs.length, answered, correct};
}

function renderHeaderHud() {
  const all = BUNDLE.questions;
  const bar = BUNDLE.meta.pass_threshold || 80;
  let ans = 0, cor = 0;
  for (const q of all) {
    const a = STATE.attempts[q.id];
    if (a) { ans++; if (a.correct) cor++; }
  }
  const pct = ans ? Math.round((cor / ans) * 100) : 0;
  document.getElementById('readinessPill').textContent = `${ans} / ${all.length} Drilled`;
  const sPill = document.getElementById('scorePill');
  sPill.textContent = ans ? `Accuracy: ${pct}% (Bar ≥${bar}%)` : BUNDLE.meta.goal_label;
  sPill.className = 'pill ' + (ans >= 5 ? (pct >= bar ? 'pass' : 'warn') : '');
}

function renderSidebar() {
  const bar = BUNDLE.meta.pass_threshold || 80;
  const wrongCnt = BUNDLE.questions.filter(q => STATE.attempts[q.id] && !STATE.attempts[q.id].correct).length;
  const flagCnt = Object.keys(STATE.flagged).filter(k => STATE.flagged[k]).length;
  const qCnt = BUNDLE.questions.length;

  let h = `<div class="nav-sec">Overview</div>
    <div class="nav-item ${VIEW==='schedule'?'active':''}" onclick="setView('schedule')"><span>🗺 ${esc(BUNDLE.meta.blueprint_title)}</span><span class="nav-badge">Plan</span></div>`;

  h += `<div class="nav-sec">1 · Mastery Lessons</div>`;
  for (const ch of BUNDLE.chapters) {
    const done = Boolean(STATE.chapters_done[ch.id]);
    const st = ch.quiz ? getModuleStats(ch.quiz) : null;
    const badge = done ? '✓ Read' : (st ? `${st.answered}/${st.total}` : 'Read');
    h += `<div class="nav-item ${VIEW===ch.id?'active':''}" onclick="setView('${ch.id}')">
      <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(ch.title)}</span>
      <span class="nav-badge ${done?'done':''}">${badge}</span>
    </div>`;
  }

  if (BUNDLE.modules.length) {
    h += `<div class="nav-sec">2 · Blind Drill Simulator</div>`;
    for (const m of BUNDLE.modules) {
      const st = getModuleStats(m.id);
      const pct = st.answered ? Math.round((st.correct / st.answered) * 100) : null;
      const label = st.answered ? `${st.correct}/${st.answered} (${pct}%)` : `0/${st.total}`;
      h += `<div class="nav-item ${VIEW==='quiz:'+m.id?'active':''}" onclick="setView('quiz:${m.id}')">
        <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">🎯 ${esc(m.title)}</span>
        <span class="nav-badge ${pct!==null && pct>=bar?'done':''}">${label}</span>
      </div>`;
    }
  }

  if (qCnt) {
    h += `<div class="nav-sec">3 · Retention & Simulation</div>`;
    h += `<div class="nav-item ${VIEW==='wrong'?'active':''}" onclick="setView('wrong')"><span>🔁 Wrong / Flagged Queue</span><span class="nav-badge">${wrongCnt + flagCnt}</span></div>`;
    h += `<div class="nav-item ${VIEW==='mock'?'active':''}" onclick="setView('mock')"><span>⏱ ${esc(BUNDLE.meta.mock_title)}</span><span class="nav-badge">${Math.min(BUNDLE.meta.mock_count, qCnt)} Qs</span></div>`;
  }
  if (BUNDLE.resources.length) {
    h += `<div class="nav-item ${VIEW==='resources'?'active':''}" onclick="setView('resources')"><span>📚 Sources & Bookmarks</span><span class="nav-badge">${BUNDLE.resources.length}</span></div>`;
  }
  document.getElementById('sidebar').innerHTML = h;
}

function submitSingle(qid, key) { api('/api/attempt', {id: qid, picked: [key]}); }
function toggleMulti(qid, key) {
  if (!PENDING_MULTI[qid]) PENDING_MULTI[qid] = new Set();
  if (PENDING_MULTI[qid].has(key)) PENDING_MULTI[qid].delete(key); else PENDING_MULTI[qid].add(key);
  renderContent();
}
function submitMulti(qid) {
  const s = PENDING_MULTI[qid];
  if (!s || s.size === 0) return;
  api('/api/attempt', {id: qid, picked: [...s].sort()});
}
function revealRecall(qid) { REVEALED_RECALL[qid] = true; renderContent(); }
function gradeRecall(qid, passed) {
  delete REVEALED_RECALL[qid];
  api('/api/attempt', {id: qid, picked: [passed ? 'PASS' : 'MISS'], self_grade: passed});
}

function startNewMock(resetAnswers) {
  const target = Math.min(BUNDLE.meta.mock_count || 20, BUNDLE.questions.length);
  const mods = BUNDLE.modules.map(m => m.id);
  const perMod = Math.max(1, Math.floor(target / Math.max(1, mods.length)));
  let picked = [];
  const chosen = new Set();
  const shuffle = arr => { for (let i = arr.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [arr[i], arr[j]] = [arr[j], arr[i]]; } return arr; };
  for (const mid of mods) {
    const pool = shuffle([...BUNDLE.questions.filter(q => q.module === mid)]);
    for (const q of pool.slice(0, perMod)) { picked.push(q.id); chosen.add(q.id); }
  }
  if (picked.length < target) {
    const rest = shuffle(BUNDLE.questions.filter(q => !chosen.has(q.id)));
    picked.push(...rest.slice(0, target - picked.length).map(q => q.id));
  }
  MOCK_IDS = shuffle(picked.slice(0, target));
  localStorage.setItem(STORAGE_PREFIX + 'mock_ids', JSON.stringify(MOCK_IDS));
  if (resetAnswers) { resetTimer(); api('/api/reset_ids', {ids: MOCK_IDS}); }
}

function toggleTimer() {
  if (TIMER_HANDLE) { clearInterval(TIMER_HANDLE); TIMER_HANDLE = null; }
  else { TIMER_HANDLE = setInterval(() => { TIMER_SEC++; const el = document.getElementById('timerDisplay'); if (el) el.textContent = fmtTime(TIMER_SEC); }, 1000); }
  renderContent();
}
function resetTimer() {
  if (TIMER_HANDLE) { clearInterval(TIMER_HANDLE); TIMER_HANDLE = null; }
  TIMER_SEC = 0;
}
function fmtTime(s) { return `${String(Math.floor(s/60)).padStart(2,'0')}:${String(s%60).padStart(2,'0')}`; }

function resetModule(modId) {
  if (!confirm('Reset answers for this module?')) return;
  const ids = BUNDLE.questions.filter(q => q.module === modId).map(q => q.id);
  api('/api/reset_ids', {ids});
}

function renderQuestionCard(q) {
  const att = STATE.attempts[q.id];
  const flagged = Boolean(STATE.flagged[q.id]);
  const isMulti = q.type === 'Multiple Answers';
  const isRecall = q.type === 'Recall';
  const curPicked = att ? new Set(att.picked) : (PENDING_MULTI[q.id] || new Set());
  const rightSet = new Set(q.correct || []);
  const revealed = Boolean(REVEALED_RECALL[q.id]) || Boolean(att);

  let bodyHtml = '';
  if (isRecall) {
    if (!revealed) {
      bodyHtml = `<div class="q-actions"><button class="btn btn-primary" onclick="revealRecall('${q.id}')">Reveal Answer</button></div>`;
    } else {
      bodyHtml = `<div class="why-box ${att ? (att.correct ? '' : 'bad') : ''}">
        <div style="font-weight:700;margin-bottom:6px">${att ? (att.correct ? '✅ Self-Graded: Got It' : '❌ Self-Graded: Missed — Queued for Retest') : 'Key Answer'}</div>
        <div style="margin-bottom:6px"><strong>${esc((q.correct || []).join(' · '))}</strong></div>
        <div>${esc(q.why)}</div>
      </div>`;
      if (!att) {
        bodyHtml += `<div class="q-actions">
          <button class="btn btn-good" onclick="gradeRecall('${q.id}', true)">✓ Got It Cold</button>
          <button class="btn btn-bad" onclick="gradeRecall('${q.id}', false)">✗ Missed It (Flag for Retest)</button>
        </div>`;
      }
    }
  } else {
    const optsHtml = (q.options || []).map(o => {
      let cls = 'opt';
      if (att) {
        if (rightSet.has(o.key)) cls += ' is-right';
        else if (curPicked.has(o.key)) cls += ' is-wrong';
      } else if (curPicked.has(o.key)) cls += ' selected';
      const clickFn = att ? '' : (isMulti ? `onclick="toggleMulti('${q.id}','${esc(o.key)}')"` : `onclick="submitSingle('${q.id}','${esc(o.key)}')"`);
      const marker = isMulti ? (curPicked.has(o.key) ? '☑' : '☐') : (curPicked.has(o.key) ? '●' : '○');
      return `<div class="${cls}" ${clickFn}><span style="font-family:var(--mono);font-weight:700;flex-shrink:0">${marker} ${esc(o.key)}</span><span>${esc(o.text)}</span></div>`;
    }).join('');
    bodyHtml = `<div class="opt-list">${optsHtml}</div>
      ${!att && isMulti ? `<div class="q-actions"><button class="btn btn-primary" onclick="submitMulti('${q.id}')">Check Selected Answers</button></div>` : ''}
      ${att ? `<div class="why-box ${att.correct ? '' : 'bad'}"><div style="font-weight:700;margin-bottom:4px">${att.correct ? '✅ Correct' : '❌ Incorrect'} — Answer: ${esc((q.correct || []).join(', '))}</div><div>${esc(q.why)}</div></div>` : ''}`;
  }

  return `<div class="q-card ${att ? (att.correct ? 'correct' : 'wrong') : ''}">
    <div class="q-head">
      <div class="q-meta">
        <span class="pill">${esc(q.module.toUpperCase())} · Q${q.num || ''}</span>
        <span>${esc(q.type || 'MCQ')}</span>
        ${q.section ? `<span>· ${esc(q.section)}</span>` : ''}
      </div>
      <div style="display:flex;gap:6px">
        <button class="btn" onclick="api('/api/flag',{id:'${q.id}'})">${flagged ? '⚑ Flagged' : '⚐ Flag'}</button>
        ${att ? `<button class="btn" onclick="api('/api/reset_ids',{ids:['${q.id}']})">Retry</button>` : ''}
      </div>
    </div>
    <div class="q-prompt">${esc(q.prompt)}</div>
    ${q.figure_img ? `<div class="q-fig"><img src="/figures/${esc(q.figure_img)}" alt="${esc(q.figure || '')}">${q.figure ? `<div class="q-fig-cap">${esc(q.figure)}</div>` : ''}</div>` : ''}
    ${bodyHtml}
  </div>`;
}

function renderSchedule() {
  const doneCh = BUNDLE.chapters.filter(c => STATE.chapters_done[c.id]).length;
  const totalCh = Math.max(1, BUNDLE.chapters.length);
  const pctCh = Math.round((doneCh / totalCh) * 100);
  const firstCh = BUNDLE.chapters[0];
  const chCards = BUNDLE.chapters.map(ch => {
    const done = Boolean(STATE.chapters_done[ch.id]);
    const st = ch.quiz ? getModuleStats(ch.quiz) : null;
    return `<div class="q-card" style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap">
      <div>
        <div style="font-weight:700;font-size:15px">${esc(ch.title)}</div>
        <div style="font-size:12.5px;color:var(--muted);margin-top:4px">${ch.slot ? `⏱ ${esc(ch.slot)}` : ''}${st ? ` · Blind Drill: ${st.correct}/${st.answered} of ${st.total}` : ''}</div>
      </div>
      <div style="display:flex;gap:8px">
        <button class="btn ${done?'btn-primary':''}" onclick="setView('${ch.id}')">${done ? 'Review Lesson' : 'Open Lesson'}</button>
        ${ch.quiz ? `<button class="btn" onclick="setView('quiz:${ch.quiz}')">Drill (${st.total} Qs)</button>` : ''}
      </div>
    </div>`;
  }).join('');

  return `
    <h1>${esc(BUNDLE.meta.title)}</h1>
    <p style="color:var(--muted);margin-top:-6px">${esc(BUNDLE.meta.subtitle)} · ${doneCh}/${BUNDLE.chapters.length} chapters read</p>
    <div class="progress-track"><div class="progress-fill" style="width:${pctCh}%"></div></div>
    <blockquote style="border-left:3px solid var(--green);background:var(--bg-card);padding:12px 15px;border-radius:8px">${BUNDLE.meta.blueprint_banner}</blockquote>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin:18px 0">
      ${firstCh ? `<button class="btn btn-primary" onclick="setView('${firstCh.id}')">Start ${esc(firstCh.title)}</button>` : ''}
      ${BUNDLE.questions.length ? `<button class="btn" onclick="setView('mock')">Run Mixed Sim</button><button class="btn" onclick="setView('wrong')">Wrong / Flagged Queue</button>` : ''}
    </div>
    ${chCards}
  `;
}

function renderContent() {
  const el = document.getElementById('content');
  const bar = BUNDLE.meta.pass_threshold || 80;
  if (SEARCH_Q.trim()) {
    const q = SEARCH_Q.toLowerCase();
    const chHits = BUNDLE.chapters.filter(c => (c.title + '\n' + c.markdown).toLowerCase().includes(q));
    const qHits = BUNDLE.questions.filter(item => (item.prompt + ' ' + (item.section||'') + ' ' + (item.why||'') + ' ' + (item.figure||'')).toLowerCase().includes(q));
    let out = `<h1>Search: "${esc(SEARCH_Q)}"</h1>`;
    if (chHits.length) out += `<h2>Matching Lessons (${chHits.length})</h2>` + chHits.map(c => `<div class="q-card" style="cursor:pointer" onclick="setView('${c.id}')"><strong>${esc(c.title)}</strong> <span style="color:var(--muted)">${c.slot ? '('+esc(c.slot)+')' : ''}</span></div>`).join('');
    if (qHits.length) out += `<h2>Matching Questions (${qHits.length}${qHits.length>35?' · showing 35':''})</h2>` + qHits.slice(0, 35).map(renderQuestionCard).join('');
    if (!chHits.length && !qHits.length) out += `<p>No matches.</p>`;
    el.innerHTML = out;
    return;
  }

  if (VIEW === 'schedule') { el.innerHTML = renderSchedule(); return; }

  const chIdx = BUNDLE.chapters.findIndex(c => c.id === VIEW);
  if (chIdx >= 0) {
    const ch = BUNDLE.chapters[chIdx];
    const done = Boolean(STATE.chapters_done[ch.id]);
    const prev = chIdx > 0 ? BUNDLE.chapters[chIdx - 1] : null;
    const next = chIdx < BUNDLE.chapters.length - 1 ? BUNDLE.chapters[chIdx + 1] : null;
    el.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:14px;flex-wrap:wrap">
        <span class="pill">${ch.slot ? '⏱ ' + esc(ch.slot) : esc(ch.title)}</span>
        <div style="display:flex;gap:8px">
          ${ch.quiz ? `<button class="btn btn-primary" onclick="setView('quiz:${ch.quiz}')">🎯 Jump to Blind Quiz (${getModuleStats(ch.quiz).total} Qs)</button>` : ''}
          <button class="btn" onclick="api('/api/chapter_done',{id:'${ch.id}'})">${done ? '✓ Lesson Read' : 'Mark Lesson Done'}</button>
        </div>
      </div>
      ${mdToHtml(ch.markdown)}
      <div style="margin-top:32px;padding-top:16px;border-top:1px solid var(--border);display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap">
        ${prev ? `<button class="btn" onclick="setView('${prev.id}')">← ${esc(prev.title)}</button>` : '<span></span>'}
        <div style="display:flex;gap:8px">
          ${ch.quiz ? `<button class="btn btn-primary" onclick="setView('quiz:${ch.quiz}')">Drill Now →</button>` : ''}
          ${next ? `<button class="btn" onclick="setView('${next.id}')">${esc(next.title)} →</button>` : ''}
        </div>
      </div>
    `;
    return;
  }

  if (VIEW.startsWith('quiz:')) {
    const modId = VIEW.slice(5);
    const mod = BUNDLE.modules.find(m => m.id === modId) || {id: modId, title: modId};
    const allQs = BUNDLE.questions.filter(q => q.module === modId);
    const st = getModuleStats(modId);
    const pct = st.answered ? Math.round((st.correct / st.answered) * 100) : 0;
    const shown = allQs.filter(q => {
      const a = STATE.attempts[q.id];
      if (FILTER === 'unanswered') return !a;
      if (FILTER === 'wrong') return a && !a.correct;
      if (FILTER === 'flagged') return STATE.flagged[q.id];
      return true;
    });
    const fbtn = (k, lbl) => `<button class="btn ${FILTER===k?'btn-primary':''}" onclick="FILTER='${k}';renderContent()">${lbl}</button>`;
    el.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
        <h1 style="margin:0">${esc(mod.title)}</h1>
        ${mod.source_url ? `<a class="btn" href="${esc(mod.source_url)}" target="_blank" rel="noopener">${esc(mod.source_label || 'Open Source')} ↗</a>` : ''}
      </div>
      <div class="q-toolbar">
        <span class="pill ${pct>=bar && st.answered?'pass':''}">Score: ${st.correct} / ${st.answered} (${pct}%) · Total ${st.total}</span>
        ${fbtn('all', 'All')}
        ${fbtn('unanswered', 'Unanswered')}
        ${fbtn('wrong', 'Wrong Only')}
        ${fbtn('flagged', 'Flagged')}
        <button class="btn" style="margin-left:auto" onclick="resetModule('${esc(modId)}')">Reset Module</button>
      </div>
      ${shown.length ? shown.map(renderQuestionCard).join('') : '<div class="q-card">No questions match this filter!</div>'}
    `;
    return;
  }

  if (VIEW === 'wrong') {
    const qs = BUNDLE.questions.filter(q => (STATE.attempts[q.id] && !STATE.attempts[q.id].correct) || STATE.flagged[q.id]);
    el.innerHTML = `<h1>Wrong & Flagged Retest Queue (${qs.length})</h1>
      <p style="color:var(--muted)">Every missed or flagged question automatically lands here. Hit Retry to re-test cold.</p>
      ${qs.length ? qs.map(renderQuestionCard).join('') : '<div class="q-card">Clean sheet — zero wrong or flagged questions right now!</div>'}`;
    return;
  }

  if (VIEW === 'mock') {
    if (!MOCK_IDS.length) startNewMock(false);
    const qs = MOCK_IDS.map(id => BUNDLE.questions.find(q => q.id === id)).filter(Boolean);
    let ans = 0, cor = 0;
    for (const q of qs) { const a = STATE.attempts[q.id]; if (a) { ans++; if (a.correct) cor++; } }
    const pct = ans ? Math.round((cor / ans) * 100) : 0;
    el.innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px">
        <h1 style="margin:0">${esc(BUNDLE.meta.mock_title)} (${qs.length} Qs)</h1>
        <div style="display:flex;gap:8px">
          <button class="btn" onclick="toggleTimer()">⏱ <span id="timerDisplay">${fmtTime(TIMER_SEC)}</span> ${TIMER_HANDLE ? 'Pause' : 'Start'}</button>
          <button class="btn btn-primary" onclick="startNewMock(true)">Fresh Mixed Set (Reset)</button>
        </div>
      </div>
      <div class="q-toolbar">
        <span class="pill ${ans===qs.length && ans ? (pct>=bar?'pass':'warn') : ''}">Progress: ${ans}/${qs.length} · Score: ${cor}/${ans} (${pct}%) — Target ≥${bar}%</span>
      </div>
      ${qs.map(renderQuestionCard).join('')}
    `;
    return;
  }

  if (VIEW === 'resources') {
    el.innerHTML = `<h1>Sources, PDFs & Curated Bookmarks</h1>
      <div class="res-grid">` + BUNDLE.resources.map(r => `
        <a class="res-card" href="${esc(r.url)}" target="_blank" rel="noopener">
          <div style="font-weight:700;margin-bottom:4px">${r.kind === 'pdf' ? '📄' : '🔗'} ${esc(r.title)}</div>
          <div style="font-size:12px;color:var(--accent)">Open ↗</div>
        </a>`).join('') + `</div>`;
    return;
  }
  el.innerHTML = renderSchedule();
}

function render() { renderHeaderHud(); renderSidebar(); renderContent(); }

document.getElementById('searchBox').addEventListener('input', e => { SEARCH_Q = e.target.value; renderContent(); });
document.addEventListener('keydown', e => {
  if (e.key === '/' && document.activeElement.tagName !== 'INPUT') { e.preventDefault(); document.getElementById('searchBox').focus(); }
});
document.getElementById('themeBtn').addEventListener('click', () => {
  const cur = document.documentElement.getAttribute('data-theme');
  const nxt = cur === 'dark' ? 'light' : 'dark';
  document.documentElement.setAttribute('data-theme', nxt);
  localStorage.setItem('mrb_theme', nxt);
  document.getElementById('themeBtn').textContent = nxt === 'dark' ? 'Light' : 'Dark';
});
loadAll();
</script>
</body>
</html>
"""


def make_handler(runbook_dir: Path):
    state_file = runbook_dir / "state.json"
    questions_file = runbook_dir / "questions.json"
    figures_dir = (runbook_dir / "figures").resolve()
    files_dir = (runbook_dir / "files").resolve()

    class Handler(BaseHTTPRequestHandler):
        def _json(self, code: int, data: dict) -> None:
            raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _serve_file(self, path: Path) -> None:
            raw = path.read_bytes()
            ctype, _ = mimetypes.guess_type(str(path))
            self.send_response(200)
            self.send_header("Content-Type", ctype or "application/octet-stream")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def do_GET(self) -> None:
            path = urllib.parse.unquote(self.path.split("?", 1)[0])
            if path == "/":
                raw = HTML_UI.encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return
            if path == "/api/bundle":
                bundle = load_bundle(runbook_dir)
                with LOCK:
                    state = load_state(state_file)
                self._json(200, {"bundle": bundle, "state": state})
                return
            if path.startswith("/figures/"):
                target = (figures_dir / path[len("/figures/"):]).resolve()
                try:
                    target.relative_to(figures_dir)
                except ValueError:
                    self._json(403, {"error": "forbidden"})
                    return
                if target.is_file():
                    self._serve_file(target)
                    return
            if path.startswith("/files/"):
                target = (files_dir / path[len("/files/"):]).resolve()
                try:
                    target.relative_to(files_dir)
                except ValueError:
                    self._json(403, {"error": "forbidden"})
                    return
                if target.is_file():
                    self._serve_file(target)
                    return
            self._json(404, {"error": "not found"})

        def do_POST(self) -> None:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8")) if length > 0 else {}
            if self.path == "/api/attempt":
                qid = body.get("id", "")
                picked = sorted(body.get("picked", []))
                qdata = load_json(questions_file) if questions_file.is_file() else {"questions": []}
                q = next((x for x in qdata.get("questions", []) if x["id"] == qid), None)
                if not q:
                    self._json(404, {"error": "unknown qid"})
                    return
                if q.get("type") == "Recall" and "self_grade" in body:
                    is_correct = bool(body["self_grade"])
                else:
                    is_correct = picked == sorted(q.get("correct", []))
                with LOCK:
                    state = load_state(state_file)
                    state["attempts"][qid] = {
                        "picked": picked,
                        "correct": is_correct,
                        "ts": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                    }
                    if not is_correct:
                        state["flagged"][qid] = True
                    save_state(state_file, state)
                self._json(200, {"ok": True, "state": state})
                return

            if self.path == "/api/flag":
                qid = body.get("id", "")
                with LOCK:
                    state = load_state(state_file)
                    if state["flagged"].get(qid):
                        state["flagged"].pop(qid, None)
                    else:
                        state["flagged"][qid] = True
                    save_state(state_file, state)
                self._json(200, {"ok": True, "state": state})
                return

            if self.path == "/api/chapter_done":
                cid = body.get("id", "")
                with LOCK:
                    state = load_state(state_file)
                    if cid in state["chapters_done"]:
                        state["chapters_done"].pop(cid, None)
                    else:
                        state["chapters_done"][cid] = time.strftime("%Y-%m-%dT%H:%M:%S%z")
                    save_state(state_file, state)
                self._json(200, {"ok": True, "state": state})
                return

            if self.path == "/api/reset_ids":
                ids = body.get("ids", [])
                with LOCK:
                    state = load_state(state_file)
                    for qid in ids:
                        state["attempts"].pop(qid, None)
                    save_state(state_file, state)
                self._json(200, {"ok": True, "state": state})
                return

            self._json(404, {"error": "not found"})

        def log_message(self, format: str, *args) -> None:
            return

    return Handler


def main() -> None:
    parser = argparse.ArgumentParser(description="Mastery Runbook Server")
    parser.add_argument("--dir", default=".", help="Path to runbook directory")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8742)
    parser.add_argument("--validate", action="store_true", help="Validate runbook and exit")
    parser.add_argument("--init", metavar="DIR", help="Scaffold a starter runbook and exit")
    parser.add_argument("--open", action="store_true", help="Open runbook in default browser")
    args = parser.parse_args()

    if args.init:
        sys.exit(init_runbook(Path(args.init).expanduser().resolve()))

    runbook_dir = Path(args.dir).expanduser().resolve()
    if args.validate:
        sys.exit(validate_runbook(runbook_dir))

    if not (runbook_dir / "manifest.json").is_file():
        print(f"ERROR: No manifest.json found in {runbook_dir}. Run with --init first.", file=sys.stderr)
        sys.exit(1)

    server = ThreadingHTTPServer((args.host, args.port), make_handler(runbook_dir))
    url = f"http://{args.host}:{args.port}"
    print(f"Mastery Runbook running at {url} (dir={runbook_dir})")
    if args.open:
        threading.Timer(0.4, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
