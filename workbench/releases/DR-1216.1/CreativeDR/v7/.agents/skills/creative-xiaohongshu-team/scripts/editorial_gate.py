#!/usr/bin/env python3
"""Check the integrity of page-specific visual review records, not aesthetics.

The reviewer must actually open the final images. This script cannot establish
whether their observations are truthful or whether the design is good. It makes
missing, incomplete, rejected, or stale reviews prevent a release declaration.
Uses only the Python standard library; no network or credential access.
"""

from __future__ import annotations

import argparse
from datetime import date
import hashlib
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import sys


SCHEMA_VERSION = "6.2"
SUPPORTED_SCHEMAS = {"6.1", "6.2"}
DEFAULT_CONTRACT = "content/pages.json"
DEFAULT_REVIEW = "reviews/deck_qc.json"
ASSET_REGISTRY = "assets/asset_registry.json"
CHECKS = (
    "image_text_relation", "readability", "brand_fit",
    "factual_alignment", "visual_quality",
)
VISUAL_ROLES = {"evidence", "demonstration", "context", "metaphor", "instruction", "typography"}
CONTENT_MODES = {"general_guide", "verified_brand", "fictional_concept"}
SCOPE = (
    "Page bindings, registered asset ids, actual final-file identity, contract freshness, review coverage, "
    "and recorded review decisions only. The script does not judge image/text "
    "relevance, verify a reviewer's observations, perform OCR, certify aesthetics, "
    "confirm user acceptance, or predict clicks. Version 6.1 retains its historical scope."
)


def _no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key: " + key)
        result[key] = value
    return result


def _no_nonfinite(value):
    raise ValueError("Non-finite JSON number: " + value)


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _choice(value, choices):
    return isinstance(value, str) and value in choices


def _recorded_text(value):
    return _text(value) and value.strip().casefold() not in {
        "todo", "tbd", "pending", "not_reviewed", "not reviewed", "placeholder",
        "待填写", "待补充", "待审核", "待审", "未查看", "未审稿", "未审",
    }


class Gate:
    def __init__(self, project):
        self.root = Path(project).resolve()
        self.diagnostics = []

    def error(self, code, message, path=""):
        self.diagnostics.append({"severity": "error", "code": code, "path": path, "message": message})

    def safe_path(self, relative):
        if not _text(relative):
            self.error("PATH_REQUIRED", "Use a nonempty project-relative path.", str(relative))
            return None
        # Backslashes and drive-relative paths are ambiguous across platforms.
        posix = PurePosixPath(relative)
        windows = PureWindowsPath(relative)
        if (posix.is_absolute() or windows.drive or "\\" in relative
                or ".." in posix.parts or "\x00" in relative):
            self.error("PATH_UNSAFE", "Absolute paths, traversal, drives, and backslashes are not allowed.", relative)
            return None
        try:
            resolved = (self.root / relative).resolve()
            resolved.relative_to(self.root)
        except (OSError, ValueError, RuntimeError):
            self.error("PATH_UNSAFE", "The path or symlink must remain inside the project.", relative)
            return None
        return resolved

    def read_json(self, relative):
        path = self.safe_path(relative)
        if path is None:
            return None, None
        try:
            data = path.read_bytes()
            value = json.loads(data.decode("utf-8-sig"), object_pairs_hook=_no_duplicates,
                               parse_constant=_no_nonfinite)
        except (OSError, UnicodeError, ValueError, RecursionError) as exc:
            self.error("JSON_UNREADABLE", str(exc), relative)
            return None, None
        if not isinstance(value, dict):
            self.error("JSON_OBJECT_REQUIRED", "The document must be a JSON object.", relative)
            return None, None
        return value, hashlib.sha256(data).hexdigest()

    def final_file(self, relative):
        path = self.safe_path(relative)
        if path is None:
            return None
        try:
            if not path.is_file():
                raise OSError("Final image is missing or is not a regular file.")
            digest = hashlib.sha256()
            with path.open("rb") as handle:
                head = handle.read(32)
                digest.update(head)
                for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                    digest.update(chunk)
        except OSError as exc:
            self.error("FINAL_FILE_UNREADABLE", str(exc), relative)
            return None
        if head.startswith(b"\x89PNG\r\n\x1a\n") and len(head) >= 24:
            media_type = "image/png"
        elif head.startswith(b"\xff\xd8\xff"):
            media_type = "image/jpeg"
        elif len(head) >= 16 and head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            media_type = "image/webp"
        else:
            self.error("FINAL_IMAGE_REQUIRED", "Point to an exported PNG, JPEG, or WebP image, not a plan or HTML source.", relative)
            return None
        # Magic bytes identify the container; the reviewer still must open/decode it.
        return {"file_sha256": digest.hexdigest(), "media_type": media_type}

    def text_list(self, value, path):
        if not isinstance(value, list) or any(not _text(item) for item in value):
            self.error("STRING_ARRAY_REQUIRED", "Use an array of nonempty strings; an explicitly empty array is allowed.", path)
            return []
        if len(value) != len(set(value)):
            self.error("DUPLICATE_ITEM", "Duplicate entries are not allowed.", path)
        return value


