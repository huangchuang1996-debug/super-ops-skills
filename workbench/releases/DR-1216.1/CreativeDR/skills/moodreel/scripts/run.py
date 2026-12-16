"""Run the reviewed Moodreel video comparators on two local files."""

import argparse
import json
import math
from pathlib import Path
import sys


PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "vendor"))

from moodreel import video
from moodreel.check import compare, diff


def local_video(value):
    try:
        path = Path(value).resolve(strict=True)
        suffix = path.suffix.lower()
        if not path.is_file() or suffix not in {".mp4", ".mov", ".m4v", ".mkv", ".webm"}:
            raise ValueError("Supply a local MP4, MOV, M4V, MKV or WebM file.")
        with path.open("rb") as source:
            header = source.read(12)
        if suffix in {".mkv", ".webm"}:
            looks_like_video = header.startswith(b"\x1a\x45\xdf\xa3")
        else:
            looks_like_video = header[4:8] in {b"ftyp", b"moov", b"mdat", b"wide", b"free", b"skip"}
        if not looks_like_video:
            raise ValueError("File header does not match its local video container.")
        return str(path)
    except (OSError, ValueError) as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def fixed_windows(path, duration):
    if path is None:
        return None
    data = json.loads(Path(path).read_text())
    if not isinstance(data, list) or not data or any(
        not isinstance(row, list) or len(row) != 3
        or not isinstance(row[0], (float, int))
        or not isinstance(row[1], (float, int))
        or not (0 <= row[0] < row[1] <= duration + 0.001)
        or not isinstance(row[2], str)
        or not row[2].strip()
        for row in data
    ):
        raise ValueError("Shot windows must be nonempty [start, end, label] entries within the reference duration.")
    return data


def board_size(path):
    meta = video.probe(path)
    width, height = meta["w"], meta["h"]
    factor = 480 / max(width, height)
    return max(2, round(width * factor)), max(2, round(height * factor))


def write_json(path, result):
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")


def diff_text(result, shots):
    summary = diff.report(result, shots)
    cuts = result["cuts"]
    if not cuts["reference"] and not cuts["remake"]:
        summary = summary.replace(
            "- nothing: every cut on its frame, the same length, the sound in sync, no gaps",
            "- no hard cuts detected in either input; no cut alignment can be verified",
        )
    elif result["audio"]["offset_ms"] is None:
        summary = summary.replace("the same length, the sound in sync, no gaps", "the same length and no gaps")
    if result["audio"]["offset_ms"] is None:
        summary = summary.replace(
            "Sound: no soundtrack in one of them.",
            "Sound: offset unavailable from these inputs; audio sync has not been verified.",
        )
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    for mode in ("compare", "diff"):
        sub = modes.add_parser(mode)
        sub.add_argument("reference", type=local_video)
        sub.add_argument("revision", type=local_video)
        sub.add_argument("--out", type=Path, required=True)
        sub.add_argument("--shots")
        if mode == "compare":
            sub.add_argument("--offset", type=float, default=0)
            sub.add_argument("--every", type=float)
    args = parser.parse_args()
    try:
        duration = compare.duration(args.reference)
        shots = fixed_windows(args.shots, duration)
        if args.mode == "compare":
            if args.every is not None and (not math.isfinite(args.every) or args.every < 0.2 or shots):
                raise ValueError("Use one explicit window method; --every must be at least 0.2 seconds.")
            if not math.isfinite(args.offset):
                raise ValueError("Offset must be finite.")
        args.out.mkdir(parents=True, exist_ok=False)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    sheet_size = board_size(args.reference)
    if args.mode == "compare":
        result = compare.compare(args.reference, args.revision, shots, args.every, args.offset, workers=1)
        summary = compare.report(result)
        write_json(args.out / "compare.json", result)
        (args.out / "COMPARE.txt").write_text(summary + "\n")
        compare.sheet(result, args.out / "pairs.jpg", offset=args.offset, cols=1, size=sheet_size)
        print(summary)
    else:
        result = diff.run(args.reference, args.revision, shots, out=None)
        summary = diff_text(result, shots)
        write_json(args.out / "diff.json", result)
        (args.out / "DIFF.md").write_text(summary + "\n")
        diff.sheet(result, args.out / "worst.jpg", size=sheet_size)
        print(summary)


if __name__ == "__main__":
    main()
