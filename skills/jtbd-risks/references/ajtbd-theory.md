# Reference: Advanced Jobs To Be Done (AJTBD) Theory

Load this file when you need context on AJTBD terminology and principles.

---

## What is a Job

A Job is a goal a person wants to achieve in a specific context in order to satisfy a need. A job always takes place in a situation and has a desired outcome.

### Job description template

```
when
    - context: {the situation in which the person performs this job}
    - prior experience/knowledge: {the experience or activating knowledge that led the person to take on this job}
    - personal characteristics: {what shapes why this particular job arises}
    - negative emotions: {what the person feels until the outcome is achieved}
    - trigger: {the event that activates the job}

I want: {the outcome the person wants to achieve}
    - success criteria: {how the person judges whether the outcome is good enough}

so that
    - {I obtain the outcome of a higher-level job}
    - and {I feel different once the outcome is achieved}
```

A job is always phrased in the first person: "I want to receive the product quickly," not "Fast delivery."

---

## Job hierarchy

| Level | Definition | Example |
|-------|------------|---------|
| **Big Job** | A job above the Core Job. It frames the context but the product does not fully execute it | "Onboard a new employee quickly and without risk" |
| **Core Job** | The highest-level job that the product executes **completely**. This is what the customer pays for | "Enter an employee's data into the system quickly and without errors" |
| **Small Job** | Jobs below the Core Job. The product may or may not perform them | Intermediate steps toward the Core Job |
| **Micro Job** | The lowest-level actions, often a "necessary evil" | "Pick a menu item," "Enter passport details" |

**Picking the right level is critical:**
- Too low → the segment is narrow and irrelevant
- Too high ("be happy") → impossible to make product decisions
- Core Job is the optimal level — the level at which the purchase happens

Moving up to higher-level jobs is a powerful growth mechanic: it lets you differentiate from competitors and render lower-level jobs obsolete.

---

## Segmentation in AJTBD

A segment is a **group of people with similar sets of Core and Big Jobs performed in a similar context**. Not an industry, not a job title, not a demographic group.

### Segmentation parameters

1. **Set of Jobs** — the root cause: 1–4 Core Jobs + 1 Big Job
2. **Outcome criteria** — how the person wants the job done: fast, cheap, reliable, low-stress
3. **Personal/company characteristics** — role, competence, experience, motivation. For B2B: business processes, budgets, frequency
4. **Profitability** — job frequency, willingness to pay, deal size, repeat purchases
5. **Scalability** — segment size, acquisition channels, accessibility of the audience
6. **Demographics** — only as a secondary filter, never the foundation

### Critical Job Path (CJP)

The CJP (Critical Job Path) is the sequence of steps a person **cannot skip** in order to achieve the Big Job.

Example: "get a diagnosis via telemedicine" → download the app → register → choose a doctor → pay → join the video call.

If the sequence breaks at any step, the job does not get done and the product loses its value. During segmentation it is essential to understand at which step the customer might "break."

---

## B2B specifics

**Job chains in B2B:** there is always a pair — the company's business job plus the personal job of the decision-maker. The main purchase motivation is often the decision-maker's personal jobs (earn a bonus, avoid getting fired, hit a KPI).

**B2B2C:** the chain includes the end customer, the intermediary, and the business. The search for a segment starts with the end customers — their jobs drive the flow of money through the chain (Follow the money).

---

## Mapping to Western JTBD