def _validate_asset_registry(gate, pages, contract_path):
    references = [
        (page_id, asset_id)
        for page_id, page in pages.items()
        if isinstance(page.get("asset_ids"), list)
        for asset_id in page["asset_ids"]
        if _text(asset_id)
    ]
    if not references:
        return
    registry, _ = gate.read_json(ASSET_REGISTRY)
    if registry is None:
        gate.error("ASSET_REGISTRY_REQUIRED", "Pages that reference asset ids need a readable local asset registry.", ASSET_REGISTRY)
        return
    entries = registry.get("assets")
    if not isinstance(entries, list):
        gate.error("ASSET_REGISTRY_FORMAT", "The asset registry must contain an assets array.", ASSET_REGISTRY)
        return
    known = set()
    for index, entry in enumerate(entries):
        location = ASSET_REGISTRY + ":assets[" + str(index) + "]"
        if not isinstance(entry, dict) or not _text(entry.get("id")):
            gate.error("ASSET_REGISTRY_ID_REQUIRED", "Each registry entry must have a nonempty string id.", location)
            continue
        asset_id = entry["id"]
        if asset_id in known:
            gate.error("ASSET_REGISTRY_ID_DUPLICATE", "Registry asset ids must be unique: " + asset_id, location)
        known.add(asset_id)
    for page_id, asset_id in references:
        if asset_id not in known:
            gate.error("PAGE_ASSET_UNKNOWN", "Page " + page_id + " references an unregistered asset id: " + asset_id,
                       contract_path + ":" + page_id + ":asset_ids")


def _cover_required_by_project(gate):
    """New carousel records opt in; never rewrite an old project or its reviews."""
    required = False
    for name in ("production_manifest.json", "team_plan.json"):
        if not (gate.root / name).exists():
            continue
        data, _ = gate.read_json(name)
        if data is None:
            continue
        records = [data] + (data.get("teams", []) if isinstance(data.get("teams"), list) else [])
        required = required or any(isinstance(r, dict) and r.get("editorial_contract_version") == "6.2"
                                   for r in records)
    return required


