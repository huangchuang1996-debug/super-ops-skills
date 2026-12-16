# Reference: AJTBD job graph theory

Load this file when you need context on building and researching a job graph.
Source: "Understanding the basics of the job graph" deck (AJTBD v1.1, February 2025, Zamesin).

---

## What is a job graph

A job graph is a visualization of all the jobs a person performs to achieve a Core Job, together with the solutions they hire for each job. It is specifically a **graph, not a tree** — one job can belong to several upper-level jobs at the same time.

**Total costs, total benefits, and the job graph are exactly what determine value.** One of the main tools for creating value is making job graphs more efficient.

---

## 7 principles of graph construction

1. **You don't need a job graph for every task** — for some business tasks, knowing the Core Job and the segment is enough
2. **The solution for an upper job = the sum of all solutions for the jobs below it** — solutions "bubble up" through the graph
3. **One lower job can connect to several upper jobs** — this is a graph, not a tree. The more important upper jobs a specific job serves, the higher the person's motivation to perform it
4. **One solution can be hired for several jobs** — including by different people. This is how scaling to segments and sub-segments works (example: Yandex Taxi → Economy/Comfort/Ultima)
5. **People predict the job graph** — they plan steps ahead of time
6. **People can opt out of performing jobs** — skipping steps they consider optional
7. **Knowledge and experience activate job execution** — new knowledge can introduce a new job into the graph (see "activating knowledge")

---

## Two types of sub-jobs

| Type | Icon | Description | Example |
|-----|--------|----------|--------|
| **Sequential** | → | Performed once, in a defined order | Take photos → Post the listing → Show it to buyers |
| **Frequency-based** | ↻ | Performed repeatedly, does NOT line up into a chain | Draw mockups, Collect feedback, Prepare for development |

When decomposing, it's important to distinguish: sequential jobs form a chain (one after another), while frequency-based jobs are a set of parallel, repeated actions.

> **Note on notation.** The emoji glyphs used by this skill (→ ↻ ⚡ ↗ 💡) — including the icons in the table above and `⚡ CJP`, `↗` (multi-parent link), and `💡` (activated job) used in the SKILL.md output template — are introduced by this skill and have no direct analogue in canonical JTBD literature (Ulwick / Christensen / Klement / Moesta). They are a custom but useful visual convention; treat them as scaffolding for the methodology, not as part of it. If you want to discuss this graph with a Western JTBD practitioner, expect to spell out the notation.

---

## Solutions form a subgraph

Every job has a **solution** — a product, a service, or actions by the person themselves ("DIY"). The choice of solution **determines the job graph one level below**.

Example: "Take a vacation by the sea"
- Solution "do it all myself" → sub-jobs: Choose where (self) → Buy tickets (Aviasales, Booking) → Take the trip (self + hotel + cafes)
- Solution "tour operator" → sub-jobs: Choose where (tour operator) → Buy everything (tour operator) → Take the trip (tour operator + self)

**Often the solution is the person's own actions** — "DIY" as a solution. A product is highly likely to have EXTREMELY unexpected competitors (bed vs. coffee, mattresses vs. warehouse management).

---

## Activating knowledge

While performing a job, **additional jobs from other needs** may appear, activated by new knowledge.

Example: "Sell a car" → at the "show to buyers" stage, the knowledge "scammers exist" is activated → a new job appears: "Protect myself from scammers" → sub-job "vet the buyer for fraud".

---

## Vertical scale of the graph

| Level | Emotions | Product | Stability |
|---------|--------|---------|-------------|
| Needs (top) | Maximum | Minimum | Millennia |
| Big Jobs | High | Few | Centuries/decades |
| Core Jobs | Medium | Medium | Decades/years |
| Small Jobs | Low | Many | Years/months |
| Micro Jobs (bottom) | Minimum | Maximum | Months/days |

**High-level jobs don't change for decades** (cave-dweller: "I want my own cave" → modern person: "I want my own apartment"). Only the solutions change.

---

## First-time jobs vs. regular use

The same solution is hired for **different jobs** depending on the user's experience:

- **First-time use:** onboarding jobs (figure out the interface, go through the process for the first time)
- **Regular use:** core jobs (draw mockups, collect feedback)

To grow conversion, you need to know both sets of jobs. To grow retention, you need the set that matches the user's lifecycle stage.

---

## More jobs ≠ more value

Training course: 20 jobs, 200 hours, 89,000 ₽
Hiring a product manager: 3 jobs, 50 hours, 1,000,000 ₽

Replacing 20 small jobs with 3 large ones can deliver an order of magnitude more value. The graph isn't only for adding features — it's also for **removing and consolidating jobs**.

---

## Methodology for researching the graph (via interviews)

Jobs live in a person's inner world. They are studied through actions (expenditures of energy, time, money). You can dig into the graph starting from any action or job.

