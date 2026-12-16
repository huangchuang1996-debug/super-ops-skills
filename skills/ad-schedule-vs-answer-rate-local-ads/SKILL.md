---
name: ad-schedule-vs-answer-rate-local-ads
description: Finds the hours of the day or week when ads bring calls that nobody answers, by matching spend and answered calls per time bucket, with the schedule_answer.py helper and the T21 and T23 thresholds. Use when someone types "when should ads run", "ad schedule vs answer rate", "ads running when nobody picks up", or "which hours waste calls". Not for call length or campaign quality; use call-quality-by-campaign-local-ads.
---

# Ad Schedule vs Answer Rate

## Use this skill when

A local business pays for calls all day, yet the phone is staffed only part of the day. This skill puts spend and answered calls side by side per hour block or day part, flags blocks with low answer rates, and reports how much of the spend sits in those blocks (T23). It never recommends switching ads off by itself, because the fix is often staffing or routing.

Common requests:

- "When should ads run?"
- "Ad schedule versus answer rate."
- "Ads are running when nobody picks up."
- "Which hours waste calls?"

Send these jobs to another skill:

- Call length and answered rate by campaign: `call-quality-by-campaign-local-ads`.
- Whether call tracking is right: `call-tracking-audit-local-ads`.
- Budget decisions: `scale-or-hold-decision-local-ads`.
- Spend outside the service area: `service-area-spend-check-local-ads`.

## Required input

Work from pasted exports and screenshots. No live account access is needed. If an input is missing, stop that finding, name the missing input, return `needs_data`, and do not estimate. A count below a volume floor returns `needs_data` (T01).

### Required

- CSV with columns `bucket`, `spend`, `calls`, `answered`. A bucket is an hour, a day part, or a weekday and hour, written the same way on every row, such as `08-10` or `Sat 18`.
- Date range and time zone of both the ad spend and the call log.
- Hours the phone is staffed, and whether calls go to voicemail or an answering service outside them.

### Optional

- Campaigns in scope, if the export covers only some.
- Whether the business offers an emergency or after-hours service.

Export route:

1. In Google Ads, export cost by hour of day for the date range, using the account time zone.
2. From the call tracking tool, export calls with the start hour and answered status, in the same time zone.
3. Sum calls and answered calls per bucket, and merge with spend into one CSV.
4. Remove caller numbers before pasting.

Build the helper CSV from the raw exports you were given. Show the CSV to the owner and ask for a yes before you run the helper, unless `client_profile.md` has a dated column mapping and the export headers match it. Then say which mapping you used and run the helper.

See `../local-ads-shared/references/getting-your-data.md`.

## Analysis workflow

Read `../local-ads-shared/references/thresholds.md` before step 1.

1. State the date range, the time zone of each export, and the opening hours. If time zones differ, stop with `needs_data`.
2. Run the helper:
   `python3 "<skill-dir>/../local-ads-shared/scripts/schedule_answer.py" "<absolute path to your hour blocks CSV>"`
3. Read each bucket. A bucket below the T23 call minimum is `insufficient_volume`, and its answered rate is arithmetic only.
4. Read `low_answer`: a bucket at or above the T23 call minimum with an answered rate under the T21 floor.
5. Read `low_answer_spend_share` and `T23_verdict`. At or above the T23 share, the verdict is `schedule_leak`. When no bucket holds enough calls, the verdict is `needs_data`.
6. Look at the cause before the cure. A low answer rate may come from the front desk at lunch, a routing rule, or no cover after closing. Ads running in those hours are only the symptom.
7. List options for the owner, ranked by effort: cover the phone, add an answering service or a call-back form, or exclude those hours from the schedule. Check the bidding strategy on the current campaign screen. Under Smart Bidding, such as target CPA or target ROAS, the platform sets bids itself, so offer only cover, routing, an answering service, or excluding the hours. Mention bid reductions only for Manual CPC bidding, and only after you confirm the control exists on the screen. Each option is a decision for a named human.
8. If the business sells emergency work, do not recommend cutting its busiest night hours until answering is solved.
9. Fill the decision table. Name what you could not see, such as chat or form leads at the same hours.

## Decision rules

Thresholds live in `../local-ads-shared/references/thresholds.md`.

Script contract: one input, the CSV path. Required columns are `bucket`, `spend`, `calls`, `answered`. Several rows per bucket are summed. An answered count above the calls count exits with code 2. Output has a bucket table, `spend_in_judged_buckets:`, `low_answer_spend_share:`, `T23_verdict:`, and `read:`.

