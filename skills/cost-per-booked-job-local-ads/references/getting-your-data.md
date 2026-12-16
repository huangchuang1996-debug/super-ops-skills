# Getting your data

Interface labels change. Paths below are practical starting points and do not promise that every account sees the same menu. Export the widest date range that still matches the question, and keep the date range in the filename. Never paste customer personal data: strip names, emails, and phone numbers before you share a file. Caller phone numbers in a call log are personal data. Delete that column and keep the campaign, the length, and the answered flag. Your business's own tracking and forwarding numbers are not personal data. Paste those in full when a skill asks for them.

Blank CSV files with the right headers for the helpers that read a file sit in `local-ads-shared/templates/`. Copy one, fill it from the exports below, and keep the header row unchanged. Money columns may carry commas, spaces, and a currency symbol, such as `1,200.50` or `€500`. Date columns may be a date or a timestamp; US dates written `MM/DD/YYYY` need the `--us-dates` flag. Files separated by semicolons are read as they are, and headers are matched without regard to case, spaces, or dashes, so `Booked Jobs` works. When a required column is missing the error lists the headers it found. A raw Google Ads download can be passed as it is: the helpers skip the report title and date-range rows above the header and drop rows that start with `Total`. A row with zero spend and some booked jobs is treated as unattributed, never as free jobs. A row whose channel is a referral, repeat, organic, Google Business Profile, or direct source is not paid, and `cost_per_job.py` keeps it out of the headline; add other names with `--non-paid-channels`.
Decimal commas are handled too. A file that writes `1.200,50` needs the `--decimal-comma` flag on the helper. When the file is separated by semicolons and a money cell looks like `1.200,50`, the helper turns the flag on by itself. A comma-separated file never turns it on by itself, because `1,200` is then ambiguous. A blank campaign or channel is read as `unattributed`.

Export routes in the skills work like this. You attach the raw exports. Claude builds the helper CSV from them, shows you the CSV, and asks you to confirm it before it runs the helper. A wrong column is easier to catch in that CSV than in the final report. If `client_profile.md` has a dated "Column mapping confirmed" line and the export headers match it, Claude skips the confirmation and says which mapping it used.

## Column mapping

Export header names vary by tool, language, and version. Treat this table as a starting point, and rename the columns in your copy to the helper's names.

| Helper column | Google Ads | Meta Ads Manager | Call tracking tool | CRM or booking system |
|---|---|---|---|---|
| `campaign` or `channel` | Campaign | Campaign name | Campaign or tracking source | A source or campaign field you store on the lead |
| `spend` | Cost | Amount spent | not applicable | not applicable |
| `search_term` | Search term | not applicable | not applicable | not applicable |
| `clicks` | Clicks | Link clicks | not applicable | not applicable |
| `conversions` | Conversions | Results | not applicable | not applicable |
| `location` | Location (user location report) | Region or city breakdown | Caller city or state | not applicable |
| `bucket` | Hour of day | Time of day | Hour of call | not applicable |
| `duration_seconds` | not applicable | not applicable | Duration, as seconds or a clock value such as 1:15 | not applicable |
| `answered` | not applicable | not applicable | Answered or call status. Words such as answered, connected, missed, abandoned, voicemail, and no answer are read | not applicable |
| `lead_date` | not applicable | Lead created time | Call start time | Lead created date |
| `booked_date` | not applicable | not applicable | not applicable | Booked or appointment-set date |
| `gclid`, `fbclid`, `meta_lead_id` | not applicable | Lead ID of an instant-form lead | Click ID field if captured | A hidden field stored on the lead |
| `medium` or `utm_medium` | not applicable | not applicable | not applicable | Medium stored with the lead, such as cpc, paid social, organic, or referral. Add it when the source column only says Google or Facebook |

A booked date is the day the job or appointment was booked, not the day it took place. If you only have the visit date, say so, and use it for the whole file.

## Google Ads

For campaign performance, open **Reports** or the campaign table, set the date range, add cost, clicks, conversions, and the conversion action column, then download CSV. For search terms, use the **Search terms** view under Insights and reports. For the location report, open **Insights and reports**, then **When and where ads showed**, or the location report in the campaign **Locations** view, and choose the user location view. For the hour report, segment by **Hour of day**. For the setting that controls who sees an ad, open the campaign **Settings**, then **Locations**, then the location options, and screenshot the targeting option. For Performance Max, open the campaign in the current interface and look for a search terms or search categories view, and note which campaigns are Performance Max. If the interface shows a full search terms report for it, export it. If it does not, treat Performance Max query data as `needs_data` and do not infer terms. For conversion settings, screenshot **Goals**, then **Conversions**, then **Summary**, showing each action's category, primary or secondary status, count setting, value, and window.

