#!/usr/bin/env python3
"""CapCut 已有工程无声段手术（capcut-silence-cut 配套脚本）。

原创编写：只用 Python 3 标准库 + 本机 ffmpeg/ffprobe，不联网、不读凭据、
不上传任何内容。只改写 CapCut 草稿 draft_info.json，不动原素材。

用法：
  python3 capcut_silence_cut.py --project-dir <工程文件夹>
      --source <主源视频> [--silence-duration 0.8] [--silence-threshold -35]
      [--padding 0.15] [--dry-run] [--backup-dir <备份目录>]
      [--report-claps] [--report-dir <报告目录>]

时间单位：CapCut 草稿 draft_info.json 的 timerange 以微秒计；本脚本内部
一律用秒换算，写回时再转回微秒。

安全顺序：先 dry-run 给用户看 → 用户确认 → 整文件夹备份 → 原子覆写。
CapCut 进程在跑时拒绝执行（须先完全退出）。
"""

import argparse
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
from datetime import datetime

US = 1_000_000  # 微秒/秒


def run(cmd):
    """跑外部命令，返回 (returncode, stdout, stderr)；命令不存在时抛错。"""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=3600)
    except FileNotFoundError as e:
        raise SystemExit(f"缺少外部命令：{e.filename}，请先安装 ffmpeg/ffprobe")
    return p.returncode, p.stdout, p.stderr


def check_capcut_running():
    rc, out, _ = run(["pgrep", "-lf", "CapCut.app/Contents/MacOS/CapCut"])
    lines = [l for l in out.splitlines() if "Helper" not in l and l.strip()]
    return bool(lines)


def detect_silence(source, duration, threshold):
    """ffmpeg silencedetect，返回 [(start_s, end_s), ...]（秒）。"""
    rc, _, err = run([
        "ffmpeg", "-hide_banner", "-i", source,
        "-af", f"silencedetect=noise={threshold}dB:d={duration}",
        "-f", "null", "-",
    ])
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    # 末尾未闭合的 silence（音频以静音结束）以源总长收尾
    if len(starts) > len(ends):
        rc2, out2, _ = run([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "csv=p=0", source,
        ])
        try:
            total = float(out2.strip())
        except ValueError:
            total = starts[-1] + duration
        ends.append(total)
    return list(zip(starts, ends))


def detect_claps(source):
    """尽力而为：逐帧 RMS 响度找突升峰值点，返回 [(time_s, rms_db), ...]。

    解析失败或无候选时返回空列表，不阻断主流程；候选只作人工复核标记。
    """
    rc, _, err = run([
        "ffmpeg", "-hide_banner", "-i", source,
        "-af", "astats=metadata=1:reset=1,"
               "ametadata=mode=print:key=lavfi.astats.Overall.RMS_level",
        "-f", "null", "-",
    ])
    # ametadata 逐帧输出形如：
    #   frame:123  pts:126976  pts_time:2.879
    #   lavfi.astats.Overall.RMS_level=-21.05
    frames = []
    cur_t = None
    for line in err.splitlines():
        m_t = re.search(r"pts_time:([\d.]+)", line)
        if m_t:
            cur_t = float(m_t.group(1))
        m_r = re.search(r"lavfi\.astats\.Overall\.RMS_level=(-?[\d.]+)", line)
        if m_r and cur_t is not None:
            frames.append((cur_t, float(m_r.group(1))))
    # 峰值：RMS > -12 dB，且比 0.15–0.5 秒外的基线中位值高 6 dB 以上
    # （与自身同簇的帧不参与比较，避免把同一声拍手互相抵消）
    import statistics
    cands = []
    for i, (t, v) in enumerate(frames):
        if v < -12:
            continue
        base = [x for tt, x in frames if 0.15 <= abs(tt - t) <= 0.5]
        if base and v - statistics.median(base) < 6:
            continue
        if cands and t - cands[-1][0] < 0.5:
            if v > cands[-1][1]:
                cands[-1] = (t, v)
            continue
        cands.append((t, v))
    return cands


def cut_intervals(silences, padding):
    """无声段收 padding 后得到切除区间；太短的无声段跳过。"""
    cuts = []
    for s, e in silences:
        cs, ce = s + padding, e - padding
        if ce - cs >= 0.05:
            cuts.append((cs, ce))
    return cuts


def removed_before(cuts, t):
    """t 时刻之前累计被切掉的时长（秒）。"""
    total = 0.0
    for s, e in cuts:
        if e <= t:
            total += e - s
        elif s < t:
            total += t - s
    return total


