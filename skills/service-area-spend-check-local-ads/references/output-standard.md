# Output standard

Every output separates supplied evidence from an explanation. A missing export, screenshot, or setting becomes `needs_data`; it never becomes a made-up fact.

## Evidence tags

- `ads_export`
- `search_terms_export`
- `call_export`
- `crm_export`
- `booking_export`
- `form_export`
- `analytics_export`
- `tag_export`
- `screenshot`
- `page_text`
- `change_log`
- `hypothesis (lab data)`: a hypothesis whose only evidence is a lab test, such as a lab speed run. It is never above `possible`.
- `hypothesis`
- `needs_data`

## Verdict vocabulary

Use only these labels for a finding or recommendation:

| Label | Meaning |
|---|---|
| `confirmed` | Direct supplied evidence establishes the finding. |
| `likely` | Pattern fits and stronger alternatives were checked, but no direct confirmation exists. |
| `possible` | Pattern is compatible with more than one explanation. |
| `needs_data` | A required source, setting, date range, or denominator is missing. |
| `monitor` | Evidence is mature enough to watch, but does not justify an action. |
| `hold` | Do not advance a live change until a stated prerequisite is met. |
| `approval_needed` | Recommendation is ready for a named human decision. |

Severity is `low`, `medium`, `high`, or `critical`. Confidence is `low`, `medium`, or `high`. Business impact is `spend`, `leads`, `booked_jobs`, `revenue`, `profit`, `measurement`, or `client_trust`.

## Required decision table

| Finding | Evidence | Verdict | Severity | Confidence | Business impact | Next step |
|---|---|---|---|---|---|---|

## Failure modes

Reject an output that treats platform conversions as booked jobs, calls tracking broken from cost alone, counts leads that have not had time to book, compares unmatched reporting sources, uses revenue where gross profit belongs, or promises a live result. Recommendations stop at an approval-ready action.
