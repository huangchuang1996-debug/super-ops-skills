# Mastery Runbook — Authoring Guide

Follow these conventions so every generated runbook feels like a razor-sharp, battle-tested field manual (never a bloated AI summary).

## 1. Chapter Blueprint Pattern
Every runbook should follow a 3-act arc:

1. **`00-bridge.md` (The Map)**
   - One ASCII or table overview of the entire domain on a single screen.
   - Answers: *What are all the pieces, how do they connect, and in what order do we kill them?*
2. **`01..NN` (Core Mastery Chapters)**
   - Target length: **1,000–2,200 words** (readable in 20–40 min before drilling).
   - Required internal structure:
     - **Top Callout (`>`):** Suggested time slot, goal, and links to source PDFs/bookmarks/code.
     - **1. Why It Exists / Failure Forced It:** What breaks without this pattern/mechanism?
     - **2. Core Mechanism & Invariants:** Exact state machine, data structure invariant, or protocol steps.
     - **3. Visual / Table Comparison:** At least one ASCII architecture/flow diagram OR side-by-side trade-off table.
     - **4. Concrete Traps & Edge Cases (`CRITICAL DISTINCTION`):** Highlight the exact misconceptions exams/interviewers exploit.
3. **`NN-trap-sheet.md` (Last-Minute Cheat Sheet)**
   - **15–30 numbered one-to-two-line traps** spanning the entire runbook.
   - Every trap contrasts **what people mistakenly guess** vs. **what actually happens**.
   - Ends with an **Execution Protocol** (exam pacing, interview narration loop, or timed-drill checklist).

## 2. Domain-Specific Adaptations

| Domain | Chapters (`01..N`) | Quiz Style |
|---|---|---|
| **University / Cert Exam** | 1 chapter per module/unit, anchored to official question pool or lecture traps | `MCQ` + `Multiple Answers` mirroring exact exam edge cases |
| **DSA Patterns** | 1 chapter per pattern cluster (Sliding Window, Monotonic Stack, Trees/LCA, Graphs/Topo/Dijkstra, DP, Intervals, Heaps) | Pattern-recognition `MCQ` (given constraints N=1e5 + condition X, which pattern + invariant?), off-by-one bug traps, and `Recall` complexity/invariant checks |
| **System Design E2E** | Core primitives (Storage/Indexes, Replication/Consensus, Caching/Queues, Partitioning) + E2E Case Studies | Failure-mode `MCQ`, trade-off `Multiple Answers`, and `Recall` back-of-the-envelope / bottleneck drills |
| **Codebase / Tech Deep Dive** | Architecture layers, request lifecycle, concurrency/locking, failure recovery | Trace-the-bug `MCQ` + `Recall` production incident drills |

## 3. Writing High-Signal Questions (`questions.json`)

Good questions test **causal reasoning**, not vocabulary recall:
- **Scenario-first prompts:** Give a concrete system state, code snippet, constraint, or failure symptom — ask what happens next or which fix works.
- **Plausible distractors:** Every wrong option should represent a real misconception (e.g., confusing data plane vs. control plane, O(N log N) vs. O(N), stale cache vs. write-through).
- **Diagnostic `why` field:** Explain why the right answer holds *and* explicitly debunk the trickiest wrong option in 2–4 crisp sentences.
- **Use `Recall` for open-ended reasoning:** When a topic needs active synthesis (e.g. *Write the loop invariant for Binary Search on Answer* or *What happens when a Kafka consumer crashes after DB commit but before offset commit?*), set `type` to `Recall`, leave `options` empty (`[]`), put the concise key answer in `correct`, and full reasoning in `why`.

## 4. Formatting Tips Supported by `runbook_server.py`
- Headings (`#`, `##`, `###`), bold (`**...**`), italic (`*...*`), inline code (backticks).
- Fenced code blocks (`cpp`, `python`, `text` for ASCII diagrams).
- GitHub-style pipe tables (`| col | col |`).
- Callout blockquotes (`> ...`).
- Inline math (`$O(N log N)$`) and display math (`$$Delta = +2$$`).
- Local figures (`![Caption](/figures/diagram.png)`) and local PDFs (`[Spec](/files/spec.pdf)`).
