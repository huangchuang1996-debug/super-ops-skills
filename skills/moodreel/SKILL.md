---
name: moodreel
description: "Moodboard in, reel out: distill a visual and motion style from reference films, then render new code-drawn films in that style; measure a remake against its reference shot by shot (cut offsets, timing, motion). Use when the user says 'make it like THIS video' and wants the timing/camera grammar measured, not eyeballed. Local pointer file — the real skill is skills/moodreel/SKILL.md in this folder."
---

> **无 API 边界（治理标注 2026-12-11）**：本技能含可选的 `TYPESAFE_API_KEY` API 路径，**API 路径默认禁用**——不填 key、不调用；只用无 API 的本地/公开路径。确需启用须经用户当次明确批准。

# Moodreel (local pointer)

The full skill is `skills/moodreel/SKILL.md` — read and follow it.

## What this folder is

The whole upstream repo (`gnipbao/moodreel`, MIT, v0.1.0 pre-alpha), kept intact
because the skill drives the repo's own CLI (`moodreel render / intake / measure /
compare / diff`) and ships style packs under `packs/` and examples under `examples/`.

## Setup (once, local toolchain only — no API key)

Python 3.11+, `uv`, Node.js 22.18+ with npm, FFmpeg (`ffmpeg` + `ffprobe` on PATH).
Then, from this folder:

```sh
uv sync --locked
npm ci
```

First install downloads dependencies and Puppeteer's Chrome. The Quickstart example
(`examples/first-light`, 12 s risograph sunrise) runs fully offline.

## Optional, NOT required

- Jev analysis (`--jev`, `TYPESAFE_API_KEY`) and `--vision` frame upload: opt-in only,
  they send measurements/frames to a third party. Never use them with the user's
  own footage or faces unless the user explicitly approves.
- The skill's core loop (intake → measure → distill → draw → compare → revise)
  needs no key and uploads nothing.

## Workflow in one line

`moodreel intake` a reference → `moodreel measure` it → distill timing/camera rules
into a style pack → draw the remake in code → `moodreel compare` ranks the worst
mismatches → revise, re-measure.
