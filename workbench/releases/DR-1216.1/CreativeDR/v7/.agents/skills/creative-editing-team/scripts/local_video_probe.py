#!/usr/bin/env python3
"""Inspect an explicitly supplied local video without installing or contacting services.

Uses Python's standard library plus ffprobe. FFmpeg is needed only when --extract
is provided. Extracted PNGs are actual decoded source frames in coded orientation
(no autorotate), with no FPS conversion, scaling, or new-media synthesis.
This helper does not detect shots, perform OCR/ASR, or promise exact replication.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlparse


def tool_path(name: str) -> str:
    result = shutil.which(name)
    if not result:
        raise RuntimeError(f"{name} is unavailable; no installation was attempted.")
    return result


def command_json(args: list[str]) -> dict:
    result = subprocess.run(
        args, stdin=subprocess.DEVNULL, capture_output=True, text=True,
        encoding="utf-8", errors="replace", check=False,
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"Command failed: {args[0]}")
    try:
        return json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"{args[0]} returned invalid JSON.") from exc


def write_json(path: Path, data: object) -> None:
    # Exclusive creation: an existing report is never silently replaced.
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def fraction_text(value: Fraction | None) -> str | None:
    if value is None:
        return None
    return f"{value.numerator}/{value.denominator}"


def frame_time(frame: dict, time_base: Fraction) -> tuple[Fraction | None, str]:
    # Keep the distinction: best_effort_timestamp may be decoder-estimated.
    for key in ("pts", "best_effort_timestamp"):
        raw = frame.get(key)
        if raw is not None:
            try:
                return int(raw) * time_base, key
            except (TypeError, ValueError):
                pass
    for key in ("pts_time", "best_effort_timestamp_time"):
        raw = frame.get(key)
        if raw is not None:
            try:
                return Fraction(str(raw)), key
            except (ValueError, ZeroDivisionError):
                pass
    return None, "missing"


def parse_indices(text: str | None) -> list[int]:
    if text is None:
        return []
    try:
        values = sorted(set(int(item.strip()) for item in text.split(",") if item.strip()))
    except ValueError as exc:
        raise ValueError("--extract must be comma-separated zero-based frame indices.") from exc
    if not values or any(value < 0 for value in values):
        raise ValueError("--extract needs at least one non-negative frame index.")
    return values


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", help="An existing local video file; URLs are rejected.")
    parser.add_argument("--out", required=True, help="New or empty output directory.")
    parser.add_argument("--extract", help="Optional source frame indices, e.g. 0,24,48.")
    args = parser.parse_args()

    windows_drive = bool(re.match(r"^[A-Za-z]:[\\/]", args.video))
    if urlparse(args.video).scheme and not windows_drive:
        raise ValueError("Only a local filesystem path is accepted; URLs are rejected.")
    source = Path(args.video).expanduser().resolve(strict=True)
    if not source.is_file():
        raise ValueError("Input must be an existing regular local file.")
    output = Path(args.out).expanduser().resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("Output must be a new or empty directory; no files were overwritten.")

    indices = parse_indices(args.extract)
    probe = tool_path("ffprobe")
    ffmpeg = tool_path("ffmpeg") if indices else None
    metadata = command_json([
        probe, "-v", "error", "-show_streams", "-show_format",
        "-of", "json", str(source),
    ])
    video_streams = [
        item for item in metadata.get("streams", [])
        if item.get("codec_type") == "video"
        and not item.get("disposition", {}).get("attached_pic", 0)
    ]
    if not video_streams:
        raise ValueError("No decodable video stream other than cover art was found.")
    selected = video_streams[0]
    stream_index = int(selected["index"])
    time_base = Fraction(selected["time_base"])
    frames_result = command_json([
        probe, "-v", "error", "-select_streams", str(stream_index),
        "-show_frames", "-show_entries",
        "frame=pts,pts_time,best_effort_timestamp,best_effort_timestamp_time,"
        "pkt_dts,pkt_dts_time,duration,duration_time,pkt_duration,"
        "pkt_duration_time,key_frame,pict_type,interlaced_frame,top_field_first",
        "-of", "json", str(source),
    ])
    frames = frames_result.get("frames", [])
    if not frames:
        raise ValueError("No video frames were returned.")
    if indices and indices[-1] >= len(frames):
        raise ValueError(f"Requested frame {indices[-1]} exceeds last frame {len(frames) - 1}.")

    times_and_sources = [frame_time(frame, time_base) for frame in frames]
    times = [item[0] for item in times_and_sources]
    first_known = next((time for time in times if time is not None), None)
    rows = []
    for index, (frame, (time, time_source)) in enumerate(zip(frames, times_and_sources)):
        next_time = times[index + 1] if index + 1 < len(times) else None
        delta = next_time - time if next_time is not None and time is not None else None
        relative = time - first_known if time is not None and first_known is not None else None
        rows.append({
            "frame_index_0": index,
            "pts": frame.get("pts"),
            "best_effort_timestamp": frame.get("best_effort_timestamp"),
            "timestamp_source": time_source,
            "timestamp_seconds_exact": fraction_text(time),
            "timestamp_seconds_decimal": float(time) if time is not None else None,
            "relative_seconds_exact": fraction_text(relative),
            "next_frame_delta_exact": fraction_text(delta),
            "packet_dts": frame.get("pkt_dts"),
            "duration_ticks": frame.get("duration", frame.get("pkt_duration")),
            "key_frame": frame.get("key_frame"),
            "picture_type": frame.get("pict_type"),
        })

    deltas = [
        b - a for a, b in zip(times, times[1:])
        if a is not None and b is not None
    ]
    delta_counts: dict[str, int] = {}
    for delta in deltas:
        key = fraction_text(delta)
        delta_counts[key] = delta_counts.get(key, 0) + 1
    duration_steps_vary = bool(deltas) and max(deltas) - min(deltas) > time_base
    timestamp_sources: dict[str, int] = {}
    for _, source_name in times_and_sources:
        timestamp_sources[source_name] = timestamp_sources.get(source_name, 0) + 1

    output.mkdir(parents=True, exist_ok=True)
    fingerprint = {
        "source_path": str(source),
        "source_bytes": source.stat().st_size,
        "source_sha256": sha256_file(source),
        "selected_video_stream_index": stream_index,
    }
    summary = {
        "schema_version": "1.0",
        **fingerprint,
        "coded_width": selected.get("width"),
        "coded_height": selected.get("height"),
        "time_base": selected.get("time_base"),
        "avg_frame_rate": selected.get("avg_frame_rate"),
        "r_frame_rate": selected.get("r_frame_rate"),
        "decoded_frame_count": len(frames),
        "timestamp_sources": timestamp_sources,
        "timestamp_step_histogram_exact_seconds": delta_counts,
        "timestamp_step_variation_over_one_tick": duration_steps_vary,
        "nonpositive_timestamp_steps": sum(delta <= 0 for delta in deltas),
        "audio_streams": [
            {key: item.get(key) for key in
             ("index", "codec_name", "sample_rate", "channels", "channel_layout",
              "time_base", "start_pts", "start_time", "duration_ts", "duration")}
            for item in metadata.get("streams", []) if item.get("codec_type") == "audio"
        ],
        "notes": [
            "Timestamp-step variation is a diagnostic, not a universal VFR classifier.",
            "best_effort_timestamp may be inferred by the decoder; consult timestamp_sources.",
            "All original stream/format metadata is preserved in metadata.json.",
            "No shot detection, OCR, transcription, or audio source separation was performed.",
            "Frame extraction uses coded orientation with no autorotate and no resampling.",
        ],
    }
    write_json(output / "metadata.json", metadata)
    write_json(output / "summary.json", summary)
    with (output / "frames.csv").open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    if indices:
        frame_dir = output / "source_frames"
        frame_dir.mkdir()
        # Integer indices are parsed above; no shell is used.
        expression = "+".join(f"eq(n\\,{index})" for index in indices)
        result = subprocess.run([
            ffmpeg, "-nostdin", "-hide_banner", "-loglevel", "error", "-n",
            "-noautorotate", "-i", str(source), "-map", f"0:{stream_index}",
            "-an", "-sn", "-dn", "-vf", "select=" + expression,
            "-fps_mode", "passthrough", "-frames:v", str(len(indices)),
            "-start_number", "0", str(frame_dir / "frame_%06d.png"),
        ], stdin=subprocess.DEVNULL, capture_output=True, text=True, check=False)
        if result.returncode:
            raise RuntimeError(result.stderr.strip() or "FFmpeg extraction failed.")
        extracted = []
        for number, index in enumerate(indices):
            frame_path = frame_dir / f"frame_{number:06d}.png"
            if not frame_path.is_file():
                raise RuntimeError(f"Expected extracted frame is missing: {frame_path.name}")
            extracted.append({
                "file": str(frame_path.relative_to(output)),
                "source_frame_index_0": index,
                "timestamp_seconds_exact": rows[index]["timestamp_seconds_exact"],
                "timestamp_source": rows[index]["timestamp_source"],
                "orientation": "coded raster; no autorotate",
            })
        write_json(output / "extracted_frames.json", extracted)

    print(json.dumps({
        "output": str(output),
        "frame_count": len(frames),
        "extracted_frames": len(indices),
        "timestamp_sources": timestamp_sources,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print(f"local_video_probe: {error}", file=sys.stderr)
        raise SystemExit(1)