def _cover_context(gate, document, pages, relative):
    context = document.get("cover_context")
    location = relative + ":cover_context"
    if not isinstance(context, dict):
        gate.error("COVER_CONTEXT_REQUIRED", "Version 6.2 needs the actual cover task and evidence scope.", location)
        return
    if not _text(context.get("cover_page_id")) or context["cover_page_id"] not in pages:
        gate.error("COVER_PAGE_UNKNOWN", "Bind the cover to an existing page id.", location)
    for field in ("account", "content_type", "target_reader", "concrete_payoff", "cover_promise",
                  "note_title", "asset_basis", "click_hypothesis"):
        if not _recorded_text(context.get(field)):
            gate.error("COVER_CONTEXT_INCOMPLETE", "Record " + field + " from this task; label assumptions.", location)
    limitations = gate.text_list(context.get("limitations"), location + ":limitations")
    if not _choice(context.get("research_status"), {"scoped", "limited"}):
        gate.error("COVER_RESEARCH_SCOPE", "Declare scoped or limited research; neither predicts performance.", location)
    entries = context.get("reference_evidence")
    if not isinstance(entries, list):
        gate.error("COVER_REFERENCES_REQUIRED", "Record actual reference access, or an empty list with limitations.", location)
        return
    if not entries and (context.get("research_status") != "limited" or not limitations):
        gate.error("COVER_RESEARCH_LIMIT_REQUIRED", "No accessed references requires limited scope and an explicit limitation.", location)
    seen = set()
    for index, entry in enumerate(entries):
        ref = location + ":reference_evidence[" + str(index) + "]"
        if not isinstance(entry, dict):
            gate.error("COVER_REFERENCE_OBJECT", "Each evidence record must be an object.", ref)
            continue
        for field in ("id", "source_url", "scope", "metric_scope", "date"):
            if not _recorded_text(entry.get(field)):
                gate.error("COVER_REFERENCE_INCOMPLETE", "Record " + field + ".", ref)
        identifier = entry.get("id")
        if _text(identifier):
            if identifier in seen:
                gate.error("COVER_REFERENCE_DUPLICATE", "Evidence ids must be unique.", ref)
            seen.add(identifier)
        try:
            date.fromisoformat(entry.get("date", ""))
        except (ValueError, TypeError):
            gate.error("COVER_REFERENCE_DATE", "Use the actual access date as YYYY-MM-DD.", ref)
        access = entry.get("access")
        if not _choice(access, {"full", "partial", "search_snippet", "blocked"}):
            gate.error("COVER_REFERENCE_ACCESS", "Declare full, partial, search_snippet, or blocked access.", ref)
        for field in ("image_seen", "body_read"):
            if type(entry.get(field)) is not bool:
                gate.error("COVER_REFERENCE_OBSERVATION", "Record " + field + " as a truthful boolean.", ref)
        if _choice(access, {"search_snippet", "blocked"}) and (entry.get("image_seen") is True or entry.get("body_read") is True):
            gate.error("COVER_REFERENCE_CONTRADICTION", "Blocked/snippet access cannot claim the source image or full body was inspected.", ref)


def _cover_review(gate, review, document, files, relative):
    context = document.get("cover_context")
    context = context if isinstance(context, dict) else {}
    cover = review.get("cover_review")
    location = relative + ":cover_review"
    if not isinstance(cover, dict):
        gate.error("COVER_REVIEW_REQUIRED", "Review the actual cover together with the actual note title.", location)
        cover = {}
    page_id = context.get("cover_page_id")
    if cover.get("cover_page_id") != page_id or not _text(page_id):
        gate.error("COVER_REVIEW_BINDING", "Review the cover page named in cover_context.", location)
    digest = files.get(page_id, {}).get("file_sha256") if _text(page_id) else None
    if not digest or cover.get("file_sha256") != digest:
        gate.error("COVER_REVIEW_STALE", "Bind the cover review to the exact current image.", location)
    if not _recorded_text(cover.get("cover_and_title_observed")):
        gate.error("COVER_TITLE_OBSERVATION", "Describe the visible cover and paired note title, not the creator's intention.", location)
    for name in ("full_size_view", "thumbnail_view"):
        view = cover.get(name)
        if not isinstance(view, dict) or view.get("opened") is not True or any(
                not _recorded_text(view.get(key)) for key in ("display_condition", "observation")):
            gate.error("COVER_VIEW_REQUIRED", "Record actual " + name + " conditions and observations.", location)
        if name == "thumbnail_view":
            width = view.get("width_px") if isinstance(view, dict) else None
            if type(width) not in (int, float) or not 0 < width < float("inf"):
                gate.error("COVER_THUMBNAIL_WIDTH", "Record the actual display width, not a claimed official threshold.", location)
    checks = cover.get("checks")
    checks = checks if isinstance(checks, dict) else {}
    for name in ("promise_fulfillment", "appearance_suitability", "content_type_fit"):
        item = checks.get(name)
        if not isinstance(item, dict) or item.get("status") != "pass" or not _recorded_text(item.get("reason")):
            gate.error("COVER_CHECK_NOT_PASSED", "Record " + name + " with an actual observed reason; this is not an AI detector or CTR score.", location)
    if cover.get("decision") != "accept" or cover.get("blocking_issues") != []:
        gate.error("COVER_NOT_ACCEPTED", "Resolve recorded cover blockers before candidate delivery.", location)
    direction = review.get("user_direction")
    if not _choice(direction, {"accepted", "unknown", "rejected"}):
        gate.error("USER_DIRECTION_REQUIRED", "Distinguish explicit acceptance/rejection from unknown; internal review is not user approval.", relative)
    if direction == "rejected":
        gate.error("USER_REJECTED_CURRENT_VERSION", "The user rejected this version; retain it as history, not a current usable result or positive recipe.", relative)
    if _choice(direction, {"accepted", "rejected"}) and not _recorded_text(review.get("user_direction_evidence")):
        gate.error("USER_DIRECTION_EVIDENCE", "Cite the explicit user feedback and its scope.", relative)
    performance = review.get("performance_evidence")
    if not isinstance(performance, dict):
        gate.error("PERFORMANCE_SCOPE_REQUIRED", "Record unmeasured or observed performance, separately from production review.", relative)
        return
    if not _choice(performance.get("status"), {"unmeasured", "observed"}) or not _recorded_text(performance.get("scope")):
        gate.error("PERFORMANCE_SCOPE_REQUIRED", "Record the actual metric/channel/time scope; do not infer CTR from likes.", relative)
    sources = gate.text_list(performance.get("source_refs"), relative + ":performance_evidence:source_refs")
    gate.text_list(performance.get("limitations"), relative + ":performance_evidence:limitations")
    if performance.get("status") == "observed" and (not sources or not _recorded_text(performance.get("observations"))):
        gate.error("PERFORMANCE_EVIDENCE_MISSING", "Observed performance needs real source references and observations.", relative)
    if performance.get("status") == "unmeasured" and sources:
        gate.error("PERFORMANCE_UNMEASURED_SOURCES", "Reference-post popularity belongs in cover_context, not this unmeasured candidate's performance.", relative)


