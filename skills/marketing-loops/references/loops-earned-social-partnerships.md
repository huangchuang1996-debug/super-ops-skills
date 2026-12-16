# Marketing loops — Earned, Social & Partnerships

Full nine-part specs for the Earned, Social & Partnerships loops indexed in `loop-catalog.md` — acts when, loop body, self-check, state/idempotency, stop/bail-out, and output for each. Read the chosen loop here in full before adapting or running it.

### The newsjacking loop
- **Check cadence**: Daily
- **Acts when**: A trending story matches the brand's space, clears newsworthiness + fit, **and** passes the veto list.
- **Purpose**: Ride relevant news with a timely angle before the window closes.
- **Skills used**: `public-relations`, `social`
- **Loop body**:
  1. Scan news/HN/Reddit/X for stories intersecting the product's space.
  2. Score newsworthiness + fit + reach.
  3. Run the veto list. For a surviving top story, draft an angle (post, pitch, or commentary).
- **Self-check**: Is the angle genuinely additive, or forced? Kill forced takes — they cost credibility.
- **Veto list (skip immediately)**: tragedies, deaths, disasters, active crises; politically or socially charged stories unless the brand explicitly takes such stances; legal/medical/financial-sensitive topics; anything sourced from an unverified/single unreliable source.
- **State / idempotency**: Dedupe on story ID; one angle per story; never re-pitch a covered story.
- **Stop / bail-out**: Any veto trip → skip. Always require human approval before pitching/posting. Most days will skip — that's correct.
- **Output**: A staged post/pitch for human approval, or nothing.

### The social-listening loop
- **Check cadence**: Daily
- **Acts when**: A thread/mention clears the ICP-fit + intent + reach score.
- **Purpose**: Surface the highest-value conversations to engage in, instead of scrolling feeds.
- **Skills used**: `social` (see its `references/listening.md`), `community-marketing`
- **Loop body**:
  1. Pull mentions and relevant threads across configured sources.
  2. Score by ICP fit, intent, reach, and comment opportunity.
  3. Draft comments/replies for the top handful.
