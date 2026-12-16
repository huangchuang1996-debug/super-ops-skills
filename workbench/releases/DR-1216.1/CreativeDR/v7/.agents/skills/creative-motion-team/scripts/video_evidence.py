#!/usr/bin/env python3
"""Local evidence helpers: probe-based EDL, bounded rerender plans, locked-pixel checks.

No ASR, semantic asset inference, generation, rendering, installation or network.
timeline/plan use the standard library; compare uses already-installed Pillow.
All output files are created exclusively. A passing check never means replica complete.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import sys
from fractions import Fraction
from pathlib import Path

import replica_guard


def read(path):
    with Path(path).open(encoding="utf-8") as f:
        return json.load(f)


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")


def exact(value):
    if isinstance(value, bool):
        raise ValueError("Boolean is not a timestamp")
    return Fraction(str(value))


def ratio(value):
    return f"{value.numerator}/{value.denominator}"


def integer(value, label, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"{label} must be an integer >= {minimum}")
    return value


def source_bounds(probe):
    summary = read(probe / "summary.json")
    with (probe / "frames.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    count = integer(summary["decoded_frame_count"], "decoded_frame_count", 1)
    if len(rows) != count or [int(x["frame_index_0"]) for x in rows] != list(range(count)):
        raise ValueError("Probe frame rows do not match decoded frame count/order")
    times = [exact(x["timestamp_seconds_exact"]) for x in rows]
    if any(b <= a for a, b in zip(times, times[1:])):
        raise ValueError("Missing/non-increasing source PTS must be resolved before an EDL")
    origin = times[0]
    ticks = rows[-1].get("duration_ticks")
    if ticks not in (None, ""):
        tail = exact(ticks) * exact(summary["time_base"])
        if tail <= 0:
            raise ValueError("Final frame duration must be positive")
        end = times[-1] + tail
    elif summary.get("source_end_seconds_exact") is not None:
        end = exact(summary["source_end_seconds_exact"])
        if end <= times[-1]:
            raise ValueError("Explicit source end must follow the final frame PTS")
    else:
        raise ValueError("Final-frame duration unavailable; do not guess it from average fps")
    return summary, [t - origin for t in times] + [end - origin]


def transcript_words(path, sha, source_end):
    if path is None:
        return [], {"status": "not_supplied", "audio_inspected_by_script": False}
    doc = read(path)
    if doc.get("source_sha256") != sha:
        raise ValueError("Transcript source fingerprint does not match probe")
    if doc.get("time_origin") != "first_decoded_video_frame":
        raise ValueError("Normalize transcript to first decoded video frame; retain original audio offset")
    if not isinstance(doc.get("provenance"), dict) or not doc["provenance"].get("tool_or_source"):
        raise ValueError("Transcript provenance.tool_or_source required")
    if not isinstance(doc.get('words'), list) or not doc['words']:
        raise ValueError('A supplied transcript must contain nonempty words; omit --transcript when unavailable')
    words, previous_start = [], Fraction(-1)
    for i, word in enumerate(doc['words']):
        start, end = exact(word["start"]), exact(word["end"])
        if not isinstance(word.get("text"), str) or not word["text"].strip():
            raise ValueError(f"Word {i} has no text")
        if not 0 <= start < end <= source_end or start < previous_start:
            raise ValueError(f"Word {i} has invalid/unordered source time")
        previous_start = start
        words.append({**word, "id": word.get("id", f"w{i:06d}"), "start": start, "end": end})
    if len({w['id'] for w in words}) != len(words):
        raise ValueError("Transcript word IDs must be unique")
    return words, doc["provenance"]


def packed(words):
    groups, current = [], []
    for word in words:
        if current and (word["start"] - current[-1]["end"] > Fraction(1, 2)
                        or len(current) >= 12
                        or word.get("speaker") != current[-1].get("speaker")):
            groups.append(current)
            current = []
        current.append(word)
        if word["text"].rstrip().endswith(tuple("。！？.!?")):
            groups.append(current)
            current = []
    if current:
        groups.append(current)
    return [{"word_ids": [w["id"] for w in g], "tokens": [w["text"] for w in g],
             "speaker": g[0].get("speaker"), "start_exact": ratio(g[0]["start"]),
             "end_exact": ratio(max(w["end"] for w in g))} for g in groups]


def timeline(args):
    summary, bounds = source_bounds(Path(args.probe))
    doc = read(args.edl)
    sha = summary["source_sha256"]
    if doc.get("source_sha256") != sha:
        raise ValueError("EDL source fingerprint does not match probe")
    policy = doc.get("time_policy")
    if policy not in {"cut_only", "locked_source_timeline"}:
        raise ValueError("time_policy must be cut_only or locked_source_timeline; retime needs another adapter")
    segments = doc.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError("EDL requires nonempty segments")
    words, provenance = transcript_words(args.transcript, sha, bounds[-1])
    mapped, captions, cuts, issues = [], [], set(), []
    cursor, frame_count, previous_out = Fraction(0), 0, 0
    ids = set()
    for i, seg in enumerate(segments):
        a = integer(seg["source_in_frame"], "source_in_frame")
        b = integer(seg["source_out_frame"], "source_out_frame", 1)
        if not a < b < len(bounds):
            raise ValueError(f"EDL segment {i} outside source half-open frame range")
        sid = seg.get("id")
        if not isinstance(sid, str) or not sid or sid in ids or not str(seg.get("reason", "")).strip():
            raise ValueError("Every EDL segment needs a unique ID and an editorial reason")
        ids.add(sid)
        if policy == "locked_source_timeline" and a != previous_out:
            raise ValueError("Locked source timeline cannot omit, reorder or repeat source frames")
        previous_out = b
        start, end = bounds[a], bounds[b]
        mapped.append({**seg, "source_start_exact": ratio(start), "source_end_exact": ratio(end),
                       "output_start_exact": ratio(cursor), "output_end_exact": ratio(cursor + end - start),
                       "output_in_frame": frame_count, "output_out_frame": frame_count + b - a})
        cuts.update([a, b])
        for w in words:
            if w["end"] <= start or w["start"] >= end:
                continue
            if w["start"] < start or w["end"] > end:
                issues.append({"code": "WORD_CROSSES_CUT", "segment_id": sid, "word_id": w["id"],
                               "text": w["text"], "source_start_exact": ratio(w["start"]),
                               "source_end_exact": ratio(w["end"]), "action": "review source audio and move cut; not silently clipped"})
                continue
            cstart, cend = cursor + w["start"] - start, cursor + w["end"] - start
            captions.append({"text": w["text"], "startMs": float(cstart * 1000), "endMs": float(cend * 1000),
                             "timestampMs": None, "confidence": w.get("confidence"),
                             "source_word_id": w["id"], "segment_id": sid,
                             "start_exact": ratio(cstart), "end_exact": ratio(cend)})
        cursor += end - start
        frame_count += b - a
    if policy == "locked_source_timeline" and previous_out != len(bounds) - 1:
        raise ValueError("Locked source timeline must preserve all source frames")
    result = {"schema_version": "7.0", "time_policy": policy, "source_sha256": sha,
              "source_avg_frame_rate": summary.get("avg_frame_rate"),
              "source_r_frame_rate": summary.get("r_frame_rate"), "source_time_base": summary["time_base"],
              "source_timestamp_sources": summary.get("timestamp_sources"), "source_fingerprint_revalidated": False,
              "source_decoded_frame_count": len(bounds)-1, "expected_output_frame_count": frame_count,
              "expected_output_duration_exact": ratio(cursor), "segments": mapped,
              "review_windows": [{"cut_at_source_frame": f, "in_frame": max(0, f-3),
                                  "out_frame": min(len(bounds)-1, f+3)} for f in sorted(cuts)],
              "issues": issues, "ready_for_render_time_mapping": not issues,
              "transcript_provenance": provenance, "media_preservation_verified": False,
              "scope": "Single-source cut-only mapping; no retiming, transitions, resampling, audio inspection or visual review. PTS preserved as rational values; millisecond captions are derived views."}
    out = Path(args.out)
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ValueError("Output directory must be new or empty")
    write(out / "timeline_map.json", result)
    write(out / "captions.json", captions)
    write(out / "packed_transcript.json", {"source_sha256": sha, "provenance": provenance, "phrases": packed(words),
                                         "note": "Packing is indexing, not a new ASR or meaning judgment; original words stay in source transcript."})
    return result, 2 if issues else 0


def covered(path, selectors):
    return replica_guard.allowed(path, selectors)


def plan(args):
    result = replica_guard.audit(args.baseline, args.candidate, args.contract)
    doc = read(args.contract)
    count = integer(doc["source_frame_count"], "source_frame_count", 1)
    units = doc.get("render_units", [])
    if not units:
        raise ValueError("render_units required to locate the smallest rerender scope")
    indexed = {}
    for unit in units:
        uid = unit.get("id")
        if not isinstance(uid, str) or not uid or uid in indexed:
            raise ValueError("Render unit IDs must be unique nonempty strings")
        a = integer(unit["in_frame"], "unit in_frame")
        b = integer(unit["out_frame"], "unit out_frame", 1)
        if not a < b <= count:
            raise ValueError("Render unit frame range invalid")
        selectors = unit.get("state_paths")
        if not isinstance(selectors, list) or not selectors or any(not isinstance(x, str) or not x.startswith('/') for x in selectors):
            raise ValueError("Render units require JSON pointer state_paths")
        indexed[uid] = unit
    visiting, done = set(), set()
    def visit(uid):
        if uid in visiting:
            raise ValueError("Render dependency cycle")
        if uid in done:
            return
        visiting.add(uid)
        for dep in indexed[uid].get("depends_on", []):
            if dep not in indexed:
                raise ValueError(f"Unknown render dependency: {dep}")
            visit(dep)
        visiting.remove(uid)
        done.add(uid)
    for uid in indexed:
        visit(uid)
    changes = result["state_changes"]
    affected = {u['id'] for u in units if any(covered(c, u['state_paths']) for c in changes)}
    global_changes = [c for c in changes if covered(c, doc.get("global_state_paths", []))]
    if global_changes:
        affected = set(indexed)
    unmapped = [c for c in changes if c not in global_changes and not any(covered(c, u['state_paths']) for u in units)]
    for c in unmapped:
        result["errors"].append({"code": "CHANGED_STATE_HAS_NO_RENDER_OWNER", "path": c})
    changed = True
    while changed:
        before = len(affected)
        affected.update(u['id'] for u in units if any(d in affected for d in u.get('depends_on', [])))
        changed = len(affected) != before
    for i, rep in enumerate(doc.get("replacements", [])):
        if not isinstance(rep, dict):
            continue
        evidence = rep.get("inspection_evidence")
        if not isinstance(evidence, list) or not evidence:
            result["errors"].append({"code": "ASSET_INSPECTION_EVIDENCE_REQUIRED", "index": i})
            continue
        for e in evidence:
            if not isinstance(e, dict) or e.get('kind') not in {'image','video_frames','video','audio'} or len(str(e.get('observations','')).strip()) < 5:
                result["errors"].append({"code": "ASSET_OBSERVATIONS_REQUIRED", "index": i})
                continue
            path = Path(args.contract).resolve().parent / str(e.get('path',''))
            if not path.is_file():
                result["errors"].append({"code": "INSPECTION_FILE_MISSING", "index": i, "path": str(path)})
    intervals=[]
    for unit in sorted((indexed[x] for x in affected), key=lambda u:(u['in_frame'],u['out_frame'])):
        a,b=unit['in_frame'],unit['out_frame']
        if intervals and a <= intervals[-1][1]:
            intervals[-1][1]=max(intervals[-1][1],b)
        else:
            intervals.append([a,b])
    result.update({"structural_locks_passed":not result['errors'], "ready_for_execution":not result['errors'],
                   "affected_render_units":sorted(affected), "rerender_intervals_half_open":intervals,
                   "global_changes":global_changes, "semantic_match_verified":False,
                   "source_frame_count":count,
                   "scope":"Project state and declared dependency/evidence-file validation only. The agent must actually inspect assets; no semantic inference from filenames; nothing was rendered."})
    write(args.output, result)
    return result, 2 if result['errors'] else 0


def compare(args):
    try:
        from PIL import Image, ImageChops
    except ImportError as e:
        raise ValueError("compare needs already-installed Pillow; no installation attempted") from e
    doc = read(args.manifest)
    count = integer(doc['source_frame_count'], 'source_frame_count', 1)
    mode = doc.get('comparison_mode')
    if mode not in {'exact','tolerance'} or not doc.get('alignment_basis'):
        raise ValueError("comparison_mode and actual frame-alignment basis required")
    tolerance = integer(doc.get('max_channel_difference', 0), 'max_channel_difference')
    if tolerance > 255 or (mode == 'exact' and tolerance != 0):
        raise ValueError("Invalid 8-bit pixel tolerance")
    if mode == 'tolerance' and not doc.get('tolerance_basis'):
        raise ValueError("A non-exact comparison needs an explicit tolerance basis")
    pairs = doc.get('pairs')
    if not isinstance(pairs,list) or not pairs:
        raise ValueError('pairs must be nonempty')
    base = Path(args.manifest).resolve().parent
    checked, results = set(), []
    for pair in pairs:
        idx = integer(pair['source_frame_index'], 'source_frame_index')
        if idx >= count or idx in checked:
            raise ValueError('Frame indices must be in-range and unique')
        checked.add(idx)
        paths = [base / pair[k] for k in ('before','after','allowed_change_mask')]
        with Image.open(paths[0]) as a, Image.open(paths[1]) as b, Image.open(paths[2]) as mask:
            if a.size != b.size or a.size != mask.size or a.mode != b.mode:
                raise ValueError('Images/mask must use the same coded size and matching image modes')
            if a.mode not in {'RGB','RGBA','L'} or mask.mode not in {'1','L'}:
                raise ValueError('Use 8-bit RGB/RGBA/L frames and a binary or 8-bit grayscale mask')
            # Work in Pillow planes, not millions of Python pixel tuples.
            locked_mask=mask.convert('L').point(lambda value:255 if value==0 else 0)
            planes=ImageChops.difference(a,b).split()
            peak=planes[0]
            for plane in planes[1:]:
                peak=ImageChops.lighter(peak,plane)
            histogram=peak.histogram(mask=locked_mask)
            locked=sum(histogram)
            changed=sum(histogram[tolerance+1:])
            maxdiff=max((i for i,n in enumerate(histogram) if n),default=0)
            total=sum(i*n for plane in planes for i,n in enumerate(plane.histogram(mask=locked_mask)))
            channels=len(planes)
            if not locked:
                raise ValueError('Mask leaves no locked pixels to verify')
            results.append({'source_frame_index':idx,'locked_pixels':locked,'changed_locked_pixels':changed,
                            'max_channel_difference':maxdiff,'mean_absolute_channel_difference':total/(locked*channels),
                            'allowed_mask_fraction':1-locked/(a.width*a.height),
                            'input_sha256':{k:replica_guard.digest(p) for k,p in zip(('before','after','mask'),paths)}})
    result={'comparison_mode':mode,'tolerance':tolerance,'tolerance_basis':doc.get('tolerance_basis'),
            'alignment_basis':doc['alignment_basis'],'checked_frame_count':len(checked),
            'declared_source_frame_count':count,'all_declared_frames_checked':len(checked)==count,
            'checked_locked_pixels_passed':all(r['changed_locked_pixels']==0 for r in results),
            'frames':results,'media_preservation_verified':False,
            'scope':'Only these aligned decoded input rasters outside supplied masks were compared. No temporal continuity, real source correspondence, sound, whole export or aesthetic verification.'}
    write(args.output,result)
    return result, 0 if result['checked_locked_pixels_passed'] else 2


def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='command',required=True)
    t=sub.add_parser('timeline');t.add_argument('--probe',required=True);t.add_argument('--edl',required=True)
    t.add_argument('--transcript');t.add_argument('--out',required=True)
    r=sub.add_parser('plan');r.add_argument('--baseline',required=True);r.add_argument('--candidate',required=True)
    r.add_argument('--contract',required=True);r.add_argument('--output',required=True)
    c=sub.add_parser('compare');c.add_argument('--manifest',required=True);c.add_argument('--output',required=True)
    args=p.parse_args()
    result,code={'timeline':timeline,'plan':plan,'compare':compare}[args.command](args)
    print(json.dumps({k:v for k,v in result.items() if k not in {'frames','segments','review_windows'}},ensure_ascii=False,allow_nan=False))
    return code


if __name__=='__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, ZeroDivisionError) as exc:
        print(json.dumps({'error':str(exc),'media_preservation_verified':False},ensure_ascii=False),file=sys.stderr)
        raise SystemExit(2)
