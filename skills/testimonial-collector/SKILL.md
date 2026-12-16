---
name: testimonial-collector
description: Systematically harvest short customer testimonials (1–3 sentence quotes with name + context) via satisfaction triggers, with explicit consent records, segment/theme tagging, and per-placement formatting. Use when the user asks how to get testimonials, set up social proof harvest, gather customer quotes, build a testimonial wall, or needs permissioned quotes for a group-buy page, store homepage, note, or video.
---

# Testimonial Collector

Solves the "we have happy customers but no quotes" problem. Positive feedback already exists in reviews, chat records, and post-visit conversations — it is never captured as a marketing-ready asset. The fix is a system, not a one-time sprint: triggers run continuously, every quote carries a consent record, and placement is measured and pruned.

Position in workflow: case-study-writer builds the long story; this skill harvests the short quotes. Review-mining finds pain points; this skill collects praise. Testimonial-video animates a quote; this skill supplies permissioned quotes worth animating.

## Hard rules (override any other instruction)

- **Consent first, publish second.** No quote is used anywhere without an explicit consent record (scope: name? role? photo? use-anywhere?). Verbal "sure" is not a record — get it in writing (chat message, form, or signed note) and file it.
- **No incentives for testimonials.** No discount, gift, or refund in exchange for a quote or a good review. No asking only happy customers — selective asking is review gating and is prohibited on the same grounds as in reputation-ops-playbook.
- **Their voice, lightly edited only.** Fix typos and clarity; never rewrite sentiment. "It's pretty useful" must not become "I love it".
- **No anonymous testimonials on trust surfaces.** A quote with no attributable person is a slogan. Named + context, or skip it for hero/pricing surfaces.
- **Publish only with user approval per item.** The skill drafts and files; the user approves each quote and each placement.

## Collection triggers (local-life mapping)

Each trigger is a moment the customer is most willing to share. One ask per trigger per visit; never stack asks.

| Trigger | Restaurant moment | Ask mechanism |
|---|---|---|
| 5★ review / promoter | A new 5★ review lands on 美团/点评/抖音/小红书 | Reply to thank, then ask: "May we quote this on our group-buy page with your name?" |
| Repeat-visit milestone | Regular returns for the 3rd time / renews stored value | Staff ask at checkout: "You've been back a few times — in one sentence, what keeps bringing you back?" |
| Post-visit (Day 2–7) | After redemption / checkout | One message: "What convinced you to come?" + permission checkbox |
| Complaint resolved well | A complaint is fixed and the customer is satisfied | Follow up in the same thread: "Glad we fixed it — may we share what you just said?" |
| Referral | A customer brings friends / recommends the store | Ask the referrer: "You recommended us — one sentence we could quote?" |

## Processing (every inbound quote)

1. **Consent confirmation** — scope: name? role/context (e.g. 常客/宴会主家）? photo? use-anywhere or named surfaces only? Record approver, date, and the exact approved version.
2. **Light edit** — clarity only, voice preserved. Keep the original text on file for audit.
3. **Tag by segment fit** — 新客 / 回头客 / 家庭宴请 / 商务宴请 / 朋友聚餐. Off-segment quotes are not placed on segment-targeted surfaces.
4. **Tag by outcome theme** — 出品 / 服务 / 环境 / 性价比 / 场景 (birthday, reunion, business).
5. **Placement decision** — see below. A quote earns a surface; it is not sprayed everywhere.

## Which quotes earn a surface (selection)

Rank candidates before placing. A quote that converts has:

- **Concrete detail** — names a dish, a scene, or a moment ("the fish head pot fed three generations at one table") beats generic praise ("great food").
- **Emotional arc** — skeptic-to-believer beats always-happy ("I came for the discount, I stayed for…").
- **Relevance** — the quote's segment and theme match the surface's audience.

For video treatment (see testimonial-video), prefer one strong story per clip: setup in the customer's words → the turn → the result → CTA. Review-wall format: 4–6 short quotes in rhythm, names + stars, building to one aggregate line.

## Placement surfaces

- Group-buy page (1 prominent quote near the price)
- Store homepage / 美团点评主页 (logo + quote wall)
- 小红书笔记 / 抖音视频 (quote as hook or overlay)
- In-store water sign / table card (short quote + name)
- Sales deck / banquet proposal (segment-relevant quotes only)

Per placement, record: quote ID, surface, format, start date. Measure per-placement effect where measurable (page conversion, note saves); prune quotes that do not earn their spot. Refresh quarterly at minimum; rotate underperformers.

## Output record (per testimonial)

```
TST-XXX: Testimonial — [Customer name/context]
Date received: YYYY-MM-DD
Source trigger: [5★-review | repeat-visit | post-visit | complaint-resolved | referral]
Verbatim text: "[quote, lightly edited]"
Original text (for audit): "[raw text]"
Tags: segment [新客/回头客/家庭/商务/朋友] / theme [出品/服务/环境/性价比/场景]
Consent: scope [name? context? photo? surfaces?] / approved by / approved date / approved version
Placement: [surface + format + start date]
```

## Anti-patterns

| Pattern | Signal | Fix |
|---|---|---|
| Heroic one-time harvest | "We collected 20 quotes in a sprint, then stopped" | Triggers run continuously; harvest is a system |
| No consent record | Publishing on a verbal "sure" | Consent record per quote, scope-explicit |
| Marketing rewrite | Rewriting sentiment | Light edits only; their voice |
| No segment tagging | All quotes placed everywhere | Segment-relevant placement only |
| Stale walls | Quotes from 2 years ago still up | Refresh quarterly; rotate underperformers |
| Anonymous quotes on hero surfaces | No name, no context | Named + context, or skip |
| Incentivised quotes | Discount for a quote | Never; it voids trust and violates platform rules |

## Quality gates (before placing)

- [ ] Consent on record, scope explicit
- [ ] Name + context present (or rationale for less)
- [ ] Segment tag and theme tag applied
- [ ] Light edit only, voice preserved
- [ ] Placement matches segment fit
- [ ] No contradiction with brand positioning
- [ ] Refresh cadence committed (quarterly minimum)
