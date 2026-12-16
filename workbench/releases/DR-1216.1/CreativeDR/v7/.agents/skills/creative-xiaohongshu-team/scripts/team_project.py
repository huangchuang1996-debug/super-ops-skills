#!/usr/bin/env python3
"""Coordinate member contracts on the existing production project; stdlib only.

Creates records, checks explicit handoffs and marks affected records stale.
Does not run agents, generate media, install tools, log in, publish or schedule.
"""
import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
SKILL = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("production_runtime", SKILL / "scripts/workflow_project.py")
runtime = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runtime)
SCOPE = "Explicit member contracts, dependencies, artifact records and capability evidence; not aesthetic certification or automatic execution."


def catalog():
    return runtime.read_json(SKILL / "assets/expert_teams.json")["teams"]


def find_team(team_id):
    teams = catalog()
    if team_id is None and len(teams) == 1:
        return teams[0]
    result = next((t for t in teams if t["id"] == team_id), None)
    if result is None:
        raise ValueError("Choose a team: " + ", ".join(t["id"] for t in teams))
    return result


def write_new(path, value):
    runtime.write_json(path, value)


def replace_json(path, value):
    # Read/modify commands are single-owner operations; never run them concurrently.
    temp = path.with_name(path.name + ".writing")
    with temp.open("x", encoding="utf-8") as handle:
        json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
        handle.write("\n")
    temp.replace(path)


def team_record(team, mode, scope, workflow_id=None):
    selected_workflow = workflow_id or team["workflow_ids"][0]
    if selected_workflow not in team["workflow_ids"]:
        raise ValueError("Workflow is not owned by this team")
    selected = set(team.get("workflow_member_ids", {}).get(selected_workflow, [m["id"] for m in team["members"]]))
    if not selected:
        raise ValueError("Workflow member profile is empty")
    return {
        "workflow_id": selected_workflow,
        "editorial_contract_version": "6.2" if selected_workflow == "social-carousel" else None,
        "team_id": team["id"], "team_name": team["name"], "skill_name": team["skill_name"],
        "mode": mode, "task_scope": scope,
        "assignment_policy": "one_agent_sequential" if mode == "lean" else "bounded_subagents_when_available",
        "parallel_limit": 1 if mode == "lean" else 3,
        "members": [{
            "id": m["id"], "name": m["name"], "status": "planned", "version": 1,
            "brief_version": None, "depends_on": m.get("depends_on", []),
            "external_depends_on": [], "input_versions": {}, "artifact_ids": [],
            "capability_ids": [], "inspection": None, "execution_mode": "not_run", "run_id": None,
            "expected_inputs": m["inputs"], "expected_outputs": m["outputs"],
            "checks": m["checks"], "repair_to": m.get("repair_to", []),
            "candidate_component_ids": m.get("component_ids", []),
            "optional": m.get("optional", False), "skip_reason": None,
            "skill_card": "references/members/" + m["id"] + ".md"
        } for m in team["members"] if m["id"] in selected]
    }


def graph(plan):
    tasks = {}
    for team in plan.get("teams", []):
        for member in team.get("members", []):
            key = team["team_id"] + "/" + member["id"]
            if key in tasks:
                raise ValueError("Duplicate member task: " + key)
            tasks[key] = (team, member)
    edges = {}
    for key, (team, member) in tasks.items():
        edges[key] = [team["team_id"] + "/" + d for d in member.get("depends_on", [])] + member.get("external_depends_on", [])
        if len(edges[key]) != len(set(edges[key])):
            raise ValueError("Duplicate dependency: " + key)
        if any(d not in tasks for d in edges[key]):
            raise ValueError("Unknown dependency: " + key)
    seen, active = set(), set()
    def visit(key):
        if key in active:
            raise ValueError("Dependency cycle at " + key)
        if key in seen:
            return
        active.add(key)
        for dep in edges[key]:
            visit(dep)
        active.remove(key)
        seen.add(key)
    for key in tasks:
        visit(key)
    return tasks, edges


def initialize(root, team_id, title, workflow_id, mode):
    team = find_team(team_id)
    workflow_id = workflow_id or team["workflow_ids"][0]
    if workflow_id not in team["workflow_ids"]:
        raise ValueError("Workflow is not owned by this team")
    record = team_record(team, mode, "Own the requested final deliverable", workflow_id)
    graph({"teams": [record]})
    result = runtime.initialize(root, workflow_id, title)
    project = runtime.read_json(root / "production_manifest.json")
    plan = {
        "schema_version": "4.0", "project_id": project["project_id"],
        "main_team": team["id"], "brief_version": 1, "teams": [record],
        "component_selections": [], "change_log": [],
        "policy": {"no_self_managed_keys": True, "single_final_owner": True,
                   "production_parallel_default": 1, "routine_review_by_team": True},
        "budget_policy": team.get("budget", {}),
        "scope": SCOPE
    }
    write_new(root / "team_plan.json", plan)
    result.update(team=team["id"], member_skills=len(record["members"]), mode=mode, agents_started=0)
    return result


