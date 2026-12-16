#!/usr/bin/env python3
"""Local task ledger. Image generation is performed by the host agent, not this CLI."""
import argparse
import hashlib
import html
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

CHECKS = ('identity', 'copy', 'claims', 'scene', 'readability', 'integration')


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, data):
    path = Path(path)
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent,
                                     delete=False) as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
        temporary = Path(stream.name)
    temporary.replace(path)


def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def dimensions(value):
    match = re.fullmatch(r'\s*(\d{1,6})\s*([:：xX×])\s*(\d{1,6})\s*', str(value))
    if not match:
        raise ValueError('尺寸须为3:4或1200x628')
    w, sep, h = match.groups()
    w, h = int(w), int(h)
    if not w or not h:
        raise ValueError('宽高必须大于0')
    if sep in ':：':
        scale = 1080 / min(w, h)
        w, h = round(w * scale), round(h * scale)
    if min(w, h) < 240 or max(w, h) > 6000 or w * h > 24_000_000:
        raise ValueError('支持短边≥240、长边≤6000、面积≤2400万像素')
    return [w, h]


def plan(brief, out):
    brief, out = Path(brief).resolve(), Path(out).resolve()
    data = read(brief)
    tasks, errors, seen = [], [], set()
    items = data.get('items')
    if not isinstance(items, list) or not items:
        raise ValueError('items必须是非空数组')
    # IDs determine output paths. Check all IDs before writing anything.
    for item in items:
        key = item.get('id', '')
        if not isinstance(key, str) or not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}', key):
            raise ValueError('商品id仅支持1–64个字母、数字、下划线和连字符')
        if key in seen:
            raise ValueError('重复商品id: ' + key)
        seen.add(key)
    for item in items:
        key = item['id']
        try:
            if not isinstance(item.get('name'), str) or not item['name'].strip():
                raise ValueError('缺少商品名称')
            sources = item.get('sources')
            if not isinstance(sources, list) or not sources:
                raise ValueError('sources须含至少一张商品参考图')
            refs = []
            for source in sources:
                path = (brief.parent / source).resolve()
                if not path.is_file():
                    raise ValueError('参考图不存在: ' + str(source))
                refs.append({'path': str(path), 'sha256': digest(path)})
            points = item.get('points')
            if not isinstance(points, list) or len(points) != 3:
                raise ValueError('默认须提供三条带依据的卖点')
            for point in points:
                if (not isinstance(point, dict) or not isinstance(point.get('text'), str)
                        or not point['text'].strip() or point.get('basis') not in
                        ('user', 'visible', 'creative') or not point.get('evidence')):
                    raise ValueError('卖点须有text、basis、evidence')
            sizes = item.get('sizes', data.get('sizes', ['3:4']))
            if not isinstance(sizes, list) or not sizes:
                raise ValueError('sizes须是非空数组')
            variants = item.get('variants')
            if not isinstance(variants, list) or not variants:
                raise ValueError('variants须含至少一个prompt')
            unique_sizes = set()
            for size in sizes:
                try:
                    wh = dimensions(size)
                    if tuple(wh) in unique_sizes:
                        continue
                    unique_sizes.add(tuple(wh))
                    for index, variant in enumerate(variants, 1):
                        prompt = variant.get('prompt')
                        if not isinstance(prompt, str) or not prompt.strip():
                            raise ValueError('缺少整图制作prompt')
                        task_id = f'{key}-v{index}-{wh[0]}x{wh[1]}'
                        tasks.append({'id': task_id, 'product': key, 'name': item['name'],
                                      'points': points, 'references': refs, 'size': wh,
                                      'prompt': prompt + f'\n交付目标：{wh[0]}×{wh[1]}像素；按画幅重排。',
                                      'status': 'pending', 'attempts': [], 'output': None})
                except (ValueError, AttributeError) as error:
                    errors.append({'product': key, 'size': str(size), 'reason': str(error)})
        except (ValueError, TypeError, KeyError, AttributeError) as error:
            errors.append({'product': key, 'reason': str(error)})
    # Never overwrite an existing run; it may contain successful paid work.
    out.mkdir(parents=True, exist_ok=False)
    (out / 'images').mkdir()
    manifest = {'schema': 1, 'tasks': tasks, 'input_errors': errors}
    write(out / 'manifest.json', manifest)
    return manifest


