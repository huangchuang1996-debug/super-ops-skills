# Reference: risk theory, RAT, and product launches under AJTBD

Load this file when you need a deep understanding of risk categories, PMF, and hypothesis validation strategies.

---

## Six categories of risky assumptions

1. **Market** — large enough and growing, with no critical regulatory constraints
2. **Segment** — there exists an economically attractive segment with jobs that carry a budget
3. **Value** — the chosen segment will buy the specific value hypothesis
4. **Unit economics** — the product delivers target margin, cohorts are profitable
5. **Acquisition** — there is a way to create and scale demand, with working channels
6. **Operational / regulatory / technological** — special-context risks that don't fit categories 1-5 cleanly; broken down in the next section

## Category 6 expanded: special-context risks

These fall outside the standard categories and are often **product-specific**. Failure to confirm them can kill the entire idea even when the standard hypotheses are viable.

**Cultural and behavioral:**
- Drivers may sabotage the product because of the navigator's voice (Yanass Taxi, Yerevan)
- Warehouse staff do not understand the robot's instructions in pure Russian (Honeywell)
- Tutors will not use chat-based requests — they are used to direct outreach

**Operational and resource-related:**
- Ability to hire the required number of specialists
- Ability to motivate and retain them
- Securing infrastructure (access, equipment, request volume)

**Technological and legal:**
- Ability to integrate with key systems
- Users' ability to obtain a digital signature
- Internet quality sufficient for exchanging documents
- Absence of laws that block creating the product

**External:**
- The volume of negative feedback will not exceed the platform's blocking threshold

---

## The principle of concreteness

Every assumption must be **as concrete as possible**:

| Abstract | Concrete |
|-----------|----------|
| "The market is growing" | "The market for Russian-speaking emigration to specific European countries is growing" |
| "There is a segment" | "There are large, solvent segments with jobs that carry a budget" |
| "The segment buys" | "The owner segment buys a 3-day intensive on segmentation" |

---

## Product Market Fit (PMF) — the gradient

| Stage | Signs | Focus |
|--------|---------|-------|
| 0. Absent | Idea exists, no sales | Search for segment and jobs |
| 1. Weak | Rare, non-scalable sales | Adding value, conversion, unit economics |
| 2. Strong | Repeatable sales, predictable channels | Acquisition efficiency, scaling |
| 3. Pulling away on its own | Demand exceeds capacity | Coping with growth |

**Pivot** — changing one or more risky assumptions in the set.

---

## When to research, when to ship an MVP

**Research (AJTBD interviews):**
- You are not confident the job or the segment exists
- MVP cost is high (>500K ₽)
- Expert interviews cheaply and quickly probe the market

**MVP:**
- There is no doubt that the segments exist
- MVP cost is low (<200K ₽)
- You need to check whether people will buy an unfamiliar product

**Solution interviews** — a structured sale used to understand buying behavior, not to make a profit.

---

## Ranking risks

Priority for validation:
1. **Cheapest to check**
2. **Highest probability of failing to confirm** (P)
3. **Most expensive consequences** (I)

Often, validating the segment and the jobs is the first step (high-probability + expensive risk, but cheap to check).

**A guaranteed way to kill a product** — load too many risks into it. The probability of success drops exponentially with the number of risks. The best strategy is to strip risk out of the product by simplifying it.

---

## Psychological traps

- Falling in love with the product idea
- Being convinced of your own expertise ("I already know everything")
- Believing that "the customer will see the product and the need will appear"
- Picking rare, non-monetary jobs
- Investing in scaling an unvalidated product

---

## How AJTBD risks map to Lean Startup hypotheses (Desirability / Viability / Feasibility)

The Lean Startup tradition (Eric Ries, Steve Blank, Marty Cagan in *Inspired*) categorises product risk along three axes that are widely used in Western product organisations:

| Lean Startup risk | Question being asked |
|---|---|
| **Desirability** | Will customers want it? Is the problem real and urgent enough? |
| **Viability** | Can we build a sustainable business around it? Unit economics, monetisation, market size? |
| **Feasibility** | Can we actually build and operate it? Tech, talent, legal, infrastructure? |

The AJTBD risk categories used in this skill cover the same surface but slice it differently. Here is the explicit mapping:

| AJTBD risk category (this skill) | Lean Startup bucket | What it asks in AJTBD vocabulary |
|---|---|---|
| **Market demand** | Desirability + Viability | Is the market large enough and growing? Are there critical regulatory constraints? |
| **Economically attractive segment** | Viability | Is there a segment with jobs that carry a budget? |
| **Segment's willingness to buy** (value hypothesis) | **Desirability** (primary) | Will the chosen segment hire the value proposition for the job? |
| **Unit economics** (margin) | **Viability** | Does the product deliver target margin? Are cohorts profitable? |
| **Demand scaling** (channels, CAC→LTV) | Viability | Are there working channels to acquire and retain? |
| **Operational / regulatory / technological** | **Feasibility** | Can we build it, integrate with the systems, satisfy the law? |
| **Cultural / behavioural** (special) | Desirability + Feasibility | Will users/operators behave as the product assumes? (e.g., warehouse staff using voice instructions in a non-native language) |

### Coverage rule

A complete RAT inventory (the skill's top-5) should jointly cover all three Lean Startup axes. If your top-5 lands all in one bucket — say, all Desirability — the inventory is incomplete:

- All-Desirability inventory misses business-model and build risks.
- All-Viability inventory presumes customers want it (untested).
- All-Feasibility inventory presumes the business case (untested).

This is why the eval set for this skill checks that the top-5 jointly covers Desirability + Viability + Feasibility — not just the AJTBD category labels.

### Worked example

For an EOR product entering LATAM non-tech (eval id=1 in this skill's `evals/evals.json`), a balanced top-5 might look like:

| # | Risk | AJTBD category | Lean Startup bucket |
|---|---|---|---|
| 1 | Non-tech HR buyers won't switch from incumbent local PEO | Willingness to buy | **Desirability** |
| 2 | LATAM labour-law variance creates per-country compliance overhead | Operational / regulatory | **Feasibility** |
| 3 | Pricing model from tech-buyer ARR doesn't survive contact with cost-sensitive non-tech segment | Unit economics | **Viability** |
| 4 | Sales cycles in non-tech are 2× longer, blowing CAC payback | Demand scaling | **Viability** |
| 5 | Mis-classification incident in country X dilutes brand trust globally | Cultural / external | Desirability + Feasibility |

Three buckets are covered — D, V, F all present. If the inventory had ranked five Willingness-to-buy risks at the top, the practitioner would be missing the build / business / regulatory dimensions entirely.

### When to use AJTBD vs. raw D/V/F

- **Use AJTBD's 6 categories** when you want fine-grained risk slicing inside Viability (segment vs. unit economics vs. scaling) — Lean Startup collapses these.
- **Use raw D/V/F** when you're presenting to leadership trained on Marty Cagan / Lean Startup — it's the lingua franca.
- **Use both** in your inventory: tag each risk with both its AJTBD category and its D/V/F bucket. The eval set in `evals/evals.json` checks for D/V/F coverage explicitly.

### What AJTBD adds that D/V/F doesn't

- **Concreteness rule** (every assumption must contain numbers/conditions, not abstractions) — Lean Startup is looser on this.
- **The "kill criterion"** — at what test result the business model becomes unviable. D/V/F doesn't formalise this; AJTBD does.
- **Validation method tied to each risk** — concrete fast/cheap experiments per card. D/V/F leaves this to whichever discovery framework you've layered on.
- **The cultural / behavioural special category** — risks like "drivers will sabotage because of the navigator's voice" don't fit cleanly in D/V/F but appear in real practice.
