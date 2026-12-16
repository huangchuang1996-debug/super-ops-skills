---
name: platform-lift-readout
description: Read a lift or incrementality study run by an ad platform's own tooling. Use when a platform offers a conversion-lift study, when a rep presents lift results, or when deciding whether to trust one.
---

# Reading a platform's own lift study

Platforms offer experiments that hold out a random share of people and compare
them with the exposed group. Done properly this is real evidence, because the
platform controls assignment in a way you cannot. It is also the platform
grading its own homework, so read it with care.

## What it can and cannot show

**Can show:** how many more conversions the exposed group produced than the
held-out group, in that campaign, window and population, as measured by whatever
conversion events the platform could see.

**Cannot show:** conversions the platform could not see, effects beyond the
window, effects on other channels, or what would happen at a different spend.
Read the result as being about exactly what was tested.

## Questions to ask of the result

1. **What counted as a conversion?** If it is the platform's own pixel or API
   events, lift is only as good as that tracking. Check it against your backend
   for the same period.
2. **How long was the window?** A short test misses delayed purchases and
   flatters fast, impulsive ones.
3. **How big was the holdout and how many conversions are behind the result?**
   A wide uncertainty range means the lift could be much smaller or larger than
   the headline.
4. **Was the test undisturbed?** Changes to budget, creative or audience in the
   middle weaken it.
5. **Who set the question up?** A test built around the campaign most likely to
   look good will do so.

## Read the range, not the headline

A result should come with an uncertainty range. The honest summary is the range,
and the decision should hold at the unfavourable end, not only the favourable
one. A headline "lift" quoted without its range is a marketing sentence.

## Separate lift from reported return

Platform-reported return counts every conversion it can attribute, including
people who would have bought anyway. Lift counts only the extra ones. The
relationship between the two tells you how much of the reported figure is
caused:

- If lift is close to the reported conversions, attribution was fairly honest.
- If lift is a small fraction, most reported conversions were people already
  heading to you, and budget based on the reported figure is overstated.

Express the reported return as a share of what the test supports, and carry that
share into any budget model.

## One test is one data point

A lift study describes a campaign at a moment. Audiences, creative and
competition change. Treat a result as a calibration to apply with judgment, and
repeat when something major changes or the decision is large.

## Be wary of requirements and results that suit the seller

Minimum spend or volume requirements exist, and they vary and change, so check
the live documentation. A study you cannot afford to power is not evidence, and
a study designed for a result is not either.

## Output

What was measured and in what window. The lift with its range and the number of
conversions behind it. The comparison with reported conversions. What the result
cannot tell you. The decision it supports at the unfavourable end of the range.

## What this does not cover

Running your own holdout when the platform's does not apply, see
`holdout-design-small-budget`. Checking tracking accuracy, which is an
instrumentation task.
