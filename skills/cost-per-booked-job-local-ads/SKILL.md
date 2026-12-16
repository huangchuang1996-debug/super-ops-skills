---
name: cost-per-booked-job-local-ads
description: Works out what a local business pays for one CRM-confirmed booked job, per ad channel and blended, with the cost_per_job.py helper, the T01 volume floor and a gross-profit check, and gives small accounts a 90-day pooled path. Use when someone types "what does a booked job cost us", "cost per booked job by channel", "Google or Meta, which books jobs cheaper", or "cost per appointment". Not for booked rate by campaign; use lead-to-booked-by-campaign-local-ads.
---

# Cost Per Booked Job

## Use this skill when

A clinic, trade business, or real estate team needs the cost of one booked job per channel, counted from the CRM or booking system. This skill divides channel spend by booked jobs for matching dates. It applies T01 as a volume floor, compares the cost with the gross profit of one job (T06), and shows which channel carries the blended number.

Common requests:

- "What does a booked job cost us?"
- "Cost per booked job by channel for last quarter."
- "Google or Meta, which books jobs cheaper?"
- "What do we pay for one appointment?"

Send these jobs to another skill:

- Booked rate of leads by campaign: `lead-to-booked-by-campaign-local-ads`.
- Platform and CRM disagree on lead counts: `ad-platform-vs-crm-lead-check-local-ads`.
- Brand and non-brand reporting: `brand-vs-non-brand-split-local-ads`.
- A budget decision: `scale-or-hold-decision-local-ads`.

## Required input

Work from pasted exports and screenshots. No live account access is needed. If an input is missing, stop that finding, name the missing input, return `needs_data`, and do not estimate. A count below a volume floor returns `needs_data` (T01).

### Required

- CSV with columns `channel`, `spend`, `booked_jobs`. Booked jobs come from the CRM or booking system for the same dates as spend.
- Date range, currency, and whether spend includes tax.
- Your definition of a booked job: a kept or booked appointment (clinic), a booked job or estimate visit (home services), a booked viewing or signed listing (real estate), or a signed engagement or a held consultation (law firm). Keep it fixed.
- Count of booked jobs whose source is unknown.
- What a "Google" or "Facebook" referral source means in the CRM: paid ads only, or also Business Profile, organic search, or organic social. Ask the owner. If it also covers non-paid leads, put those jobs on a separate `google_mixed` or `facebook_mixed` row. Any channel name ending in `mixed` is kept out of every paid line, out of `blended_media`, and out of the T08 share, and prints on a `mixed:` line. Blended cost then uses paid-attributed and unattributed jobs, without mixed rows, so it can overstate the true cost. Say so beside the number.
- With no lead CRM, such as a clinic with booking software only, build the paid rows from the paid-rows recipe in `../local-ads-shared/references/getting-your-data.md`: booked calls tagged on the Google Ads tracking numbers plus booked website forms with a `gclid` or paid UTM for `google_ads`, and the rows marked booked in the Meta lead download for `meta_leadform`. Practice-software Google and Facebook counts go on the mixed rows, and only for jobs not already on a paid row.

### Optional

- Gross profit of one job after job costs, passed as `--gross-profit-per-job`. For a clinic that sells a course of treatment, state the window you used, such as the first visit or 12 months.
- Non-media cost such as agency fee, call tracking, or contractor time, passed as `--extra-cost`.
- A `date` column per row, for small accounts (T07).
- A `job_value` column: the total CRM value of the booked jobs in each row. Use it when one channel books cheap jobs and another books large ones, since cost per booked job treats them the same.

Export route:

1. In Google Ads, export cost per campaign for the date range.
2. In Meta Ads Manager, export amount spent per campaign for the same dates.
3. From the CRM or booking system, count booked jobs for the same dates by source or campaign. Ask what each referral source label covers before you map it to a paid channel.
4. Map campaigns to channel names and build the CSV.

Build the helper CSV from the raw exports you were given. Show the CSV to the owner and ask for a yes before you run the helper, unless `client_profile.md` has a dated column mapping and the export headers match it. Then say which mapping you used and run the helper.

See `../local-ads-shared/references/getting-your-data.md`.

## Analysis workflow