### Step 1. Find the job the solution was hired for
> "Tell me, why did you buy and use {solution being studied}?"

### Step 2. Move up to a higher-level job
> "Why did you want to get {expected outcome}? In order to do what?"

### Step 3. Explore the preceding and following jobs
> "Did you do anything else for {upper-job outcome} before that?"

### Step 4. Explore current usage (if the person actively buys it)
> "How do you buy {solution} now? What outcome do you get?"

### Step 5. Explore jobs at the level below

**For frequency-based jobs:**
> "What scenarios do you usually use {solution} in to get {I want}?"
> "For which tasks/scenarios do you use {solution}?"

**For sequential jobs:**
> "Walk me through, step by step, what you did to get {outcome}?"
> "What do you do in order to get {expected outcome}?"

### Segmentation criterion
The segmentation criterion is that the person performed the job **in the past**. You can segment by a single job or by a bundle of jobs.

---

## How CJP relates to Ulwick's Job Map

The CJP (Critical Job Path) used in this skill and Anthony Ulwick's **Job Map** are both ways to decompose a customer's flow into ordered steps — but they serve different goals and don't substitute for each other. If you've been trained in Outcome-Driven Innovation (ODI) and you're confused by CJP, this section is the bridge.

### Ulwick's Job Map: 8 universal steps

Ulwick's claim is that *every* functional job can be decomposed into the same 8 steps, regardless of domain (Strategyn calls this the "universal job map"):

| # | Step | What the customer is trying to do |
|---|------|------------------------------------|
| 1 | **Define** | Determine the goal, plan the approach, set objectives |
| 2 | **Locate** | Gather the inputs / information / resources needed |
| 3 | **Prepare** | Set up the environment / materials before main execution |
| 4 | **Confirm** | Verify that everything is in place before proceeding |
| 5 | **Execute** | Carry out the core action — the heart of the job |
| 6 | **Monitor** | Check progress and quality during execution |
| 7 | **Modify** | Adjust the approach if conditions change |
| 8 | **Conclude** | Wrap up, finalise, transition to the next state |

This is a **prescriptive scaffold**: ODI practitioners ask outcome-statement questions for each of the 8 steps and quantify importance vs. satisfaction (the Opportunity Algorithm) to find under-served jobs.

### CJP: product-specific, failure-oriented

The CJP in this skill is different in three concrete ways:

| Aspect | Ulwick Job Map | This skill's CJP |
|---|---|---|
| **Scope** | Universal — all 8 steps for every job | Product-specific — only the steps where breakage kills the Core Job |
| **Goal** | Map the full job to find quantitative opportunities | Identify where the customer *will not finish* the Core Job and act there |
| **Output length** | All 8 steps × outcome statements per job | A short sequence (often 4–6 steps) marked ⚡ on the graph |
| **Step naming** | Universal verbs (Define/Locate/...) | Whatever the customer actually does in their words |
| **Failure framing** | Each step has its own importance score | "If this step breaks, the entire Core Job is impossible" |

### Concrete mapping example: buying air tickets

Take the Aviasales family-traveller Core Job: *"Buy air tickets at the best price for the trip without overpaying or stress."*

Ulwick Job Map decomposition:

| Ulwick step | What the family does |
|---|---|
| Define | Decide we want this trip, set rough dates, set price ceiling |
| Locate | Look up route options, scan meta-search engines, gather agency reputations |
| Prepare | Pick the shortlist, decide which option to pursue |
| Confirm | Verify the agency, verify total price including baggage |
| Execute | Click "Book", enter passenger details, pay |
| Monitor | Watch for schedule changes, do online check-in |
| Modify | React to schedule changes, re-book seats |
| Conclude | Arrive at airport, board, fly |

CJP for the same Core Job (a subset, picked for "if this breaks, the family does not fly on the right tickets at the right price"):

```
Define a price ceiling ⚡ → Locate via meta-search ⚡ → Confirm the agency
⚡ → Execute payment ⚡ → Monitor & check-in ⚡ → Conclude at airport ⚡
```

CJP **drops** Prepare (the family does fine without explicit "preparation" if Locate and Confirm work) and **drops** Modify (it's optional — when nothing changes, no modification happens). CJP **keeps** the steps where third-party failure (agency fraud, payment-provider rejection, airline rescheduling) ruins the Core Job.

### When to use which

- **Use Ulwick's Job Map** for completeness audits — checking that your product covers each universal step (especially when designing a new product end-to-end).
- **Use CJP** for *triaging breakage risk* — which step is most likely to lose the customer and is therefore the highest priority to fix.
- **You can use both** — overlay them. The Job Map tells you what *could* be in the flow; the CJP tells you what *must not break*.

CJP is narrower and more actionable; Ulwick's Job Map is broader and more analytic. Neither replaces the other.
