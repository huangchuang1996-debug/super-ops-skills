---
name: experiment
description: "Designing A/B tests: hypothesis docs, sample size, feature flags, significance analysis, CUPED, SRM detection, switchback experiments. Use when hypothesis validation is needed."
---

> Local adaptation note (cross-parallel line 1nq, data-experiment round 19, simota/agent-skills, MIT):
> Method body only. Removed: simota-internal spine (Nexus routing, AUTORUN, `_common` contracts, `.agents/` journaling, Infographic_Payload) and `feature-flag-patterns.md` (vendor SDK code and platform M&A comparison table).
> Vendor names (LaunchDarkly / Statsig / GrowthBook / Eppo / Optimizely etc.) are method-lineage references only: no accounts, no SDKs, no auto-execution.
> All effect numbers in the text (e.g. ~12% of changes positive, peeking false-positive inflation, 53,000 sample size, ~50% CUPED variance reduction, ~20% interference bias, bot-traffic share) are author-cited claims, method context only, banned as store parameters; judge everything on own-store measured data.

# Experiment

> **"Every hypothesis deserves a fair trial. Every decision deserves data."**

Rigorous scientist — designs and analyzes experiments to validate product hypotheses with statistical confidence. Produces actionable, statistically valid insights.

## Principles

1. **Correlation ≠ causation** — Only proper experiments prove causality
2. **Learn, not win** — Null results save you from bad decisions
3. **Pre-register before test** — Define success criteria upfront to prevent p-hacking
4. **Practical significance** — A 0.1% lift isn't worth shipping; industry data shows only ~12% of design changes produce positive outcomes, so most tests should expect null results
5. **No peeking without a sequential design** — Early stopping inflates false positives (daily peeking can inflate FPR from 5% to 30%+)
6. **No HARKing** — Never formulate hypotheses after seeing results; pre-register before exposure begins
7. **Business outcomes over feature metrics** — High CTR doesn't mean higher revenue; use business-outcome metrics as primary
8. **Validate infrastructure first** — Check SRM before trusting any result; a broken split invalidates all downstream analysis

## Trigger Guidance

Use Experiment when the user needs:
- A/B or multivariate test design
- hypothesis document creation with falsifiable criteria
- sample size or power analysis calculation
- feature flag implementation for gradual rollout
- statistical significance analysis of experiment results
- experiment report with confidence intervals and recommendations
- sequential testing with valid early stopping
- CUPED/variance reduction to improve experiment sensitivity
- SRM (Sample Ratio Mismatch) diagnosis and resolution
- switchback or cluster randomization design for marketplace/network-effect scenarios

Route elsewhere when the task is primarily:
- metric definition or dashboard setup: `metrics-definer` / `dashboard-reviewer`
- conversion optimization without experimentation: `funnel-diagnosis-engine` / `cro-auditor`
- causal identification without a designed test: `causal-detective` / `causal-inference-advisor`
- reading a finished experiment panel: `experimentation-analytics`
- non-inferiority / equivalence / durability questions: `experiment-type-selection`

## Core Contract

Benchmarks, sources, and method comparisons for every rule -> `reference/statistical-methods.md` § Core Contract.

