---
name: reactivation-economics
description: Work out what winning a customer back is actually worth, and whether reactivation spend beats acquisition spend. Use before funding a winback campaign, or when deciding between retention and acquisition budget.
---

> Local-life mapping (cross-parallel line 1nq, data-experiment round 19, MadalaVijay/retention-ops-skills, MIT):
> The original is subscription-framed; this library takes only its winback-economics arithmetic. Term mapping: subscription/renewal -> membership / stored-value / multi-visit-card expiry and renewal; failed payment -> stored-value auto-renewal or membership deduction failure; churned customer -> dormant customer (visit interval beyond the store norm); reactivation -> second visit.
> Division of labour with installed skills: `retention-diagnosis` diagnoses, `churn-early-warning` warns, `incrementality-ledger` books incrementality; this skill only answers "is winback spend worth it, per segment". It does not answer "who to contact, when" (that is recall timing and touch layers).
> Any recall action itself needs item-by-item user approval; no auto-messaging, no auto-coupons.


# Reactivation economics

"Winning back a customer is cheaper than acquiring a new one" is repeated as a
law. It is sometimes true. Whether it is true for you is arithmetic, and the
arithmetic is rarely done.

## Compare like with like

Put the two side by side on the same definitions:

| | Acquisition | Reactivation |
|---|---|---|
| Cost | Media plus sales effort per new customer | Campaign cost plus effort per returned customer |
| Conversion base | People who have never bought | People who already left once |
| Expected tenure | Your normal cohort | **Usually shorter** |
| Value per period | Standard | Often lower if a discount brought them back |

The two rows people skip are the last two, and they are what decide it.

## Returned customers usually leave again sooner

Someone who left once has demonstrated they will. Unless the reason they left is
genuinely fixed, expect shorter second tenure than your average new customer.

**So do not value a reactivation at full customer lifetime value.** Use the
observed tenure of previously-returned customers if you have it. If you do not,
assume materially shorter and say that you assumed it.

This single correction flips a lot of winback business cases.

## The discount compounds the problem

If a discount brought them back, they return at reduced value *and* shorter
tenure. Multiply those together before calling it cheaper than acquisition.

A winback at a steep discount can easily be worth less than a new customer at
full price even though its headline cost per conversion is lower. Cost per
conversion is the wrong metric here; value per conversion net of cost is the
right one.

## Count the people who would have come back anyway

Some lapsed customers return without being asked. A campaign that reaches them
takes credit for it, and the measured cost per reactivation flatters.

**Hold out a portion of the list.** Do not contact them, and compare return
rates. This is the only way to know whether the campaign caused anything, and it
costs nothing except patience. Below meaningful volume it will not resolve —
say so rather than reporting a number.

## Where reactivation genuinely wins

It is a strong buy in specific conditions, and worth naming them so the decision
is not vibes:

- **Involuntary churn.** Recovering a failed payment is by far the cheapest
  revenue available and is not really reactivation at all
- **A real fix shipped** — the reason they left no longer exists, and you can
  name it
- **Seasonal or cyclical products**, where leaving was never a rejection
- **A lapsed segment with a long prior tenure.** Habit is predictive

It is a weak buy against people who never activated, against unexplained churn,
and whenever the only lever available is price.

## Output

Cost and expected value per reactivation against the same for acquisition, using
observed second-tenure where available and a stated assumption where not. The
holdout design and result if volume supports one. Then the verdict per segment,
which will usually be yes for some and no for most.

## What this does not cover

Which customers to contact — see `winback-segmentation`. And incrementality
beyond a simple holdout, which is a larger measurement question.