def split_segments(segments, cuts, old_total):
    """把 tracks[0] 的分段按切除区间切分；返回 (新分段, 新总长秒)。"""
    new_segments = []
    for seg in segments:
        tr = seg.get("target_timerange") or {}
        sr = seg.get("source_timerange") or {}
        if "start" not in tr or "duration" not in tr:
            print(f"  跳过无时间轴分段：{seg.get('id', '?')}", file=sys.stderr)
            new_segments.append(copy.deepcopy(seg))
            continue
        t0 = tr["start"] / US
        t1 = t0 + tr["duration"] / US
        s0 = sr.get("start", 0) / US
        # 保留区间 = [t0, t1] 减去切除区间
        keep = [(t0, t1)]
        for cs, ce in cuts:
            nxt = []
            for a, b in keep:
                if ce <= a or cs >= b:
                    nxt.append((a, b))
                else:
                    if cs > a:
                        nxt.append((a, cs))
                    if ce < b:
                        nxt.append((ce, b))
            keep = nxt
        for a, b in keep:
            piece = copy.deepcopy(seg)
            if "id" in piece:
                piece["id"] = str(uuid.uuid4())
            piece["target_timerange"] = {
                "start": int(round(a * US)),
                "duration": int(round((b - a) * US)),
            }
            if sr:
                piece["source_timerange"] = {
                    "start": int(round((s0 + (a - t0)) * US)),
                    "duration": int(round((b - a) * US)),
                }
            new_segments.append(piece)
    # 按新时间轴连续重排 start
    cursor = 0.0
    for seg in new_segments:
        dur = seg["target_timerange"]["duration"] / US
        seg["target_timerange"]["start"] = int(round(cursor * US))
        cursor += dur
    return new_segments, cursor


def shift_track_segments(segments, cuts):
    """tracks[1+]：各分段 start 按其起点之前被切掉的量前移。"""
    for seg in segments:
        tr = seg.get("target_timerange") or {}
        if "start" not in tr:
            continue
        start_s = tr["start"] / US
        shift = removed_before(cuts, start_s)
        tr["start"] = int(round(max(0.0, start_s - shift) * US))


def main():
    ap = argparse.ArgumentParser(description="CapCut 草稿无声段手术（本地执行）")
    ap.add_argument("--project-dir", required=True, help="CapCut 工程文件夹")
    ap.add_argument("--source", required=True, help="主源视频路径（无声检测对象）")
    ap.add_argument("--silence-duration", type=float, default=0.8)
    ap.add_argument("--silence-threshold", type=float, default=-35)
    ap.add_argument("--padding", type=float, default=0.15)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--backup-dir", default=None)
    ap.add_argument("--report-claps", action="store_true")
    ap.add_argument("--report-dir", default=None)
    args = ap.parse_args()

    draft_path = os.path.join(args.project_dir, "draft_info.json")
    if not os.path.isdir(args.project_dir) or not os.path.isfile(draft_path):
        raise SystemExit(f"工程文件夹或 draft_info.json 不存在：{args.project_dir}")
    if not os.path.isfile(args.source):
        raise SystemExit(f"主源视频不存在：{args.source}")
    if sys.platform == "darwin" and check_capcut_running():
        raise SystemExit("CapCut 仍在运行：请保存后彻底退出（Cmd+Q）再执行")

    with open(draft_path, "r", encoding="utf-8") as f:
        draft = json.load(f)
    tracks = draft.get("tracks") or []
    if not tracks or not isinstance(tracks[0], dict) or "segments" not in tracks[0]:
        raise SystemExit("draft_info.json 结构不符合预期：tracks[0].segments 不存在，请先备份并人工核对")

    silences = detect_silence(args.source, args.silence_duration, args.silence_threshold)
    cuts = cut_intervals(silences, args.padding)
    old_total = 0.0
    for seg in tracks[0]["segments"]:
        tr = seg.get("target_timerange") or {}
        if "start" in tr and "duration" in tr:
            old_total = max(old_total, (tr["start"] + tr["duration"]) / US)

    new_segments, new_total = split_segments(tracks[0]["segments"], cuts, old_total)
    removed = old_total - new_total

    print(f"原分段：{len(tracks[0]['segments'])} → 新分段：{len(new_segments)}")
    print(f"原长：{old_total:.2f}s → 新长：{new_total:.2f}s")
    print(f"切除：{removed:.2f}s（无声段 {len(silences)} 处，切除区间 {len(cuts)} 个）")
    if args.report_claps:
        claps = detect_claps(args.source)
        print(f"拍手候选：{len(claps)} 个（只标记，不自动切）")
        for t, v in claps:
            print(f"  - {t:08.3f}s / RMS {v:.1f} dB / 待人工确认")
        if args.report_dir:
            os.makedirs(args.report_dir, exist_ok=True)
            with open(os.path.join(args.report_dir, "clap_candidates.txt"),
                      "w", encoding="utf-8") as f:
                for t, v in claps:
                    f.write(f"{t:.3f}\t{v:.1f}\n")

    if args.dry_run:
        print("dry-run：未改写任何文件。确认无误后去掉 --dry-run 再执行。")
        return 0

    # 备份整个工程文件夹
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = args.backup_dir or f"{args.project_dir.rstrip(os.sep)}_backup_{ts}"
    if os.path.exists(backup):
        raise SystemExit(f"备份目录已存在，拒绝覆盖：{backup}")
    shutil.copytree(args.project_dir, backup)
    print(f"已备份整个工程文件夹 → {backup}")

    draft["tracks"][0]["segments"] = new_segments
    for tr in tracks[1:]:
        if isinstance(tr, dict) and "segments" in tr:
            shift_track_segments(tr["segments"], cuts)

    fd, tmp = tempfile.mkstemp(dir=args.project_dir, suffix=".json.tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(draft, f, ensure_ascii=False)
        os.replace(tmp, draft_path)
    except Exception:
        os.unlink(tmp)
        raise
    print("已原子覆写 draft_info.json。请打开 CapCut 核对时间线；有问题用备份恢复。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