This plugin encodes the **AJTBD framework authored by Ivan Zamesin** ([ajtbd.com](https://ajtbd.com)). Western JTBD has three loose schools — they share the core "customers hire products to do jobs" idea but diverge in vocabulary and tooling. Knowing the mapping helps you talk to a Western audience without inventing translations on the fly.

### Western tradition: who's who

| School | Key authors | Core artefact | Defining lens |
|---|---|---|---|
| **Switch / Forces of Progress** | Bob Moesta, Alan Klement (with Chris Spiek; lineage from Christensen) | Demand-Side Timeline + Forces (Push / Pull / Anxiety / Habit) | "Why and when does someone switch from one solution to another?" |
| **Outcome-Driven Innovation (ODI)** | Anthony Ulwick (Strategyn) | Job Map (8 universal job steps), Opportunity Algorithm | "Quantify outcome statements to find under-served jobs" |
| **Christensen / "Milkshake" tradition** | Clayton Christensen, Taddy Hall | "Hire" verb, the milkshake job study | "Identify the job a product is hired for, design around that job" |

The Russian-speaking AJTBD tradition draws from all three — but its day-to-day vocabulary diverges, mostly because it was developed in workshops and product-team practice rather than in books published in English.

### Concept-by-concept mapping (expanded with examples)

| AJTBD term used in this plugin | Closest Western analogue | Where to find it | Example of difference |
|---|---|---|---|
| **Core Job** vs. **Big Job** vs. **Small Job** vs. **Micro Job** (4-level hierarchy) | "Job at different levels of abstraction" — Christensen / Ulwick treat this informally; AJTBD makes the 4 levels explicit and codified | *Competing Against Luck* discusses this as "job-to-be-done at the right altitude" | AJTBD says "Core Job is the level the customer pays for" — Western JTBD has no equivalent rule for picking the level, it's left to interviewer judgement |
| **Critical Job Path (CJP)** | Ulwick's **Job Map** (8 universal steps: Define / Locate / Prepare / Confirm / Execute / Monitor / Modify / Conclude) | Strategyn's "Job Map" framework, Ulwick's *Jobs to be Done: Theory to Practice* | Ulwick's 8 steps are universal across all jobs; CJP is job-specific — the sequence of steps you can't skip for *this particular* Core Job |
| **Activating knowledge (💡)** | Klement's **Pull force** / "Magnetism of the new" (when new awareness triggers switching) | Klement's *When Coffee and Kale Compete*; Moesta's "First Thought" stage in the Demand-Side Timeline | AJTBD says "new knowledge spawns a new job mid-process"; Western forces frame it as "new knowledge attracts you toward an alternative solution" |
| **`solution:` field on each job** (product / self / competitor) | Christensen's **"hire" verb** — what the customer hires to do the job | *Competing Against Luck*, milkshake study | AJTBD makes "self" (DIY) a first-class solution; Western JTBD often forgets that DIY is the most common competitor |
| **First-time jobs** | **Onboarding / activation jobs** (Moesta's Demand-Side Timeline includes this implicitly) | Moesta's "Switch" stage; product-led-growth literature treats these separately | AJTBD treats them as a separate first-time block on the job graph; Western JTBD usually folds them into the regular Job Map |
| **Forces of Progress** (Push / Pull / Anxiety / Habit) | **Direct match** — Moesta's framework; the Russian community kept it unchanged | Bob Moesta, *Demand-Side Sales 101*; Klement, *When Coffee and Kale Compete* | This is the one term where AJTBD did NOT invent its own vocabulary — Forces of Progress used as-is |
| **5-segment attractiveness scoring** (jtbd-segment skill) | Loosely related to Ulwick's **Opportunity Algorithm** (importance × dissatisfaction) | Strategyn ODI methodology | AJTBD scoring is qualitative across 4 factors (TAM/value/profitability/scalability); Ulwick's Opportunity Algorithm is quantitative on 2 axes |
| **Job-graph notation (→ ↻ ⚡ ↗ 💡)** | **No analogue** — invented for this skill | — | Treat the glyphs as scaffolding, not canon. See the disclaimer in `ajtbd-jobgraph-theory.md` |
| **"No pain word" rule** | Loose match: Christensen's caution against "wants/needs/pains" abstractions; AJTBD makes it a hard prohibition | *Competing Against Luck* | AJTBD treats "pain" as a hint that the practitioner skipped the situational job statement and jumped to a feeling |
| **B2B Job pair** (business job + decision-maker personal job) | Implicit in Christensen's B2B examples; Bob Moesta talks about this as the "buyer / user split" | Moesta's later writing on enterprise sales | AJTBD makes the personal-job lens explicit and required for B2B segmentation; Western JTBD often loses it under "buyer persona" |

### When to seek out the Western source instead

- You're presenting to executives trained on Christensen → use his "milkshake" example as bridge before introducing AJTBD vocabulary.
- You need universal job-step coverage (e.g., for a UX audit) → use Ulwick's 8-step Job Map; AJTBD's CJP is product-specific and won't generalise.
- You're doing customer-switch interviews → Moesta's Demand-Side Timeline (Replay technique) is more developed than the AJTBD interview guides.
- You want to quantify opportunity sizes → Ulwick's Opportunity Algorithm; AJTBD's 5-factor scoring is qualitative.

### What's distinctive about this plugin's AJTBD

- **Explicit 4-level job hierarchy** (Big / Core / Small / Micro) with a rule for picking the right level.
- **`solution:` field on every job** — forcing the practitioner to surface DIY and competitor solutions, not just product solutions.
- **CJP as a product-specific concept** — narrower than Ulwick's universal Job Map but more actionable for "where does my flow break?"
- **Job graph as a tool to remove jobs** — the practice of "fewer jobs ≠ less value" is more emphasised in AJTBD than in Western JTBD.
- **Activating knowledge spawning new jobs mid-flow** — the 💡 marker is the AJTBD-specific representation of Pull/First-Thought ideas in graph form.

---

## Antipatterns

- **Do not use the word "pain"** — only motivations, situations, and criteria
- **False segmentation** — slicing by abstract labels (enthusiasts, athletes), classes, or company size without considering jobs
- **Unconscious segmentation** — working with churned or non-converting users (potentially unprofitable segments)
