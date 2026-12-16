#!/usr/bin/env python3
"""长片场记台账：逐镜登记、人物状态机、拼片前冲突检查。本地运行，无网络。"""
import argparse, json, os, sys

def load(p):
    with open(p, encoding='utf-8') as f: return json.load(f)
def save(p, d):
    with open(p, 'w', encoding='utf-8') as f: json.dump(d, f, ensure_ascii=False, indent=2)

def cmd_init(a):
    os.makedirs(a.project, exist_ok=True)
    bible = os.path.join(a.project, 'production-bible.md')
    if not os.path.exists(bible):
        tpl = os.path.join(os.path.dirname(__file__), '..', 'templates', 'production-bible.md')
        text = open(tpl, encoding='utf-8').read().replace('{{TITLE}}', a.title)
        open(bible, 'w', encoding='utf-8').write(text)
    save(os.path.join(a.project, 'shot-ledger.json'),
         {'title': a.title, 'target_duration_s': a.target, 'canon': {}, 'shots': []})
    save(os.path.join(a.project, 'character-state.json'), {'characters': {}})
    print(f'台账已建：{a.project}（production-bible.md / shot-ledger.json / character-state.json）')

def cmd_add_shot(a):
    p = os.path.join(a.project, 'shot-ledger.json'); d = load(p)
    if any(s['shot'] == a.shot for s in d['shots']):
        sys.exit(f'镜号 {a.shot} 已登记，拒绝重复')
    d['shots'].append({'shot': a.shot, 'duration_s': a.duration, 'characters': a.characters,
                       'wardrobe': a.wardrobe, 'props': a.props, 'scene': a.scene,
                       'camera': a.camera, 'prompt_version': a.prompt_version, 'file': a.file,
                       'status': a.status})
    d['shots'].sort(key=lambda s: s['shot']); save(p, d)
    print(f'已登记镜 {a.shot}，共 {len(d["shots"])} 镜，合计 {sum(s["duration_s"] for s in d["shots"]):.1f}s')

def cmd_set_state(a):
    p = os.path.join(a.project, 'character-state.json'); d = load(p)
    c = d['characters'].setdefault(a.character, {'history': []})
    c[a.field] = a.value
    c['history'].append({'shot': a.shot, 'field': a.field, 'value': a.value, 'reason': a.reason})
    save(p, d); print(f'{a.character} {a.field} -> {a.value}（镜{a.shot}，原因：{a.reason}）')

def cmd_canon(a):
    p = os.path.join(a.project, 'shot-ledger.json'); d = load(p)
    d['canon'][a.character] = a.path; save(p, d)
    print(f'canon 已登记：{a.character} -> {a.path}')

def cmd_check(a):
    d = load(os.path.join(a.project, 'shot-ledger.json'))
    st = load(os.path.join(a.project, 'character-state.json'))
    problems, shots = [], d['shots']
    nums = [s['shot'] for s in shots]
    if nums != list(range(1, len(nums) + 1)):
        problems.append(f'镜号不连续：{nums}')
    total = sum(s['duration_s'] for s in shots)
    if d.get('target_duration_s') and abs(total - d['target_duration_s']) > 0.5:
        problems.append(f'时长合计 {total:.1f}s 与目标 {d["target_duration_s"]}s 不符')
    explained = {(h['shot'], c) for c, v in st['characters'].items() for h in v.get('history', [])}
    for prev, cur in zip(shots, shots[1:]):
        for field in ('wardrobe', 'props'):
            if prev[field] != cur[field] and prev['scene'] == cur['scene']:
                if not any(shot == cur['shot'] for shot, _ in explained):
                    problems.append(f'镜{prev["shot"]}->{cur["shot"]} 同场景 {field} 跳变无状态变更记录：{prev[field]} -> {cur[field]}')
        if prev['characters'] != cur['characters'] and prev['scene'] == cur['scene']:
            problems.append(f'镜{prev["shot"]}->{cur["shot"]} 同场景人物构成变化：{prev["characters"]} -> {cur["characters"]}（查左右互换/多出人）')
    for s in shots:
        if s['status'] != 'approved':
            problems.append(f'镜{s["shot"]} 状态 {s["status"]}，未批准不许拼片')
        if s['file'] and not os.path.exists(s['file']):
            problems.append(f'镜{s["shot"]} 文件不存在：{s["file"]}')
    for name in {c for s in shots for c in s['characters'].split(',') if c}:
        if name not in d['canon']:
            problems.append(f'人物 {name} 无 canon 参考登记')
    if problems:
        print('冲突检查未通过：'); [print(' -', x) for x in problems]; sys.exit(1)
    print(f'冲突检查通过：{len(shots)} 镜，合计 {total:.1f}s')

def main():
    ap = argparse.ArgumentParser(description=__doc__); sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('init'); p.add_argument('project'); p.add_argument('--title', required=True)
    p.add_argument('--target', type=float, default=0); p.set_defaults(fn=cmd_init)
    p = sub.add_parser('add-shot'); p.add_argument('project'); p.add_argument('--shot', type=int, required=True)
    p.add_argument('--duration', type=float, required=True); p.add_argument('--characters', default='')
    p.add_argument('--wardrobe', default=''); p.add_argument('--props', default='')
    p.add_argument('--scene', default=''); p.add_argument('--camera', default='')
    p.add_argument('--prompt-version', default='v1'); p.add_argument('--file', default='')
    p.add_argument('--status', default='candidate'); p.set_defaults(fn=cmd_add_shot)
    p = sub.add_parser('set-state'); p.add_argument('project'); p.add_argument('--character', required=True)
    p.add_argument('--field', required=True); p.add_argument('--value', required=True)
    p.add_argument('--shot', type=int, required=True); p.add_argument('--reason', required=True)
    p.set_defaults(fn=cmd_set_state)
    p = sub.add_parser('canon'); p.add_argument('project'); p.add_argument('--character', required=True)
    p.add_argument('--path', required=True); p.set_defaults(fn=cmd_canon)
    p = sub.add_parser('check'); p.add_argument('project'); p.set_defaults(fn=cmd_check)
    a = ap.parse_args(); a.fn(a)

if __name__ == '__main__':
    main()
