# Marketing loops — Ongoing Ops / Meta

Full nine-part specs for the Ongoing Ops / Meta loops indexed in `loop-catalog.md` — acts when, loop body, self-check, state/idempotency, stop/bail-out, and output for each. Read the chosen loop here in full before adapting or running it.

### The weekly-marketing-review loop
- **Check cadence**: Weekly (Mon 9am)
- **Acts when**: Always runs — this is the heartbeat. It "acts" by flagging the week's notable movers.
- **Purpose**: One standing full-funnel pulse so nothing drifts unnoticed.
- **Skills used**: `analytics`, `marketing-plan`, `marketing-ideas`
- **Loop body**:
  1. Pull top-line AARRR metrics vs. last week and vs. plan.
  2. Flag the biggest mover (good and bad) per stage.
  3. Tie each flag to the loop or skill that should act on it; surface 1–2 experiment ideas.
- **Self-check**: Distinguish trend from noise before raising an alarm.
- **State / idempotency**: Store each week's snapshot for accurate week-over-week deltas.
- **Stop / bail-out**: Manual disable + error-halt. On a data-source outage, report "stale data," never fabricated movement. (Not "n/a" — even the heartbeat needs an off switch and an error path.)
- **Output**: A one-page weekly digest with owners/next actions.

### The experiment-backlog loop
- **Check cadence**: Weekly
- **Acts when**: New hypotheses exist to log, the backlog needs re-ranking, or a test slot is free.
- **Purpose**: Keep the experiment pipeline full and prioritized. **Thin wrapper — defer all test design, statistical analysis, and velocity management to `ab-testing`.**
- **Skills used**: `ab-testing` (owner), `cro`, `analytics`
- **Loop body**:
  1. Harvest new hypotheses from the week (data, research, competitors, support, other loops).
  2. Re-rank the backlog with ICE.
  3. If a slot is free, hand the top idea to `ab-testing`; if a test concluded there, log the learning.
- **Self-check**: Is the top idea actually testable with current traffic, or ICE-inflated?
- **State / idempotency**: Dedupe incoming hypotheses against the backlog; track which tests are live.
- **Stop / bail-out**: Backlog full and a test running → just log new ideas. Don't duplicate `ab-testing`'s job.
- **Output**: An updated, ranked backlog (the source of record lives with `ab-testing`).

### The analytics-anomaly loop
- **Check cadence**: Daily
- **Acts when**: A tracked metric breaks its expected band (spike or drop beyond normal variance).
- **Purpose**: Catch anything breaking — good or bad — before it runs for days unnoticed.
- **Skills used**: `analytics`
- **Loop body**:
  1. Check key metrics (traffic, signups, conversion, revenue, spend) against their normal range.
  2. Flag anomalies; separate "real event" from "tracking artifact."
  3. Route each to the responsible loop/owner for diagnosis.
- **Self-check**: Is the anomaly real or a tracking/seasonality artifact? Check for known causes (holiday, launch, deploy) before alarming.
- **State / idempotency**: Track already-alerted anomalies; don't re-alert the same ongoing one daily.
- **Stop / bail-out**: All metrics in-band → silent (no alert = good). Escalate a revenue/spend anomaly immediately.
- **Output**: An anomaly alert routed to an owner, or nothing.

