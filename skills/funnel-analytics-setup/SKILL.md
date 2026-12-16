---
name: funnel-analytics-setup
description: Design a measurable growth funnel — signup, activation, retention, and payment events — with a consistent naming convention and a step-by-step instrumentation plan. Use when the user wants product analytics or funnel tracking, asks where users drop off, needs an event taxonomy or tracking plan, or asks to set up PostHog, Mixpanel, GA4, or a similar tool. Produces an event tracking spec and a verification checklist; only writes code or configures a connected analytics tool after showing the plan and getting explicit confirmation. Do not use for ad-platform pixel setup alone or for data-warehouse ETL design.
license: MIT
metadata:
  author: Akashic
  version: '1.0.0'
---

# Funnel & Analytics Setup

Turn "we should track things" into a small, correct, verifiable event taxonomy: 5–8 events from first visit to payment, named consistently, gated on consent, and confirmed working with real test events.

**Respond in the user's language.** The tracking spec and all discussion should be in the language the user is conversing in; event names stay in English `snake_case`.

## Step 1 — Define the funnel backwards from the value moment

Ask (or infer from context) two things:

1. **The value moment**: the single user action that most proves the product delivered value (e.g. first report generated, first order shipped). Not "logged in".
2. **The commercial moment**: trial start, subscription, or first payment.

Then lay out the minimal funnel — resist tracking everything:

```
page_viewed → signup_completed → email_verified (if applicable)
→ <value_moment_event> → <value_moment_event> repeated in week 2 (retention)
→ trial_started / payment_completed
```

5–8 events is the correct starting size. Every additional event must answer a question someone will actually ask weekly.

## Step 2 — Write the tracking spec

Produce a table the user signs off on **before any implementation**:

| Field | Rule |
| --- | --- |
| Event name | `snake_case`, verb in past tense (`signup_completed`), stable forever, never constructed dynamically |
| Trigger | The exact user/system action, unambiguous ("server confirms payment webhook", not "user pays") |
| Properties | Only what filters a real question (`plan`, `source`, `locale`); flat, typed; numbers as numbers, never quoted strings; omit empty values instead of sending `null` |
| Source | client or server — prefer **server-side** for money and account events (ad blockers, retries) |

Identity rules that prevent permanently corrupted data:

- Use the database primary key as the user ID — never email (emails change).
- Call identify on every login **and** app re-open; call reset on logout, or the next user on the device merges into the previous one.
- Fire `signup_completed` **after** identify, not before.

Consent: if users may be in the EU/UK or other consent-required regions (including appropriate handling under Taiwan's PDPA), initialize analytics **only after** consent. If a consent banner/flag already exists in the product, wire to it; if not, flag this as a blocking to-do in the spec.

## Step 3 — Choose the implementation path

Present the applicable path and **ask before acting**:

1. **An analytics connector (MCP tool) is available** — e.g. PostHog or Mixpanel is connected in this workspace. Show the spec, then, after an explicit yes, create the funnel/insights and verify events. Never create dashboards, cohorts, or keys silently.
2. **Codebase access, no connector** — generate the instrumentation code (SDK init behind the consent gate, event calls at the exact triggers, identity wiring) as a reviewable change. Check first whether a taxonomy already exists — extend it consistently rather than inventing a parallel one.
3. **Neither** — deliver the spec as a handoff document: events table, identity rules, consent requirement, plus per-platform notes for whichever tool the team chooses.

Tool choice guidance if asked: any product-analytics tool that supports funnels and identity (PostHog, Mixpanel, Amplitude) beats pageview-only setups for this purpose; self-hosting matters only when data-residency policy demands it.

## Step 4 — Verify or it didn't happen

The setup is done only when all of these pass:

- [ ] Each spec event fired once from a test account and appeared in the tool with correct properties.
- [ ] The same test user shows as **one** identity across anonymous → signup → login.
- [ ] A funnel view exists: visit → signup → activation → payment, with a dated baseline screenshot/number.
- [ ] Consent gate verified: events do **not** fire before consent where required.
- [ ] A weekly 15-minute review ritual is named (owner + day) — data nobody reads is decoration.

## Guardrails

- Show the spec and get explicit confirmation before writing code or touching any connected tool. Read-only exploration of existing data needs no confirmation; anything that creates or modifies does.
- Never send real user PII into analytics properties (no raw emails, names, addresses) — use IDs.
- Do not double-instrument: if autocapture/pageview tracking is already on, do not add manual duplicates of the same events.
- If the product has no working signup or core flow yet, say so and stop — route back to `growth-audit`.

Companion skills: `growth-audit` (choose the bottleneck first), `pricing-monetization-check` (payment events' downstream), `icp-outbound-planner` (acquisition upstream).