## Meta Ads

For campaign, ad set, and ad performance, open **Ads Manager**, set the date range and the attribution setting, add amount spent, impressions, link clicks, leads, and cost per lead, then export CSV. For region work use the **Breakdown** menu and choose **By delivery**, **Region**. For instant forms, open the form in **Forms Library** or the **Instant forms** area and screenshot the questions, the privacy step, and the completion screen. Advantage+ campaigns hide some placement and audience detail, so note which campaigns use Advantage+.

## Call tracking

From the call tracking tool or from Google forwarding numbers, export one row per call with call start time, campaign or source, duration, and answered status. Delete the caller number and name columns. Add the tracking number pool setting, the minimum call length that counts as a conversion, and whether the number swaps on the site (a screenshot of the settings page is enough).

## CRM and booking system

This is the source that makes local paid work honest. From the CRM or booking system, export one row per lead with created date, source, campaign, click ID, and booked date. Where the value is stored, add the value of the booked job, and in the cost file put it in a `job_value` column (the total for the row), which `cost_per_job.py` turns into value per booked job. Check that the CRM's Google or Facebook source means paid ads only. A source that also holds organic or Business Profile leads makes the click ID share look worse than it is. It also makes a cost per booked job look better than it is, if those jobs are counted as paid. Put them on a separate row whose name ends in `mixed`, such as `google_mixed`. `cost_per_job.py` keeps a `mixed` row out of every paid line and out of `blended_media`, and prints it on a `mixed:` line. Blended cost then rests on paid-attributed and unattributed jobs, without mixed rows, so it can overstate the true cost. A booking system export beats a lead stage when the two disagree. Delete names, emails, and phone numbers before you paste anything.

### No campaign stored on the lead yet

If the campaign field is empty for many leads, the helpers print the share as unattributed. Do not guess a campaign. Use these fallbacks, in this order:

1. Blended cost per booked job. Total ad spend divided by all paid and unattributed booked jobs. In `cost_per_job.py` add one row with the channel `unattributed` and zero spend. Helper output shows `blended_media` as the headline, and that line includes the unattributed jobs. Referral and repeat jobs print on a separate `non_paid` line and never enter it.
2. Call tracking source. A call tracking tool that swaps numbers per campaign gives a source for calls even when the form leads have none. Label it `directional`.
3. Start capture. Store the source, campaign, and click ID on the lead when it is created, then follow `utm-and-click-id-check-local-ads`. Leads created after capture starts are attributable; older ones stay unattributed.

### Matured leads recipe

Use this for `lead_to_booked.py`. Export one row per lead with `campaign`, `lead_date`, and `booked_date`, leaving the booked date blank when the lead has not booked. Pass the export date with `--as-of`. Set `--lag-days` to the real time a lead needs to book. Younger leads are left out. For cost columns add a spend file with `campaign,spend` that covers only leads dated on or before the maturity date the helper prints.

To judge one cohort week, add `--from` and `--to` with the first and last lead date. Both days count, and the output prints a `lead_window:` line. `weekly-local-ads-readout-local-ads` uses this for its booked column.

### Location and service area recipe

Use this for `service_area.py`. List every place you serve in one column called `location`, spelled the way the Google Ads location report spells it. A trailing `*` matches by prefix, such as `SW1*` for postcodes. Save the report columns `location`, `spend`, and, if you have them, `clicks`, `leads`, and `booked_jobs`.

### No lead CRM (clinic or practice software)

Many clinics and practices have booking software but no lead CRM. Build the files from what you have.

