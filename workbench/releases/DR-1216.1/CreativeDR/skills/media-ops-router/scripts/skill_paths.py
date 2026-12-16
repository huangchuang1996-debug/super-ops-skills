"""Read-only fallback index for Codex. Prefer the current session's listed entry."""
import argparse
import json
import re
from pathlib import Path
from common import home


def identity(path):
    if path.name != "SKILL.md" or not path.is_file():
        return None
    with path.open(encoding="utf-8-sig") as f:
        if f.readline().strip() != "---":
            return None
        for line in f:
            if line.strip() == "---":
                break
            match = re.fullmatch(r"""name:\s*['"]?([\w.-]+)['"]?\s*(?:#.*)?""", line.rstrip())
            if match:
                return match[1]
    return None


def locate(name, entry, active=None, base=None):
    """Never guess among marketplaces or multiple installed versions."""
    base = base or home()
    if not re.fullmatch(r"[\w.-]+", name) or name in {".", ".."}:
        raise ValueError("invalid skill name")
    target = Path(entry.get("target") or base/"skills"/name/"SKILL.md")
    if active:
        path = Path(active).expanduser()
        if identity(path) != name:
            raise ValueError("当前会话入口与技能名不符")
        return path
    if identity(target) == name:
        return target
    try:
        channel, package, version, kind, slug, file = target.relative_to(base/"plugins/cache").parts
    except ValueError:
        return None
    if kind != "skills" or file != "SKILL.md" or ".." in target.parts:
        return None
    candidates = [p for p in target.parents[3].glob("*/skills/"+slug+"/SKILL.md")
                  if identity(p) == name]
    if len(candidates) > 1:
        raise ValueError(f"{name} 同源多版本，需指定当前会话 --active-path")
    return candidates[0] if candidates else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", nargs="?")
    parser.add_argument("--active-path", help="本轮技能清单中的实际 SKILL.md")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    entries = json.loads((home()/"skill-catalog/registry.json").read_text())["entries"]
    if args.check:
        errors = []
        for e in entries:
            try:
                if locate(e["name"], e) != Path(e["target"]):
                    errors.append(e["name"])
            except ValueError as exc:
                errors.append(str(exc))
        print(json.dumps({"checked": len(entries), "stale_or_ambiguous": errors}, ensure_ascii=False))
        raise SystemExit(int(bool(errors)))
    if not args.name:
        parser.error("请给出技能名或 --check")
    matches = [e for e in entries if args.name in (e["name"], e.get("runtime_name"))]
    if len(matches) > 1:
        parser.error("同名入口待选，请给出宿主完整名称")
    entry = matches[0] if matches else {}
    try:
        result = locate(entry.get("name", args.name), entry, args.active_path)
    except ValueError as exc:
        parser.error(str(exc))
    if not result:
        parser.error("无可靠入口，请查当前会话技能清单")
    print(result)