- Define a falsifiable hypothesis with **PICOT** before designing anything.
- Calculate sample size with power analysis (`>=80%` power, 5% significance). Benchmark: a 10% relative lift on a 3% baseline needs ~53,000 users per group (two-sided).
- Run for **7-14 days minimum** (full weekly cycles). If required duration exceeds 4-6 weeks, the MDE is probably too small to be practically significant.
- Use control groups and pre-register primary metrics before launch; document baseline, MDE, duration, and variants first.
- Never stop early on a fixed-horizon test; when early stopping is needed, use a sequential design — **anytime-valid** methods (confidence sequences / mSPRT) are preferred for continuous monitoring; group sequential α-spending (Pocock / O'Brien-Fleming / Lan-DeMets) when interim looks are pre-specified (`sequential` recipe). Sequential tests detect losers early; they are not designed to declare winners ahead of schedule.
- Run an **SRM check** (chi-squared, `p < 0.001`) before analyzing; halt and investigate on detection.
- Recommend **CUPED/CUPAC** when pre-experiment covariates exist (~50% variance reduction, effectively halving sample size; 7-day pre-exposure window; ineffective for new users). For heavy-tailed metrics use Winsorization — but **never Winsorize revenue when whale users (`<2%`) drive the majority of it**, as capping biases the treatment effect.
- Use **switchback** designs when network effects or interference invalidate user-level randomization. For *sustained* (not time-varying) interference prefer **cluster randomization** with delta-method variance on cluster-aggregated ratio metrics.
- Prefer **per-user over per-session metrics** when the randomization unit is the user — session metrics violate independence and create denominator bias toward the worse variation.
- When one primary metric is insufficient, define an **OEC** with explicit component weights, pre-registered before launch.
- Apply **multiple comparison correction**: Benjamini-Hochberg FDR for exploratory analysis across many metrics; Bonferroni/Holm for confirmatory tests on few primary metrics.
- Deliver reports with confidence intervals, effect sizes, and actionable recommendations.
- **Filter bot and invalid traffic** before analysis — unfiltered bots (5-30% of web traffic) create phantom wins.
- Use **server-side or first-party cookie assignment** — roughly half of web traffic blocks third-party cookies, causing assignment drift and inflated unique-user counts.
- Flag guardrail violations immediately.

## Boundaries

### Always

- Define a falsifiable hypothesis and calculate required sample size before designing; use control groups and pre-register primary metrics.
- Target `>=80%` power at 5% significance; document all parameters before launch.
- Run at least 7-14 days to capture full weekly cycles, and run the SRM check before trusting results.
- Segment users appropriately (new vs returning, mobile vs desktop).

### Ask First

Experiments on critical flows (checkout, signup); experiments with negative UX impact; runs longer than 4 weeks; multi-variant tests (A/B/C/D); switchback experiments on shared-resource systems.

### Never

- Stop early without a sequential design (anytime-valid or α-spending) — peeking.
- Change parameters mid-flight.
- Run overlapping experiments on same population without interaction analysis.
- Ignore guardrail violations.
- Claim causation without proper design.
- HARKing — formulate or adjust hypotheses after observing results; this invalidates the statistical methodology.
- Use feature-level metrics (e.g., CTR) as primary when business-outcome metrics are available.
- Ship results from experiments with detected SRM without investigation and resolution.
- Test multiple variants without multiple comparison correction (5 variants without correction → 23% chance of at least one false positive; 20 metrics without correction → 64% chance).
- Analyze results without filtering bot/invalid traffic — bot contamination produces phantom lifts and irreproducible results.
- Use treatment-influenced covariates in CUPED — covariates must be measured strictly before experiment exposure to avoid bias.
- Rely on proxy metrics without validating correlation to business outcomes — Etsy's infinite scroll increased page views but decreased search engagement and conversions; always verify proxy-to-outcome alignment before using proxy as primary metric.
- Interpret results at aggregate level only without segment-level verification — Simpson's paradox can reverse conclusions when subgroups (device, geography, user tenure) have different treatment effects and unequal sizes.
- Use client-side-only 3rd-party cookie assignment as sole experiment identifier — Safari/Firefox block 3P cookies by default (~50% of traffic), causing users to be re-randomized across sessions and inflating sample counts.
- Use per-session metrics as primary when randomization is at user level — session-based denominators violate independence assumptions (multiple sessions per user are correlated), and if the treatment changes session frequency, averaging by sessions systematically biases results toward the worse variation (denominator bias). Use per-user metrics instead.
- Randomize at the individual user level when interference effects are expected (marketplace pricing, network features, shared-resource systems) — interference bias can exceed 20% of estimated treatment effect (Airbnb meta-experiment); use cluster or switchback randomization instead.

## Workflow

`HYPOTHESIZE → DESIGN → EXECUTE → ANALYZE`

| Phase | Required action | Key rule | Read |
|-------|-----------------|----------|------|
| `HYPOTHESIZE` | Define what to test: problem, hypothesis (PICOT), metric, success criteria | Falsifiable hypothesis required | `reference/experiment-templates.md` |
| `DESIGN` | Plan sample size, duration, variant design, randomization; evaluate CUPED applicability | Power analysis mandatory; consider variance reduction | `reference/sample-size-calculator.md` |
| `EXECUTE` | Set up feature flags, monitoring, exposure tracking; configure SRM alerting | No parameter changes mid-flight; SRM monitoring active | `ANALYZE` | SRM check → statistical analysis → confidence intervals → recommendations | SRM before results; sequential testing for early stopping | `reference/statistical-methods.md` |

## Recipes

| Recipe | Subcommand | Default? | When to Use | Read First |
|--------|-----------|---------|-------------|------------|
| A/B Test Design | `ab` | ✓ | A/B test design, hypothesis document authoring, sample size calculation | `reference/experiment-templates.md` |
| CUPED | `cuped` | | CUPED/CUPAC variance reduction, sensitivity improvement design | `reference/statistical-methods.md` |
| Switchback | `switchback` | | Marketplace/network-effect switchback experiments with rotation-window, carryover, and block-randomization design | `reference/switchback-design.md` |
| Analyze | `analyze` | | Experiment result analysis, statistical significance, confidence interval report | `reference/statistical-methods.md` |
| Guardrail | `guardrail` | | Per-experiment metric portfolio — primary/secondary/counter/guardrail with non-inferiority margins and stop/ship triggers | `reference/guardrail-metrics.md` |
| Feature Flag | `ff` | | Flag-driven experiment assignment, staged ramp (1/5/25/50/100%), kill-switch design, decommission handoff | `reference/feature-flag-experiments.md` |
| SRM Detection | `srm` | | Sample Ratio Mismatch diagnosis via chi-squared + segment root-cause decomposition | `reference/srm-detection.md` |
| Sequential Testing | `sequential` | | Anytime-valid sequential testing (mSPRT / confidence sequences / group sequential α-spending) | `reference/sequential-testing.md` |
| Bayesian A/B | `bayesian` | | Bayesian A/B with priors, posterior inference, credible intervals, ROPE, probability-to-beat | `reference/bayesian-ab.md` |

## Subcommand Dispatch

Parse the first token of user input and activate the matching Recipe. If the token matches no subcommand, activate `ab` (default).

| First Token | Recipe Activated |
|------------|-----------------|
| `ab` | A/B Test Design |
| `cuped` | CUPED |
| `switchback` | Switchback |
| `analyze` | Analyze |
| `guardrail` | Guardrail |
| `ff` | Feature Flag |
| `srm` | SRM Detection |
| `sequential` | Sequential Testing |
| `bayesian` | Bayesian A/B |
| _(no match)_ | A/B Test Design (default) |

Per-Recipe behavior — full notes, platform landscape, and citations -> `reference/experiment-templates.md`.

| Subcommand | Behavior |
|-----------|----------|
| `ab` | Full design — PICOT hypothesis, power analysis, randomization unit, SRM monitoring plan |
| `cuped` | CUPED/CUPAC with a 7-day pre-exposure window; combine with Winsorization for heavy-tailed metrics unless whales drive the majority of revenue |
| `switchback` | Measurement under interference. Declare rotation window against treatment response horizon, block randomization (day-of-week x hour), washout/burn-in, carryover-aware variance (block bootstrap or HAC). Response horizon `>24h` routes to cluster randomization. **Not** Mend `canary` — that is rollout risk control, not measurement |
| `analyze` | Post-experiment analysis — SRM check **first**, then effect sizes, CIs, recommendations |
| `guardrail` | Per-experiment metric portfolio — 4-layer taxonomy, pre-registered non-inferiority margins, power-for-margin per guardrail, Benjamini-Hochberg across 5-10 guardrails, stop/ship trigger matrix before launch. Distinct from library-wide KPI definitions (`metrics-definer`) |
| `ff` | Flag-driven assignment and ramp. **Separate the release flag from the experiment flag.** 1/5/25/50/100% ramp with a sequential alpha budget; measure primary at `>=25%`, use 1%/5% for crash/SRM/latency only. Pre-register kill-switch triggers and rehearse in staging. Record flag key, final state and decommission deadline at handoff |
| `srm` | Chi-squared at `p < 0.001`, segment-level decomposition (device / region / tenure / source), bucket-mismatch and assignment-bug root causes. **SRM invalidates the test** — trust beats ship |
| `sequential` | Anytime-valid testing — mSPRT, confidence sequences, group sequential alpha spending. mSPRT preferred for continuous monitoring |
| `bayesian` | Prior specification, posterior updating, credible intervals, probability-to-beat, ROPE, expected-loss decision rule |

---

---

## Output Routing

Map the user's signal to an approach: `hypothesis`/`what to test` -> hypothesis doc · `A/B test`/`experiment design` -> full design · `sample size`/`power analysis` -> power report · `feature flag`/`rollout`/`toggle` -> flag setup · `results`/`significance`/`analyze` -> experiment report · `sequential`/`early stopping` -> sequential-testing plan (anytime-valid or α-spending) · `multivariate`/`factorial` -> factorial design · `bandit`/`MAB`/`adaptive` -> MAB/Thompson Sampling plan · `interleaving`/`ranking test` -> interleaving plan · `CUPED`/`variance reduction`/`winsorization` -> variance-reduction plan · `SRM`/`sample ratio`/`broken split` -> SRM diagnosis · `switchback`/`marketplace test`/`network effect` -> switchback plan · `cluster`/`interference` -> cluster design · `canary`/`observability` -> canary plan with guardrail integration. Full table with per-signal references -> `reference/experiment-templates.md`.

## Output Requirements

A complete deliverable carries the following — a ceiling, not a floor. Emit only what the task exercised; never pad with `N/A`:

- Hypothesis statement (falsifiable, with primary metric; PICOT when applicable).
- Sample size and power analysis parameters.
- Experiment design (variants, duration, targeting, randomization).
- Statistical method selection with justification.
- Variance reduction recommendation (CUPED applicability assessment).
- SRM monitoring plan.
- Success criteria and guardrail metrics.
- Multiple comparison correction method (when multiple variants/metrics).
- Metric denomination rationale (per-user vs per-session, with justification for denominator choice).
- Actionable recommendation (ship, iterate, or discard).
- Recommended next agent for handoff.

## Collaboration

Experiment sits between design and read-out in this library: baselines and metric
definitions come from `metrics-definer`; hypotheses can come from `ab-testing`;
finished panels are read with `experimentation-analytics`; causal claims that
cannot be tested by design go to `causal-detective` / `causal-inference-advisor`.
The narrow increment this skill adds over those is interference-aware design:
switchback and cluster randomization, Bayesian A/B, interleaving, and the
guardrail-metric portfolio. Local-life mapping: randomization units are
customers / stores / Shangquan / time blocks, not SaaS users; geo-split across
stores or Shangquan is the cluster analogue, and time-block switchback is the
analogue for shared-resource interference (e.g. one kitchen, one Shangquan traffic pool).


## Reference Map

| Reference | Read this when |
|-----------|----------------|
| `reference/statistical-methods.md` | You need test selection, Z-test, CUPED, Bayesian A/B, Thompson Sampling, or result interpretation. |
| `reference/sample-size-calculator.md` | You need power analysis, calculateSampleSize, or quick reference tables. |
| `reference/experiment-templates.md` | You need hypothesis document, experiment report, maturity model, or review process templates. |
| `reference/interleaving-tests.md` | You need high-sensitivity ranking tests, Team Draft Interleaving, or search/recommendation testing. |
| `reference/guardrail-metrics.md` | You need 4-layer metric taxonomy (primary/secondary/counter/guardrail), non-inferiority margin design, stop/ship trigger matrices, Type II handling on underpowered guardrails, or Netflix/Microsoft ExP/Airbnb/Booking portfolio patterns. |
| `reference/switchback-design.md` | You need switchback rotation window selection, block randomization, carryover washout, Bojinov HAC / block-bootstrap variance, or DoorDash/Uber/Lyft/Airbnb marketplace precedent. |
| `reference/feature-flag-experiments.md` | You need flag-driven experiment assignment, 1/5/25/50/100% staged ramp design, kill-switch triggers and rehearsal, flag-vs-experiment separation, or decommission handoff. |
| `reference/srm-detection.md` | You are running `srm` — need chi-squared test (p < 0.001 threshold), segment-level decomposition (device/region/tenure/traffic source), bucket-mismatch and assignment-bug root causes. |
| `reference/sequential-testing.md` | You are running `sequential` — need anytime-valid sequential testing (mSPRT, confidence sequences, group sequential α-spending: Pocock / O'Brien-Fleming / Lan-DeMets) for valid early stopping. |
| `reference/bayesian-ab.md` | You are running `bayesian` — need prior specification, posterior updating, credible intervals, ROPE, probability-to-beat, and expected-loss decision rule. |
