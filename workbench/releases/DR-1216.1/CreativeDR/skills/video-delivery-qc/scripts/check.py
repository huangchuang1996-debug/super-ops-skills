"""Inspect a complete local video export and optionally compare it to its master."""

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import statistics
import subprocess


def media_path(value):
    p = Path(value).resolve(strict=True)
    if p.suffix.lower() not in (".mp4", ".m4v", ".mov", ".mkv", ".webm") or not p.is_file():
        raise argparse.ArgumentTypeError("Use a readable local video file.")
    with p.open("rb") as f:
        h = f.read(12)
    if not (h.startswith(b"\x1a\x45\xdf\xa3") or h[4:8] in (b"ftyp", b"moov", b"mdat", b"wide", b"free")):
        raise argparse.ArgumentTypeError("Local file header does not match a supported container.")
    return str(p)


def invoke(argv):
    return subprocess.run(argv, check=True, text=True, capture_output=True, shell=False).stdout


def sha(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def probe(path, width, height, frames, fps):
    result = json.loads(invoke([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe",
        "-select_streams", "v:0", "-show_streams", "-show_frames",
        "-show_entries", "stream=width,height,avg_frame_rate,pix_fmt:frame=best_effort_timestamp_time",
        "-of", "json", path,
    ]))
    video = result["streams"][0]
    pts = [float(row["best_effort_timestamp_time"]) for row in result["frames"]]
    tolerance = min(0.002, 0.08 / fps)
    drift = max((abs(t - pts[0] - i / fps) for i, t in enumerate(pts)), default=None)
    audio = json.loads(invoke([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file,pipe",
        "-select_streams", "a", "-show_entries", "stream=codec_name,sample_rate",
        "-of", "json", path,
    ]))["streams"]
    checks = {
        "dimensions": (video["width"], video["height"]) == (width, height),
        "frame_count": len(pts) == frames,
        "average_fps": abs(float(Fraction(video["avg_frame_rate"])) - fps) <= 0.01,
        "frame_timestamps": drift is not None and drift <= tolerance and all(a < b for a, b in zip(pts, pts[1:])),
    }
    return {
        "file": str(path), "width": video["width"], "height": video["height"],
        "fps": video["avg_frame_rate"], "pixel_format": video["pix_fmt"],
        "decoded_video_frames": len(pts), "first_pts": pts[0] if pts else None,
        "last_pts": pts[-1] if pts else None, "max_cadence_drift_seconds": drift,
        "audio_streams": audio, "sha256": sha(path), "checks": checks,
    }


def compare_pair(master, final, fps, frames):
    # Both presentations were checked against the requested timebase before this.
    # Rebase onto frame index so container timestamp quantization cannot select a neighboring frame.
    num, den = fps.numerator, fps.denominator
    rule = f"settb={den}/{num},setpts=N,format=yuv420p"
    graph = f"[0:v]{rule}[master];[1:v]{rule}[final];[master][final]ssim=stats_file=-:shortest=1:repeatlast=0[out]"
    output = invoke([
        "ffmpeg", "-nostdin", "-v", "error", "-xerror",
        "-threads", "2", "-protocol_whitelist", "file,pipe", "-i", master,
        "-threads", "2", "-protocol_whitelist", "file,pipe", "-i", final,
        "-filter_complex_threads", "2", "-filter_complex", graph,
        "-map", "[out]", "-f", "null", "-",
    ])
    rows = [(int(n), float(score)) for n, score in re.findall(r"(?m)^n:(\d+) .*?\bAll:([0-9.]+)", output)]
    if [i for i, _ in rows] != list(range(1, frames + 1)):
        raise ValueError(f"Frame similarity report covered {len(rows)} rows, expected {frames}.")
    worst, minimum = min(rows, key=lambda value: value[1])
    return {
        "frames_compared": len(rows), "min_ssim": minimum, "worst_frame_zero_based": worst - 1,
        "mean_ssim": statistics.fmean(score for _, score in rows),
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("final", type=media_path)
    cli.add_argument("--reference", type=media_path)
    cli.add_argument("--width", required=True, type=int)
    cli.add_argument("--height", required=True, type=int)
    cli.add_argument("--frames", required=True, type=int)
    cli.add_argument("--fps", required=True, type=Fraction)
    cli.add_argument("--min-ssim", type=float)
    cli.add_argument("--out", type=Path, required=True)
    a = cli.parse_args()
    if min(a.width, a.height, a.frames, a.fps) <= 0:
        cli.error("Frame count, rate and geometry must be positive.")
    if a.min_ssim is not None and (not a.reference or not 0 < a.min_ssim <= 1):
        cli.error("A similarity threshold needs a reference and must lie in (0, 1].")

    final = probe(a.final, a.width, a.height, a.frames, float(a.fps))
    master = probe(a.reference, a.width, a.height, a.frames, float(a.fps)) if a.reference else None
    structure_ok = all(final["checks"].values()) and (master is None or all(master["checks"].values()))
    metrics = compare_pair(a.reference, a.final, a.fps, a.frames) if structure_ok and a.reference else None
    if not a.reference:
        invoke(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-threads", "2",
                "-protocol_whitelist", "file,pipe", "-i", a.final, "-map", "0:v:0", "-f", "null", "-"])
    passed = structure_ok and (a.min_ssim is None or (metrics is not None and metrics["min_ssim"] >= a.min_ssim))
    report = {"passed": passed, "final": final, "reference": master, "encoded_picture_similarity": metrics}
    with a.out.open("x", encoding="utf-8") as handle:
        json.dump(report, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    print(f"{'PASS' if passed else 'FAIL'}: {a.out}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
