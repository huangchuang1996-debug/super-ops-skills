---
name: mmm-lite-sanity
description: Sanity-check a marketing mix model or regression-based channel estimate without building one. Use when a vendor, analyst or tool presents per-channel return from a mix model, or when deciding whether your data can support one.
---

# Sanity checks for a mix model you did not build

A marketing mix model estimates each channel's contribution from how sales moved
as spend moved. It can be useful and it can produce precise-looking nonsense.
This skill is for the person who has to decide whether to believe one.

## First: can your data support one at all?

A model learns from variation. It needs spend in each channel to have gone up and
down, independently of the others, over a long enough history. It struggles
when:

- **Channels moved together.** If every channel was raised in the same months, the
  model cannot separate them, and its split is arbitrary.
- **Spend barely changed.** A channel held flat for a year teaches the model
  nothing about that channel.
- **History is short,** or a lot changed in it: pricing, product, tracking.
- **Volume is thin.** Weekly outcomes made of a few conversions are mostly noise.

If these apply, say the data cannot support a per-channel answer and stop.

## Ask what it was calibrated against

An uncalibrated model gives plausible numbers that disagree with experiments. A
better one is checked against real lift tests. Ask: did the model's estimates
for any channel get compared with a holdout or lift study? If yes, how close? If
never, treat the channel numbers as hypotheses to test, not facts.

## Check the signs and the shapes

- **A channel with negative return** usually means the model is confused, not
  that the ads hurt. Investigate before acting on it.
- **Implausibly high returns** for brand or retargeting are common, because those
  channels are present when buyers are already likely to purchase.
- **Saturation curves** should flatten at high spend. A straight line at any
  spend is a warning.
- **Delays.** Check the assumed lag between spend and effect against what you know
  about your buying cycle.

## Look at the uncertainty

A responsible output has ranges. If the vendor gives one number per channel with
no interval, ask for the interval. If the ranges for two channels overlap
heavily, the model has not told you which is better, whatever the ranking says.

## Beware the story that arrives with it

Models often confirm what the sponsor hoped. Ask what result would have
disappointed the builder, and whether you would have been shown it. Ask what
variables are in the model and what was left out: promotions, pricing,
seasonality and competitor activity all drive sales, and omitting them hands
their effect to the channels.

## Use it for direction, then test the big call

Even a good model is a guide to which questions to test. If it says to move a
large share of budget, run an experiment on that move before committing. See
`holdout-or-not`.

## Output

Whether the data can support the model, with the specific reasons. Whether it was
calibrated and against what. Sign and shape checks that passed or failed. The
uncertainty on the channels that matter. The decision it can and cannot support,
and the experiment to run before any large reallocation.

## What this does not cover

Building a model, choosing a library, or tuning priors. Those are modelling
tasks; this is the buyer's checklist.
