#!/usr/bin/env python3
"""Search the local awesome-muse-skills catalog index. No network access.

Usage: search_catalog.py <keyword...> [--limit N]
All keywords must match (case-insensitive) in name/description/category.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SKILLS_DIR = os.path.dirname(ROOT)


def load(fname, layer):
    with open(os.path.join(ROOT, fname), encoding="utf-8") as f:
        return [(layer, e) for e in json.load(f)]


def main(argv):
    limit = 20
    words = []
    i = 0
    while i < len(argv):
        if argv[i] == "--limit" and i + 1 < len(argv):
            limit = int(argv[i + 1])
            i += 2
        else:
            words.append(argv[i].lower())
            i += 1
    if not words:
        print(__doc__)
        return 2
    entries = load("skills.json", "original") + load("skills-imported.json", "imported")
    installed = set(os.listdir(SKILLS_DIR))
    hits = []
    for layer, e in entries:
        hay = " ".join(str(e.get(k, "")) for k in ("name", "description", "category")).lower()
        if all(w in hay for w in words):
            score = sum(3 if w in str(e.get("name", "")).lower() else 1 for w in words)
            hits.append((score, layer, e))
    hits.sort(key=lambda t: (-t[0], t[2].get("name", "")))
    print(f"{len(hits)} hits for {' '.join(words)!r} (index: 901 original + 2560 imported)")
    for _, layer, e in hits[:limit]:
        mark = " [already installed]" if e.get("name") in installed else ""
        lic = e.get("license") or "NO LICENSE FIELD"
        print(f"- {e.get('name')} ({layer}, {e.get('category')}, {lic}){mark}")
        print(f"  {str(e.get('description', ''))[:180]}")
        print(f"  {e.get('github_url', '')}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