- **Self-check**: Would a human recognize each reply as genuinely useful, not promotional?
- **State / idempotency**: Track already-engaged threads; never double-reply. Respect a per-account interaction cooldown.
- **Stop / bail-out**: Nothing clears the threshold → skip. Stage replies for human post (don't auto-post — bot-detection + brand risk).
- **Output**: A short list of threads with drafted, on-brand replies.

### The community-engagement loop
- **Check cadence**: Daily
- **Acts when**: A target community (subreddit/Slack/Discord/forum) has a relevant thread where a helpful, non-promotional reply fits.
- **Purpose**: Build durable presence and trust in the communities where the ICP lives.
- **Skills used**: `community-marketing`, `social`
- **Loop body**:
  1. Scan configured communities for relevant threads/questions.
  2. Score for genuine help opportunity (not just keyword match).
  3. Draft value-first replies; note any that warrant a longer resource.
- **Self-check**: Does the reply lead with help and respect community norms? Self-promo ratio stays low.
- **State / idempotency**: Track engaged threads + per-community posting cadence to avoid over-posting.
- **Stop / bail-out**: No genuine-help opportunity → skip. Stage for human review where communities are strict about vendors.
- **Output**: Drafted community replies + resource ideas.

### The competitor-watch loop
- **Check cadence**: Weekly
- **Acts when**: A competitor makes a substantive pricing, positioning, product, or messaging change.
- **Purpose**: Catch competitor moves early enough to respond.
- **Skills used**: `competitor-profiling`, `competitors`, `product-marketing`
- **Loop body**:
  1. Fetch competitor pricing pages, homepages, changelogs, recent posts.
  2. Diff vs. last snapshot.
  3. Summarize meaningful changes; flag anything needing a response (comparison-page update, counter-messaging).
- **Self-check**: Substantive vs. cosmetic? Don't raise a copy tweak as a strategic shift.
- **State / idempotency**: Store per-competitor snapshots; diff against the last, and don't re-flag a known change.
- **Stop / bail-out**: No meaningful diffs → log "no change."
- **Output**: A change digest + recommended responses.

### The growth-move watch loop
- **Check cadence**: Monthly
- **Acts when**: A company already torn down with `reverse-engineer-marketing` makes a new growth move: a new ad network, page family, product loop, pricing change, content format, or hiring burst in one channel.
- **Purpose**: Keep a teardown current, so the user's plays track what the company is doing now, not what it did a year ago.
- **Skills used**: `reverse-engineer-marketing`, plus whichever skill a new move routes to
- **Loop body**:
  1. Rerun the teardown script's `stack`, `history`, `hero`, `site`, `dns`, and `subdomains` commands plus the industry pack's commands, check the ad libraries and paid promotion, and pull the last month's posts and new interviews.
  2. Append new dated moves to a fresh move log.
  3. Run the script's `diff` against the previous month's log.
  4. For each new move, decide whether it changes a play, and name the skill to hand it to.
- **Self-check**: Is the move real and dated, with a link? A pixel alone is inferred, so confirm it in the ad library before calling it a new paid channel.
- **State / idempotency**: One dated move log per month in `teardowns/<target>/`; the diff only reports moves missing from the previous log, so nothing is flagged twice.
- **Stop / bail-out**: No new moves → log "no new moves" and exit. Three straight quiet months → suggest dropping to quarterly.
- **Output**: A short watch report: new moves with links, which plays they change, and where to hand them.

### The backlink-prospecting loop
- **Check cadence**: Weekly
- **Acts when**: New relevant link/guest-post/mention targets appear (or the pipeline is thin).
- **Purpose**: Keep a steady flow of link-building and earned-mention opportunities aimed at the pages that need authority.
- **Skills used**: `link-building`, `public-relations`, `seo-audit`
- **Loop body**:
  1. Find new prospects: sites linking to two or more competitors' ranking pages, unlinked brand mentions, the third-party pages AI engines cite for the target prompts, resource pages, and broken links to dead resources.
  2. Qualify by relevance, legitimacy, and value to a target page (checks in `link-building`'s prospecting reference).
  3. Draft outreach for the top targets, one ask each.
- **Self-check**: Is the target genuinely relevant, or a low-quality link that could hurt? Skip spammy sites, and never propose paying for a followed link.
- **State / idempotency**: The outreach tracker is the state: skip anyone already contacted, respect a single follow-up, don't re-pitch cold.
- **Stop / bail-out**: No qualified new targets → skip. Human-approve outreach sends.
- **Output**: A qualified prospect list with drafted outreach, plus placements won since the last run.

### The directory-submission loop
- **Check cadence**: Monthly
- **Acts when**: A relevant new directory/launch platform/marketplace exists that the product isn't listed on.
- **Purpose**: Steadily expand distribution and referral/SEO footprint via directories.
- **Skills used**: `directory-submissions`
- **Loop body**:
  1. Check for new/relevant directories, launch sites, and marketplaces.
  2. Qualify by relevance, authority, and audience fit.
  3. Prepare listing copy/assets for the top ones.
- **Self-check**: Real audience/SEO value, or a link farm? Skip low-quality directories.
- **State / idempotency**: Maintain a submitted-directories list; never resubmit.
- **Stop / bail-out**: No worthwhile new directories → skip.
- **Output**: Prepared listings staged for submission.

### The partner-pipeline loop
- **Check cadence**: Monthly
- **Acts when**: A viable co-marketing, integration, affiliate, or newsletter-swap opportunity surfaces (or the pipeline is thin).
- **Purpose**: Keep a fresh pipeline of partnership and co-marketing opportunities.
- **Skills used**: `co-marketing`, `referrals`
- **Loop body**:
  1. Scan for potential partners (complementary tools, aligned audiences, active newsletters, integration targets).
  2. Qualify by audience overlap + reach + fit.
  3. Draft partnership/swap outreach for the top prospects.
- **Self-check**: Real audience overlap and mutual value, or a one-sided ask? Skip mismatches.
- **State / idempotency**: Track contacted partners + status; respect follow-up cadence.
- **Stop / bail-out**: No qualified opportunities → skip. Human-approve outreach.
- **Output**: A qualified partner list with drafted outreach.

### The creator-scouting loop
- **Check cadence**: Monthly
- **Acts when**: A creator with roughly 5–10K followers posts about your space and fits your audience.
- **Purpose**: Build relationships with creators before they grow, when they're more reachable and cheaper to work with.
- **Skills used**: `influencer-marketing`, `social`
- **Loop body**:
  1. Search X, Instagram, TikTok, LinkedIn, and YouTube for small accounts already posting about the problem you solve.
  2. Vet with the influencer-marketing skill's audience-alignment test and fake-follower checks.
  3. Add qualified creators to a watchlist; draft a first touch (a genuine reply, a product invite) for the best fits.
- **Self-check**: Is their audience your buyer, or just adjacent? Reach without fit doesn't count.
- **State / idempotency**: Track every creator scouted, contacted, and declined; never re-pitch inside the cooldown.
- **Stop / bail-out**: No qualified creators → skip. Human-approve all outreach.
- **Output**: A creator watchlist with notes and drafted first touches.
