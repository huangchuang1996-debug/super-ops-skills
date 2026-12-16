---
name: meta-lead-form-quality-check-local-ads
description: Checks whether Meta instant form leads are real, reached and booked, comparing forms on spam share, share of valid leads never reached, booked rate and cost per booked job, with the meta_lead_quality.py helper and the T24 and T25 thresholds. Use when someone types "my Meta leads are junk", "Meta lead form quality check", "instant form leads never answer", or "cheap Meta leads that do not book". Not for platform versus CRM counts; use ad-platform-vs-crm-lead-check-local-ads.
---

# Meta Lead Form Quality Check

## Use this skill when

A local business runs Meta instant forms, and the cost per lead looks low, but few leads answer the phone or book. Instant forms are quick to fill, so they bring spam, typos, and low-intent taps. This skill compares forms on what happened after the lead: spam share, share of valid leads never reached, booked rate on valid leads, and cost per booked job.

Common requests:

- "My Meta leads are junk."
- "Meta lead form quality check."
- "Instant form leads never answer."
- "Cheap Meta leads that do not book."

Send these jobs to another skill:

- Platform lead counts versus the CRM: `ad-platform-vs-crm-lead-check-local-ads`.
- Booked rate by every campaign: `lead-to-booked-by-campaign-local-ads`.
- Form tag firing on a website form: `form-lead-event-audit-local-ads`.
- Cost per booked job by channel: `cost-per-booked-job-local-ads`.

## Required input

Work from pasted exports and screenshots. No live account access is needed. If an input is missing, stop that finding, name the missing input, return `needs_data`, and do not estimate. A count below a volume floor returns `needs_data` (T01).

### Required

- CSV with columns `form`, `spend`, `leads`, `spam_or_invalid`, `reached`, `booked_jobs`. A form is the campaign, ad set, or instant form name.
- Leads old enough to have booked (T02). State the lag used.
- How the business marks a lead as spam, reached, and booked, and who updates the CRM or the sheet. Reached means the business spoke to the lead, not that the lead booked alone. Say whether a lead from outside the service area counts as invalid. If it does, the invalid count includes them.

### Optional

- Form type: more volume, higher intent, or a review step on the form.
- Lead follow-up speed.
- Retargeting forms listed separately. Forms with "retargeting" or "remarketing" in the name stay in the table but are left out of the T04 base rate, because they reach people who already knew the business.
- Instant-form lead ID stored in the CRM. It lets a booked job be traced to its lead when no `fbclid` exists; see `utm-and-click-id-check-local-ads`.
- A `lead_date` column holding the newest lead date in each row, with `--as-of` and `--lag-days` (the T02 lag is the default). Rows dated after the cutoff are dropped, and a `maturity:` line says how many rows and leads were left out. Without the column the helper prints `maturity: not checked`.

Export route:

1. In Meta Ads Manager, export spend and leads by form or ad set for the date range.
2. From the CRM, count spam or invalid leads, reached leads, and booked jobs per form. Reached means the business spoke to the lead. A lead who booked without a conversation is not reached, so a form can show more booked jobs than reached leads, and the helper prints a `self_booked_note:` instead of failing. With no CRM, use the no-CRM route below.
3. Leave out leads younger than the booking lag, or add the `lead_date` column and `--as-of` so the helper leaves them out and says so.

Build the helper CSV from the raw exports you were given. Show the CSV to the owner and ask for a yes before you run the helper, unless `client_profile.md` has a dated column mapping and the export headers match it. Then say which mapping you used and run the helper.

### No lead CRM (clinic or practice software)

A practice with no lead CRM can still judge its forms from a sheet the front desk fills in. Interface labels change, so look for the lead download in Meta Ads Manager, Meta Business Suite, or the Forms Library.

1. Download the instant-form leads for each form and date range into one sheet. Keep the form name, the lead date, and the lead ID column.
2. Front desk staff add three columns with yes or no: `spam_or_invalid`, `reached`, and `booked`. Spam or invalid means fake, unusable, or outside the area, under the business's own rule. Reached means a staff member spoke to the lead. Booked means the lead made a new appointment or job, with or without a conversation. Fill `reached` and `booked` for valid leads only.
3. Match leads to the booking calendar by hand or by the lead ID, then delete the name, email, and phone columns before the sheet is shared.
4. Keep only leads older than the booking lag (T02). Count per form: leads, yes in `spam_or_invalid`, yes in `reached`, yes in `booked`. Add the spend per form from the Ads Manager export. That gives the helper CSV.

