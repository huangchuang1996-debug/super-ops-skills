#!/usr/bin/env python3
"""motion-v1 validation, slicing, reporting and fixture generation.

Canonical exchange format (JSON):
{
  "format": "motion-v1",
  "fps": 25,
  "frames": 125,
  "start_frame": 162,
  "units": "m",
  "axes": "x_right_y_depth_z_up",
  "data": [
    {"frame": 162,
     "ROLE_ID": {"yaw_deg": 0.0,
                 "joints": {"head": [x, y, z], "wr_l": [x, y, z]}}}
  ]
}

Rules: fps is a positive number; frames is the total frame count;
start_frame is zero-based source numbering; every data item carries its
source frame and one key per present role; joints are metres with z up.
Unknown yaw/joints stay missing (absent or null). Estimates are never
written back into joints; they are described in a separate report.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import math
import os
import sys
from collections import Counter, defaultdict

FORMAT = "motion-v1"
AXES = "x_right_y_depth_z_up"

# Preview/report aliases. Source joint names are preserved; canonical
# names only make coverage, missing-data and estimate reporting accurate.
JOINT_ALIASES = {
    "head": ("head", "neck_head", "skull"),
    "chest": ("chest", "spine_chest", "upper_spine", "thorax"),
    "waist": ("waist", "pelvis", "hips", "hip_center", "root"),
    "sh_l": ("sh_l", "shoulder_l", "left_shoulder", "shoulder_left"),
    "sh_r": ("sh_r", "shoulder_r", "right_shoulder", "shoulder_right"),
    "el_l": ("el_l", "elbow_l", "left_elbow", "elbow_left"),
    "el_r": ("el_r", "elbow_r", "right_elbow", "elbow_right"),
    "wr_l": ("wr_l", "wrist_l", "left_wrist", "wrist_left"),
    "wr_r": ("wr_r", "wrist_r", "right_wrist", "wrist_right"),
    "hip_l": ("hip_l", "left_hip", "hip_left"),
    "hip_r": ("hip_r", "right_hip", "hip_right"),
    "kn_l": ("kn_l", "knee_l", "left_knee", "knee_left"),
    "kn_r": ("kn_r", "knee_r", "right_knee", "knee_right"),
    "an_l": ("an_l", "ankle_l", "left_ankle", "ankle_left"),
    "an_r": ("an_r", "ankle_r", "right_ankle", "ankle_right"),
    "hand_l": ("hand_l", "left_hand", "hand_left"),
    "hand_r": ("hand_r", "right_hand", "hand_right"),
    "toe_l": ("toe_l", "left_toe", "toe_left", "foot_l"),
    "toe_r": ("toe_r", "right_toe", "toe_right", "foot_r"),
    "chest_marker": ("chest_marker", "front_marker"),
    "back_marker": ("back_marker", "rear_marker"),
}
_ALIAS_TO_CANONICAL = {alias: canonical
                       for canonical, aliases in JOINT_ALIASES.items()
                       for alias in aliases}


def canonical_joint_name(name):
    return _ALIAS_TO_CANONICAL.get(name, name)


def _is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(float(value))


def load_motion(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def roles_of(motion):
    roles = []
    for item in motion.get("data", []):
        if isinstance(item, dict):
            for key in item:
                if key != "frame" and key not in roles:
                    roles.append(key)
    return roles


def validate_motion(motion):
    """Return a list of validation errors; empty means valid motion-v1."""
    errors = []
    if not isinstance(motion, dict):
        return ["root must be a JSON object"]
    if motion.get("format", FORMAT) != FORMAT:
        errors.append(f"format must be {FORMAT!r} when present")
    fps = motion.get("fps")
    if not _is_number(fps) or float(fps) <= 0:
        errors.append("fps must be a positive finite number")
    frames = motion.get("frames")
    if not isinstance(frames, int) or isinstance(frames, bool) or frames <= 0:
        errors.append("frames must be a positive integer total frame count")
    start = motion.get("start_frame")
    if not isinstance(start, int) or isinstance(start, bool) or start < 0:
        errors.append("start_frame must be a zero-based non-negative integer")
    data = motion.get("data")
    if not isinstance(data, list) or not data:
        errors.append("data must be a non-empty array")
        return errors
    if isinstance(frames, int) and frames != len(data):
        errors.append(f"frames={frames} does not equal len(data)={len(data)}")
    seen_roles = set()
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            errors.append(f"data[{i}] must be an object")
            continue
        expected = start + i if isinstance(start, int) else None
        if item.get("frame") != expected:
            errors.append(f"data[{i}].frame={item.get('frame')!r}, expected {expected!r}")
        role_keys = [k for k in item if k != "frame"]
        if not role_keys:
            errors.append(f"data[{i}] has no role keys")
        for role in role_keys:
            seen_roles.add(role)
            payload = item[role]
            if payload is None:
                continue  # whole role unknown this frame: preserved as missing
            if not isinstance(payload, dict):
                errors.append(f"data[{i}].{role} must be an object or null")
                continue
            yaw = payload.get("yaw_deg")
            if yaw is not None and not _is_number(yaw):
                errors.append(f"data[{i}].{role}.yaw_deg must be a finite number or null/missing")
            joints = payload.get("joints", {})
            if joints is None:
                joints = {}
            if not isinstance(joints, dict):
                errors.append(f"data[{i}].{role}.joints must be an object")
                continue
            for name, xyz in joints.items():
                if xyz is None:
                    continue
                if not (isinstance(xyz, (list, tuple)) and len(xyz) == 3 and all(_is_number(v) for v in xyz)):
                    errors.append(f"data[{i}].{role}.joints.{name} must be [x,y,z] finite metres or null")
    if not seen_roles:
        errors.append("no roles found in data")
    return errors


def require_valid(motion):
    errors = validate_motion(motion)
    if errors:
        raise ValueError("invalid motion-v1:\n- " + "\n- ".join(errors))
    return motion


def slice_motion(motion, start_frame, end_frame_inclusive, source=None):
    """Slice by zero-based source frame numbers, preserving frame numbers."""
    require_valid(motion)
    first = motion["start_frame"]
    last = first + motion["frames"] - 1
    if start_frame > end_frame_inclusive:
        raise ValueError("start frame must be <= end frame")
    if start_frame < first or end_frame_inclusive > last:
        raise ValueError(f"slice {start_frame}-{end_frame_inclusive} outside source {first}-{last}")
    offset = start_frame - first
    count = end_frame_inclusive - start_frame + 1
    out = {
        "format": FORMAT,
        "fps": motion["fps"],
        "frames": count,
        "start_frame": start_frame,
        "units": motion.get("units", "m"),
        "axes": motion.get("axes", AXES),
        "data": copy.deepcopy(motion["data"][offset:offset + count]),
    }
    if source:
        out["source"] = source
    # Carry descriptive metadata, never estimates-as-joints.
    for key in ("yaw_note", "notes"):
        if key in motion:
            out[key] = motion[key]
    require_valid(out)
    return out


def _dist(a, b):
    return math.sqrt(sum((float(a[i]) - float(b[i])) ** 2 for i in range(3)))


def motion_report(motion):
    """Independent report: coverage, missing data, yaw, speeds, estimates.

    Estimates are described here only. They are not inserted into the
    motion data; a renderer may visualise them if clearly labelled.
    """
    require_valid(motion)
    fps = float(motion["fps"])
    roles = roles_of(motion)
    report = {
        "format": FORMAT,
        "fps": motion["fps"],
        "frames": motion["frames"],
        "start_frame": motion["start_frame"],
        "end_frame_inclusive": motion["start_frame"] + motion["frames"] - 1,
        "duration_seconds": motion["frames"] / fps,
        "roles": roles,
        "role_count": len(roles),
        "per_role": {},
        "estimates": [],
        "missing_policy": "unknown yaw/joints remain absent or null in motion data; estimates live only in this report and in clearly labelled preview objects",
    }
    all_xyz = []
    for role in roles:
        joint_present = Counter()
        joint_missing = Counter()
        canonical_present = Counter()
        canonical_missing = Counter()
        aliases_detected = {}
        joint_names = []
        canonical_names = []
        for item in motion["data"]:
            payload0 = item.get(role)
            if isinstance(payload0, dict):
                for name in (payload0.get("joints") or {}):
                    if name not in joint_names:
                        joint_names.append(name)
                    canonical = canonical_joint_name(name)
                    if canonical not in canonical_names:
                        canonical_names.append(canonical)
                    if name != canonical:
                        aliases_detected[name] = canonical
        yaw_values = []
        yaw_missing = 0
        role_missing_frames = 0
        max_speed = {}
        prev = {}
        bounds = [[math.inf, -math.inf] for _ in range(3)]
        for item in motion["data"]:
            payload = item.get(role)
            if not isinstance(payload, dict):
                role_missing_frames += 1
                for name in joint_names:
                    joint_missing[name] += 1
                for canonical in canonical_names:
                    canonical_missing[canonical] += 1
                continue
            yaw = payload.get("yaw_deg")
            if _is_number(yaw):
                yaw_values.append((item["frame"], float(yaw)))
            else:
                yaw_missing += 1
            joints = payload.get("joints") or {}
            for canonical in canonical_names:
                present = any(joints.get(alias) is not None
                              for alias in JOINT_ALIASES.get(canonical, (canonical,)))
                if present:
                    canonical_present[canonical] += 1
                else:
                    canonical_missing[canonical] += 1
            for name in joint_names:
                xyz = joints.get(name)
                if xyz is None:
                    joint_missing[name] += 1
                else:
                    joint_present[name] += 1
                    all_xyz.append(xyz)
                    for axis in range(3):
                        bounds[axis][0] = min(bounds[axis][0], float(xyz[axis]))
                        bounds[axis][1] = max(bounds[axis][1], float(xyz[axis]))
                    if name in prev:
                        speed = _dist(xyz, prev[name][1]) * fps
                        if name not in max_speed or speed > max_speed[name]["speed_m_s"]:
                            max_speed[name] = {"speed_m_s": round(speed, 3), "at_frame": item["frame"]}
                    prev[name] = (item["frame"], xyz)
        yaw_steps = [abs(yaw_values[i][1] - yaw_values[i - 1][1]) for i in range(1, len(yaw_values))]
        role_report = {
            "joint_names": joint_names,
            "joint_present_frames": dict(sorted(joint_present.items())),
            "joint_missing_frames": dict(sorted(joint_missing.items())),
            "canonical_joint_present_frames": dict(sorted(canonical_present.items())),
            "canonical_joint_missing_frames": dict(sorted(canonical_missing.items())),
            "aliases_detected": dict(sorted(aliases_detected.items())),
            "role_missing_frames": role_missing_frames,
            "yaw_missing_frames": yaw_missing,
            "bounds_m": {axis: [round(bounds[i][0], 4), round(bounds[i][1], 4)]
                         for i, axis in enumerate("xyz")} if joint_present else None,
            "max_joint_speeds_m_s": dict(sorted(max_speed.items())),
        }
        if yaw_values:
            role_report["yaw_deg"] = {
                "first": yaw_values[0][1],
                "last": yaw_values[-1][1],
                "net_change": round(yaw_values[-1][1] - yaw_values[0][1], 3),
                "min": min(v for _, v in yaw_values),
                "max": max(v for _, v in yaw_values),
                "max_abs_step": round(max(yaw_steps), 3) if yaw_steps else 0.0,
                "independent_per_role": True,
            }
        report["per_role"][role] = role_report

        # Estimate descriptions (never written into joints).
        names = set(canonical_names)
        for side in ("l", "r"):
            if f"wr_{side}" in names and not ({f"hand_{side}", f"finger_{side}", f"thumb_{side}"} & names):
                report["estimates"].append({
                    "role": role, "kind": f"hand_{side}_center", "status": "estimate_only",
                    "method": "extend elbow->wrist direction by 0.085 m in preview; no hand/finger joint exists in source data",
                    "source_joints": [f"el_{side}", f"wr_{side}"],
                    "frames_available": canonical_present[f"wr_{side}"],
                    "frames_unavailable_missing_wrist": canonical_missing[f"wr_{side}"],
                })
            if f"an_{side}" in names and not ({f"toe_{side}", f"heel_{side}", f"foot_{side}"} & names):
                report["estimates"].append({
                    "role": role, "kind": f"foot_{side}", "status": "estimate_only",
                    "method": "elongated block forward from ankle along role yaw; toe/heel orientation is not in source data",
                    "source_joints": [f"an_{side}", "yaw_deg"],
                    "frames_available": canonical_present[f"an_{side}"],
                    "frames_unavailable_missing_ankle": canonical_missing[f"an_{side}"],
                })
        if yaw_missing:
            report["estimates"].append({
                "role": role, "kind": "yaw_deg", "status": "estimate_only",
                "frames": yaw_missing,
                "method": "preview may infer facing from chest/back markers or shoulder axis; source yaw stays missing",
            })
        if "head" in names and not ({"nose", "face", "eye_l", "eye_r"} & names):
            report["estimates"].append({
                "role": role, "kind": "nose_direction", "status": "estimate_only",
                "method": "small nose wedge follows role yaw and head-chest tilt in preview; no face landmark exists in source data",
            })
    if all_xyz:
        report["bounds_m"] = {
            axis: [round(min(float(p[i]) for p in all_xyz), 4),
                   round(max(float(p[i]) for p in all_xyz), 4)]
            for i, axis in enumerate("xyz")
        }
    return report


def make_solo_fixture():
    """Deterministic single-role, non-integer-fps fixture with missing data."""
    fps = 12.5
    start = 40
    frames = 37
    data = []
    for i in range(frames):
        t = i / fps
        yaw = -20.0 + i * 9.0  # independent continuous turn
        rad = math.radians(yaw)
        forward = (math.sin(rad), -math.cos(rad))
        side = (math.cos(rad), math.sin(rad))
        root_x = -0.55 + i * 0.03
        root_y = 0.12 * math.sin(t * 1.7)
        bob = 0.025 * math.sin(t * 6.0)
        waist = [root_x, root_y, 0.94 + bob]
        chest = [root_x + forward[0] * 0.03, root_y + forward[1] * 0.03, 1.42 + bob]
        head = [chest[0] + forward[0] * 0.05, chest[1] + forward[1] * 0.05, 1.70 + bob]

        def offset(base, side_amt, fwd_amt, z):
            return [base[0] + side[0] * side_amt + forward[0] * fwd_amt,
                    base[1] + side[1] * side_amt + forward[1] * fwd_amt, z]

        swing = 0.28 * math.sin(t * 3.2)
        joints = {
            "head": head,
            "chest": chest,
            "waist": waist,
            "sh_l": offset(chest, 0.20, 0.0, chest[2]),
            "sh_r": offset(chest, -0.20, 0.0, chest[2]),
            "el_l": offset(chest, 0.34, swing, 1.16 + bob),
            "el_r": offset(chest, -0.34, -swing, 1.16 + bob),
            "wr_l": offset(chest, 0.42, swing * 1.5, 0.92 + bob),
            "wr_r": offset(chest, -0.42, -swing * 1.5, 0.92 + bob),
            "hip_l": offset(waist, 0.11, 0.0, waist[2]),
            "hip_r": offset(waist, -0.11, 0.0, waist[2]),
            "kn_l": offset(waist, 0.14, -swing * 0.7, 0.52),
            "kn_r": offset(waist, -0.14, swing * 0.7, 0.52),
            "an_l": offset(waist, 0.15, swing, 0.08 + max(0.0, 0.05 * math.sin(t * 3.2))),
            "an_r": offset(waist, -0.15, -swing, 0.08 + max(0.0, -0.05 * math.sin(t * 3.2))),
            "chest_marker": offset(chest, 0.0, 0.15, chest[2]),
            "back_marker": offset(chest, 0.0, -0.15, chest[2]),
        }
        if i in (10, 11):
            joints["el_r"] = None  # unknown stays missing
        yaw_value = None if i == 20 else round(yaw, 3)
        rounded = {k: ([round(float(v), 4) for v in xyz] if xyz is not None else None)
                   for k, xyz in joints.items()}
        data.append({"frame": start + i,
                     "SOLO": {"yaw_deg": yaw_value, "joints": rounded}})
    motion = {"format": FORMAT, "fps": fps, "frames": frames, "start_frame": start,
              "units": "m", "axes": AXES, "data": data,
              "notes": "synthetic genericity fixture: one role, 12.5 fps, missing el_r/yaw preserved"}
    require_valid(motion)
    return motion


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_json(path, obj):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def main(argv=None):
    ap = argparse.ArgumentParser(description="motion-v1 validate / slice / report / fixture")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "report"):
        p = sub.add_parser(name)
        p.add_argument("input")
        p.add_argument("--report")
    p = sub.add_parser("slice")
    p.add_argument("input")
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--end", type=int, required=True, help="inclusive zero-based source frame")
    p.add_argument("--out", required=True)
    p.add_argument("--report")
    p = sub.add_parser("fixture")
    p.add_argument("--out", required=True)
    p.add_argument("--report")
    args = ap.parse_args(argv)

    if args.cmd == "fixture":
        motion = make_solo_fixture()
        write_json(args.out, motion)
        report = motion_report(motion)
    else:
        motion = load_motion(args.input)
        if args.cmd == "validate":
            errors = validate_motion(motion)
            report = {"valid": not errors, "errors": errors,
                      "input": os.path.abspath(args.input),
                      "sha256": sha256_file(args.input)}
            if not errors:
                report.update({k: motion_report(motion)[k] for k in
                               ("fps", "frames", "start_frame", "end_frame_inclusive", "roles")})
            print(json.dumps(report, ensure_ascii=False, indent=2))
            if args.report:
                write_json(args.report, report)
            return 0 if not errors else 2
        if args.cmd == "slice":
            source = {"path": os.path.abspath(args.input), "sha256": sha256_file(args.input),
                      "slice_start_frame": args.start, "slice_end_frame_inclusive": args.end}
            motion = slice_motion(motion, args.start, args.end, source=source)
            write_json(args.out, motion)
        report = motion_report(motion)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if getattr(args, "report", None):
        write_json(args.report, report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
