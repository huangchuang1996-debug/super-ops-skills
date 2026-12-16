#!/usr/bin/env python3
"""分段接缝质检：抽前段末帧与后段首帧，算 PSNR 与平均色差。本地 ffmpeg+Pillow，无网络。
数值只是筛子，身份与动作仍须抽帧肉眼核。"""
import argparse, os, subprocess, sys, tempfile
from PIL import Image

def probe(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'csv=p=0', path],
                         capture_output=True, text=True)
    return out.stdout.strip()

def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(out.stdout.strip())

def frame(path, at, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(at), '-i', path,
                    '-frames:v', '1', out], check=True)

def mean_rgb(img):
    px = list(img.resize((64, 64)).convert('RGB').getdata())
    return tuple(sum(c[i] for c in px) / len(px) for i in range(3))

def psnr(a, b):
    w, h = min(a.width, b.width), min(a.height, b.height)
    a, b = a.convert('RGB').resize((w, h)), b.convert('RGB').resize((w, h))
    pa, pb = list(a.getdata()), list(b.getdata())
    mse = sum((x[i] - y[i]) ** 2 for x, y in zip(pa, pb) for i in range(3)) / (len(pa) * 3)
    if mse == 0: return float('inf')
    import math; return 10 * math.log10(255 * 255 / mse)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('prev'); ap.add_argument('next')
    ap.add_argument('--mode', choices=['continuous', 'cut'], default='continuous',
                    help='continuous=同场景连续动作，cut=换场切镜')
    ap.add_argument('--keep-frames', default='', help='保留抽帧的目录')
    a = ap.parse_args()
    for f in (a.prev, a.next):
        if not os.path.exists(f): sys.exit(f'文件不存在：{f}')
    tmp = a.keep_frames or tempfile.mkdtemp(prefix='seam-qc-')
    os.makedirs(tmp, exist_ok=True)
    last, first = os.path.join(tmp, 'prev-last.png'), os.path.join(tmp, 'next-first.png')
    frame(a.prev, max(duration(a.prev) - 0.05, 0), last)
    frame(a.next, 0.0, first)
    ia, ib = Image.open(last), Image.open(first)
    p, ma, mb = psnr(ia, ib), mean_rgb(ia), mean_rgb(ib)
    color_diff = sum(abs(x - y) for x, y in zip(ma, mb)) / 3
    print(f'前段 {a.prev} [{probe(a.prev)}]')
    print(f'后段 {a.next} [{probe(a.next)}]')
    print(f'接缝 PSNR {p:.2f} dB，平均色差 {color_diff:.1f}（0-255），抽帧在 {tmp}')
    if a.mode == 'continuous':
        verdict = '通过' if p >= 20 and color_diff <= 12 else ('警告：接缝跳变明显，抽帧肉眼核人物位置与色调' if p >= 14 else '不通过：疑似换人/换场/重影，重抽或改切点')
    else:
        verdict = '通过（切镜）' if color_diff <= 25 else '警告：切镜色调跳变大，考虑统一调色'
    print('判定：', verdict)

if __name__ == '__main__':
    main()
