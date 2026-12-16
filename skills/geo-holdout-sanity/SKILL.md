---
name: geo-holdout-sanity
description: Check a region-based holdout for the problems that quietly ruin it. Use when ads are switched off or reduced in some regions and left on in others to measure lift, or when someone proposes comparing one region with another.
---

# Sanity checks for a region-based holdout

Splitting by region is the usual route when you cannot randomise people. It is
also easy to get wrong in ways that produce confident, false answers. Check each
of these before believing the result.

## One region versus one region is an anecdote

Two regions will differ for reasons unrelated to the ads. A single pair tells
you how those two regions behaved, not what the ads did. Use several regions in
each group, so that one odd region does not decide the answer. Where you only
have two, label the result as indicative and expect to be wrong.

## Match on the past, not on size

Pair or group regions by how they behaved before the test: the level and the
trend in the outcome you care about, over a period long enough to include a
normal cycle. Matching on population or revenue alone can leave two groups with
different trends, and a trend difference looks exactly like a lift.

Check that the groups tracked each other in the pre-period. If they did not,
fix the groups before starting, not after.

## Watch the borders

People cross regional lines: they commute, travel and share devices, and
platforms locate them imperfectly. Exposure leaks from exposed regions into held
out ones. Leakage makes the held-out group look better than it should, which
shrinks the measured lift, so a small result may understate the true effect.

Where you can, prefer holdout regions that are not neighbours of heavy-spend
regions, and be cautious with metropolitan areas that straddle a boundary.

## Know what else varies by region

Local promotions, stock, store openings, weather, local competitors, and
differences in sales channels all move by region. List what you know about
differing between your groups. If something regional changed mid-test, the
result carries that change.

## Other channels do not respect your split

Email, organic, partnerships and offline spend may be running at different
levels in different regions. If they are skewed toward the exposed regions, the
lift is partly theirs. Keep other activity even across the groups, or record
where it was not.

## Scale and what it cannot tell you

A region test measures the effect of the ads at the spend level you tested, in
the regions you tested. Do not assume the same effect at double the spend, or
in a different market. Extrapolate cautiously and in writing.

## Read the result as a range

A single point estimate from a modest test is false precision. State a plausible
range, not one number, and say which end the decision would still hold at. If
the decision flips inside the range, the test did not answer the question, and
you should say that rather than pick a side.

## Output

The regions in each group and how they were matched. The pre-period check. Known
leakage risks. Known regional differences and mid-test changes. The result as a
range with the decision it supports, or an explicit statement that it does not.

## What this does not cover

Deciding whether to run the test, see `holdout-or-not`. Overall design, see
`holdout-design-small-budget`.
