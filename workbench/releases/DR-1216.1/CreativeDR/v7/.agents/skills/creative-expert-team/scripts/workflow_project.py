#!/usr/bin/env python3
"""Initialize/check explicit production records; stdlib, no network or generation.

check --stage checks that stage's prerequisites, plus global record integrity.
check without --stage checks the whole project for completion. A passing result
does not certify aesthetics or independently verify remote-resource declarations.
"""
import argparse
import importlib.util
import json
import math
import re
import sys
import uuid
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
ACCESS = {"native", "no_key_local", "subscription_login", "oauth_only"}
STATES = {"planned", "in_progress", "produced", "checked", "accepted", "blocked", "stale"}
STAGE_STATES = STATES | {"skipped"}
MEDIA = {"video", "video_take", "animatic", "previs_video"}
CONTROL_ROLES = {"first_frame", "end_frame", "depth", "normals", "pose", "mask", "camera_trajectory", "motion_video"}
ALIASES = {"firstframe": "first_frame", "endframe": "end_frame", "camera_path": "camera_trajectory"}
SCOPE = "Explicit structure/prerequisites and declared controls only; not full provider-schema validation, aesthetic certification, media playback, live account verification, or permission to spend/publish."


def editorial_release_check(root):
    """Check the current per-page review records without claiming visual judgment."""
    try:
        module_spec = importlib.util.spec_from_file_location("editorial_release_gate", SKILL / "scripts/editorial_gate.py")
        module = importlib.util.module_from_spec(module_spec)
        module_spec.loader.exec_module(module)
        return module.check(root)
    except (OSError, ValueError, TypeError, ImportError, AttributeError) as exc:
        return {"release_ready": False, "diagnostics": [{"severity": "error", "code": "EDITORIAL_GATE_UNAVAILABLE", "message": str(exc), "path": "scripts/editorial_gate.py"}]}