- Leads: the call tracking rows plus the Meta lead download.
- Booked: the new-patient list with the booking date, plus the paid sources in the two sections below. Count jobs per channel per week by booked date, the day the job was booked, and use that rule on every row.
- File: fill `templates/small_account.csv`, which has the columns `channel`, `spend`, `booked_jobs`, and `date`. Write one row per channel per week, dated by the first day of that week, with the weekly spend and the jobs booked that week. Keep the date column, because the 90-day window cannot be cut without it.
- Run: for the weekly readout, run that file through `cost_per_job.py` with `--window-days 90`, `--row-days 7`, and a `--pool` per group, which is the pooled path. `--row-days 7` keeps a week that straddles the window start, instead of dropping it.
- Cohort line: report the matured-cohort line as `needs_data`, because there is no lead-level booked date. That is a missing input, not a failure of the account.
- No source: a new patient with no referral source goes on a row whose name ends in `mixed`, such as `nosource_mixed`, and never on `unattributed`. Walk-ins, word of mouth, and insurance referrals are not ad jobs, and `unattributed` jobs sit inside `blended_media`.
- Source names: practice software that records only a source name such as Google or Facebook cannot tell an ad click from a search, a Maps listing, or a Facebook page visit. Do not put those counts on a paid row. Build the paid rows with the recipe in "Paid rows without a CRM" below, and keep the practice-software counts as a sanity line.
- Phone leads: there is a way to get a booked rate per campaign without a CRM. Read the next section.

### Call-tracker bridge (no CRM)

If your call tracker has an outcome or disposition field, use it as the lead record for phone leads. Front desk staff tag every tracked call: booked when it ends in a new-patient or new-job booking, existing patient or repeat when the caller is already a patient or has called before, and neither otherwise. A blank booked date means not booked, so an existing patient left in the file counts as an unbooked lead and drags the rate down, most of all on brand campaigns. Only new-patient calls count as leads. Delete the existing-patient and repeat rows before export, or filter the export to first-time callers if your tracker can. You can also keep those rows and mark them yes in a column named `existing_patient`: `lead_to_booked.py` then leaves them out of every figure and prints an `excluded:` line. Export 90 days of calls with the columns `campaign`, the call date renamed `lead_date` (`call_quality.py` reads that same column when `call_date` is missing), and `booked_date`, filled only for booked calls, plus `existing_patient` if you kept those rows. Leave out the caller number and name. That file goes into `lead_to_booked.py` with `--as-of` and `--lag-days`, and it gives a booked rate per campaign for phone leads with no patient detail. If new-patient calls cannot be separated from the rest, the booked rate is a floor, not a rate. Mark it `hypothesis`, and do not report a `weak_booked_rate` label from it as a finding, because T04 compares campaigns that carry existing patients unevenly. Limits: it covers calls only, so a Meta form lead still has no booked date. It also depends on the front desk tagging every call. If a week of calls was not tagged, call that week `needs_data`, not zero booked. Say in the report that the rate comes from front-desk tags.

### Paid rows without a CRM

This recipe puts booked jobs on the paid rows when no lead CRM links a booking to an ad. Use the same week and the same booked-date rule on every row. Count each person once: a patient who called and then filled in a form is one booked job.

- **`google_ads` row.** Booked jobs are the calls the front desk marked booked in the call tracker on the Google Ads tracking numbers, plus the booked website-form leads that carry a `gclid` or a paid UTM. Store the click ID or the UTM on the lead, which `utm-and-click-id-check-local-ads` checks. A booked form lead with neither goes on the `nosource_mixed` row.
- **`meta_leadform` row.** Booked jobs are the rows marked booked in the Meta lead download. Build that file with the no-CRM route in `meta-lead-form-quality-check-local-ads`: the front desk adds `spam_or_invalid`, `reached`, and `booked` columns, and the names, emails, and phones are deleted after matching. Count the booked rows per week for this row, and per form for the quality helper.
- **`google_mixed`, `facebook_mixed`, and `nosource_mixed` rows.** Practice-software "Google" and "Facebook" new-patient counts, and patients with no source, are not paid jobs. Put on these rows only the jobs that are not already on a paid row, so a patient is never counted twice. `cost_per_job.py` then prints a `mixed_bound:` line: the best case if every mixed job came from ads. `blended_media` is the other end only if every `unattributed` job also came from a paid click. Here that holds when `unattributed` is empty, so keep it empty. If some jobs on it did not come from a paid click, the paid per-channel cost is the ceiling, and the range is not a true bound.
- **Optional front-desk question.** At booking, ask how the new patient found you, with fixed answers: "Google ad", "Google search or Maps", "Facebook or Instagram ad", "Friend or family", "Other". Answers come from memory, so treat them as `hypothesis` evidence. "Google ad" and "Facebook or Instagram ad" answers can back up the paid rows. "Google search or Maps" answers go on the `google_mixed` row, since they are not paid.

