#!/usr/bin/env python3
"""Local scoped creative memory. Python stdlib only; no network or LLM calls.

One shared SQLite event log; explicit corrections retain their original scope.
This is retrieval and workflow feedback, not model training or account sync.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import sqlite3
import sys
from datetime import datetime, timezone
import uuid

SCOPES = {"global": 0, "team": 1, "workflow": 2, "brand": 3, "project": 4, "task": 5}
KINDS = ("explicit", "inferred", "recipe")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def stamp(value):
    d = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if d.tzinfo is None:
        raise ValueError("timestamps must include timezone")
    return d


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def resolve_root(value=None):
    if value or os.environ.get("CREATIVE_MEMORY_ROOT"):
        return Path(value or os.environ["CREATIVE_MEMORY_ROOT"]).expanduser().resolve()
    for folder in [Path.cwd(), *Path.cwd().parents]:
        config = folder / "creative_workspace.json"
        if config.is_file():
            loc = read(config).get("memory_root")
            if loc:
                return (folder / loc).resolve()
    raise ValueError("Specify --root, CREATIVE_MEMORY_ROOT, or creative_workspace.json; do not create separate memories per team")


class Memory:
    def __init__(self, root):
        self.root = Path(root).resolve()
        self.root.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(self.root / "memory.sqlite3", timeout=30)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA busy_timeout=30000")
        self.db.execute("CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY AUTOINCREMENT, id TEXT UNIQUE NOT NULL, ts TEXT NOT NULL, type TEXT NOT NULL, data TEXT NOT NULL)")
        self.db.execute("CREATE TABLE IF NOT EXISTS meta (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
        self.db.execute("INSERT OR IGNORE INTO meta VALUES ('schema', '6')")
        version = self.db.execute("SELECT value FROM meta WHERE key='schema'").fetchone()[0]
        if version != "6":
            raise ValueError("Unsupported schema: " + version)
        self.db.commit()

    def close(self):
        self.db.close()

    def events(self):
        return [{"seq": row[0], "id": row[1], "timestamp": row[2], "type": row[3], "data": json.loads(row[4])}
                for row in self.db.execute("SELECT seq,id,ts,type,data FROM events ORDER BY seq")]

    def _append(self, typ, data, eid=None):
        eid = eid or "MEM-" + uuid.uuid4().hex
        payload = json.dumps(data, ensure_ascii=False, sort_keys=True, allow_nan=False)
        old = self.db.execute("SELECT type,data FROM events WHERE id=?", (eid,)).fetchone()
        if old:
            if old != (typ, payload):
                raise ValueError("Idempotency ID already used for different content")
            return {"id": eid, "already_exists": True}
        self.db.execute("INSERT INTO events(id,ts,type,data) VALUES (?,?,?,?)", (eid, now(), typ, payload))
        return {"id": eid, "already_exists": False}

    def active(self, at=None):
        current = stamp(at) if at else datetime.now(timezone.utc)
        # A historical view must ignore later assertions and retractions, not
        # merely test expiry against the requested date.
        events = [e for e in self.events() if stamp(e["timestamp"]) <= current]
        inactive = set()
        # A revision permanently supersedes its predecessor; retracting the revision
        # does not silently revive an old preference. Restore explicitly by a new event.
        for e in events:
            d = e["data"]
            if e["type"] == "retract":
                inactive.add(d["target_id"])
            if e["type"] == "assert" and d.get("supersedes"):
                inactive.add(d["supersedes"])
        return [e for e in events if e["type"] == "assert" and e["id"] not in inactive
                and (not e["data"].get("expires_at") or stamp(e["data"]["expires_at"]) > current)]

    def remember(self, statement, scope, target, slot, kind="explicit", source="", evidence=None,
                 confidence=None, polarity="prefer", supersedes=None, expires_at=None, event_id=None):
        if scope not in SCOPES or kind not in KINDS or polarity not in ("prefer", "avoid", "lock"):
            raise ValueError("Invalid scope, kind or polarity")
        if not statement.strip() or not slot.strip() or not source.strip():
            raise ValueError("statement, slot and source are required")
        if (scope != "global" and not target.strip()) or (scope == "global" and target):
            raise ValueError("Non-global scope requires target; global scope requires empty target")
        confidence = (1.0 if kind == "explicit" else 0.5) if confidence is None else float(confidence)
        if not math.isfinite(confidence) or not 0 <= confidence <= 1 or (kind == "inferred" and confidence > 0.75):
            raise ValueError("confidence must be finite in [0,1]; inferred maximum is .75")
        if expires_at:
            stamp(expires_at)
        evidence = evidence or []
        if not isinstance(evidence, list) or not all(isinstance(x, str) and x for x in evidence):
            raise ValueError("evidence must be a list of nonempty references")
        if kind == "recipe" and not evidence:
            raise ValueError("A recipe needs real execution/QA evidence; hypotheses use inferred")
        data = dict(statement=statement, scope=scope, target=target, slot=slot, kind=kind,
                    source=source, evidence=evidence, confidence=confidence, polarity=polarity,
                    supersedes=supersedes, expires_at=expires_at)
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if supersedes:
                old = next((e for e in self.active() if e["id"] == supersedes), None)
                if not old:
                    raise ValueError("Superseded event must be active")
                if any(old["data"][k] != data[k] for k in ("scope", "target", "slot")):
                    raise ValueError("Revision must retain scope, target and slot; create scoped exception separately")
                if old["data"]["kind"] == "explicit" and kind != "explicit":
                    raise ValueError("Inferred preferences or recipes cannot supersede explicit user preferences")
            return self._append("assert", data, event_id)

    def retract(self, target_id, reason):
        if not reason.strip():
            raise ValueError("Retraction reason required")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if not any(e["id"] == target_id for e in self.active()):
                raise ValueError("Retraction target must be active")
            return self._append("retract", {"target_id": target_id, "reason": reason})

    def recall(self, context=None, query="", at=None):
        context = context or {}
        unknown = set(context) - set(SCOPES)
        if unknown:
            raise ValueError("Unknown context keys: " + ",".join(sorted(unknown)))
        candidates = []
        for e in self.active(at):
            d = e["data"]
            if d["scope"] != "global" and d["target"] != context.get(d["scope"]):
                continue
            candidates.append(e)
        candidates.sort(key=lambda e: (e["data"]["kind"] == "explicit", SCOPES[e["data"]["scope"]], stamp(e["timestamp"]), e["seq"]), reverse=True)
        effective, alternatives, winners = [], [], {}
        for e in candidates:
            key = e["data"]["slot"]
            if key not in winners:
                winners[key] = e["id"]
                effective.append(e)
            else:
                alternatives.append({**e, "shadowed_by": winners[key]})
        if query:
            # Resolve precedence before searching: a matching hypothesis must
            # not hide an unrelated-worded explicit lock for the same slot.
            def matches(e):
                return query.casefold() in (e["data"]["statement"] + " " + e["data"]["slot"]).casefold()
            effective = [e for e in effective if e["data"]["kind"] == "explicit" or matches(e)]
            selected = {e["id"] for e in effective}
            alternatives = [e for e in alternatives if e["shadowed_by"] in selected or matches(e)]
        return {"context": context, "effective": effective, "alternatives": alternatives,
                "precedence": "explicit before inferred/recipe, then task/project/brand/workflow/team/global, then event timestamp; insertion order only breaks exact time ties; scoped retrieval only",
                "instruction": "Apply effective explicit records. Treat inferred records as hypotheses, not user approvals. Inspect alternatives for conflicts."}

    def outcome(self, experiment_id, scope, target, observations, evidence, decision, limitation):
        if scope not in SCOPES or (scope != "global" and not target) or (scope == "global" and target):
            raise ValueError("Invalid outcome scope/target")
        if not experiment_id or not isinstance(observations, dict) or not observations or not evidence or not limitation:
            raise ValueError("Outcome needs experiment_id, observations, evidence and limitation")
        if decision not in ("keep", "revise", "inconclusive"):
            raise ValueError("decision must be keep/revise/inconclusive")
        with self.db:
            return self._append("outcome", dict(experiment_id=experiment_id, scope=scope, target=target,
                                observations=observations, evidence=evidence, decision=decision, limitation=limitation))

    def export(self, dest):
        dest = Path(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        obj = {"schema_version": 6, "exported_at": now(), "events": self.events()}
        # Exclusive create avoids overwriting a snapshot accidentally.
        with dest.open("x", encoding="utf-8") as handle:
            json.dump(obj, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
        return {"file": str(dest.resolve()), "event_count": len(obj["events"]),
                "sha256": hashlib.sha256(dest.read_bytes()).hexdigest()}

    def import_v6(self, path):
        obj = read(path)
        if obj.get("schema_version") != 6 or not isinstance(obj.get("events"), list):
            raise ValueError("Not a V6 full export")
        count = 0
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            ids = {e["id"] for e in self.events()}
            for e in obj["events"]:
                if e["type"] not in ("assert", "retract", "outcome"):
                    raise ValueError("Unknown event type")
                stamp(e["timestamp"])
                d = e["data"]
                if e["type"] == "assert":
                    if d.get("scope") not in SCOPES or d.get("kind") not in KINDS:
                        raise ValueError("Invalid assertion in export")
                    if not all(isinstance(d.get(k), str) and d[k].strip() for k in ("statement", "slot", "source")):
                        raise ValueError("Missing assertion text, slot or source")
                    if d.get("scope") != "global" and not d.get("target"):
                        raise ValueError("Missing scoped target in export")
                    if d.get("scope") == "global" and d.get("target"):
                        raise ValueError("Global assertion cannot have target")
                    if d.get("polarity") not in ("prefer", "avoid", "lock") or not isinstance(d.get("evidence"), list):
                        raise ValueError("Invalid polarity/evidence")
                    conf = d.get("confidence")
                    if not isinstance(conf, (int, float)) or not math.isfinite(conf) or not 0 <= conf <= 1:
                        raise ValueError("Invalid confidence in export")
                    if d["kind"] == "inferred" and conf > .75:
                        raise ValueError("Invalid inferred confidence in export")
                    if d["kind"] == "recipe" and not d.get("evidence"):
                        raise ValueError("Recipe is missing execution evidence")
                    if d.get("expires_at"):
                        stamp(d["expires_at"])
                pointer = d.get("supersedes") if e["type"] == "assert" else d.get("target_id") if e["type"] == "retract" else None
                if pointer and pointer not in ids:
                    raise ValueError("Export has a missing predecessor")
                if pointer:
                    predecessor = self.db.execute("SELECT type,data,ts FROM events WHERE id=?", (pointer,)).fetchone()
                    if not predecessor or predecessor[0] != "assert":
                        raise ValueError("Revision/retraction predecessor must be an assertion")
                    previous = json.loads(predecessor[1])
                    if stamp(e["timestamp"]) < stamp(predecessor[2]):
                        raise ValueError("Revision/retraction cannot precede the original event")
                    if e["type"] == "assert":
                        if any(previous[k] != d.get(k) for k in ("scope", "target", "slot")):
                            raise ValueError("Imported revision must retain scope, target and slot")
                        if previous["kind"] == "explicit" and d["kind"] != "explicit":
                            raise ValueError("Imported inferred preferences or recipes cannot supersede explicit preferences")
                payload = json.dumps(d, ensure_ascii=False, sort_keys=True, allow_nan=False)
                old = self.db.execute("SELECT ts,type,data FROM events WHERE id=?", (e["id"],)).fetchone()
                if old:
                    if old != (e["timestamp"], e["type"], payload):
                        raise ValueError("Import conflicts with existing ID")
                    continue
                self.db.execute("INSERT INTO events(id,ts,type,data) VALUES (?,?,?,?)", (e["id"], e["timestamp"], e["type"], payload))
                ids.add(e["id"])
                count += 1
        return {"imported": count, "existing_store_preserved": True}

    def seed(self, path):
        obj = read(path)
        results = []
        for group in ("global_preferences", "project_locks", "rejected_directions", "inferred_candidates"):
            for item in obj.get(group, []):
                scope, _, target = item.get("scope", "global").partition(":")
                if scope != "global" and not target:
                    # Legacy workflow preference was global delivery policy, not a workflow ID.
                    if item.get("id") == "PREF-WORK-001":
                        scope, target = "global", ""
                    else:
                        raise ValueError("Legacy scoped seed needs a target: " + str(item.get("id")))
                if scope == "team" and target == "copy":
                    target = "copy-strategy"
                slot = item.get("slot") or {"PREF-COPY-001": "copy.brand_voice", "PREF-WORK-001": "delivery.operation_policy", "LOCK-XMZ-001": "copy.headline", "REJ-XMZ-001": "copy.rejected_headline"}.get(item.get("id"), item.get("id", "preference"))
                seed_id = "SEED-" + item["id"]
                if not any(e["id"] == seed_id for e in self.events()) and any(
                    e["data"]["kind"] == "explicit" and e["data"]["scope"] == scope
                    and e["data"]["target"] == target and e["data"]["slot"] == slot for e in self.active()
                ):
                    results.append({"id": seed_id, "skipped": "existing explicit preference retained"})
                    continue
                results.append(self.remember(item["statement"], scope, target, slot,
                    kind="inferred" if group == "inferred_candidates" else "explicit",
                    source=item.get("source") or item.get("reason") or "user-confirmed seed supplied in this conversation",
                    confidence=item.get("confidence"), polarity="avoid" if group == "rejected_directions" else "lock" if group == "project_locks" else "prefer",
                    event_id=seed_id))
        return {"records": results}

    def migrate_v5(self, folder):
        """Import recognizable V5 preference records; ambiguous ones stay quarantined.

        Never infer a target from a sanitized filename. Source files remain untouched.
        V5 has no defined retraction semantics, so unknown statuses are not activated.
        """
        folder = Path(folder).resolve()
        paths = sorted((folder / "preferences").glob("*.json")) + sorted((folder / "projects").glob("*.json"))
        feedback = folder / "events" / "feedback.jsonl"
        records = []
        for path in paths:
            obj = read(path)
            for key in ("preferences", "brands", "items", "candidates", "locks"):
                if isinstance(obj.get(key), list):
                    records.extend(obj[key])
        if feedback.is_file():
            records.extend(json.loads(line) for line in feedback.read_text(encoding="utf-8").splitlines() if line.strip())
        seen, imported, quarantine = set(), [], []
        for item in records:
            identity = item.get("event_id") or item.get("id") or hashlib.sha256(json.dumps(item, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
            if identity in seen:
                continue
            seen.add(identity)
            try:
                if item.get("status", "active") != "active":
                    raise ValueError("Legacy status needs manual interpretation")
                scope, _, embedded = item.get("scope", "").partition(":")
                target = item.get("target") or embedded
                if scope == "workflow" and not target and identity == "PREF-WORK-001":
                    scope = "global"
                if scope == "team" and target == "copy":
                    target = "copy-strategy"
                kind = item.get("explicitness") or item.get("type") or ("explicit" if item.get("source") == "explicit_user_rejection" or identity == "REJ-XMZ-001" else None)
                if kind not in ("explicit", "inferred"):
                    raise ValueError("No reliable explicitness recorded")
                polarity = "avoid" if item.get("feedback_type") == "reject" or identity == "REJ-XMZ-001" else "lock" if item.get("feedback_type") == "lock" or identity == "LOCK-XMZ-001" else "prefer"
                slot = item.get("slot") or {"PREF-COPY-001": "copy.brand_voice", "PREF-WORK-001": "delivery.operation_policy", "LOCK-XMZ-001": "copy.headline", "REJ-XMZ-001": "copy.rejected_headline"}.get(identity, "legacy." + identity)
                result = self.remember(item["statement"], scope, target, slot, kind,
                    source=item.get("source") or "V5 retained preference record", evidence=item.get("evidence_refs", []),
                    confidence=item.get("confidence"), polarity=polarity, event_id="V5-" + identity)
                imported.append(result)
            except (ValueError, KeyError, TypeError) as exc:
                quarantine.append({"legacy_id": identity, "reason": str(exc), "record": item})
        return {"imported_or_existing": imported, "quarantine": quarantine, "source_files_changed": False,
                "note": "Full legacy source remains in its original folder; ambiguous scope/status is not activated."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root")
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("init")
    add = sp.add_parser("remember")
    for name in ("statement", "scope", "slot", "source"):
        add.add_argument("--" + name, required=True)
    add.add_argument("--target", default="")
    add.add_argument("--kind", choices=KINDS, default="explicit")
    add.add_argument("--polarity", choices=("prefer", "avoid", "lock"), default="prefer")
    add.add_argument("--confidence", type=float)
    add.add_argument("--evidence", action="append", default=[])
    add.add_argument("--supersedes")
    add.add_argument("--expires-at")
    add.add_argument("--event-id")
    ret = sp.add_parser("retract")
    ret.add_argument("--id", required=True)
    ret.add_argument("--reason", required=True)
    rec = sp.add_parser("recall")
    for scope in SCOPES:
        if scope != "global":
            rec.add_argument("--" + scope)
    rec.add_argument("--query", default="")
    sp.add_parser("history")
    exp = sp.add_parser("export")
    exp.add_argument("--output", required=True)
    for command in ("import", "seed", "outcome", "migrate-v5"):
        sub = sp.add_parser(command)
        sub.add_argument("--input", required=True)
    args = ap.parse_args()
    mem = Memory(resolve_root(args.root))
    try:
        if args.cmd == "init":
            out = {"root": str(mem.root), "schema_version": 6, "events": len(mem.events())}
        elif args.cmd == "remember":
            out = mem.remember(**{k: v for k, v in vars(args).items() if k not in ("root", "cmd")})
        elif args.cmd == "retract":
            out = mem.retract(args.id, args.reason)
        elif args.cmd == "recall":
            out = mem.recall({s: getattr(args, s) for s in SCOPES if s != "global" and getattr(args, s)}, args.query)
        elif args.cmd == "history":
            out = {"events": mem.events()}
        elif args.cmd == "export":
            out = mem.export(args.output)
        elif args.cmd == "import":
            out = mem.import_v6(args.input)
        elif args.cmd == "seed":
            out = mem.seed(args.input)
        elif args.cmd == "migrate-v5":
            out = mem.migrate_v5(args.input)
        else:
            out = mem.outcome(**read(args.input))
        print(json.dumps(out, ensure_ascii=False, indent=2, allow_nan=False))
    finally:
        mem.close()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2)