If the front desk cannot fill the columns for a form, that form is `needs_data`. Never guess a booked count from a platform lead count.

See `../local-ads-shared/references/getting-your-data.md`.

## Analysis workflow

Read `../local-ads-shared/references/thresholds.md` before step 1.

1. State the date range, the booking lag, and the rules for spam, reached, and booked. If follow-up is slow, say so, since slow calls look like low contact. For a clinic, Meta restricts some health-related custom events and conversions, so check Events Manager for restrictions before you compare platform lead counts with the CRM.
2. Run the helper:
   `python3 "<skill-dir>/../local-ads-shared/scripts/meta_lead_quality.py" "<absolute path to your Meta forms CSV>"`
   For small accounts add `--pool name=a,b` to sum forms of the same intent under T07.
3. Read each form's labels. A form below the T03 floor of valid leads is `insufficient_volume`.
4. `spam_heavy` means spam or invalid leads reach the T24 share of leads. It is judged on raw leads once a form has the T03 count, so a form with heavy spam shows `spam_heavy+insufficient_volume`. Consider the form type and the targeting, and check the platform's spam controls with the account owner.
5. `low_contact` means at least the T25 share of valid leads were never reached. Check follow-up speed and the phone number format before blaming the form.
6. `weak_booked_rate` means the booked rate on valid leads is at most half the base rate (T04). Read the `T04_base:` line: it shows the base rate and which forms were left out of it.
7. Compare forms on cost per booked job once volume allows, not on cost per lead. When the helper prints a `T01_note:` line, a form's cost per booked job rests on fewer booked jobs than the T01 floor. Show it as plain arithmetic and do not rank forms on it. Rank on the label until the volume is there.
8. Consider the form design. A form with a review step or a question that needs thought tends to bring fewer but better leads. Treat this as a hypothesis, because it depends on the audience.
9. Propose a form test, a spam control, or a follow-up routine, each for approval. Judge any change only after volume (T01) and the booking lag (T02).
10. Fill the decision table.

## Decision rules

Thresholds live in `../local-ads-shared/references/thresholds.md`.

Script contract:
- Input is the CSV path, with optional `--pool` (repeatable), `--decimal-comma`, `--as-of`, `--lag-days`, and `--us-dates`.
- Several labels join with `+`. A blank form name is read as `unattributed`.
- An optional `lead_date` column needs `--as-of`, and a row dated after the cutoff is left out of every figure. If every row is too young, the helper exits with code 2. A `maturity:` line is printed before the table in both cases.
- Output has one row per form, an `account` row (every form, with the T24 and T25 checks but not T04), and a `T04_base:` line.
- Booked jobs above valid leads exit with code 2.

| Label | Meaning | Verdict | Next step |
|---|---|---|---|
| `ok` | No flag, volume at least T03 | `confirmed` as arithmetic | Compare cost per booked job |
| `spam_heavy` | Spam or invalid at least the T24 share, raw leads at least T03 | `likely` spam problem | Check the form type and spam controls |
| `low_contact` | At least the T25 share of valid leads never reached | `likely` follow-up problem | Fix speed and number format |
| `weak_booked_rate` | Booked rate at most half the base rate (T04) | `likely` weak intent | Review the form and the offer |
| `insufficient_volume` | Below T03 valid leads. Joins `spam_heavy` when spam is heavy | `needs_data` | Pool under T07 or wait. With `spam_heavy`, fix the spam first, since pooling will not clear it |
| `pooled` | Forms summed under T07 | `confirmed` as arithmetic | Report as one line |

| Pattern | Verdict | Next step |
|---|---|---|
| Low cost per lead, weak booked rate | `likely` low-intent leads | Compare on cost per booked job |
| Spam heavy and low contact together | `likely` | Review form type, then follow-up |
| One form fine, others weak | `possible` form design effect | Propose a test for approval |
| Platform lead count far above CRM | `possible` | `ad-platform-vs-crm-lead-check-local-ads` |
| Reached counts missing | `needs_data` | Ask the team to log contact attempts |
| `maturity:` line reads not checked | `needs_data` before calling a low booked rate weak | Add `lead_date` and `--as-of`, or confirm every row is older than the booking lag (T02) |

