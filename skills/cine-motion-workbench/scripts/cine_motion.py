#!/usr/bin/env python3
"""Lightweight universal video-motion workflow entry (cloud-local, no API).

Natural-language routing lands here via the cine-motion-workbench skill.
This CLI validates motion-v1, slices arbitrary frame ranges, builds an
editable Blender director stage for any role count, renders a light
preview serially on CPU, and verifies the result. It never calls a
video-generation model and never uploads anything.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion_v1  # noqa: E402

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))


def find_blender(explicit=""):
    candidates = []
    if explicit:
        candidates.append(explicit)
    if os.environ.get("BLENDER_BIN"):
        candidates.append(os.environ["BLENDER_BIN"])
    if shutil.which("blender"):
        candidates.append(shutil.which("blender"))
    candidates.extend(sorted(glob.glob(os.path.expanduser(
        "~/workspace/tools/blender-*/blender")), reverse=True))
    for candidate in candidates:
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    raise RuntimeError("Blender executable not found (set --blender or BLENDER_BIN)")


def run(cmd, **kwargs):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run(cmd, check=True, text=True, **kwargs)


def ffprobe(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-count_frames", "-show_entries",
        "stream=width,height,r_frame_rate,avg_frame_rate,nb_read_frames,duration,codec_name",
        "-of", "json", path], text=True)
    return json.loads(out)["streams"][0]


def contact_sheet(image_paths, out_path, labels):
    from PIL import Image, ImageDraw
    images = [Image.open(p).convert("RGB") for p in image_paths]
    if not images:
        raise ValueError("no images for contact sheet")
    thumb_w = 480
    thumbs = []
    for img, label in zip(images, labels):
        thumb_h = int(img.height * thumb_w / img.width)
        thumb = img.resize((thumb_w, thumb_h))
        canvas = Image.new("RGB", (thumb_w, thumb_h + 30), (18, 20, 24))
        canvas.paste(thumb, (0, 30))
        ImageDraw.Draw(canvas).text((10, 8), label, fill=(240, 240, 240))
        thumbs.append(canvas)
    cols = min(3, len(thumbs))
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * thumb_w, rows * thumbs[0].height), (18, 20, 24))
    for i, thumb in enumerate(thumbs):
        sheet.paste(thumb, ((i % cols) * thumb_w, (i // cols) * thumb.height))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    sheet.save(out_path, quality=90)
    return out_path


def build(args):
    motion = motion_v1.require_valid(motion_v1.load_motion(args.motion))
    os.makedirs(args.out_dir, exist_ok=True)
    blend_path = os.path.join(args.out_dir, args.blend_name)
    frames_dir = os.path.join(args.out_dir, "frames")
    blender_report_path = os.path.join(args.out_dir, "blender_report.json")
    blender = find_blender(args.blender)
    cmd = [blender, "-b", "--factory-startup", "--python",
           os.path.join(SCRIPT_DIR, "blender_director.py"), "--",
           "--motion", os.path.abspath(args.motion),
           "--blend", os.path.abspath(blend_path),
           "--render-dir", os.path.abspath(frames_dir),
           "--report", os.path.abspath(blender_report_path),
           "--width", str(args.width), "--height", str(args.height),
           "--camera-azimuth", str(args.camera_azimuth),
           "--camera-elevation", str(args.camera_elevation),
           "--camera-distance", str(args.camera_distance),
           "--lens", str(args.lens), "--threads", str(args.threads),
           "--samples", str(args.samples)]
    if args.denoise:
        cmd.append("--denoise")
    if args.resume:
        cmd.append("--resume")
    if args.camera_target:
        cmd += ["--camera-target", args.camera_target]
    if args.render_sequence:
        cmd.append("--render-sequence")
    if args.key_frames:
        cmd += ["--key-frames", args.key_frames]
    if args.alternate_views:
        cmd += ["--alternate-views", args.alternate_views]
    # Serial by design: one Blender process, one frame at a time (low memory).
    # Blender is verbose; keep the full log beside the artefacts.
    log_path = os.path.join(args.out_dir, "blender.log")
    print("+", " ".join(str(c) for c in cmd), f"> {log_path}", flush=True)
    with open(log_path, "w", encoding="utf-8") as log:
        proc = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, text=True)
    if proc.returncode != 0:
        with open(log_path, encoding="utf-8", errors="ignore") as log:
            tail = "".join(log.readlines()[-40:])
        raise RuntimeError(f"Blender failed ({proc.returncode}); log tail:\n{tail}")
    with open(blender_report_path, encoding="utf-8") as f:
        blender_report = json.load(f)

    preview_path = ""
    probe = None
    if args.render_sequence:
        preview_path = os.path.join(args.out_dir, args.preview_name)
        pattern = os.path.join(frames_dir, "frame_%06d.png")
        run(["ffmpeg", "-y", "-v", "error",
             "-framerate", str(motion["fps"]),
             "-start_number", str(motion["start_frame"]),
             "-i", pattern,
             "-frames:v", str(motion["frames"]),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23",
             "-preset", "veryfast", "-movflags", "+faststart",
             preview_path])
        probe = ffprobe(preview_path)
        if int(probe["nb_read_frames"]) != int(motion["frames"]):
            raise RuntimeError(f"preview frame count {probe['nb_read_frames']} != {motion['frames']}")

    key_frames = [int(v) for v in args.key_frames.split(",") if v.strip()]
    sheet_path = ""
    if key_frames:
        images, labels = [], []
        for frame in key_frames:
            seq = os.path.join(frames_dir, f"frame_{frame:06d}.png")
            key = os.path.join(frames_dir, f"key_{frame:06d}_main.png")
            path = seq if os.path.isfile(seq) else key
            if os.path.isfile(path):
                images.append(path)
                labels.append(f"source frame {frame} main")
            for view in [v.strip() for v in args.alternate_views.split(",") if v.strip()]:
                alt = os.path.join(frames_dir, f"key_{frame:06d}_{view}.png")
                if os.path.isfile(alt):
                    images.append(alt)
                    labels.append(f"source frame {frame} {view}")
        if images:
            sheet_path = contact_sheet(
                images, os.path.join(args.out_dir, "contact_sheet.jpg"), labels)

    report = {
        "workflow": "cine-motion-workbench",
        "motion": os.path.abspath(args.motion),
        "motion_sha256": motion_v1.sha256_file(args.motion),
        "motion_report": motion_v1.motion_report(motion),
        "blender": blender,
        "blend": os.path.abspath(blend_path),
        "blend_sha256": motion_v1.sha256_file(blend_path),
        "preview": os.path.abspath(preview_path) if preview_path else None,
        "preview_sha256": motion_v1.sha256_file(preview_path) if preview_path else None,
        "preview_probe": probe,
        "contact_sheet": os.path.abspath(sheet_path) if sheet_path else None,
        "blender_report": blender_report,
        "gates": {
            "character_makeup": "separate gate: verify bound face/full-body references and same-frame lineup before any final generation",
            "motion": "motion-v1 validated and previewed in Blender; estimates labelled, missing data preserved",
            "final_film": "separate gate: this workflow does not generate or approve a final film",
        },
    }
    report_path = os.path.join(args.out_dir, "build_report.json")
    motion_v1.write_json(report_path, report)
    print(json.dumps({
        "blend": report["blend"], "preview": report["preview"],
        "contact_sheet": report["contact_sheet"], "report": os.path.abspath(report_path),
        "roles": report["motion_report"]["roles"],
        "frames": report["motion_report"]["frames"],
        "fps": report["motion_report"]["fps"],
        "preview_probe": probe,
    }, ensure_ascii=False, indent=2))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description="CINE motion-v1 Blender director workflow")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("validate", help="validate motion-v1 and write report")
    p.add_argument("motion")
    p.add_argument("--report")

    p = sub.add_parser("slice", help="slice inclusive zero-based source frames")
    p.add_argument("motion")
    p.add_argument("--start", type=int, required=True)
    p.add_argument("--end", type=int, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--report")

    p = sub.add_parser("fixture", help="write generic single-role fixture")
    p.add_argument("--out", required=True)
    p.add_argument("--report")

    p = sub.add_parser("build", help="build editable Blender stage + light preview")
    p.add_argument("motion")
    p.add_argument("--out-dir", required=True)
    p.add_argument("--blend-name", default="director_stage.blend")
    p.add_argument("--preview-name", default="preview.mp4")
    p.add_argument("--blender", default="")
    p.add_argument("--width", type=int, default=640)
    p.add_argument("--height", type=int, default=360)
    p.add_argument("--render-sequence", action="store_true")
    p.add_argument("--key-frames", default="")
    p.add_argument("--alternate-views", default="")
    p.add_argument("--camera-azimuth", type=float, default=-14.0)
    p.add_argument("--camera-elevation", type=float, default=7.0)
    p.add_argument("--camera-distance", type=float, default=0.0)
    p.add_argument("--camera-target", default="")
    p.add_argument("--lens", type=float, default=42.0)
    p.add_argument("--threads", type=int, default=2)
    p.add_argument("--samples", type=int, default=4)
    p.add_argument("--denoise", action="store_true")
    p.add_argument("--resume", action="store_true", help="skip existing rendered PNGs")

    args = ap.parse_args(argv)
    if args.cmd == "build":
        return build(args)
    if args.cmd == "validate":
        motion = motion_v1.load_motion(args.motion)
        errors = motion_v1.validate_motion(motion)
        report = {"valid": not errors, "errors": errors}
        if not errors:
            report["motion_report"] = motion_v1.motion_report(motion)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if args.report:
            motion_v1.write_json(args.report, report)
        return 0 if not errors else 2
    if args.cmd == "slice":
        motion = motion_v1.load_motion(args.motion)
        source = {"path": os.path.abspath(args.motion),
                  "sha256": motion_v1.sha256_file(args.motion),
                  "slice_start_frame": args.start,
                  "slice_end_frame_inclusive": args.end}
        sliced = motion_v1.slice_motion(motion, args.start, args.end, source=source)
        motion_v1.write_json(args.out, sliced)
        report = motion_v1.motion_report(sliced)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if args.report:
            motion_v1.write_json(args.report, report)
        return 0
    if args.cmd == "fixture":
        motion = motion_v1.make_solo_fixture()
        motion_v1.write_json(args.out, motion)
        report = motion_v1.motion_report(motion)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if args.report:
            motion_v1.write_json(args.report, report)
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
