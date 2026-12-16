#!/usr/bin/env python3
"""Validate and compare social metric observations. Offline; never scrapes or posts.

Input JSON: {observations:[{platform,post_id,observed_at,source_url,access_context,
metric_definition_version,adapter,metrics:{likes:{value,meaning,unit,window, ...}}}]}.
Schema/template and interpretation rules: references/social-evidence-v6.md.
"""
import argparse
import copy
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import re
from statistics import median
import sys

MISSING = {"", "-", "--", "n/a", "na", "null", "none", "不可用", "暂无", "未获取", "未知", "未显示", "未提供", "不公开", "无数据"}
CONTEXTS = {"public", "own", "ad_library", "synthetic"}


def date(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("observed_at requires a timezone")
    return dt


def count(value):
    if value is None or isinstance(value, bool):
        return None, "missing", "missing_or_non_numeric"
    if isinstance(value, (int, float)):
        if not math.isfinite(value) or value < 0:
            return None, "missing", "negative_sentinel_or_non_finite"
        return value, "exact", None
    text = str(value).strip().replace(",", "")
    if text.lower() in MISSING:
        return None, "missing", "unavailable"
    approximate = bool(re.match(r"^(?:约|大约|~|≈)", text))
    text = re.sub(r"^(?:大约|约|~|≈)\s*", "", text)
    m = re.fullmatch(r"(\d+(?:\.\d+)?)\s*([万亿kKmMbBwW]?)(\+?)", text)
    if not m:
        return None, "missing", "unparsed_display"
    scale = {"": 1, "万": 10000, "亿": 100000000, "w": 10000, "k": 1000, "m": 1000000, "b": 1000000000}[m[2].lower()]
    return float(m[1]) * scale, "lower_bound" if m[3] else "rounded" if m[2] or approximate else "exact", None


def normalize(observation):
    row = copy.deepcopy(observation)
    required = ("platform", "post_id", "observed_at", "source_url", "access_context", "metric_definition_version")
    for name in required:
        if not row.get(name) or not isinstance(row[name], str):
            raise ValueError("Missing string field: " + name)
    date(row["observed_at"])
    if row["access_context"] not in CONTEXTS:
        raise ValueError("Unknown access_context")
    # IDs remain strings; rounded JavaScript numbers must not identify a work.
    if row.get("id_precision") == "rounded":
        raise ValueError("Rounded post ID requires URL/text verification before use")
    adapter = row.get("adapter", "")
    raw_metrics = row.get("metrics", {})
    if not isinstance(raw_metrics, dict):
        raise ValueError("metrics must be an object")
    result, warnings = {}, []
    for name, entry in raw_metrics.items():
        info = copy.deepcopy(entry) if isinstance(entry, dict) else {"value": entry}
        # Re-normalizing an exported observation must not turn a display such
        # as '1k' into an exact 1000 simply because value is now numeric.
        raw = info["raw_value"] if "raw_value" in info else info.get("value")
        value, precision, reason = count(raw)
        prior_precision = info.get("precision")
        if prior_precision == "missing":
            reason = info.get("missing_reason") or "previous_precision_missing"
        elif prior_precision in {"rounded", "lower_bound"} and precision == "exact":
            precision = prior_precision
        elif prior_precision == "lower_bound" and precision == "rounded":
            precision = "lower_bound"
        elif prior_precision is not None and prior_precision not in {"exact", "rounded", "lower_bound", "missing"}:
            reason = "unrecognized_prior_precision"
        if info.get("display"):
            _, display_precision, _ = count(info["display"])
            if display_precision != "exact" and not (precision == "lower_bound" and display_precision == "rounded"):
                precision = display_precision
        info.update(raw_value=raw, value=value, precision=precision)
        if adapter == "opencli.douyin.search" and name in ("plays", "views", "comments", "shares"):
            reason = "adapter_placeholder_not_observed"
        if adapter in ("opencli.douyin.detail", "opencli.xiaohongshu.creator-stats") and value == 0 and info.get("raw_field_present") is not True:
            reason = "adapter_zero_requires_raw_field_evidence"
        if adapter == "opencli.douyin.search" and name == "likes" and value == 0 and info.get("raw_field_present") is not True:
            reason = "parsed_zero_may_mean_no_display_count"
        if info.get("provenance") == "placeholder":
            reason = "explicit_placeholder"
        if reason:
            info.update(value=None, precision="missing", missing_reason=reason)
        else:
            info["missing_reason"] = None
        if adapter == "opencli.douyin.hashtag.hot" and name in ("view_count", "views"):
            name = "hot_value"
            info.update(meaning="platform_hot_index", unit="index", cumulative=False)
            warnings.append("hashtag hot_value is a platform index, not plays/views")
        if info.get("value") is not None and not all(info.get(k) for k in ("meaning", "unit", "window")):
            warnings.append(name + ": missing meaning/unit/window; comparison/rates disabled")
            info["comparable"] = False
        else:
            info["comparable"] = info.get("value") is not None and info.get("precision") == "exact"
        if name in result:
            raise ValueError("Metric rename collision: " + name)
        result[name] = info
    row["metrics"], row["quality_warnings"] = result, warnings
    row["read_coverage"] = summarize_coverage(row.get("read_coverage"))
    return row


def nonnegative_integer(value):
    """Unknown counters remain None; bool and negative sentinel are not counts."""
    return value if isinstance(value, int) and not isinstance(value, bool) and value >= 0 else None


def summarize_coverage(raw):
    """Describe provided read receipts only; never infer viewing from downloading."""
    if raw is None:
        return {"status": "unreported", "media": None, "comments": None,
                "limitations": ["no_read_receipts_supplied"]}
    if not isinstance(raw, dict):
        raise ValueError("read_coverage must be an object")
    out = copy.deepcopy(raw)
    issues = []
    media = raw.get("media")
    if media is not None:
        if not isinstance(media, dict) or not isinstance(media.get("items", []), list):
            raise ValueError("read_coverage.media requires object with items array")
        entries = copy.deepcopy(media.get("items", []))
        if any(not isinstance(item, dict) for item in entries):
            raise ValueError("media items must be objects")
        positions = [nonnegative_integer(item.get("position")) for item in entries]
        ordered = all(p is not None and p > 0 for p in positions) and len(set(positions)) == len(positions)
        if not ordered:
            issues.append("original_media_order_missing_or_duplicate")
        else:
            entries.sort(key=lambda item: item["position"])
        declared = nonnegative_integer(media.get("declared"))
        viewed = sum(item.get("visual_status") == "viewed" for item in entries)
        downloaded = sum(item.get("download_status") == "downloaded" for item in entries)
        full_sequence = declared is not None and ordered and sorted(positions) == list(range(1, declared + 1))
        out["media"] = {**media, "items": entries, "declared": declared,
                        "recorded": len(entries), "downloaded": downloaded, "visually_viewed": viewed,
                        "original_order_verified": ordered, "declared_sequence_covered": full_sequence,
                        "visual_coverage_complete": full_sequence and viewed == declared}
        if declared is not None and len(entries) > declared:
            issues.append("media_count_exceeds_declared")
    comments = raw.get("comments")
    if comments is not None:
        if not isinstance(comments, dict):
            raise ValueError("read_coverage.comments must be an object")
        parents = nonnegative_integer(comments.get("parents_loaded"))
        replies = nonnegative_integer(comments.get("replies_loaded"))
        declared = nonnegative_integer(comments.get("declared_total"))
        # A UI total can mean parents only. Never silently compare it to all replies.
        complete = (parents is not None and replies is not None and declared is not None
                    and comments.get("declared_count_scope") == "parents_and_replies"
                    and parents + replies == declared
                    and comments.get("end_marker_seen") is True
                    and comments.get("stop_reason") == "end_marker")
        if comments.get("exhaustive") is True and not complete:
            issues.append("unverified_comment_exhaustive_claim")
        out["comments"] = {**comments, "parents_loaded": parents, "replies_loaded": replies,
                           "declared_total": declared, "exhaustive": False,
                           "visible_declared_scope_complete": complete,
                           "all_platform_comments_verified": False,
                           "interpretation": "loaded visible slice; hidden/deleted/unavailable comments are not verified"}
    out["status"] = "reported_with_issues" if issues else "reported"
    out["limitations"] = issues + list(raw.get("limitations", []))
    return out


def metric_signature(row, metric):
    return (row["platform"], row["post_id"], row["access_context"], row.get("account_id"),
            row["metric_definition_version"], row.get("traffic_scope"), metric.get("meaning"),
            metric.get("unit"), metric.get("window"), metric.get("metric_scope_id"))


def deltas(rows):
    grouped = {}
    for row in rows:
        group = (row["platform"], row["post_id"], row["access_context"], row.get("account_id"))
        grouped.setdefault(group, []).append(row)
    results = []
    for group, group_rows in grouped.items():
        ordered = sorted(group_rows, key=lambda x: date(x["observed_at"]))
        if len(ordered) < 2:
            results.append({"platform": group[0], "post_id": group[1], "status": "insufficient_snapshots"})
            continue
        for first, second in zip(ordered, ordered[1:]):
            hours = (date(second["observed_at"]) - date(first["observed_at"])).total_seconds() / 3600
            for name in sorted(set(first["metrics"]) | set(second["metrics"])):
                a, b = first["metrics"].get(name, {}), second["metrics"].get(name, {})
                out = dict(platform=group[0], post_id=group[1], metric=name,
                           first_observed_at=first["observed_at"], last_observed_at=second["observed_at"], status="not_comparable")
                if hours <= 0:
                    out["reason"] = "nonpositive_time_interval"
                elif not a.get("comparable") or not b.get("comparable"):
                    out["reason"] = "missing_or_rounded_or_unlabelled"
                elif metric_signature(first, a) != metric_signature(second, b):
                    out["reason"] = "different_metric_definition_scope_or_window"
                elif a.get("cumulative") is not True or b.get("cumulative") is not True:
                    out["reason"] = "not_a_cumulative_metric"
                else:
                    diff = b["value"] - a["value"]
                    out.update(delta=diff, interval_hours=hours)
                    if diff < 0:
                        out.update(status="correction_or_reset", reason="negative_delta_not_negative_popularity")
                    else:
                        out.update(status="observed_change", delta_per_hour=diff / hours,
                                   interpretation="descriptive change between these captures, not causal attribution or algorithm weight")
                results.append(out)
    return results


def rate(row, numerator, denominator):
    a, b = row["metrics"].get(numerator, {}), row["metrics"].get(denominator, {})
    base = {"numerator": numerator, "denominator": denominator, "value": None}
    if not a.get("comparable") or not b.get("comparable"):
        return {**base, "reason": "missing_or_rounded_or_unlabelled"}
    if not a.get("metric_scope_id") or a.get("metric_scope_id") != b.get("metric_scope_id") or a.get("window") != b.get("window"):
        return {**base, "reason": "denominator_scope_or_window_not_verified"}
    if a.get("unit") != "count" or b.get("unit") != "count":
        return {**base, "reason": "count_units_required"}
    if b["value"] <= 0:
        return {**base, "reason": "zero_denominator"}
    # This is a descriptive ratio. It is NOT automatically a platform CTR,
    # engagement rate or recommendation score and can exceed 1.
    return {**base, "value": a["value"] / b["value"], "reason": None,
            "label": numerator + " / " + denominator, "interpretation": "descriptive_ratio_only"}


def creator_baselines(rows, requests):
    """Within-account descriptive medians; excluded records retain their reasons."""
    outputs = []
    for request in requests:
        metric = request["metric"]
        as_of = date(request["as_of"])
        lookback = request.get("lookback_days", 90)
        minimum = request.get("min_posts", 5)
        age_range = request.get("age_range_days")
        if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 2:
            raise ValueError("baseline min_posts must be an integer >= 2")
        if not isinstance(lookback, (float, int)) or isinstance(lookback, bool) or lookback <= 0:
            raise ValueError("baseline lookback_days must be positive")
        if age_range is not None and (not isinstance(age_range, list) or len(age_range) != 2
                                     or not all(isinstance(x, (float, int)) and not isinstance(x, bool) for x in age_range)
                                     or not 0 <= age_range[0] <= age_range[1]):
            raise ValueError("age_range_days must be [nonnegative minimum, maximum]")
        excluded, latest, conflicts = [], {}, set()
        # One measurement per post/cohort. Do not let repeated snapshots inflate N.
        for row in rows:
            identity = (row["platform"], row["post_id"], row["access_context"], row.get("account_id"),
                        row.get("traffic_scope"), row["metric_definition_version"])
            if date(row["observed_at"]) > as_of:
                excluded.append({"post_id": row["post_id"], "reason": "observed_after_as_of"})
                continue
            previous = latest.get(identity)
            if previous is None or date(previous["observed_at"]) < date(row["observed_at"]):
                latest[identity] = row
                conflicts.discard(identity)
            elif date(previous["observed_at"]) == date(row["observed_at"]) and previous["metrics"].get(metric) != row["metrics"].get(metric):
                conflicts.add(identity)
        groups = {}
        for identity, row in latest.items():
            reason = None
            published = row.get("published_at")
            if identity in conflicts:
                reason = "conflicting_same_time_snapshot"
            elif not row.get("account_id") or not row.get("content_type"):
                reason = "missing_account_or_content_type"
            elif not published:
                reason = "unknown_publication_date"
            else:
                try:
                    published = date(published)
                except (ValueError, AttributeError, TypeError):
                    reason = "invalid_publication_date"
            m = row["metrics"].get(metric, {})
            if reason is None:
                age = (date(row["observed_at"]) - published).total_seconds() / 86400
                if age < 0:
                    reason = "publication_after_observation"
                elif (as_of - published).total_seconds() / 86400 > lookback:
                    reason = "outside_publication_window"
                elif age_range is not None and not age_range[0] <= age <= age_range[1]:
                    reason = "outside_publication_age_cohort"
                elif request.get("exclude_pinned", True) and row.get("pinned") is True:
                    reason = "pinned_excluded"
                elif request.get("exclude_sponsored", True) and row.get("sponsored") is True:
                    reason = "sponsored_excluded"
                elif m.get("value") is None:
                    reason = "metric_unknown"
                elif m.get("comparable") is not True:
                    reason = "metric_rounded_or_unlabelled"
            if reason:
                excluded.append({"platform": row["platform"], "post_id": row["post_id"], "reason": reason})
                continue
            key = (row["platform"], row["account_id"], row["content_type"], row["access_context"],
                   row.get("traffic_scope"), row["metric_definition_version"], m["meaning"], m["unit"], m["window"])
            groups.setdefault(key, []).append(row)
        cohorts = []
        for key, members in groups.items():
            values = [r["metrics"][metric]["value"] for r in members]
            posts = []
            for row in members:
                peers = [r["metrics"][metric]["value"] for r in members if r["post_id"] != row["post_id"]]
                med = median(peers) if peers else None
                status = "descriptive_lift"
                if len(peers) < minimum:
                    status = "too_few_baseline_posts"
                elif med == 0:
                    status = "baseline_zero"
                lift = row["metrics"][metric]["value"] / med if status == "descriptive_lift" else None
                posts.append({"post_id": row["post_id"], "source_url": row["source_url"],
                              "value": row["metrics"][metric]["value"], "baseline_posts": len(peers),
                              "baseline_median": med, "lift": lift, "status": status})
            cohorts.append({"platform": key[0], "account_id": key[1], "content_type": key[2],
                            "access_context": key[3], "traffic_scope": key[4], "metric_definition_version": key[5],
                            "metric_meaning": key[6], "unit": key[7], "window": key[8],
                            "eligible_posts": len(members), "cohort_median": median(values), "posts": posts,
                            "limitations": ["descriptive association, not a virality or causal verdict"] +
                            ([] if age_range is not None else ["publication ages not explicitly matched"])})
        outputs.append({"metric": metric, "as_of": request["as_of"], "lookback_days": lookback,
                        "min_baseline_posts": minimum, "cohorts": cohorts, "excluded": excluded,
                        "method": "same platform/account/format/definition; latest eligible snapshot; leave-one-out post lift"})
    return outputs


def capability_routes(routes, as_of=None):
    """Screen a specific branch, never infer installed/working from its README."""
    outputs = []
    checked_at = date(as_of) if as_of else datetime.now(timezone.utc)
    for route in routes:
        out = copy.deepcopy(route)
        status, reasons = "candidate_unverified", []
        state = route.get("project_status", "unknown")
        auth = route.get("auth", "unknown")
        implemented = route.get("implementation", "unknown")
        if state in {"retired", "deleted", "rebuilding", "unavailable"}:
            reasons.append("project_not_currently_available")
        if implemented in {"stub", "unimplemented"}:
            reasons.append("implementation_unavailable")
        if auth in {"third_party_key", "api_token", "self_managed_model_key"} or route.get("requires_third_party_key") is True:
            reasons.append("third_party_key_excluded")
        if route.get("billing") in {"usage_based", "paid_data_api"}:
            reasons.append("paid_data_service_excluded_from_default")
        elif route.get("billing") not in {"none", "existing_native_entitlement"}:
            reasons.append("billing_conditions_unknown")
        if state != "active" or auth not in {"none", "account_login", "oauth", "local_auth"}:
            if not reasons:
                reasons.append("route_conditions_unknown")
        probe = route.get("probe", {})
        operation = route.get("operation")
        valid_probe = (probe.get("status") == "verified" and operation in {"read", "generation", "draft", "publish"}
                       and probe.get("operation") == operation and probe.get("evidence") and probe.get("tested_at"))
        probe_issues = []
        if probe.get("access_context") == "synthetic":
            valid_probe = False
            probe_issues.append("synthetic_probe_is_not_live_validation")
        if valid_probe:
            try:
                probe_time = date(probe["tested_at"])
                max_age = route.get("probe_max_age_days", 30)
                if not isinstance(max_age, (int, float)) or isinstance(max_age, bool) or not math.isfinite(max_age) or max_age < 0:
                    raise ValueError("probe_max_age_days must be finite and nonnegative")
                age = (checked_at - probe_time).total_seconds() / 86400
                if age < 0:
                    valid_probe = False
                    probe_issues.append("future_probe_timestamp")
                elif age > max_age:
                    valid_probe = False
                    probe_issues.append("probe_needs_refresh")
            except (ValueError, TypeError, AttributeError):
                valid_probe = False
                probe_issues.append("invalid_probe_time_or_freshness_window")
        if reasons:
            status = "excluded_from_default"
        elif implemented == "method_only":
            status = "method_only"
        elif implemented == "inspected" and valid_probe:
            status = "runtime_verified_for_recorded_operation"
        elif implemented == "inspected":
            status = "implementation_inspected_not_run"
        elif implemented == "documented":
            status = "documented_only"
        out.update(execution_state=status, default_runtime_ready=status == "runtime_verified_for_recorded_operation",
                   exclusion_reasons=reasons, no_third_party_key_candidate=not reasons,
                   probe_issues=probe_issues,
                   note="record validation only; probe truth/freshness and user authorization require actual evidence")
        outputs.append(out)
    return outputs


def analyze(data):
    if not isinstance(data, dict) or not isinstance(data.get("observations"), list):
        raise ValueError("Input must contain observations array")
    rows = [normalize(r) for r in data["observations"]]
    ratios = []
    for row in rows:
        for spec in data.get("requested_ratios", []):
            ratios.append({"platform": row["platform"], "post_id": row["post_id"], "observed_at": row["observed_at"],
                           **rate(row, spec["numerator"], spec["denominator"])})
    return {"schema_version": 7, "observations": rows, "deltas": deltas(rows), "ratios": ratios,
            "creator_baselines": creator_baselines(rows, data.get("baseline_requests", [])),
            "capability_routes": capability_routes(data.get("capabilities", []), data.get("capability_as_of")),
            "coverage": {"observations": len(rows), "unique_posts": len({(r["platform"], r["post_id"]) for r in rows}),
                         "platforms": sorted({r["platform"] for r in rows}),
                         "sampling_note": data.get("sampling_note", "not supplied; no population-wide inference")},
            "scope": "Offline normalization and arithmetic only. No live account access, posting, scheduler, causality or virality prediction."}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input")
    ap.add_argument("--output")
    args = ap.parse_args()
    result = analyze(json.loads(Path(args.input).read_text(encoding="utf-8")))
    text = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if args.output:
        path = Path(args.output)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8") as handle:
            handle.write(text)
        print(json.dumps({"output": str(path.resolve()), "observations": len(result["observations"])}, ensure_ascii=False))
    else:
        print(text, end="")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2)
