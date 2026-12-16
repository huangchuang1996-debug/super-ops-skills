#!/usr/bin/env python3
"""漂移审计：canon 参考与各镜抽帧拼成对照图，并生成评分表。本地 ffmpeg+Pillow，无网络。
视觉对照审计，不是生物识别，不生成人脸模板。"""
import argparse, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw

def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                          '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(out.stdout.strip())

def grab(path, at, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(at), '-i', path,
                    '-frames:v', '1', out], check=True)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--canon', required=True, help='canon 参考图')
    ap.add_argument('--shots', nargs='+', required=True, help='各镜视频或图片')
    ap.add_argument('--at', type=float, default=0.6, help='抽帧位置占时长比例，默认 0.6（避开首帧）')
    ap.add_argument('--out', required=True, help='对照图输出路径')
    ap.add_argument('--tile', type=int, default=320)
    a = ap.parse_args()
    if not os.path.exists(a.canon): sys.exit(f'canon 不存在：{a.canon}')
    tmp = tempfile.mkdtemp(prefix='drift-audit-')
    tiles = [('CANON', Image.open(a.canon).convert('RGB'))]
    for i, s in enumerate(a.shots, 1):
        if not os.path.exists(s): sys.exit(f'文件不存在：{s}')
        if s.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            tiles.append((f'SHOT {i}', Image.open(s).convert('RGB')))
        else:
            f = os.path.join(tmp, f'shot{i}.png'); grab(s, duration(s) * a.at, f)
            tiles.append((f'SHOT {i}', Image.open(f).convert('RGB')))
    t = a.tile; cols = min(len(tiles), 4); rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * t, rows * (t + 28)), (24, 24, 24))
    draw = ImageDraw.Draw(sheet)
    for idx, (label, img) in enumerate(tiles):
        img = img.copy(); img.thumbnail((t, t))
        x, y = (idx % cols) * t, (idx // cols) * (t + 28)
        sheet.paste(img, (x + (t - img.width) // 2, y + 28))
        draw.text((x + 8, y + 8), label, fill=(255, 255, 0))
    sheet.save(a.out)
    rubric = os.path.splitext(a.out)[0] + '-评分表.md'
    lines = ['# 漂移审计评分表', '', f'对照图：{a.out}', '',
             '| 镜 | 脸型0-2 | 五官0-2 | 发型0-2 | 服装0-2 | 体型0-2 | 总分/10 | 判定 |',
             '|---|---:|---:|---:|---:|---:|---:|---|']
    for i in range(1, len(a.shots) + 1):
        lines.append(f'| {i} |  |  |  |  |  |  | 待评 |')
    lines += ['', '规则：任一项 0 分或总分低于 6 重抽；6-7 可用但登记偏差；8 以上通过。评分标准见 templates/drift-rubric.md。']
    open(rubric, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print(f'对照图 {a.out}（{len(tiles)} 格），评分表 {rubric}')

if __name__ == '__main__':
    main()