def attach(root, team_id, mode, scope, workflow_id=None):
    team = find_team(team_id)
    plan = runtime.read_json(root / "team_plan.json")
    if not scope.strip():
        raise ValueError("Give the supporting team a bounded task scope")
    if any(t["team_id"] == team["id"] for t in plan["teams"]):
        raise ValueError("Team already attached; update its task scope without duplicating it")
    plan["teams"].append(team_record(team, mode, scope, workflow_id))
    graph(plan)
    replace_json(root / "team_plan.json", plan)
    return {"attached": team["id"], "main_team": plan["main_team"], "project_id": plan["project_id"], "agents_started": 0, "scope": SCOPE}


def check(root, selected=None):
    checker = runtime.Checker(root)
    plan = checker.load("team_plan.json")
    brief = checker.load("brief.json")
    project = checker.load("production_manifest.json")
    capabilities = checker.load("capability_snapshot.json")
    registry = checker.load("assets/asset_registry.json")
    for name, obj in [("team_plan", plan), ("brief", brief), ("capabilities", capabilities)]:
        checker.credentials(obj, name)
    if plan.get("project_id") != project.get("project_id"):
        checker.add("PROJECT_MISMATCH", "Member plan and production records belong to different projects")
    for key in ["objective", "audience", "platform"]:
        if not isinstance(brief.get(key), str) or not brief[key].strip():
            checker.add("BRIEF_INCOMPLETE", "Specify " + key + " or record an assumption", "brief.json")
    if plan.get("policy", {}).get("no_self_managed_keys") is not True:
        checker.add("NO_KEY_POLICY_MISSING", "Keep the user's no-key policy")
    assets = checker.index(checker.array(registry, "assets", "assets"), "id", "assets")
    caps = checker.index(checker.array(capabilities, "capabilities", "capabilities"), "id", "capabilities")
    try:
        tasks, edges = graph(plan)
    except (KeyError, TypeError, ValueError) as exc:
        checker.add("TEAM_GRAPH_INVALID", str(exc))
        tasks, edges = {}, {}
    if not tasks:
        checker.add("TEAM_EMPTY", "Member plan has no valid tasks")
    if selected and selected not in tasks:
        checker.add("MEMBER_UNKNOWN", "Use team-id/member-id")
    for cid, cap in caps.items():
        checker.credentials(cap, "capability:" + cid)
    for choice in plan.get("component_selections", []):
        checker.capability(choice.get("capability_id"), caps, "component_selection")
    for key, (team, member) in tasks.items():
        status = member.get("status")
        if status not in runtime.STAGE_STATES:
            checker.add("MEMBER_STATUS_INVALID", "Unknown member task status", key)
        if status == "skipped":
            if member.get("optional") is not True or not member.get("skip_reason"):
                checker.add("MEMBER_SKIP_UNJUSTIFIED", "Only optional work with a reason may be skipped", key)
        requires_inputs = status in {"in_progress", "produced", "checked", "accepted"} or key == selected
        if requires_inputs:
            for dep in edges[key]:
                previous = tasks[dep][1]
                if previous.get("status") != "accepted":
                    checker.add("MEMBER_DEPENDENCY_NOT_ACCEPTED", "Await accepted dependency " + dep, key)
            if not member.get("capability_ids"):
                checker.add("MEMBER_CAPABILITY_MISSING", "Record the actual host/tool capability needed or used", key)
            for cid in member.get("capability_ids", []):
                checker.capability(cid, caps, key)
        if status == "accepted":
            if member.get("brief_version") != plan.get("brief_version"):
                checker.add("MEMBER_BRIEF_STALE", "Accepted work uses a different brief version", key)
            for dep in edges[key]:
                if member.get("input_versions", {}).get(dep) != tasks[dep][1].get("version"):
                    checker.add("MEMBER_INPUT_STALE", "Recorded input version differs: " + dep, key)
            if not member.get("artifact_ids") or not checker.inspection(member):
                checker.add("MEMBER_EVIDENCE_MISSING", "Accepted work needs real outputs and passed inspection", key)
            checker.require_assets(member.get("artifact_ids", []), assets, key)
            if member.get("execution_mode") not in {"sequential", "subagent"}:
                checker.add("MEMBER_EXECUTION_MISSING", "Record how the work actually ran", key)
            if member.get("execution_mode") == "subagent" and not member.get("run_id"):
                checker.add("MEMBER_AGENT_EVIDENCE_MISSING", "Independent-agent claim needs a real run reference", key)
    complete = bool(tasks) and all(m.get("status") in {"accepted", "skipped"} for _, m in tasks.values())
    if selected is None and not complete:
        checker.add("TEAM_WORK_INCOMPLETE", "Some member work is not accepted; inspect the next member's prerequisites")
    editorial = None
    has_carousel = project.get("workflow_id") == "social-carousel" or any(
        t.get("workflow_id") == "social-carousel" for t in plan.get("teams", []))
    accepted_final = any(m.get("id") == "xhs-review-delivery" and m.get("status") == "accepted" for _, m in tasks.values())
    if has_carousel and (selected is None or (selected and selected.endswith("/xhs-review-delivery")) or accepted_final):
        editorial = runtime.editorial_release_check(root)
        for item in editorial.get("diagnostics", []):
            checker.add("EDITORIAL_" + item["code"], item["message"], item.get("path", "reviews/deck_qc.json"))
    errors = sum(d["severity"] == "error" for d in checker.diagnostics)
    return {"ready": errors == 0, "team_work_complete": complete and errors == 0,
            "checked_member": selected, "editorial_release_ready": editorial.get("release_ready") if editorial else None,
            "errors": errors, "diagnostics": checker.diagnostics, "scope": SCOPE}


