---
name: holdout-design-small-budget
description: Design a holdout test on a modest budget without a data science team. Use after deciding a holdout is worth running, when choosing the unit, the size of the held-out group, the duration and the rule for reading the result.
---

# Designing a holdout on a small budget

The design choices that decide whether a holdout can be believed are few and
mostly about avoiding contamination. This is the practical set.

## 1. Choose the unit that cannot leak

The unit is what gets assigned to see or not see ads: individual people,
households, regions, or time periods.

- **People or accounts,** when the platform can randomise them. Cleanest, and
  usually only available through the platform's own tooling.
- **Regions,** when you cannot control individuals. Workable, with the border and
  matching issues in `geo-holdout-sanity`.
- **Time,** on for a period and off for another. The weakest. Anything that
  changes between the periods, such as season, promotions or news, lands in your
  result.

Prefer the strongest unit you can operate. Say which you chose and why.

## 2. Assign before you look

Assignment must not depend on past performance or on anyone's preference. If
the held-out group is hand-picked, it will differ from the exposed group in the
ways that guided the choice. Use a random or documented rule and write it down
before the test.

## 3. Size the held-out group for the decision

A larger holdout gives a more readable result and costs more lost sales. A very
small one is cheap and unreadable. Pick the smallest group that can show the
size of effect your decision cares about, using your own conversion volume. If
you cannot get there, go back to `holdout-or-not`.

## 4. Run it long enough, once

Cover at least one full buying cycle for your product, plus any weekly rhythm.
Stopping early because the early gap looks good is the most common way to get a
false result. Fix the end date in advance and do not move it.

## 5. Freeze everything else

During the test, avoid changes to budgets, creative, audiences, pricing, email
cadence or other channels in the affected groups. Anything that changes unevenly
between groups is a confounder. If something unavoidable changes, record the
date and what it touched.

## 6. Decide how you will read it, in advance

Write down: the outcome measured (a backend count, not a platform report), the
comparison (exposed versus held out, per unit), and the result that would lead
to each decision. Reading the result without this invites choosing the framing
that flatters the preferred answer.

## 7. Check the groups were alike

Compare the two groups on the period before the test. If they already differed
on conversions per unit, the later gap partly reflects that. A matched or
adjusted comparison helps, and an unexplained pre-gap is a reason to distrust
the result.

## Output

Unit and why. Assignment rule. Group sizes and the reasoning. Start and end
dates. What is frozen. The outcome source. The pre-written decision rule. The
pre-period check.

## What this does not cover

Power calculations and formal statistics; this is a design checklist, and a
statistician should check anything that will drive a large budget decision.
Region-specific issues, see `geo-holdout-sanity`.