def contained(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('输出路径越界')
    return path


def record(run, task_id, image, qa_path):
    from PIL import Image
    root = Path(run).resolve()
    data = read(root / 'manifest.json')
    task = next((t for t in data['tasks'] if t['id'] == task_id), None)
    if task is None:
        raise ValueError('任务不存在')
    if len(task['attempts']) >= 3:
        raise ValueError('已达初稿加两次修复上限；新需求请另建版本批次')
    qa = read(qa_path)
    if not isinstance(qa, dict):
        raise ValueError('QA必须是对象')
    source = Path(image).resolve()
    with Image.open(source) as im:
        im.load()
        size = list(im.size)
        image_format = im.format
    if image_format not in ('PNG', 'JPEG', 'WEBP'):
        raise ValueError('仅支持PNG/JPEG/WebP')
    ext = {'PNG': '.png', 'JPEG': '.jpg', 'WEBP': '.webp'}[image_format]
    filename = f"images/{task_id}-r{len(task['attempts']) + 1}{ext}"
    target = contained(root, filename)
    shutil.copyfile(source, target)
    checks = {key: qa.get(key) for key in CHECKS}
    refs_unchanged = all(Path(ref['path']).is_file() and digest(ref['path']) == ref['sha256']
                         for ref in task['references'])
    passed = size == task['size'] and all(v is True for v in checks.values()) and refs_unchanged
    receipt = {'output': filename, 'sha256': digest(target), 'size': size,
               'qa': checks, 'references_unchanged': refs_unchanged,
               'note': qa.get('note', ''), 'passed': passed}
    task['attempts'].append(receipt)
    task['output'] = filename
    task['status'] = 'passed' if passed else 'needs_review'
    write(root / 'manifest.json', data)
    return receipt


def receipt_valid(root, task, receipt):
    from PIL import Image
    try:
        path = contained(root, receipt['output'])
        with Image.open(path) as im:
            im.load()
            size = list(im.size)
        refs_ok = all(Path(ref['path']).is_file() and digest(ref['path']) == ref['sha256']
                      for ref in task['references'])
        return (receipt.get('passed') is True and
                all(receipt.get('qa', {}).get(key) is True for key in CHECKS) and
                digest(path) == receipt['sha256'] and size == task['size'] and refs_ok)
    except (OSError, ValueError, KeyError):
        return False


def select_attempt(run, task_id, attempt):
    root = Path(run).resolve()
    data = read(root / 'manifest.json')
    task = next((t for t in data['tasks'] if t['id'] == task_id), None)
    if task is None or attempt < 1 or attempt > len(task['attempts']):
        raise ValueError('任务或修订序号不存在；序号从1开始')
    receipt = task['attempts'][attempt - 1]
    if not receipt_valid(root, task, receipt):
        raise ValueError('该稿未通过或文件/参考已变化，不能选为已通过最终稿')
    task.setdefault('selection_history', []).append(
        {'from': task.get('output'), 'to': receipt['output'], 'attempt': attempt})
    task['output'] = receipt['output']
    task['status'] = 'passed'
    write(root / 'manifest.json', data)
    return {'task': task_id, 'attempt': attempt, 'output': task['output'], 'status': 'passed'}


def report(run):
    root = Path(run).resolve()
    data = read(root / 'manifest.json')
    counts = {'passed': 0, 'pending': 0, 'needs_review': 0}
    cards = []
    for task in data['tasks']:
        state = 'pending'
        output = task.get('output')
        if output and task['attempts']:
            state = 'needs_review'
            receipt = next((r for r in reversed(task['attempts']) if r['output'] == output), None)
            if receipt and receipt_valid(root, task, receipt):
                state = 'passed'
        task['status'] = state
        counts[state] += 1
        e = html.escape
        media = ''
        if output:
            contained(root, output)
            media = f'<a href="{e(output, quote=True)}"><img src="{e(output, quote=True)}" alt="{e(task["name"], quote=True)}"></a>'
        points = ' · '.join(p['text'] for p in task['points'])
        cards.append(f'<article><h2>{e(task["name"])}</h2><p>{e(task["id"])} · {state}</p>{media}<p>{e(points)}</p></article>')
    summary = {**counts, 'input_errors': len(data['input_errors'])}
    write(root / 'manifest.json', data)
    write(root / 'summary.json', summary)
    errors = ''.join(f'<li>{html.escape(json.dumps(error, ensure_ascii=False))}</li>' for error in data['input_errors'])
    page = ('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>海报交付预览</title>'
            '<style>body{font:16px system-ui;max-width:1200px;margin:40px auto;padding:0 24px;background:#f5f3ef;color:#242424}'
            'main{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:28px}'
            'img{width:100%;height:auto}article{min-width:0}p,li{overflow-wrap:anywhere}</style>'
            '<h1>海报交付预览</h1><p>passed=已通过；pending=待生成；needs_review=待检查或未通过。视觉QA由执行代理记录。</p>'
            f'<p>{html.escape(json.dumps(summary, ensure_ascii=False))}</p>'
            '<p><a href="manifest.json">制作清单</a></p><ul>' + errors + '</ul><main>' + ''.join(cards) + '</main></html>')
    (root / 'preview.html').write_text(page, encoding='utf-8')
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    p = commands.add_parser('plan')
    p.add_argument('brief')
    p.add_argument('--out', required=True)
    p = commands.add_parser('record')
    p.add_argument('run')
    p.add_argument('--task', required=True)
    p.add_argument('--image', required=True)
    p.add_argument('--qa', required=True)
    p = commands.add_parser('select', help='选择已有且仍通过验收的修订，不新增生图或验收次数')
    p.add_argument('run')
    p.add_argument('--task', required=True)
    p.add_argument('--attempt', required=True, type=int)
    p = commands.add_parser('report')
    p.add_argument('run')
    args = parser.parse_args()
    try:
        if args.command == 'plan':
            result = plan(args.brief, args.out)
            print(json.dumps({'tasks': len(result['tasks']), 'input_errors': result['input_errors']}, ensure_ascii=False))
            return int(bool(result['input_errors']))
        if args.command == 'record':
            result = record(args.run, args.task, args.image, args.qa)
            print(json.dumps(result, ensure_ascii=False))
            return int(not result['passed'])
        if args.command == 'select':
            result = select_attempt(args.run, args.task, args.attempt)
            print(json.dumps(result, ensure_ascii=False))
            return 0
        result = report(args.run)
        print(json.dumps(result, ensure_ascii=False))
        return int(bool(result['pending'] or result['needs_review'] or result['input_errors']))
    except (OSError, ValueError, KeyError, TypeError, ImportError) as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