def _explicit_user_feedback(gate, document, pages, files):
    """Optional current-version feedback applies without rewriting old reviews."""
    relative = "reviews/user_direction.json"
    if not (gate.root / relative).exists():
        return None
    feedback, _ = gate.read_json(relative)
    if feedback is None:
        return None
    decision = feedback.get("decision")
    if not _choice(decision, {"accepted", "unknown", "rejected"}) or feedback.get("scope") != "current_cover_version":
        gate.error("USER_FEEDBACK_SCOPE", "Record a scoped accepted/unknown/rejected direction for this cover version.", relative)
    if _choice(decision, {"accepted", "rejected"}) and not _recorded_text(feedback.get("source")):
        gate.error("USER_FEEDBACK_SOURCE", "Record the explicit user feedback and its source.", relative)
    expected = feedback.get("cover_file_sha256")
    if not _text(expected) or len(expected) != 64 or any(ch not in "0123456789abcdef" for ch in expected):
        gate.error("USER_FEEDBACK_BINDING", "Bind feedback to the exact cover file SHA-256.", relative)
    context = document.get("cover_context") if isinstance(document, dict) else None
    page_id = context.get("cover_page_id") if isinstance(context, dict) else next(iter(pages), None)
    actual = files.get(page_id, {}).get("file_sha256") if _text(page_id) else None
    if expected != actual or actual is None:
        return None  # Retain feedback for a different image as history, not approval.
    if decision == "rejected":
        gate.error("USER_REJECTED_CURRENT_VERSION", "Explicit user feedback rejects this exact cover; a historical internal accept does not override it.", relative)
    return decision if _choice(decision, {"accepted", "unknown", "rejected"}) else None


