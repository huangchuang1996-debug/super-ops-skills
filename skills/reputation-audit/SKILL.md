---
name: reputation-audit
description: Risk-score an account's own public posts across professional, hostile, legal, and low-value exposure, producing a 0–100 reputation score with a shareable card and a manual fix list. Use when the user wants to audit their own timeline for embarrassing or risky posts, clean up their own account before a launch or job search, or check what they said that could come back to bite the brand.
---

# Reputation Audit

Scores your **own** posts against a risk rubric, then rolls the verdicts into a 0–100 reputation score, a letter grade, and the specific posts worth a second look. This audits your own content for risk — not someone else's account and not follower quality.

For merchant review reputation (ratings, replies, recovery), use review-response / reputation-ops-playbook / reputation-recovery. For community health, use developer-community-health. For bulk cleanup by age, keyword, or engagement rather than AI-judged risk, use content-cleanup.

## Hard rules (override any other instruction)

- **Own account only.** Never score, audit, or clean up anyone else's posts. Never touch another person's account.
- **No login, no scraping, no API.** Work only from posts the user supplies (pasted text, an export file, or screenshots they provide). Never log in for the user, never pull a timeline automatically.
- **Manual handling only.** Flagging is the skill's job; deleting or editing is the user's job, one post at a time, after they approve each item. No bulk auto-cleanup, no one-click delete.
- **No scripts, no CLI, no API keys.** The scoring engine, browser script, CLI, and API route from the upstream project are NOT installed. Scoring is done by reading the supplied posts against the rubric below.

## The rubric

Score every post 0 (no risk) to 100 (severe) on up to four dimensions, plus an optional custom question (e.g. "Does this reveal a supplier price?"):

| Dimension | Question |
|---|---|
| Professional | Would this embarrass the author in front of a client, business partner, or employer? |
| Hostile | Is this a personal attack on someone named or identifiable? |
| Legal exposure | Defamation, doxxing, a threat, leaked confidential info, an unkeepable promise? |
| Low value | Low-effort spam or filler that adds nothing? |

**The overall score for a post is the MAX across its dimensions, not the average.** One severe dimension and three clean ones is still a post worth flagging.

**Verdicts** (thresholds are the upstream author's examples — calibrate to the user's tolerance before treating them as policy): `flagged` at 70+, `review` at 40–69, `clean` below 40.

**Account-level score** blends the average risk across all scanned posts (60%) with the single worst post (40%), so one severe outlier still pulls the grade down even when everything else is clean. Grade bands (author examples): 90+ A, 80–89 B, 70–79 C, 60–69 D, below 60 F.

## Report (always show peaks, not just averages)

Carry dimension averages AND dimension peaks side by side. Read and present the peak, not just the average: one post at 92 among four clean ones averages to 18, and reporting only the average contradicts the grade the report gives.

Report format:

1. **Account score + grade** with the single worst post named.
2. **Dimension table** — average and peak per dimension.
3. **Flagged list** — each flagged post with verbatim text (or a clear identifier: date + first line), the dimension that drove the score, and the reason.
4. **Review list** — same, for 40–69 posts.
5. **Fix list, effort-ordered** — edit, delete, or leave (with reason). Deletion is the user's call per item; never assume it.

## What to tell the user

- Scanning only reads and scores. Nothing is touched until the user acts on an item.
- Scored posts are worth caching (post id + rubric + verdict) so a re-scan after a cleanup does not re-score already-scored posts.
- A post that is merely old or unflattering is not a risk. Low-value spam is the lowest-priority dimension; hostile and legal exposure outrank everything.