def read_json(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(str(path) + " must contain an object")
    return value


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        json.dump(value, out, ensure_ascii=False, indent=2, allow_nan=False)
        out.write("\n")


def initialize(root, workflow_id, title):
    workflows = read_json(SKILL / "assets/workflows.json")["workflows"]
    workflow = next((w for w in workflows if w["id"] == workflow_id), None)
    if workflow is None:
        raise ValueError("Unknown workflow; choose: " + ", ".join(w["id"] for w in workflows))
    if root.exists() and any(root.iterdir()):
        raise ValueError("Refusing to overwrite a nonempty project directory")
    manifest = read_json(SKILL / "assets/production_manifest.template.json")
    manifest.update(project_id="PRJ-" + uuid.uuid4().hex[:12], title=title,
                    workflow_id=workflow_id, created_at=datetime.now(timezone.utc).isoformat())
    if workflow_id == "social-carousel":
        manifest["editorial_contract_version"] = "6.2"
    manifest["stages"] = []
    previous = []
    root.mkdir(parents=True, exist_ok=True)
    for stage in workflow["stages"]:
        manifest["stages"].append({
            "id": stage["id"], "owner": stage["owner"], "status": "planned",
            "depends_on": previous[:], "required_capabilities": [],
            "optional": stage.get("optional", stage["id"] == "previs"),
            "required_by_brief": False, "skip_reason": None,
            "input_artifact_ids": [], "artifact_ids": [], "inspection": None,
            "expected_outputs": stage["outputs"], "acceptance": stage["check"],
        })
        previous = [stage["id"]]
        for output in stage["outputs"]:
            parts = Path(output).parts
            if Path(output).is_absolute() or ".." in parts:
                raise ValueError("Unsafe workflow output path")
            # Dynamic SH###/EP### names are patterns, not real assets or shots.
            stable = []
            for part in parts:
                if any(ch in part for ch in "#*?{"):
                    break
                stable.append(part)
            directory = Path(*stable) if output.endswith("/") or len(stable) < len(parts) else Path(*stable).parent
            (root / directory).mkdir(parents=True, exist_ok=True)
    brief = read_json(SKILL / "assets/brief.json")
    brief["title"] = title
    brief["workflow_id"] = workflow_id
    brief["require_whitebox"] = None
    brief["mode"] = {"ai-film": "video", "narrative-series": "video", "footage-edit": "video",
                     "motion-explainer": "video", "video-replica": "video", "ui-product": "ui", "social-carousel": "social",
                     "social-research": "research", "trend-feedback": "research",
                     "copy-directing": "research"}.get(workflow_id, "image")
    brief["deliverables"] = workflow["deliverables"]
    if brief["mode"] == "video":
        brief["budget"] = {"principal_limit": None, "edit_limit": None, "principal_used": 0,
                           "edits_used": 0, "note": "Set project and per-shot budgets; do not reuse a single-image allowance for a whole film."}
    files = {"production_manifest.json": manifest, "brief.json": brief,
             "capability_snapshot.json": {"schema_version": "1.0", "capabilities": []},
             "assets/asset_registry.json": {"schema_version": "1.0", "assets": []},
             "shots/shots.json": {"schema_version": "1.0", "shots": []},
             "runs/generation_plan.json": {"schema_version": "1.0", "requests": []}}
    if workflow_id == "social-carousel":
        files["content/pages.json"] = read_json(SKILL / "assets/cover_contract.template.json")
        files["reviews/deck_qc.json"] = read_json(SKILL / "assets/cover_review.template.json")
    for name, value in files.items():
        write_json(root / name, value)
    return {"created": str(root), "workflow": workflow_id, "ready": False,
            "stages": len(manifest["stages"]), "media_created": 0,
            "diagnostics": [{"severity": "info", "code": "INITIALIZED_ONLY",
                             "message": "All stages planned; capabilities, references, shots, media and inspections remain unverified."}],
            "scope": SCOPE}


class Checker:
    def __init__(self, root):
        self.root, self.diagnostics = root, []

    def add(self, code, message, location="project", severity="error"):
        self.diagnostics.append(dict(severity=severity, code=code, location=location, message=message))

    def load(self, name):
        try:
            return read_json(self.root / name)
        except (OSError, ValueError) as exc:
            self.add("DOCUMENT_INVALID", str(exc), name)
            return {}

    def array(self, obj, key, location):
        value = obj.get(key, [])
        if not isinstance(value, list):
            self.add("LIST_REQUIRED", key + " must be a list", location)
            return []
        return value

    def index(self, records, key, location):
        result = {}
        for item in records:
            if not isinstance(item, dict) or not isinstance(item.get(key), str) or not item[key].strip():
                self.add("ID_REQUIRED", "Each record needs a nonempty " + key, location)
            elif item[key] in result:
                self.add("DUPLICATE_ID", item[key], location)
            else:
                result[item[key]] = item
        return result

    def credentials(self, value, location):
        if isinstance(value, dict):
            for key, child in value.items():
                name = key.lower().replace("-", "_")
                if name in {"api_key", "access_key", "secret_key", "client_secret", "oauth_token", "access_token", "refresh_token", "api_token", "license_key", "vidu_token", "krea_api_token", "password"} and child:
                    self.add("CREDENTIAL_FORBIDDEN", "Do not store or require user-managed credentials; value redacted", location + "." + key)
                if name in {"requires_api_key", "self_managed_key", "requires_third_party_key"} and child is not False and child is not None:
                    self.add("KEY_ROUTE_FORBIDDEN", "This route requires a user-managed key", location + "." + key)
                if name in {"access", "auth", "auth_type"} and isinstance(child, str) and child.lower() in {"api_key", "key", "secret", "bearer_token", "self_managed", "api_token", "token", "manual_token", "provider_token", "license", "license_key", "vidu_token", "krea_api_token"}:
                    self.add("KEY_ROUTE_FORBIDDEN", "Choose a verified native/local/login/OAuth route", location + "." + key)
                self.credentials(child, location + "." + key)
        elif isinstance(value, list):
            for i, child in enumerate(value):
                self.credentials(child, location + "[" + str(i) + "]")

    @staticmethod
    def inspection(record):
        item = record.get("inspection")
        return isinstance(item, dict) and item.get("result") == "passed" and all(
            isinstance(item.get(k), str) and item[k].strip() for k in ("reviewer", "checked_at", "evidence"))

    def timing(self, record, location):
        if not isinstance(record, dict):
            self.add("TIMING_INVALID", "timing must be an object", location)
            return
        frames, fps, seconds = record.get("frames"), record.get("fps"), record.get("duration_seconds")
        if all(x is None for x in (frames, fps, seconds)):
            return
        seconds_valid = isinstance(seconds, (int, float)) and not isinstance(seconds, bool) and math.isfinite(seconds) and seconds > 0
        if not seconds_valid:
            self.add("DURATION_INVALID", "duration_seconds must be positive", location)
        # A seconds-only request need not invent fps before a provider returns it.
        # Frame conversion and accepted media still require actual fps.
        if frames is None and fps is None and record.get("frame_range") is None:
            return
        try:
            if isinstance(fps, bool) or fps is None:
                raise ValueError()
            rate = float(Fraction(str(fps)))
            if not math.isfinite(rate) or rate <= 0:
                raise ValueError()
        except (ValueError, ZeroDivisionError, OverflowError):
            self.add("FPS_REQUIRED", "Record the actual positive fps, e.g. 24 or 30000/1001", location)
            return
        if frames is not None:
            if type(frames) is not int or frames <= 0:
                self.add("FRAMES_INVALID", "frames must be a positive integer", location)
            elif seconds_valid and abs(frames / rate - seconds) > (0.5 / rate + 1e-6):
                self.add("FRAME_SECOND_MISMATCH", "frames/fps is %.6fs, not the declared seconds" % (frames / rate), location)
        span = record.get("frame_range")
        if span is not None:
            if not isinstance(span, dict) or type(span.get("start")) is not int or type(span.get("end")) is not int or type(span.get("end_inclusive")) is not bool:
                self.add("FRAME_RANGE_INVALID", "Declare integer start/end and boolean end_inclusive", location)
            elif frames != span["end"] - span["start"] + int(span["end_inclusive"]):
                self.add("FRAME_RANGE_MISMATCH", "frame_range count differs from frames", location)

    def artifact(self, item, location, require_accepted=False):
        if item.get("status") not in STATES:
            self.add("STATUS_INVALID", "Unknown artifact status", location)
        required = require_accepted or item.get("status") in {"produced", "checked", "accepted"}
        path, resource = item.get("path"), item.get("resource_uri")
        if required:
            if path:
                if not isinstance(path, str):
                    self.add("ARTIFACT_PATH_INVALID", "path must be a string", location)
                else:
                    p = self.root / path
                    try:
                        exists = p.is_file() and p.stat().st_size > 0
                        if p.is_dir():
                            exists = any(f.is_file() and f.stat().st_size > 0 for f in p.rglob("*"))
                    except OSError:
                        exists = False
                    if not exists:
                        self.add("ARTIFACT_MISSING", "Artifact file is missing/empty or directory contains no real files", location)
            elif isinstance(resource, str) and resource.strip():
                check = item.get("resource_check", {})
                if not isinstance(check, dict) or check.get("exists") is not True or not check.get("verified_at") or not check.get("evidence"):
                    self.add("RESOURCE_UNVERIFIED", "Remote resource needs existence evidence and verification time", location)
                else:
                    self.add("RESOURCE_NOT_LIVE_CHECKED", "Resource existence uses recorded evidence; no network check performed", location, "warning")
            else:
                self.add("ARTIFACT_MISSING", "No real file or verified stable resource identifier", location)
        if require_accepted or item.get("status") == "accepted":
            if item.get("status") != "accepted" or item.get("inspected") is not True or not self.inspection(item):
                self.add("INSPECTION_REQUIRED", "Accepted/input assets need inspected=true and passed inspection with reviewer, time and evidence", location)
        if item.get("kind") in MEDIA and item.get("status") == "accepted":
            timing = item.get("timing", {})
            if not isinstance(timing, dict) or timing.get("observed") is not True or not timing.get("duration_seconds") or not timing.get("fps"):
                self.add("MEDIA_METADATA_REQUIRED", "Accepted video needs observed duration/fps; planning duration is not measured media", location)
        if item.get("timing"):
            self.timing(item["timing"], location + ".timing")

    def require_assets(self, ids, assets, location):
        if not isinstance(ids, list):
            self.add("LIST_REQUIRED", "artifact_ids must be a list", location)
            return
        for aid in ids:
            if not isinstance(aid, str) or aid not in assets:
                self.add("ASSET_UNKNOWN", "Referenced asset ID is missing from registry", location)
            else:
                self.artifact(assets[aid], "asset:" + aid, True)

    def capability(self, cid, capabilities, location):
        cap = capabilities.get(cid) if isinstance(cid, str) else None
        if not cap:
            self.add("CAPABILITY_MISSING", "Declare an actual capability ID", location)
            return {}
        evidence = cap.get("verification")
        if cap.get("status") != "available" or cap.get("verified") is not True or not isinstance(evidence, dict) or not evidence.get("checked_at") or not evidence.get("evidence"):
            self.add("CAPABILITY_UNVERIFIED", "Capability must be available and verified, with time and evidence", location)
        if cap.get("access") not in ACCESS:
            self.add("KEY_FREE_ROUTE_UNVERIFIED", "No verified native/local/login/OAuth access route", location)
        return cap

    def check(self, stage_id=None):
        docs = {name: self.load(name) for name in ("production_manifest.json", "brief.json", "capability_snapshot.json", "assets/asset_registry.json", "shots/shots.json", "runs/generation_plan.json")}
        for name, value in docs.items():
            self.credentials(value, name)
        project, brief = docs["production_manifest.json"], docs["brief.json"]
        for name in ("project_id", "title", "workflow_id"):
            if not isinstance(project.get(name), str) or not project[name].strip():
                self.add("PROJECT_FIELD_REQUIRED", name + " is missing")
        for name in ("objective", "audience", "platform"):
            if not isinstance(brief.get(name), str) or not brief[name].strip():
                self.add("BRIEF_INCOMPLETE", "Specify " + name + " or document a reasonable assumption", "brief.json")
        caps = self.index(self.array(docs["capability_snapshot.json"], "capabilities", "capabilities"), "id", "capabilities")
        assets = self.index(self.array(docs["assets/asset_registry.json"], "assets", "assets"), "id", "assets")
        shots = self.index(self.array(docs["shots/shots.json"], "shots", "shots"), "shot_id", "shots")
        stages = self.index(self.array(project, "stages", "stages"), "id", "stages")
        required = self.array(project, "required_capabilities", "project")
        if not required:
            self.add("CAPABILITY_MISSING", "Declare at least the host capability needed by the workflow")
        for cid in required:
            self.capability(cid, caps, "project")
        for aid, item in assets.items():
            self.artifact(item, "asset:" + aid)
        selected = stages if stage_id is None else {stage_id: stages[stage_id]} if stage_id in stages else {}
        if not selected:
            self.add("STAGE_UNKNOWN", "Requested stage is missing or stage list is empty")
        for sid, stage in stages.items():
            status = stage.get("status")
            if status not in STAGE_STATES:
                self.add("STATUS_INVALID", "Unknown stage status", sid)
            if status == "skipped":
                video = brief.get("video", {})
                whitebox = brief.get("require_whitebox") is True or (isinstance(video, dict) and video.get("require_whitebox") is True)
                if stage.get("optional") is not True or not isinstance(stage.get("skip_reason"), str) or not stage["skip_reason"].strip():
                    self.add("SKIP_UNJUSTIFIED", "Only an explicitly optional stage with skip_reason may be skipped", sid)
                if stage.get("required_by_brief") is True or (sid == "previs" and whitebox):
                    self.add("REQUIRED_STAGE_SKIPPED", "The brief explicitly requires this deliverable", sid)
                continue
            if status == "accepted":
                if not self.array(stage, "artifact_ids", sid) or not self.inspection(stage):
                    self.add("ACCEPTED_WITHOUT_EVIDENCE", "Accepted stage needs real outputs and passed inspection", sid)
                self.require_assets(stage.get("artifact_ids", []), assets, sid)
            if sid not in selected:
                continue
            if status in {"blocked", "stale"}:
                self.add("STAGE_NOT_READY", "Stage is " + status, sid)
            if status != "accepted":
                self.add("STAGE_PENDING", "Stage has not been accepted", sid, "warning")
            for dep in self.array(stage, "depends_on", sid):
                if not isinstance(dep, str) or dep not in stages or stages[dep].get("status") not in {"accepted", "skipped"}:
                    self.add("DEPENDENCY_NOT_ACCEPTED", "An upstream stage is absent or not accepted", sid)
            for cid in self.array(stage, "required_capabilities", sid):
                self.capability(cid, caps, sid)
            self.require_assets(stage.get("input_artifact_ids", []), assets, sid)
        retired = self.array(project, "retired_shot_ids", "project")
        for sid, shot in shots.items():
            if not re.fullmatch(r"(?:EP\d+[-_])?SH\d+", sid) or sid in retired:
                self.add("SHOT_ID_INVALID", "Use a unique stable SH001 or EP001_SH001; never reuse retired IDs", sid)
            if shot.get("status") not in STATES:
                self.add("STATUS_INVALID", "Unknown shot status", sid)
            if shot.get("status") == "accepted":
                if not shot.get("artifact_ids") or not self.inspection(shot):
                    self.add("ACCEPTED_WITHOUT_EVIDENCE", "Accepted shot needs an output and inspection", sid)
                self.require_assets(shot.get("artifact_ids", []), assets, sid)
            if shot.get("timing"):
                self.timing(shot["timing"], sid)
        requests = self.index(self.array(docs["runs/generation_plan.json"], "requests", "requests"), "request_id", "requests")
        if stage_id == "generate" and not requests:
            self.add("GENERATION_PLAN_EMPTY", "Declare actual shot requests and the verified generation capability before generating")
        for rid, request in requests.items():
            if stage_id != "generate":
                continue
            if request.get("stage_id") != "generate":
                self.add("REQUEST_STAGE_INVALID", "Generation requests must explicitly declare stage_id=generate", rid)
                continue
            cap = self.capability(request.get("capability_id"), caps, rid)
            supports = self.array(cap, "supports", rid)
            ids = request.get("shot_ids", [request.get("shot_id")])
            if not isinstance(ids, list) or not ids:
                self.add("SHOT_UNKNOWN", "A request needs shot_id or nonempty shot_ids", rid)
                ids = []
            controls = self.array(request, "requested_controls", rid) + self.array(request, "claimed_controls", rid)
            extra_inputs = self.array(request, "additional_reference_inputs", rid)
            if extra_inputs:
                self.require_assets(extra_inputs, assets, rid)
                controls.append("multi_reference")
            for sid in ids:
                if not isinstance(sid, str) or sid not in shots:
                    self.add("SHOT_UNKNOWN", "Request refers to a missing shot", rid)
                    continue
                shot = shots[sid]
                controls += self.array(shot, "required_controls", sid)
                for ref in self.array(shot, "references", sid):
                    if not isinstance(ref, dict):
                        self.add("REFERENCE_INVALID", "References need asset_id and role", sid)
                        continue
                    aid, role = ref.get("asset_id"), ref.get("role")
                    self.require_assets([aid], assets, sid)
                    role = ALIASES.get(role, role) if isinstance(role, str) else None
                    if not role:
                        self.add("REFERENCE_ROLE_REQUIRED", "Give each reference an explicit purpose", sid)
                    if role in CONTROL_ROLES:
                        controls.append(role)
                    if role == "first_frame" and (not isinstance(aid, str) or assets.get(aid, {}).get("kind") != "shot_frame"):
                        self.add("FIRST_FRAME_KIND", "first_frame must reference a single shot_frame, never a storyboard_sheet", sid)
            for control in controls:
                normalized = ALIASES.get(control, control) if isinstance(control, str) else None
                if normalized not in supports:
                    self.add("CONTROL_UNSUPPORTED", "Declared control is not supported by the verified capability: " + str(normalized), rid)
            if request.get("timing"):
                self.timing(request["timing"], rid)
            video_request = request.get("output_kind", "video" if project.get("workflow_id") in {"ai-film", "narrative-series"} else None) == "video"
            timing = request.get("timing")
            if video_request and (not isinstance(timing, dict) or not timing.get("duration_seconds")):
                self.add("GENERATION_TIMING_REQUIRED", "Video request needs a target duration; do not invent fps before it is known", rid)
            # Multiple planned shots alone do not imply a batch submission.
            if request.get("mode") == "batch":
                pilot = project.get("pilot", {})
                if not isinstance(pilot, dict) or pilot.get("status") != "accepted" or pilot.get("shot_id") not in shots or not pilot.get("artifact_ids") or not pilot.get("representative_reason") or not self.inspection(pilot):
                    self.add("PILOT_REQUIRED", "Explicit batch requires a representative accepted pilot with output/inspection", rid)
                else:
                    self.require_assets(pilot["artifact_ids"], assets, rid + ".pilot")
                    pilot_kinds = MEDIA if video_request else MEDIA | {"image", "shot_frame"}
                    if not any(isinstance(a, str) and assets.get(a, {}).get("kind") in pilot_kinds for a in pilot["artifact_ids"]):
                        self.add("PILOT_MEDIA_REQUIRED", "Pilot must have an inspected media output, not only a plan document", rid)
                    if pilot.get("capability_id") != request.get("capability_id") or not request.get("input_version") or pilot.get("input_version") != request.get("input_version"):
                        self.add("PILOT_STALE", "Pilot must match the actual capability and input version", rid)
        complete = bool(stages) and all(s.get("status") in {"accepted", "skipped"} for s in stages.values())
        if stage_id is None and not complete:
            self.add("PROJECT_INCOMPLETE", "Project still has unaccepted stages; use --stage to check a specific next step")
        editorial = None
        if project.get("workflow_id") == "social-carousel" and (
                stage_id is None or stage_id in {"editorial-qc", "publish-pack", "review"}
                or any(stages.get(s, {}).get("status") == "accepted" for s in ("editorial-qc", "publish-pack"))):
            editorial = editorial_release_check(self.root)
            for item in editorial.get("diagnostics", []):
                self.add("EDITORIAL_" + item["code"], item["message"], item.get("path", "reviews/deck_qc.json"))
        errors = sum(d["severity"] == "error" for d in self.diagnostics)
        return {"ready": errors == 0, "project_complete": complete and errors == 0,
                "checked_stage": stage_id, "editorial_release_ready": editorial.get("release_ready") if editorial else None,
                "errors": errors, "diagnostics": self.diagnostics, "scope": SCOPE}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create planned records only; never fabricate media")
    init.add_argument("project", type=Path)
    init.add_argument("--workflow", required=True)
    init.add_argument("--title", required=True)
    check = commands.add_parser("check", help="Check explicit prerequisites and record integrity")
    check.add_argument("project", type=Path)
    check.add_argument("--stage")
    args = parser.parse_args()
    try:
        if args.command == "init":
            if not args.title.strip():
                raise ValueError("Title cannot be empty")
            result = initialize(args.project.resolve(), args.workflow, args.title)
        else:
            result = Checker(args.project.resolve()).check(args.stage)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
        return 0 if args.command == "init" or result["ready"] else 2
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({"ready": False, "diagnostics": [{"severity": "error", "code": "INPUT_ERROR", "message": str(exc)}], "scope": SCOPE}, ensure_ascii=False))
        return 2


if __name__ == "__main__":
    sys.exit(main())