def _load_contract(gate, relative):
    document, digest = gate.read_json(relative)
    if document is None:
        return None, None, {}, {}
    if not _choice(document.get("schema_version"), SUPPORTED_SCHEMAS):
        gate.error("CONTRACT_VERSION", "Use schema_version 6.1 for history or 6.2 for new cover work.", relative)
    if _cover_required_by_project(gate) and document.get("schema_version") != "6.2":
        gate.error("COVER_CONTRACT_DOWNGRADE", "This new carousel was initialized for 6.2; do not downgrade to bypass the cover context.", relative)
    if not _text(document.get("topic")):
        gate.error("TOPIC_REQUIRED", "Record the specific topic/promise being delivered.", relative)
    if not isinstance(document.get("content_mode"), str) or document.get("content_mode") not in CONTENT_MODES:
        gate.error("CONTENT_MODE", "Choose general_guide, verified_brand, or fictional_concept.", relative)
    locked = gate.text_list(document.get("locked_copy"), relative + ":locked_copy")
    rows = document.get("pages")
    if not isinstance(rows, list) or not rows:
        gate.error("PAGES_REQUIRED", "Record at least one page.", relative + ":pages")
        return document, digest, {}, {}
    pages, files = {}, {}
    for index, page in enumerate(rows):
        location = relative + ":pages[" + str(index) + "]"
        if not isinstance(page, dict):
            gate.error("PAGE_OBJECT", "Each page must be an object.", location)
            continue
        page_id = page.get("id")
        if not _text(page_id):
            gate.error("PAGE_ID", "Each page needs a nonempty id.", location)
            continue
        if page_id in pages:
            gate.error("PAGE_ID_DUPLICATE", "Page ids must be unique.", location)
            continue
        pages[page_id] = page
        for field in ("purpose", "reader_takeaway", "expected_visual", "relation_reason"):
            if not _text(page.get(field)):
                gate.error("PAGE_BINDING_INCOMPLETE", "Record " + field + " for this page's use of the image.", location)
        for field in ("headline", "body"):
            if not isinstance(page.get(field), str):
                gate.error("PAGE_COPY_REQUIRED", "Freeze " + field + " as a string, including an explicit empty string for a text-free page.", location)
        role = page.get("visual_role")
        if not isinstance(role, str) or role not in VISUAL_ROLES:
            gate.error("VISUAL_ROLE", "Choose an explicit supported visual role.", location)
        assets = gate.text_list(page.get("asset_ids"), location + ":asset_ids")
        if not assets and role != "typography":
            gate.error("PAGE_ASSET_BINDING_MISSING", "Bind the actual visual asset ids to this page.", location)
        gate.text_list(page.get("must_not_imply"), location + ":must_not_imply")
        info = gate.final_file(page.get("final_file"))
        if info is not None:
            files[page_id] = info
    _validate_asset_registry(gate, pages, relative)
    if document.get("schema_version") == "6.2":
        _cover_context(gate, document, pages, relative)
    copy_texts = [page.get("headline", "") + "\n" + page.get("body", "")
                  for page in pages.values()
                  if isinstance(page.get("headline"), str) and isinstance(page.get("body"), str)]
    for locked_text in locked:
        if not any(locked_text in page_copy for page_copy in copy_texts):
            gate.error("LOCKED_COPY_MISSING", "A locked phrase is absent from the declared page copy: " + locked_text, relative)
    return document, digest, pages, files


def _review_contract(gate, document, contract_digest, pages, files, relative):
    review, _ = gate.read_json(relative)
    if review is None:
        return
    if review.get("schema_version") != document.get("schema_version"):
        gate.error("REVIEW_VERSION", "The review version must match the current contract version.", relative)
    if review.get("contract_sha256") != contract_digest or contract_digest is None:
        gate.error("CONTRACT_REVIEW_STALE", "The review must name the exact current pages.json SHA-256; re-review changed page copy or visual intent.", relative)
    reviewer = review.get("reviewer")
    if not isinstance(reviewer, dict):
        gate.error("REVIEWER_REQUIRED", "Record who reviewed the actual final images and how.", relative)
    else:
        for field in ("role", "method", "run_ref"):
            if not _recorded_text(reviewer.get(field)):
                gate.error("REVIEWER_EVIDENCE", "Record reviewer " + field + ".", relative)
        if not isinstance(reviewer.get("mode"), str) or reviewer.get("mode") not in {"self_review", "independent_review"}:
            gate.error("REVIEW_MODE", "Declare self_review or independent_review truthfully.", relative)
    if review.get("overall_decision") != "accept":
        gate.error("OVERALL_REVIEW_NOT_ACCEPTED", "The final editorial decision must be accept after actual review.", relative)
    if review.get("blocking_issues") != []:
        gate.error("OVERALL_BLOCKERS", "Record blocking_issues as an empty array only when no blockers remain.", relative)
    rows = review.get("pages")
    if not isinstance(rows, list):
        gate.error("PAGE_REVIEWS_REQUIRED", "Record a review for every final page.", relative)
        rows = []
    seen = set()
    for index, item in enumerate(rows):
        location = relative + ":pages[" + str(index) + "]"
        if not isinstance(item, dict):
            gate.error("PAGE_REVIEW_OBJECT", "Each page review must be an object.", location)
            continue
        page_id = item.get("page_id")
        if not _text(page_id) or page_id not in pages:
            gate.error("PAGE_REVIEW_UNKNOWN", "Review only page ids in the current contract.", location)
            continue
        if page_id in seen:
            gate.error("PAGE_REVIEW_DUPLICATE", "Each page must have one final review.", location)
            continue
        seen.add(page_id)
        expected = files.get(page_id, {}).get("file_sha256")
        if not expected or item.get("file_sha256") != expected:
            gate.error("FINAL_REVIEW_STALE", "The review must name this final image's exact current SHA-256.", location)
        if item.get("opened_final_file") is not True:
            gate.error("FINAL_NOT_OPENED", "The reviewer must actually open the exported image and record that inspection.", location)
        if not _recorded_text(item.get("observed_visual")):
            gate.error("VISUAL_OBSERVATION_MISSING", "Describe what is actually visible, not merely the intended prompt.", location)
        checks = item.get("checks")
        if not isinstance(checks, dict):
            gate.error("CHECKS_REQUIRED", "Record separate substantive visual review checks.", location)
            checks = {}
        for name in CHECKS:
            check = checks.get(name)
            if not isinstance(check, dict):
                gate.error("REVIEW_CHECK_MISSING", "Record " + name + " with status and an observed reason.", location)
                continue
            if check.get("status") != "pass":
                gate.error("REVIEW_CHECK_NOT_PASSED", name + " is not passed; pending and revise are release blockers.", location)
            if not _recorded_text(check.get("reason")):
                gate.error("REVIEW_REASON_MISSING", "Explain the " + name + " judgment using the actual page.", location)
        if item.get("blocking_issues") != []:
            gate.error("PAGE_BLOCKERS", "Resolve this page's blockers before recording an empty blocking_issues array.", location)
        if item.get("decision") != "accept":
            gate.error("PAGE_NOT_ACCEPTED", "This page needs an explicit accept decision after review.", location)
    for page_id in pages:
        if page_id not in seen:
            gate.error("PAGE_REVIEW_MISSING", "Missing final review for page " + page_id + ".", relative)
    if document.get("schema_version") == "6.2":
        _cover_review(gate, review, document, files, relative)
    return review


