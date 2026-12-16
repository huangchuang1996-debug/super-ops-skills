#!/usr/bin/env python3
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ROOT / "packages"


def skill_dirs():
    return sorted(
        path for path in ROOT.iterdir()
        if path.is_dir() and path.name.startswith("xiaohongshu-") and (path / "SKILL.md").exists()
    )


def package_skill(skill_dir: Path) -> Path:
    name = skill_dir.name
    output = PACKAGES / f"{name}.skill"
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        archive.write(skill_dir / "SKILL.md", f"{name}/SKILL.md")
        agents = skill_dir / "agents" / "openai.yaml"
        if agents.exists():
            archive.write(agents, f"{name}/agents/openai.yaml")
    return output


def main() -> None:
    PACKAGES.mkdir(exist_ok=True)
    outputs = [package_skill(skill_dir) for skill_dir in skill_dirs()]
    for output in outputs:
        print(output)


if __name__ == "__main__":
    main()
