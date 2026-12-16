#!/usr/bin/env python3
import json
import re
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ROOT / "packages"
ROOT_PUBLIC_FILES = ["README.md", "LAUNCH.md", "CONTRIBUTING.md", "LICENSE"]
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".json"}
PROJECT_NAME = "小红书运营手册 · AI工作台"
HANDBOOK_URL = "https://xiaobot.net/p/xiaohongshuku"
AUTHOR_LINE = "作者：王梦珂 Mengke｜好事发生 App 开发者｜好事引力创始人｜畅销书《爆款》作者"

FORBIDDEN_PATTERNS = [
    r"YAO",
    r"182\s*个小红书",
    r"原始爆款",
    r"验证过的爆款公式",
    r"来源：",
    r"Tony Robbins",
    r"Gary V",
    r"奥普拉",
    r"杜蕾斯",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def parse_frontmatter(text: str) -> dict:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        fail("missing YAML frontmatter")
    data = {}
    current_key = None
    for raw_line in match.group(1).splitlines():
        line = raw_line.rstrip()
        if not line:
            continue
        if not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            current_key = key.strip()
            value = value.strip()
            data[current_key] = "" if value in {">", "|"} else value.strip('"')
        elif current_key:
            data[current_key] = (data[current_key] + " " + line.strip()).strip()
    return data


def skill_dirs():
    return sorted(
        path for path in ROOT.iterdir()
        if path.is_dir() and path.name.startswith("xiaohongshu-") and (path / "SKILL.md").exists()
    )


def public_text_files(skill_dirs):
    for file_name in ROOT_PUBLIC_FILES:
        path = ROOT / file_name
        if path.exists():
            yield path
    for skill_dir in skill_dirs:
        yield skill_dir / "SKILL.md"
        yield skill_dir / "agents" / "openai.yaml"
        eval_dir = skill_dir / "evals"
        if eval_dir.exists():
            for path in sorted(eval_dir.rglob("*")):
                if path.is_file() and path.suffix in TEXT_SUFFIXES:
                    yield path


def validate_no_unwanted_files() -> None:
    for path in ROOT.rglob(".DS_Store"):
        fail(f"unwanted macOS metadata file found: {path.relative_to(ROOT)}")


def validate_no_forbidden_references(paths) -> None:
    for path in paths:
        text = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN_PATTERNS:
            if re.search(pattern, text, re.I):
                fail(f"{path.relative_to(ROOT)}: forbidden external reference pattern found: {pattern}")


def validate_brand_imprint(skill_dirs) -> None:
    for file_name in ["README.md", "LAUNCH.md", "CONTRIBUTING.md"]:
        path = ROOT / file_name
        text = path.read_text(encoding="utf-8")
        for token in [PROJECT_NAME, HANDBOOK_URL, AUTHOR_LINE]:
            if token not in text:
                fail(f"{file_name}: missing brand imprint token: {token}")
    for skill_dir in skill_dirs:
        skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        for token in [PROJECT_NAME, HANDBOOK_URL, AUTHOR_LINE]:
            if token not in skill_text:
                fail(f"{skill_dir.name}: SKILL.md missing brand imprint token: {token}")
        agents_text = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        if PROJECT_NAME not in agents_text:
            fail(f"{skill_dir.name}: agents/openai.yaml missing project name")


def validate_evals(skill_dir: Path) -> None:
    eval_dir = skill_dir / "evals"
    if not eval_dir.exists():
        fail(f"{skill_dir.name}: missing evals directory")
    eval_files = sorted(eval_dir.glob("*.json"))
    if not eval_files:
        fail(f"{skill_dir.name}: missing eval json files")
    for eval_file in eval_files:
        try:
            cases = json.loads(eval_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            fail(f"{eval_file.relative_to(ROOT)}: invalid json: {exc}")
        if not isinstance(cases, list) or not cases:
            fail(f"{eval_file.relative_to(ROOT)}: expected a non-empty list")
        for index, case in enumerate(cases, start=1):
            if not isinstance(case, dict):
                fail(f"{eval_file.relative_to(ROOT)} case {index}: expected object")
            for key in ["id", "prompt", "must", "must_not"]:
                if key not in case:
                    fail(f"{eval_file.relative_to(ROOT)} case {index}: missing {key}")
            if not isinstance(case["id"], str) or not case["id"]:
                fail(f"{eval_file.relative_to(ROOT)} case {index}: id must be non-empty string")
            if not isinstance(case["prompt"], str) or not case["prompt"]:
                fail(f"{eval_file.relative_to(ROOT)} case {index}: prompt must be non-empty string")
            for key in ["must", "must_not"]:
                if not isinstance(case[key], list) or not all(isinstance(item, str) and item for item in case[key]):
                    fail(f"{eval_file.relative_to(ROOT)} case {index}: {key} must be a non-empty string list")


def validate_skill_dir(skill_dir: Path) -> None:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = parse_frontmatter(text)
    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    if name != skill_dir.name:
        fail(f"{skill_dir.name}: frontmatter name must match directory")
    if not re.fullmatch(r"[a-z0-9-]{1,64}", name):
        fail(f"{skill_dir.name}: invalid skill name")
    if not description:
        fail(f"{skill_dir.name}: missing description")
    if len(description) > 1024:
        fail(f"{skill_dir.name}: description too long")
    if "<" in description or ">" in description:
        fail(f"{skill_dir.name}: description cannot contain angle brackets")
    agents = skill_dir / "agents" / "openai.yaml"
    if not agents.exists():
        fail(f"{skill_dir.name}: missing agents/openai.yaml")
    agents_text = agents.read_text(encoding="utf-8")
    for token in ["display_name:", "short_description:", "default_prompt:", f"${name}"]:
        if token not in agents_text:
            fail(f"{skill_dir.name}: agents/openai.yaml missing {token}")
    validate_evals(skill_dir)


def validate_package(skill_dir: Path) -> None:
    package = PACKAGES / f"{skill_dir.name}.skill"
    if not package.exists():
        fail(f"{skill_dir.name}: missing package {package}")
    with zipfile.ZipFile(package) as archive:
        skill_name = f"{skill_dir.name}/SKILL.md"
        agents_name = f"{skill_dir.name}/agents/openai.yaml"
        names = set(archive.namelist())
        if skill_name not in names:
            fail(f"{skill_dir.name}: package missing SKILL.md")
        if agents_name not in names:
            fail(f"{skill_dir.name}: package missing agents/openai.yaml")
        packaged_skill = archive.read(skill_name).decode("utf-8")
        source_skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        if packaged_skill != source_skill:
            fail(f"{skill_dir.name}: package SKILL.md does not match source")
        packaged_agents = archive.read(agents_name).decode("utf-8")
        source_agents = (skill_dir / "agents" / "openai.yaml").read_text(encoding="utf-8")
        if packaged_agents != source_agents:
            fail(f"{skill_dir.name}: package openai.yaml does not match source")


def main() -> None:
    validate_no_unwanted_files()
    dirs = skill_dirs()
    expected = {
        "xiaohongshu-suite",
        "xiaohongshu-title",
        "xiaohongshu-profile",
        "xiaohongshu-magazine",
        "xiaohongshu-topic-planner",
        "xiaohongshu-comment-reply",
        "xiaohongshu-conversion-path",
    }
    found = {path.name for path in dirs}
    if expected != found:
        fail(f"expected skill dirs {sorted(expected)}, found {sorted(found)}")
    for skill_dir in dirs:
        validate_skill_dir(skill_dir)
        validate_package(skill_dir)
    validate_no_forbidden_references(public_text_files(dirs))
    validate_brand_imprint(dirs)
    print("OK: all xiaohongshu skills validated")


if __name__ == "__main__":
    main()