def check(project, contract=DEFAULT_CONTRACT, review=DEFAULT_REVIEW):
    """Return record-level release readiness; never a script-based aesthetic score."""
    gate = Gate(project)
    if not gate.root.is_dir():
        gate.error("PROJECT_MISSING", "The project directory does not exist.", str(project))
    document, digest, pages, files = _load_contract(gate, contract)
    recorded_review = _review_contract(gate, document, digest, pages, files, review) if document is not None else None
    recorded_review = recorded_review if isinstance(recorded_review, dict) else {}
    performance = recorded_review.get("performance_evidence")
    feedback_direction = _explicit_user_feedback(gate, document, pages, files)
    return {
        "release_ready": not gate.diagnostics,
        "readiness_basis": "recorded_review_integrity",
        "semantic_quality_verified_by_script": False,
        "performance_verified_by_script": False,
        "user_acceptance_verified_by_script": False,
        "contract_version": document.get("schema_version") if document else None,
        "recorded_user_direction": feedback_direction or recorded_review.get("user_direction", "not_recorded_in_legacy_review"),
        "recorded_performance_status": performance.get("status") if isinstance(performance, dict) else "not_recorded_in_legacy_review",
        "page_count": len(pages),
        "contract_sha256": digest,
        "diagnostics": gate.diagnostics,
        "scope": SCOPE,
    }


def hashes(project, contract=DEFAULT_CONTRACT):
    """Produce identities for a review only; this command does not accept anything."""
    gate = Gate(project)
    _, digest, pages, files = _load_contract(gate, contract)
    return {
        "hashes_ready": not gate.diagnostics,
        "contract_sha256": digest,
        "pages": [dict(page_id=page_id, final_file=pages[page_id]["final_file"], **info)
                  for page_id, info in files.items()],
        "diagnostics": gate.diagnostics,
        "scope": "File identities only. Hash creation does not constitute visual review or approval.",
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("check", "hash"):
        subparser = commands.add_parser(command)
        subparser.add_argument("project", type=Path)
        subparser.add_argument("--contract", default=DEFAULT_CONTRACT)
        if command == "check":
            subparser.add_argument("--review", default=DEFAULT_REVIEW)
    args = parser.parse_args(argv)
    if args.command == "check":
        result = check(args.project, args.contract, args.review)
        ready = result["release_ready"]
    else:
        result = hashes(args.project, args.contract)
        ready = result["hashes_ready"]
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    return 0 if ready else 2


if __name__ == "__main__":
    sys.exit(main())
