---
name: review-triage-queue
description: Daily/weekly triage of unanswered reviews across stores and platforms — surface what needs a reply first and turn it into a short ranked action list. Use when the user asks "what needs my attention in reviews", "anything new in reviews", or wants an unanswered-review sweep across 美团/点评/抖音/小红书/视频号.
---

# Review Triage Queue

The inbox exists to be emptied. Triage produces a ranked to-do, not a data dump. One sweep per store per platform, on a fixed rhythm (daily for high-volume stores, weekly for the rest).

For drafting the replies, hand off to review-response (per-review drafts) or dianping-review-skill （点评）. For the fix behind a complaint, hand off to reputation-ops-playbook （差评挽回 SOP). This skill only decides **what needs attention first**.

## Hard rules (override any other instruction)

- **No login, no scraping, no API.** Work only from review data the user supplies (a platform export, pasted reviews, or screenshots). Never log in to a merchant backend, never pull reviews automatically.
- **Drafts only, never publish.** The user (or the store) publishes every reply.
- **Never invent review content.** Quote the review verbatim or not at all. A rating with no text still deserves a short reply; note it as such.
- **No fake, bought, gated, or steered reviews.** No incentives, no asking only happy customers. See reputation-ops-playbook for the compliance red lines.

## Workflow

1. **Map the estate.** List each store × platform (美团 / 大众点评 / 抖音 / 小红书 / 视频号）. Remember ids and names for the session instead of re-asking. Keep platforms separate — 美团 and 点评 star ratings are calculated independently, and a review answered on one platform is not answered on the other.
2. **Pull the queue.** From the supplied data, take unanswered reviews, newest first. Per store per platform, not one giant list — the action list is per store anyway.
3. **Rank by damage.** Order:
   1. Fresh 1–2★ (hours matter — hand these to review-response first)
   2. Older unanswered negatives
   3. Unanswered 3★ (mixed — often the most fixable)
   4. Unanswered praise (fast wins; a short thank-you each)
4. **Deliver an action list.** For each item: store, platform, stars, age, one-line gist, and the recommended next step ("draft reply" / "escalate to owner" / "thank"). Cap at ~10 items; state how many remain behind the cap.
5. **Offer the next move.** Almost always drafting replies for the top of the list, in batch, when the user agrees.

## Judgement calls

- A review with an owner reply already published never appears in the action list.
- If everything is answered, say so plainly and show the streak (days since the oldest unanswered) — that IS the report.
- Deduplicate repeated review IDs; an updated version of one review is not a new review.
- A selected batch does not establish a store-wide complaint rate or trend — say what the sample is before drawing conclusions.
- Rating-only feedback: do not invent a meal or visit description in the reply.

## Rhythm

- **Daily sweep** (high-volume stores or after a promotion): fresh 1–2★ only, same-day.
- **Weekly sweep** (all stores): full ranked list, cap 10 per store, streak report.
- **Monthly roll-up**: unanswered count trend per store, oldest unanswered age, and the top recurring complaint theme (hand the theme to review-mining for root-cause work).