Limits: a patient who saw an ad and booked in another way, with no call tag, click ID, or lead record, is missed. So the paid cost per booked job is a ceiling, not a measurement. Say that in the report. If the front desk did not tag a week of calls or leads, call that week `needs_data`, not zero booked.

### Clinic and patient privacy

Prefer weekly counts per source over per-patient rows. Drop exact dates where a weekly count works. Check your local health-privacy rules before you paste a patient-level file into an AI tool. HIPAA in the US is one example. When in doubt, paste counts only.

## Small accounts

When a channel books fewer jobs than the volume floor (T01) in the normal window, the floor stops a per-channel cost. Use small account mode (T07): export a rolling 90 days ending on the export date, and pool campaigns of the same platform and intent into one line labeled `pooled`.

- Flags: `cost_per_job.py` and `call_quality.py` take `--window-days 90` and one `--pool name=member_a,member_b` per pool. `lead_to_booked.py` and `meta_lead_quality.py` take `--pool` but not `--window-days`, so give them a 90-day file. Other helpers take neither, so cut the export to the last 90 days first.
- Pool names: put the platform first, such as `google_search_nonbrand_plumbing` and `google_search_nonbrand_drains`, or `meta_leadform_roofing` and `meta_leadform_gutters`. Helper code reads the first word as the platform and refuses a pool across platforms.
- Never pool: brand with non-brand, retargeting or remarketing with prospecting, or one platform with another. Exclude brand from Performance Max before pooling it with non-brand.
- Still thin: if the pooled line falls below T01, the answer is `needs_data`, and the number stays arithmetic only.
- Monthly trend: export the last 120 days, so that the 90-day line this month and the 90-day line a month earlier both have full data. When the file starts after the window start, the helper prints a `coverage_note:` line. Read it as a partial window, and ask for the full range.

Weekly rows: date each row by the first day of its week and run the helper with `--row-days 7`. Without it, a row dated before the window start is dropped whole, even when most of its week falls inside the window. `coverage_note:` still fires when the file starts after the window start.

## Client profile

Fill `templates/client_profile.md` once per client and attach it every week. It holds the facts that no export carries: the booking lag, the booked-job definition, gross profit per job, brand terms, staffed hours, the service area list, services not sold, the time zone, and the currency. Skills read these from it instead of asking again each week.

## Export recipes for common systems

Menu names below are from memory, tagged `[heuristic]`, and not checked against each vendor's current help pages. If a report is not where it says, search that vendor's help center for the report name, and keep the same fields. What you need from any of them is the same: when the lead or request was created, the source or campaign, and the date it was booked.

| System | Where to look `[heuristic]` | Fields to export |
|---|---|---|
| ServiceTitan | Reports, then a leads or calls report, and a jobs report | Lead created date, campaign, job booked date, job type |
| Jobber | Requests list, and Jobs list | Request created date, lead source, job created date |
| Housecall Pro | Leads, and Jobs, or their reports | Lead created date, lead source, job or estimate scheduled date |
| Clio (Clio Grow for intake) | Clio Grow leads, with the source and the date a lead became a client | Lead created date, source, converted date. Leave names out |
| Open Dental or Dentrix | A new patient report, or a referral report | First appointment set date, referral source, counts per week. Leave patient names out |
| JobNimbus | Contacts or jobs report, with the lead source field | Contact created date, lead source, job created or sold date |
| AccuLynx | Leads and jobs reports, with the lead source field | Lead created date, lead source, job or contract date |
| Boulevard | Reports for new clients, with the referral source | First booking date, referral source, counts per week. Leave client names out |
| Zenoti | Reports for new guests, with the source | First appointment date, guest source, counts per week. Leave guest names out |
| Vagaro | Reports for new customers, with how they found you | First appointment date, source, counts per week. Leave customer names out |
| Mindbody | Reports for new clients, with the referral type | First visit date, referral type, counts per week. Leave client names out |

Join the lead export to the job export on a campaign or source field you store on the lead. Do not join on a customer name or phone number. If there is no shared field, use the weekly counts route above.

## Pages

Take a full-page screenshot on desktop and on mobile, and paste the visible text of the page. For an ad-to-page check, also paste the exact ad headline, description, and offer. For a form, record each screen from the ad click to the thank-you page. For mobile, screenshot the first screen on a phone without scrolling.

## A useful habit

Export with a clear date range every time. If the same dates, timezone, conversion definition, and attribution settings cannot be established, the output says `needs_data` and does not present a comparison as fact.