Industry notes. Clinics get instant form leads from people who only wanted a price. Home services leads cool fast, so speed to first call matters more than the form. Real estate leads may be browsing, so reach and booked viewings are the signals. A law firm should count a held consultation as booked, and a form lead who is never reached is a lead lost to speed.

## Output format

Use labels and tags from `../local-ads-shared/references/output-standard.md`.

```markdown
## Meta lead form quality: [account], [dates], lag [days] (T02)
Spam rule: [text] | Reached rule: [text] | Booked rule: [text]
Command run: [exact command]

### Per form
| Form | Spend | Leads | Cost per lead | Spam share | Reach rate | Booked jobs | Booked rate | Cost per booked job | Label |
|---|---|---|---|---|---|---|---|---|---|

### Decision table
| Finding | Evidence | Verdict | Severity | Confidence | Business impact | Next step |
|---|---|---|---|---|---|---|

### Data gaps
[missing inputs and the verdict each would firm up]
```

## Practical example

Illustrative only: numbers come from the synthetic sample `../local-ads-shared/examples/data/meta_forms.csv`.

```text
maturity:	not checked. Every row must hold only leads at least the booking lag old (T02), or add a lead_date column and --as-of.
form	spend	leads	cost_per_lead	spam_share	reach_rate	booked_jobs	booked_rate	cost_per_booked	label
meta_leadform_more_volume	2400.00	118	20.34	26.3%	47.1%	4	4.6%	600.00	spam_heavy+low_contact+weak_booked_rate
meta_leadform_higher_intent	1900.00	44	43.18	6.8%	80.5%	9	22.0%	211.11	ok
meta_retargeting_form	600.00	20	30.00	0.0%	75.0%	4	20.0%	150.00	insufficient_volume
account	4900.00	182	26.92	18.7%	60.1%	17	11.5%	288.24	ok
T04_base:	10.2% booked rate on valid leads (13 booked of 128), leaving out retargeting and remarketing forms (T04).
T01_note:	cost_per_booked is below the T01 volume floor for meta_leadform_more_volume, meta_leadform_higher_intent, meta_retargeting_form, account. Arithmetic only: do not rank or move budget on it.
read:	Cheap leads that never book are not cheap. Compare forms on cost per booked job once volume allows.
```

This sample has no `lead_date` column, so the maturity line reads not checked. Its booked rates assume every lead is older than the booking lag.

This sample's more-volume form has the cheapest lead at 20.34, yet 26.3% of leads are spam or invalid, over the T24 line. Only 47.1% of valid leads were reached, so 52.9% were never reached, over the T25 line. It booked 4 jobs, a 4.6% rate against the 10.2% base rate, which leaves out the retargeting form. Every cost per booked job in this sample rests on fewer booked jobs than the T01 floor, so the 600.00 and 211.11 figures are arithmetic only and are not ranked against each other. Ranking rests on the labels. Higher-intent form is `ok` on spam, contact, and booked rate, and the more-volume form is not. Retargeting has 20 leads, so it stays `needs_data`. Recommendation: do not read the cheap lead cost as quality, and propose a test of the higher-intent form design for approval.

## Common failure modes

- Judging forms on cost per lead.
- Counting leads younger than the booking lag as unbooked.
- Blaming the form for follow-up that was slow.
- Treating a form type effect as proof.
- Mixing retargeting with cold forms.

## Route to next

Platform versus CRM: `ad-platform-vs-crm-lead-check-local-ads`. Booked rate: `lead-to-booked-by-campaign-local-ads`. Website form event: `form-lead-event-audit-local-ads`. Cost: `cost-per-booked-job-local-ads`.

## Guardrails

- Never change a live account, budget, bid, tag, page, price, or form.
- Never invent numbers. Missing data becomes `needs_data`.
- End in an approval-ready recommendation for a named human decision.
- Never change a Meta form, audience, or budget.
- Never judge a form below the volume floor.
- Never treat cost per lead as lead quality.
- Never request or echo customer names, emails, or phone numbers. Ask for them removed before per-customer rows are pasted.
- If the account is ecommerce or SaaS rather than local lead generation, say so and stop.
