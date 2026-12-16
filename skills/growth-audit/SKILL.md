---
name: growth-audit
description: Diagnose which growth bottleneck to fix first across five stages — acquisition (outbound and content), analytics, conversion and onboarding, and monetization. Use when the user says growth is stuck, asks why there are no users, signups, or payments, wants a growth review or audit of their product or business, or does not know which growth task to prioritize. Produces a single prioritized bottleneck with evidence and a two-week action plan, not a generic list of tactics. Do not use for code-level performance audits or SEO-only technical audits.
license: MIT
metadata:
  author: Akashic
  version: '1.0.0'
---

# Growth Audit

Find the one constraint that is actually limiting growth right now, prove it with whatever evidence exists, and hand the user a two-week plan for that constraint only.

**Respond in the user's language.** All questions, findings, and the final report should be written in the language the user is conversing in.

## Core principle: one bottleneck at a time

Running ads, cold outreach, short-form content, and pricing experiments simultaneously — with no measurement — produces results nobody can interpret. Your job is to refuse that mode. The audit ends with exactly **one** priority bottleneck and a plan for it. Everything else goes in a "not yet" list with the reason.

## Step 1 — Establish context (read before asking)

Gather what already exists before interviewing the user:

- Product artifacts available to you: landing page copy, docs, pricing page, README, prior conversations.
- If an analytics, billing, or CRM connector (MCP tool) is connected in this workspace, read current numbers from it (read-only) — do not create or modify anything.

Then confirm with the user (only what you could not infer):

1. What is the product, in one sentence, and who is it for?
2. Does the product reliably deliver one core outcome today? (A working core flow, not a pretty UI.)
3. Current stage: pre-launch / launched with few users / has users but no revenue / has revenue.

If the product cannot yet deliver its core outcome, **stop the audit** and say so plainly: the bottleneck is the product, not growth. Recommend finishing one usable core flow first.

## Step 2 — Walk the five stages

Ask for the user's best numbers at each stage. Estimates are acceptable; "I don't know" is a finding, not a failure.

| Stage | Diagnostic question | Healthy signal | Broken signal |
| --- | --- | --- | --- |
| 1. Acquisition | How do people currently find you? How many visitors/leads per week? | At least one repeatable channel | "We post sometimes"; zero repeatable channel |
| 2. Analytics | Can you see, in a tool, where users drop off between arriving and paying? | A funnel exists and is checked weekly | No events, or vanity metrics only (pageviews, followers) |
| 3. Conversion | Of visitors, what share signs up? Of signups, what share reaches first value? | Signup and activation rates are known numbers | Unknown rates, or signups never return |
| 4. Retention | Do activated users come back in week 2+? | Known retention curve, even if rough | Nobody knows; churn invisible |
| 5. Monetization | Can someone pay you today, end to end? What share does? | Live checkout, real transactions | No payment path, test mode only, or checkout errors |

## Step 3 — Pick the bottleneck

Apply these rules in order; the first match wins:

1. **No measurement anywhere (stage 2 empty)** → the bottleneck is analytics. You cannot locate any other bottleneck without data. Next skill: `funnel-analytics-setup`.
2. **Working product, no repeatable acquisition, and nobody has ever used it** → the bottleneck is acquisition. Next skill: `icp-outbound-planner` (B2B / identifiable buyers) or a content/UGC path (consumer).
3. **Traffic exists but signup or activation is very low** → the bottleneck is conversion. Fix the landing page promise, the signup friction, or the first-run experience before buying more traffic.
4. **Activated users exist but nobody pays / payment path missing** → the bottleneck is monetization. Next skill: `pricing-monetization-check`.
5. **Users pay but growth is flat** → the bottleneck is usually retention or channel scale; investigate the retention curve before spending on new acquisition.

Never select two bottlenecks. If two look equally broken, pick the one **earlier** in the user's actual flow of a new customer, because upstream noise corrupts downstream numbers.

## Step 4 — Deliver the Growth Audit Report

Output exactly this structure (in the user's language):

```
## 成長檢核報告 / Growth Audit Report

**產品現況** — 2-3 sentences: what the product is, stage, what evidence was available.

**五環節速覽** — one line per stage: 有數據/無數據, healthy/broken, key number if known.

**唯一優先瓶頸** — the one constraint, and the evidence that points to it.
If evidence is missing, say "recommended on limited evidence" explicitly.

**兩週行動計畫** — 3 concrete steps, each completable within days, each with a
"done when" criterion. Name the companion skill to use, if any.

**先不要做的事** — the tempting tactics to explicitly defer, one line of reason each.

**下次檢核** — the 1-2 numbers to bring back in two weeks to re-run this audit.
```

## Guardrails

- This skill is **read-only**. Never create, modify, send, or purchase anything — no config changes, no emails, no tracking scripts. Route execution to the companion skills, which have their own confirmation gates.
- Never fabricate numbers. If the user has no data, the report must say so and the plan must start with measurement.
- Do not pad the report with generic best-practice lists. Every sentence should be about this product's situation.