Read `../local-ads-shared/references/thresholds.md` before step 1.

1. State date range, currency, tax treatment, and the booked-job definition. If spend and job dates or currencies differ, stop with `needs_data`.
2. Confirm every job count comes from the CRM or booking system. A platform conversion, a form fill, and a call are never a booked job.
3. Add unknown-source jobs as an `unattributed` row with zero spend. Never spread them across channels. Its helper row prints `n/a`, since a cost has no meaning there. Unattributed jobs stay in `blended_media`, the headline. With no lead CRM, patients who list no source are not ad jobs, so they go on a row ending in `mixed`, such as `nosource_mixed`, and never on `unattributed`. Jobs from referral, repeat, organic, Google Business Profile, or direct sources are not paid media. List them as their own rows. Helper output keeps them out of every paid line and prints them on a `non_paid:` line. Jobs from a mixed CRM source go on a row ending in `mixed`, such as `google_mixed`, and print on a `mixed:` line. They are not counted as paid, so a blended cost and its T06 verdict rest on paid-attributed and unattributed jobs, without mixed rows, and the helper's `mixed:` line says that. If such a row also carries spend, the helper prints a `non_paid_spend_ignored:` line: that spend is in no paid line, so move it to a paid channel row if it was ad spend. With no CRM, build the paid rows with the paid-rows recipe in `getting-your-data.md`, and read the `mixed_bound:` range as a best case, not as true bounds. Add other names with `--non-paid-channels`.
4. Run the helper:
   `python3 "<skill-dir>/../local-ads-shared/scripts/cost_per_job.py" "<absolute path to your CSV>" --extra-cost 1800 --gross-profit-per-job 420`
   Drop `--extra-cost` or `--gross-profit-per-job` when that figure was not supplied.
5. Read each channel's cost per booked job and its T01 label. A line labelled `insufficient_volume` returns `needs_data` under T01: show its arithmetic, and do not rank it or estimate it.
6. A small account should expect most channels to fail T01, so this step is the default path, not a rescue: small account mode (T07). Add a `date` column, then add `--window-days 90`, `--as-of <export date>`, and one `--pool name=channel_a,channel_b` per group of the same platform and intent. Name pool members with the platform first, such as `google_search_nonbrand_plumbing` and `google_search_nonbrand_drains`, or `meta_leadform_roofing` and `meta_leadform_gutters`. Exclude brand from Performance Max before pooling it with non-brand. Never pool retargeting or remarketing with prospecting. Helper logic reads the first word of each name as the platform and refuses a pool that mixes platforms, mixes brand with non-brand, or mixes retargeting with prospecting. A pooled line cannot be split back out. If it still falls below T01, it stays `needs_data`.
7. Compare each cost with gross profit per job (T06). Read the helper's `ok`, `review`, or `hold` label. A clinic with a long course of treatment should state the gross profit window before this step.
8. Compare share of booked jobs with share of spend. A channel carries the blend when its job share exceeds its spend share by at least the T08 margin. Report that channel on its own line.
9. Apply T09. When brand campaigns hold the T09 share of booked jobs, route to `brand-vs-non-brand-split-local-ads`.
10. Apply T08 to the `unattributed` row. At or above its share, per-channel lines are provisional.
11. Fill the decision table and route each open question.

## Decision rules

Thresholds live in `../local-ads-shared/references/thresholds.md`.

Script contract:
- Inputs are the CSV path, optional `--extra-cost`, `--gross-profit-per-job`, `--window-days`, `--as-of`, `--row-days` (7 for weekly rows dated by their first day), `--us-dates`, `--decimal-comma`, `--non-paid-channels`, and `--pool` (repeatable).
- Required columns are `channel`, `spend`, `booked_jobs`, and several rows per channel are summed.
- An optional `job_value` column adds a table of value per booked job and spend per 1 of value for each channel, followed by a `job_value_note:` line. That value is the CRM figure you supplied, not gross profit, so read it beside cost per booked job and not as a replacement for T06. A blank `job_value` on a row with booked jobs counts as 0 and is listed on a `blank_job_value:` line.
- Headers are case-insensitive, and a comma or semicolon delimiter is detected. Money may carry thousands commas, spaces, and a currency symbol or code. A blank cell, `NaN`, `--`, or a European decimal comma without the flag exits with code 2, and a column error lists the headers found.
- A channel with zero booked jobs prints `n/a`, never 0. A row with zero spend and booked jobs prints `n/a` and the label `unattributed`. A blank channel is read as `unattributed`.
- A channel whose name ends in `mixed` prints on a `mixed:` line and is kept out of every paid line and out of `blended_media`. When there is paid spend, the `mixed:` line is followed by a `mixed_bound:` line: the best case if every mixed job came from ads, and a warning that `blended_media` is the other end only if every `unattributed` job also came from a paid click.
- When the file starts after the window start, a `coverage_note:` line says the window is partial.