### The brand-mention / reputation loop
- **Check cadence**: Daily
- **Acts when**: A meaningful brand mention appears anywhere (not just where you're listening for engagement).
- **Purpose**: Monitor and protect reputation; respond where it matters.
- **Skills used**: `social`, `public-relations`
- **Loop body**:
  1. Scan the open web/social/forums for brand mentions.
  2. Classify sentiment + reach + risk.
  3. Route: positive → amplify/thank; negative/risky → drafted response for human review; unlinked mention → backlink-prospecting.
- **Self-check**: Does a negative mention need a response, or would engaging amplify it? Judge reach + legitimacy.
- **State / idempotency**: Dedupe on mention ID; track handled mentions.
- **Stop / bail-out**: No meaningful mentions → skip. **Always human-approve responses to negative/crisis mentions** — never auto-reply to a complaint.
- **Output**: A mention digest with routed actions.

### The tracking-QA loop
- **Check cadence**: Weekly (and on deploy / campaign launch)
- **Acts when**: Analytics, pixels, UTMs, or conversion events are missing, misfiring, or misconfigured.
- **Purpose**: Keep the measurement layer trustworthy — every other loop depends on it.
- **Skills used**: `analytics`
- **Loop body**:
  1. Verify key events fire correctly, pixels are present, UTMs are consistent, and conversions attribute.
  2. Flag broken/missing/duplicate tracking, especially after deploys or new campaigns.
  3. Recommend fixes.
- **Self-check**: Is it truly broken, or an expected change? Confirm against a known-good baseline.
- **State / idempotency**: Track open tracking issues; update rather than re-file.
- **Stop / bail-out**: All tracking healthy → log "clean." **Escalate a broken revenue/conversion event immediately** — every downstream loop is blind until it's fixed.
- **Output**: A tracking-QA report with prioritized fixes.

### The claim-drift loop
- **Check cadence**: On every deploy or merge to the product, or daily
- **Acts when**: A product change (price, plan limit, feature, integration, supported platform) makes a statement on a marketing surface false.
- **Purpose**: Stop the site, docs, comparison pages, and ads from describing a product that no longer exists.
- **Skills used**: `product-marketing`, `copy-editing`, `competitors`, `pricing`
- **Loop body**:
  1. Read the product changes since the last run: merged PRs, commits, release notes, pricing config.
  2. Pick out the ones that change a customer-facing fact.
  3. Search every marketing surface for the old fact (pages, docs, comparison tables, FAQ, structured data, ad copy, email templates) and stage corrections.
  4. For new capabilities, add a backlog item: which queries or comparisons can the product now win?
- **Self-check**: Has the change shipped to customers, or is it behind a flag or still in beta? Only correct facts that are live.
- **State / idempotency**: Keep a claims ledger (each claim, its source of truth, and the pages that state it) plus the last processed commit or release as the watermark.
- **Stop / bail-out**: No customer-facing changes → log "no action." Pricing and legal claims always go to a human before publishing.
- **Output**: Staged corrections listed by page, and backlog items for newly winnable queries.

### The campaign-postmortem loop
- **Check cadence**: On campaign end (event-based)
- **Acts when**: A campaign (launch, promo, seasonal push) concludes.
- **Purpose**: Capture results, lessons, and reusable assets so each campaign compounds.
- **Skills used**: `analytics`, `marketing-plan`, `product-marketing`
- **Loop body**:
  1. Pull final campaign results vs. goals.
  2. Capture what worked, what didn't, and why; save reusable assets (copy, creative, workflows).
  3. Feed learnings into the experiment backlog and the next plan; log follow-ups.
  4. Propose the lessons that should change future work as rows for the **Learnings** table in the product-marketing context doc (see `loop-state.md`).
- **Self-check**: Are conclusions supported by the data, or hindsight narrative? Separate correlation from cause.
- **State / idempotency**: One postmortem per campaign; don't re-run on an already-documented campaign.
- **Stop / bail-out**: No concluded campaign → skip.
- **Output**: A postmortem doc + backlog/plan inputs.

### The launch-reaction loop
- **Check cadence**: Hourly to every few hours for the first 24 hours after a launch (event-based)
- **Acts when**: A launch, pricing change, or major announcement goes live.
- **Purpose**: Hear how people actually react while there's still time to adjust messaging, answer questions, and fix confusion.
- **Skills used**: `social` (see its `references/listening.md`), `launch`, `copywriting`
- **Loop body**:
  1. Pull posts, replies, and threads about the launch across X (Grok can search it directly), LinkedIn, Reddit, Hacker News, and Product Hunt.
  2. Group reactions: praise, confusion, objections, bugs, pricing pushback.
  3. Draft replies and messaging fixes (a clearer headline, an FAQ entry) for the top themes; route bugs to the product team.
- **Self-check**: Is a theme a pattern, or one loud thread? Weight by count and by who's saying it.
- **State / idempotency**: One run log per launch; track threads already answered.
- **Stop / bail-out**: Stops after 24 hours, then hands off to the campaign-postmortem loop. Escalate a crisis or a security report to a human immediately.
- **Output**: A reaction digest with themes, drafted replies, and messaging fixes.
