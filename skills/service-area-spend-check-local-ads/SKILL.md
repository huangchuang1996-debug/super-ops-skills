---
name: service-area-spend-check-local-ads
description: Finds ad spend that lands outside the area a local business actually serves, from a location report and an in-area list, with the service_area.py helper and the T20 threshold, and explains the Google and Meta location settings that cause the leak. Use when someone types "ads showing outside my area", "service area spend check", "am I paying for clicks out of town", or "location report check". Not for search term cleanup; use search-term-intent-filter-local-ads.
---

# Service Area Spend Check

## Use this skill when

A local business serves a defined area, and the owner suspects clicks and leads come from outside it. This skill joins a location report to a list of places the business serves, sorts spend into in area, out of area, and unmapped, and applies the T20 threshold.

Common requests:

- "My ads show outside my area."
- "Service area spend check."
- "Am I paying for clicks out of town?"
- "Check my location report."

Send these jobs to another skill:

- Junk search queries such as job seekers: `search-term-intent-filter-local-ads`.
- Out-of-area leads that arrive as Meta form fills: `meta-lead-form-quality-check-local-ads`, where the business counts them as invalid. Fix them in the location setting, which this skill proposes for approval.
- Budget decisions: `scale-or-hold-decision-local-ads`.
- Call handling: `call-quality-by-campaign-local-ads`.

## Required input

Work from pasted exports and screenshots. No live account access is needed. If an input is missing, stop that finding, name the missing input, return `needs_data`, and do not estimate. A count below a volume floor returns `needs_data` (T01).

### Required

- A location report CSV with `location` and `spend`. Optional columns: `clicks`, `leads`, `booked_jobs`.
- An in-area list CSV with one column, `location`. A trailing `*` matches by prefix, such as `SW1*` for postcodes.
- Date range, and the campaigns the report covers.

### Optional

- A screenshot of the campaign location setting, so the check can read the targeting option.
- Meta region or city breakdown, if Meta is in scope.

Export route:

1. In Google Ads, open the location report for the user location view and export the date range.
2. In Meta Ads Manager, use the Breakdown menu and choose By delivery, then Region.
3. List every place you serve, spelled as the report spells it.

Build the helper CSV from the raw exports you were given. Show the CSV to the owner and ask for a yes before you run the helper, unless `client_profile.md` has a dated column mapping and the export headers match it. Then say which mapping you used and run the helper.

See `../local-ads-shared/references/getting-your-data.md`.

## Analysis workflow

Read `../local-ads-shared/references/thresholds.md` before step 1.

1. State the date range, the campaigns, and which report you used (user location or location of interest).
2. Check that the in-area list is complete. A missing suburb will look like a leak.
3. Run the helper:
   `python3 "<skill-dir>/../local-ads-shared/scripts/service_area.py" "<absolute path to your location report CSV>" "<absolute path to your in-area list CSV>"`
4. Read the share of spend in `out_of_area`. At or above the T20 line, the verdict is `area_leak`.
5. Read `unmapped`. Names such as Other or Unknown carry spend that cannot be placed. When unmapped spend alone reaches the T20 line, the verdict is `needs_data`.
6. If the report has booked jobs, read `out_of_area_booked_jobs`. An out-of-area place that still books suggests the in-area list is too tight, so recheck it before cutting.
7. Check the targeting setting in the current interface. In Google Ads, read which location option the campaign uses, such as Presence or interest, or Presence, and what the screen says each option does. A leak under a wider option is often a setting issue. In Meta, open the ad set location and read which location type the current Ads Manager offers and which one is set. Record the exact label you saw, and do not assume what it means.
8. Suggest an exclusion or a setting change only as an approval-ready action. Do not apply it.
9. Fill the decision table.

## Decision rules

Thresholds live in `../local-ads-shared/references/thresholds.md`.

Script contract: two inputs, the location report and the in-area list. Matching ignores case. Output has a class table, `T20_verdict:`, a `top_out_of_area:` block (spend and share, plus leads and booked jobs when the report has those columns), an optional `out_of_area_booked_jobs:` line, and `read:`.

