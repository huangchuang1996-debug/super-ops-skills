---
name: mastery-runbook
description: "Use when building an interactive GitBook study runbook."
version: 1.0.0
author: Devdeep Shetranjiwala (devdeepjs)
license: MIT
platforms: [macos, linux, windows]
metadata:
  hermes:
    tags: [study, gitbook, runbook, quiz, exam-prep, dsa, system-design, learning]
    category: productivity
---

# Mastery Runbook — Interactive GitBook & Blind Drill Engine

Turn any dense technical topic, course exam, DSA pattern map, system design curriculum, bookmark dump, or codebase into a local, zero-dependency **GitBook-style Mastery Runbook** with concise high-signal chapters, a Last-Minute Trap Cheat Sheet, a Blind Quiz Simulator, a Wrong/Flagged Retest Queue, and a Balanced Mixed Mock Sim.

Inspired by the high-yield exam runbook workflow: **concise mental-model chapters first, blind active-recall drills immediately after, zero passive rereading.**

## When to Use
- Preparing for a university/certification exam from slides, PDFs, or question pools.
- Compressing a sprawling skill (DSA patterns, System Design E2E, distributed systems papers, CUDA/GPU internals) into a weekend mastery runbook.
- Synthesizing saved bookmarks, docs, and notes into one structured study portal with self-tests.

## Directory Layout of Every Runbook
Create a dedicated folder (e.g., `./my-topic-runbook/`) with:

```text
my-topic-runbook/
├── manifest.json          # Metadata, chapter order, schedule slots, resources
├── chapters/
│   ├── 00-roadmap-bridge.md
│   ├── 01-topic-one.md
│   ├── ...
│   └── NN-trap-sheet.md   # Mandatory final chapter: high-yield traps & checklist
├── questions.json         # Modules + blind questions (MCQ, Multiple Answers, Recall)
├── figures/               # Optional PNG/SVG/JPG diagrams referenced in chapters/questions
├── files/                 # Optional local PDFs/slides linked from Resources tab
└── state.json             # Auto-created by server (progress, attempts, flags)
```

## Workflow (Follow in Order)

### Step 1 — Audit Sources & Design the Blueprint
1. Inspect the user's input sources (PDFs, question pools, bookmarks, repo docs, or curated topic list).
2. Read `references/authoring-guide.md` for chapter density, ASCII diagram style, and non-trivial question design rules.
3. Split the subject into **5–10 crisp chapters**:
   - `00-*`: **Course / Mental-Map Bridge** (how all pieces connect + prerequisite anchors).
   - `01..N`: **Core Mastery Chapters** — one focused mental model per chapter, paired 1-to-1 with a quiz module.
   - `NN-trap-sheet.md`: **High-Yield Trap Cheat Sheet & Protocol** — 15–30 numbered distinction traps, formulas, and pre-interview/pre-exam checklist.

### Step 2 — Author Chapters (`chapters/*.md`)
Write every chapter to be **scannable, concrete, and mechanism-first** (never fluffy textbook prose):
- Start with a top metadata blockquote (`Schedule`, `Goal`, `Source links`).
- Use **Why it exists -> Core Mechanism -> ASCII Diagram / Comparison Table -> Concrete Traps & Edge Cases**.
- Tie abstract rules to concrete numbers, complexity bounds, failure modes, or code traces.
- Keep each chapter focused (~20–45 min read) so the learner finishes the chapter and hits the Blind Quiz in the same sitting.

### Step 3 — Author Blind Drills (`questions.json`)
Use `templates/questions.json` as the exact schema. Every core chapter gets a matching `module` with **8–40 high-signal questions**:
- **`MCQ`**: Single best answer testing mechanism, trade-off, or subtle distinction.
- **`Multiple Answers`**: Check-all-that-apply (`correct` array with 2+ keys) for multi-property invariants.
- **`Recall`**: Open-ended blind prompt (e.g., *Trace complexity and invariant* or *Design the failure mode*) — hides answer until the learner clicks **Reveal**, then self-grades **Got It / Missed It**.
- Every question MUST include a sharp **`why`** explanation explaining *both* why the right answer holds and why the main distractor fails.

### Step 4 — Write `manifest.json` & Validate
1. Create `manifest.json` from `templates/manifest.json`, linking every chapter file, its paired `quiz` module ID (or `null`), and curated `resources` (external URLs or `/files/...` local PDFs).
2. Validate the runbook before launching:

```bash
python3 <SKILL_DIR>/scripts/runbook_server.py --dir /path/to/my-topic-runbook --validate
```

### Step 5 — Launch & Verify
Start the zero-dependency local server (pure Python 3 stdlib):

```bash
python3 <SKILL_DIR>/scripts/runbook_server.py --dir /path/to/my-topic-runbook --port 8742 --open
```

Features available immediately at `http://127.0.0.1:8742`:
- **Blueprint Home** with per-chapter reading/drill progress and quick-launch buttons.
- **GitBook Reader** (Dark/Light theme, Prev/Next chapter nav, math & code blocks, tables, images, `Mark Lesson Done`).
- **Blind Quiz Simulator** (`All` / `Unanswered` / `Wrong Only` / `Flagged` filters, auto-flag on wrong answer, per-question Retry).
- **Wrong & Flagged Queue** for spaced re-testing before an exam or interview.
- **Mixed Simulation** drawing a balanced random set across all modules with live score vs. pass bar and optional stopwatch.
- **Instant Global Search (`/`)** across every lesson, trap, and question.

## Quality Bar (Non-Negotiable)
- Never generate shallow filler chapters or trivial definition quizzes.
- Never invent facts from source PDFs — ground every claim and explanation in the actual source or verified primitives.
- Always run `--validate` before handing the runbook URL to the user.