| Bucket label | Meaning | Verdict | Next step |
|---|---|---|---|
| `ok` | At or above the T21 floor with enough calls | `confirmed` as arithmetic | None |
| `low_answer` | Under the T21 floor with enough calls | `confirmed` as a handling gap | Fix cover before changing ads |
| `insufficient_volume` | Too few calls in the bucket (T23) | `needs_data` | Widen the window |

| T23 verdict | Meaning | Verdict | Next step |
|---|---|---|---|
| `schedule_leak` | Low-answer spend is at or above the T23 share | `likely` wasted spend | Choose between cover, routing, or the schedule |
| `within_limit` | Low-answer spend is under the T23 share | `monitor` | Recheck next period |
| `needs_data` | No bucket has enough calls | `needs_data` | Widen the window or use T07 |

| Pattern | Verdict | Next step |
|---|---|---|
| Low answer only after closing | `likely` no cover | Add an answering service or a call-back form |
| Low answer at lunch and at opening | `likely` front desk busy | Change routing or staffing |
| Low answer at every hour | `likely` routing or number problem | `call-tracking-audit-local-ads` |
| Emergency trade, night hours low | `possible` revenue risk if cut | Fix answering first |
| Calls fine, few booked jobs | `possible` | `lead-to-booked-by-campaign-local-ads` |

## Output format

Use labels and tags from `../local-ads-shared/references/output-standard.md`.

```markdown
## Ad schedule vs answer rate: [account], [dates], [time zone]
Staffed hours: [text] | Outside hours: [voicemail / service / unknown]
Command run: [exact command]

### Per bucket
| Bucket | Spend | Share of spend | Calls | Answered | Answered rate | Label |
|---|---|---|---|---|---|---|

Low-answer spend share: [value] | T23 verdict: [value]

### Decision table
| Finding | Evidence | Verdict | Severity | Confidence | Business impact | Next step |
|---|---|---|---|---|---|---|

### Data gaps
[missing exports and the verdict each would firm up]
```

## Practical example

Illustrative only: numbers come from the synthetic sample `../local-ads-shared/examples/data/hour_blocks.csv`.

```text
bucket	spend	share_of_spend	calls	answered	answered_rate	label
06-08	300.00	5.0%	18	6	33.3%	insufficient_volume
08-10	900.00	15.0%	52	44	84.6%	ok
10-12	1000.00	16.7%	55	49	89.1%	ok
12-14	800.00	13.3%	40	33	82.5%	ok
14-16	900.00	15.0%	44	37	84.1%	ok
16-18	850.00	14.2%	41	35	85.4%	ok
18-20	700.00	11.7%	30	14	46.7%	low_answer
20-22	550.00	9.2%	22	6	27.3%	low_answer
spend_in_judged_buckets:	95.0%
low_answer_spend_share:	20.8%
T23_verdict:	schedule_leak
read:	Low answer is a staffing or routing signal. Check call routing and opening hours before cutting ad hours.
```

Two evening blocks, 18-20 and 20-22, answered 46.7% and 27.3% of calls, under the T21 floor. Together they hold 20.8% of spend, over the T23 line, so the verdict is `schedule_leak`. Block 06-08 has 18 calls, below the T23 call minimum, so it stays `needs_data`. Recommendation: ask who covers the phone after 18:00. Offer the owner these options: staff or route the phone, add a call-back form or an answering service, or exclude the evening hours. Any ad schedule change is `approval_needed`.

## Common failure modes

- Cutting ad hours before checking who answers the phone.
- Mixing time zones between the ad export and the call log.
- Judging a bucket below the T23 call minimum.
- Turning off emergency hours on a trade that earns its money at night.
- Reading an answered rate as lead quality.

## Route to next

Call quality: `call-quality-by-campaign-local-ads`. Call tracking: `call-tracking-audit-local-ads`. Budget: `scale-or-hold-decision-local-ads`. Area spend: `service-area-spend-check-local-ads`.

## Guardrails

- Never change a live account, budget, bid, tag, page, price, or form.
- Never invent numbers. Missing data becomes `needs_data`.
- End in an approval-ready recommendation for a named human decision.
- Never change an ad schedule or bid adjustment.
- Never recommend cutting hours without asking who answers the phone.
- Never judge a bucket below the volume floor.
- Never request or echo customer names, emails, or phone numbers. Ask for them removed before per-customer rows are pasted.
- If the account is ecommerce or SaaS rather than local lead generation, say so and stop.