| Row label | Meaning | Verdict | Next step |
|---|---|---|---|
| `ok` | Channel meets the T01 floor | `confirmed` as arithmetic | Compare with gross profit and share of spend |
| `insufficient_volume` | Channel sits below the T01 floor | `needs_data`, arithmetic only | Widen the window or use T07 before comparing |
| `no_booked_jobs` | Zero booked jobs, cost prints `n/a` | `needs_data` | Check the CRM source join first |
| `unattributed` | Zero-spend row for jobs with no known source | `needs_data` for its cost | Apply T08, then `utm-and-click-id-check-local-ads` |
| mixed row | Jobs from a CRM source that holds ads and non-paid leads, or patients with no source | Not counted as paid; blended cost is `likely` an overstatement | Use the paid-rows recipe (tagged booked calls, the Meta lead download), or ask the front desk or CRM owner for a paid-only split, or start capturing source. Until then report the paid per-channel costs as the ceiling and the `mixed_bound:` best case as the floor. `blended_media` is the other end only if every `unattributed` job came from a paid click |
| `pooled` | Same-platform, same-intent channels summed under T07, at or above T01 | `confirmed` as arithmetic | Report as one line |

| T06 verdict | Meaning | Verdict | Next step |
|---|---|---|---|
| `ok` | Cost is under half of gross profit per job | `confirmed` | Keep watching |
| `review` | Cost is at least half of gross profit per job | `likely` margin pressure | Review the channel before any increase |
| `hold` | Cost is at least the gross profit per job | `hold` for scaling | `scale-or-hold-decision-local-ads` |
| `needs_data` | Below T01, or no gross profit supplied | `needs_data` | Supply the missing figure |

| Pattern | Verdict | Next step |
|---|---|---|
| Spend and job dates or currency differ | `needs_data` | Re-export matched windows |
| Job counts come from an ad platform | `needs_data` | Replace with CRM counts |
| One campaign alone, below T01 even after the T07 window, and no pool partner | `needs_data` for its cost | Say so plainly, and name what the owner can do: keep running until it reaches the floor, or read the campaign by its booked rate from the lead download (`meta-lead-form-quality-check-local-ads`), which needs only T03 valid leads. Show the cost as arithmetic only |
| Brand holds the T09 share of booked jobs | `likely` that the blend hides costlier lines | `brand-vs-non-brand-split-local-ads` |
| Unattributed jobs reach the T08 share | `needs_data` for ranking | `utm-and-click-id-check-local-ads` |
| Question moves to spending more | `hold` until the gates pass | `scale-or-hold-decision-local-ads` |

Cost from matched CRM data is `confirmed` arithmetic. Any reason one channel costs more stays `hypothesis` until evidence supports it.

Industry notes. A drain clearance or a cleaning visit books in a day, so a 30-day window is usually enough. An implant consultation, a roof replacement, or a house listing can take weeks to months, so use a longer window or the T07 pooled path, and say which date you counted jobs by. Real estate teams should count a booked viewing or a signed listing, and say which one. A law firm should count a booked consultation as the booked event and say so. A case is often signed weeks later, so state the window and use the `job_value` column only if the CRM holds a value for signed cases. A med spa should count a booked consultation or a booked first treatment, say which one, and state the gross profit window for a course of treatments.

## Output format

Use labels and tags from `../local-ads-shared/references/output-standard.md`.

