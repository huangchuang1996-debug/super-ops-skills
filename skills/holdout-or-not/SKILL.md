---
name: holdout-or-not
description: Decide whether a holdout test is worth running before designing one. Use when someone says "we should test incrementality", when platform-reported results look too good, or when a budget decision depends on whether ads cause sales.
---

# Is a holdout worth running?

A holdout test withholds ads from a comparable group and measures the
difference. It is the cleanest way to learn whether ads cause sales, and it is
also expensive, slow, and often impossible at small volume. **Run one only when
the answer would change a decision.**

## Start from the decision

Finish this sentence: "If the test shows lift is high I will do A, and if it
shows lift is low I will do B." If A and B are the same action, do not run it.
If neither will be acted on within the quarter, do not run it.

Typical decisions that justify one:

- Cutting or doubling spend on a channel whose reported return looks too good.
- Choosing between two ways of buying the same audience.
- Deciding whether a retargeting or brand-demand program deserves its budget.

## What a holdout costs

Count all of it before agreeing:

- **Lost sales** in the withheld group, if the ads were in fact working. This is
  the price of learning, and it is largest exactly when the ads are best.
- **Time.** Long enough for the effect to show, which for considered purchases
  can be weeks.
- **Attention.** Someone has to hold the line while the test runs and resist
  "just this once" exceptions.

## Can your volume answer the question?

A holdout can only show a difference that is large relative to the noise. With a
small number of conversions in each group, a real effect and a random swing look
the same. Before starting, ask the plain version of the question: if the ads
were adding a meaningful share of conversions, would the gap between the two
groups be big enough to see with the conversions I actually get? If the honest
answer is "probably not", the test will return "cannot tell" and cost money to
do so.

Tune the threshold to your situation. As a rough convention, if each group would
see only a handful of conversions in the test window, choose a cheaper method
below.

## Cheaper options when a holdout is out of reach

These are weaker and should be labelled weaker:

- **A planned spend change** in a defined area or time, compared with a similar
  area or time that stayed flat. Weaker than random assignment because the
  comparison group differs for other reasons.
- **Pausing a single campaign** and watching total conversions, not the
  campaign's own. Only informative if nothing else changed.
- **A platform's own lift study,** see `platform-lift-readout`.

State the limit of each in the writeup. A weak method honestly labelled is
useful; one presented as proof is not.

## When not to bother

If the channel is a small share of spend, if the decision is cheap to reverse,
or if reported and backend numbers already agree closely, a holdout is probably
not the best use of the next month.

## Output

The decision it would inform, with the action for each outcome. The estimated
cost in lost sales and time. Whether volume can answer the question, in plain
words. Go, no-go, or a named cheaper method with its stated weakness.

## What this does not cover

How to build the test, see `holdout-design-small-budget`. Checking platform
numbers against your own records, which is a reconciliation job and not an
incrementality one.