| T20 verdict | Meaning | Verdict | Next step |
|---|---|---|---|
| `area_leak` | Out-of-area spend is at or above the T20 share | `likely` setting or list problem | Review the location setting, then exclusions |
| `within_limit` | Out-of-area spend is under the T20 share | `monitor` | Recheck next period |
| `needs_data` | Unmapped spend alone reaches the T20 share | `needs_data` | Map the unknown places |

| Pattern | Verdict | Next step |
|---|---|---|
| Leak under a wider location option on the current screen | `likely` | Propose the narrower option shown there, for approval |
| Out-of-area place books jobs | `possible` list is incomplete | Add the place or confirm it is out of scope |
| Leak from one or two towns | `confirmed` as spend, `possible` as cause | Propose location exclusions for approval |
| Leads come from outside the area, spend does not | `possible` | Check the location setting in step 7, then `lead-to-booked-by-campaign-local-ads` to see whether those leads book |

Industry notes. A plumber or a cleaner has a true radius, so a leak is waste. A clinic may draw patients from further away for a specialist treatment, so check where booked patients live before excluding. Real estate teams may want buyers from other cities when selling a home, but not when recruiting listings.

## Output format

Use labels and tags from `../local-ads-shared/references/output-standard.md`.

```markdown
## Service area spend: [account], [dates], [campaigns]
Report used: [user location or location of interest] | Location setting: [value or needs_data]
Command run: [exact command]

### Spend by class
| Class | Locations | Spend | Share | Clicks | Leads | Booked jobs |
|---|---|---|---|---|---|---|

T20 verdict: [value] | Top out-of-area places: [list]

### Decision table
| Finding | Evidence | Verdict | Severity | Confidence | Business impact | Next step |
|---|---|---|---|---|---|---|

### Data gaps
[missing exports or settings and the verdict each would firm up]
```

## Practical example

Illustrative only: numbers come from the synthetic samples `../local-ads-shared/examples/data/location_report.csv` and `../local-ads-shared/examples/data/service_area.csv`.

```text
class	locations	spend	share_of_spend	clicks	leads	booked_jobs
in_area	5	6900.00	82.1%	2110	112	44
out_of_area	3	1320.00	15.7%	390	12	1
unmapped	1	180.00	2.1%	50	1	0
total	9	8400.00	100.0%
T20_verdict:	area_leak
top_out_of_area:	location	spend	share_of_spend	leads	booked_jobs
	Millbrook	650.00	7.7%	7	1
	Harborview	420.00	5.0%	3	0
	Fairview	250.00	3.0%	2	0
out_of_area_booked_jobs:	1. Check that the in-area list is complete before treating this spend as waste.
read:	A location report shows where clicks came from, not the location setting. Check whether the campaign targets people in the area only (presence) or also people who show interest in it.
```

Out-of-area places took 1320.00 of 8400.00, 15.7%, over the T20 line, so the verdict is `area_leak`. Millbrook alone took 650.00 and brought 7 leads and 1 booked job. That booked job means the in-area list may be incomplete, and it needs a check before any exclusion. Harborview and Fairview brought 5 leads and no booked jobs for 670.00. Unmapped spend is 2.1%, well under the T20 line. Recommendation: confirm the list, screenshot the location setting, and propose a narrower location option or exclusions for approval.

## Common failure modes

- Treating a missing suburb in the list as a leak.
- Reading the location of interest report as proof of where people are.
- Excluding a place that still books jobs.
- Ignoring unmapped spend.
- Changing location settings without approval.

## Route to next

Search queries: `search-term-intent-filter-local-ads`. Budget: `scale-or-hold-decision-local-ads`. Meta form leads from outside the area: `meta-lead-form-quality-check-local-ads`. Calls: `call-quality-by-campaign-local-ads`.

## Guardrails

- Never change a live account, budget, bid, tag, page, price, or form.
- Never invent numbers. Missing data becomes `needs_data`.
- End in an approval-ready recommendation for a named human decision.
- Never exclude a location without approval.
- Never present the report as the targeting setting.
- Never call a place out of area without the business's own list.
- Never request or echo customer names, emails, or phone numbers. Ask for them removed before per-customer rows are pasted.
- If the account is ecommerce or SaaS rather than local lead generation, say so and stop.