```markdown
## Cost per booked job: [account], [currency], [dates], tax [included/excluded]
Job source: [CRM or booking system] | Booked job means: [definition] | Unattributed: [count]
Command run: [exact command]

### Per channel
| Channel | Spend | Booked jobs | Cost per booked job | Share of spend | Share of booked | T01 label | T06 verdict |
|---|---|---|---|---|---|---|---|

Headline blended media (`blended_media`): [value] | Blended with extra cost: [value] | Extra cost items: [list] | Non-paid jobs left out: [count]

### Decision table
| Finding | Evidence | Verdict | Severity | Confidence | Business impact | Next step |
|---|---|---|---|---|---|---|

### Data gaps
[missing exports or settings, and the verdict each would firm up]

### Approval-ready recommendation
[one action, its owner, and its prerequisite]
```

## Practical example

Illustrative only: numbers come from the synthetic sample `../local-ads-shared/examples/data/cost_by_channel.csv`, with 1800 of made-up extra cost and a made-up gross profit of 420 per job.

```text
channel	spend	booked_jobs	cost_per_booked_job	share_of_spend	share_of_booked	T01_label	cost_vs_gross_profit	T06_verdict
google_search_nonbrand	9600.00	38	252.63	52.7%	46.3%	ok	60.2%	review
google_search_brand	1400.00	24	58.33	7.7%	29.3%	ok	13.9%	ok
google_pmax	3000.00	9	333.33	16.5%	11.0%	insufficient_volume	n/a	needs_data
meta_lead_form	4200.00	11	381.82	23.1%	13.4%	insufficient_volume	n/a	needs_data
blended_media	18200.00	82	221.95	100.0%	100.0%	ok	52.8%	review
blended_with_extra_cost	20000.00	82	243.90	-	-	ok	58.1%	review
T08_carrier:	carries the blend: google_search_brand (21.6 points). Share of booked jobs beats share of spend by the T08 margin. Report it on its own line.
read:	Cost per booked job uses jobs booked in the CRM or booking system. Platform conversions are not booked jobs.
```

Google non-brand search has 38 booked jobs, over the T01 floor, at 252.63 each. That is 60.2% of gross profit, above the T06 review line, so it returns `review`. Performance Max has 9 booked jobs and Meta has 11. Both are under T01, so they return `needs_data` and their costs stay arithmetic. Brand holds 29.3% of booked jobs on 7.7% of spend, a gap of 21.6 points. That is above the T08 blend-carrier margin, so brand carries the blend and lowers the headline. It is under the T09 share, so the split is a note rather than a rule, but route it to `brand-vs-non-brand-split-local-ads` before anyone reads 221.95 as the cost of a new customer. Extra cost lifts the blend from 221.95 to 243.90, which is 58.1% of gross profit. Recommendation: do not scale on the blend. Review non-brand search first. Rerun the two thin channels over 90 days under T07 before comparing them, and never pool them with each other, since they sit on different platforms.

## Common failure modes

- Counting platform conversions, calls, or form fills as booked jobs.
- Printing 0 for a channel with no booked jobs.
- Spreading unattributed jobs across channels by spend share.
- Ranking channels on a line labelled `insufficient_volume`.
- Quoting the blended number while brand carries most jobs.
- Mixing dates, currencies, or tax treatment between spend and the CRM.
- Using revenue where gross profit belongs.

## Route to next

Booked rate by campaign: `lead-to-booked-by-campaign-local-ads`. Platform versus CRM gap: `ad-platform-vs-crm-lead-check-local-ads`. Brand blend: `brand-vs-non-brand-split-local-ads`. Missing source on leads: `utm-and-click-id-check-local-ads`. Budget decision: `scale-or-hold-decision-local-ads`.

## Guardrails

- Never change a live account, budget, bid, tag, page, price, or form.
- Never invent numbers. Missing data becomes `needs_data`.
- End in an approval-ready recommendation for a named human decision.
- Never use a platform-reported conversion as a booked job.
- Never present an `insufficient_volume` line as a finding.
- Never present cost per booked job as profit.
- Never request or echo customer names, emails, or phone numbers. Ask for them removed before per-customer rows are pasted.
- If the account is ecommerce or SaaS rather than local lead generation, say so and stop.