def invalidate(root, selected, reason):
    if not reason.strip():
        raise ValueError("A targeted repair needs an observed reason")
    plan = runtime.read_json(root / "team_plan.json")
    tasks, edges = graph(plan)
    if selected not in tasks:
        raise ValueError("Unknown team-id/member-id")
    affected = {selected}
    while True:
        more = {key for key, deps in edges.items() if any(d in affected for d in deps)}
        if more <= affected:
            break
        affected |= more
    asset_ids = set()
    for key in affected:
        member = tasks[key][1]
        member["status"] = "stale"
        member["version"] = member.get("version", 1) + 1
        asset_ids.update(member.get("artifact_ids", []))
    registry = runtime.read_json(root / "assets/asset_registry.json")
    for item in registry.get("assets", []):
        if item.get("id") in asset_ids:
            item["status"] = "stale"
    project = runtime.read_json(root / "production_manifest.json")
    stale_stages = {s["id"] for s in project["stages"] if asset_ids.intersection(s.get("artifact_ids", []))}
    while True:
        more = {s["id"] for s in project["stages"] if any(d in stale_stages for d in s.get("depends_on", []))}
        if more <= stale_stages:
            break
        stale_stages |= more
    for stage in project["stages"]:
        if stage["id"] in stale_stages:
            stage["status"] = "stale"
    plan["change_log"].append({"at": datetime.now(timezone.utc).isoformat(), "reason": reason,
                               "affected_members": sorted(affected), "affected_stages": sorted(stale_stages),
                               "files_deleted": 0})
    replace_json(root / "team_plan.json", plan)
    replace_json(root / "assets/asset_registry.json", registry)
    replace_json(root / "production_manifest.json", project)
    return {"marked_stale": sorted(affected), "affected_stages": sorted(stale_stages), "files_deleted": 0,
            "note": "Versions and status changed; successful unrelated work and original media remain intact."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="Show supplied teams and their member skill modules")
    init = commands.add_parser("init", help="Initialize one real production project plus member plan")
    init.add_argument("project", type=Path)
    init.add_argument("--team")
    init.add_argument("--workflow")
    init.add_argument("--title", required=True)
    init.add_argument("--mode", choices=["lean", "full"], default="full")
    add = commands.add_parser("attach", help="Attach a supporting team to the same project state")
    add.add_argument("project", type=Path)
    add.add_argument("--team")
    add.add_argument("--workflow")
    add.add_argument("--scope", required=True)
    add.add_argument("--mode", choices=["lean", "full"], default="lean")
    check_cmd = commands.add_parser("check", help="Check real member handoffs; use workflow_project.py for stage checks")
    check_cmd.add_argument("project", type=Path)
    check_cmd.add_argument("--member")
    stale = commands.add_parser("invalidate", help="Mark affected work stale without deleting media")
    stale.add_argument("project", type=Path)
    stale.add_argument("--member", required=True)
    stale.add_argument("--reason", required=True)
    args = parser.parse_args()
    if args.command == "list":
        result = {"teams": [{"id": t["id"], "name": t["name"], "skill_name": t["skill_name"],
                              "workflows": t["workflow_ids"], "member_skills": len(t["members"])} for t in catalog()]}
    else:
        root = args.project.resolve()
        if args.command == "init":
            if not args.title.strip():
                raise ValueError("Title cannot be empty")
            result = initialize(root, args.team, args.title, args.workflow, args.mode)
        elif args.command == "attach":
            result = attach(root, args.team, args.mode, args.scope, args.workflow)
        elif args.command == "check":
            result = check(root, args.member)
        else:
            result = invalidate(root, args.member, args.reason)
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 2 if args.command == "check" and not result["ready"] else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"ready": False, "error": str(exc), "scope": SCOPE}, ensure_ascii=False))
        raise SystemExit(2)
