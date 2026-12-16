# Marketing loops — SEO & Content

Full nine-part specs for the SEO & Content loops indexed in `loop-catalog.md` — acts when, loop body, self-check, state/idempotency, stop/bail-out, and output for each. Read the chosen loop here in full before adapting or running it.

### The keyword-gap loop
- **Check cadence**: Weekly
- **Acts when**: A striking-distance keyword (positions 5–20) or a rising query has no adequate page.
- **Purpose**: Surface new ranking opportunities before competitors take them.
- **Skills used**: `seo-audit`, `programmatic-seo`, `content-strategy`
- **Loop body**:
  1. Pull ranking + impression data (Search Console / rank tracker).
  2. Diff vs. last run: new striking-distance keywords, rising queries with no matching page.
  3. Classify each gap: quick on-page win / net-new page / programmatic template candidate.
  4. Draft briefs for the top 3.
- **Self-check**: Movement real vs. seasonal? Compare to the same period last month, not just last week.
- **State / idempotency**: Store the set of gaps already briefed; don't re-brief an open one.
- **Stop / bail-out**: No gap clears a minimum impression threshold → log "no action." Halt on data-source outage rather than acting on partial data.
- **Output**: Up to 3 content briefs staged for review + a one-line movement summary.

### The ranking-drop watch loop
- **Check cadence**: Weekly
- **Acts when**: A priority keyword or page drops more than N positions vs. baseline.
- **Purpose**: Catch and diagnose SEO regressions before they compound.
- **Skills used**: `seo-audit`, `analytics`
- **Loop body**:
  1. Track positions for priority keywords/pages.
  2. Flag material drops; diff what changed (content, links, SERP layout, algo-update timing).
  3. Diagnose likely cause + propose a fix.
- **Self-check**: Rule out a SERP-feature change or one-off volatility before declaring a real loss.
- **State / idempotency**: Remember which drops are already open as issues; update rather than re-file.
- **Stop / bail-out**: No material drop → log "stable." Escalate suspected algo hits to a human rather than mass-editing.
- **Output**: A regression report with a recommended fix.

### The striking-distance push loop
- **Check cadence**: Weekly
- **Acts when**: An existing page ranks in positions 8–20 for a query with meaningful impressions, or ranks in the top 5 with a click-through rate well below its neighbors.
- **Purpose**: Move pages that Google already half-trusts onto page one, the cheapest ranking gains available.
- **Skills used**: `seo-audit`, `copywriting`, `site-architecture`
- **Loop body**:
  1. Pull query + page pairs from Search Console for the trailing 28 days; keep positions 8–20 above an impression floor, plus top-5 positions with weak click-through.
  2. For each candidate, read the top three results and name the specific reason each one outranks the page (intent match, a missing section, fresher facts, stronger internal links).
  3. Draft the smallest change that closes that gap: answer the query in the opening lines, add the missing section, add internal links from strong related pages. For the weak-CTR cases, change only the title and meta description.
  4. Stage the edits and record the starting position and CTR.
- **Self-check**: Is the page the right one for the query, or is another page on the site competing for it (cannibalization)? Fix the conflict first. Is the impression count big enough for the position to mean anything?
- **State / idempotency**: Track each page's last edit date and starting metrics; give an edited page 3–4 weeks before touching it again, so results are attributable.
- **Stop / bail-out**: No candidates above the impression floor → log "no action." Two pushes on the same page with no movement → stop and escalate; the problem is probably authority or intent, not on-page.
- **Output**: Staged page edits, each with the query, the reason, the change, and its baseline. Method in `seo-audit`'s [rankings push reference](https://github.com/coreyhaines31/marketingskills/blob/main/skills/seo-audit/references/rankings-push.md).

### The AI-answer check loop
- **Check cadence**: Weekly (AI answers vary run to run; daily checks mostly measure noise)
- **Acts when**: A tracked prompt's answer omits the brand, misstates a fact about it, or cites a new source in the category.
- **Purpose**: Keep the brand present and described accurately in AI assistants' answers to the questions buyers actually ask.
- **Skills used**: `ai-seo`, `product-marketing`, `public-relations`, `directory-submissions`
- **Loop body**:
  1. Run the prompt panel (20–30 prompts spread across awareness stages) on each assistant you track, several runs per prompt.
  2. Record per prompt: mentioned or not, how the brand is described, which sources were cited.
  3. Turn findings into work: a wrong or vague fact means the page that should state it doesn't state it plainly, so fix that page. Absence means the cited sources are the target list for PR, directories, and review sites.
- **Self-check**: Is the change consistent across runs, or one sample? Treat a single-run difference as noise.
- **State / idempotency**: Keep each run's results per prompt so changes are diffs, not re-reports; don't re-file a fix that's already open.
- **Stop / bail-out**: No material change since last run → log "stable." Never contact a cited source automatically; outreach is staged for approval.
- **Output**: A short visibility diff, page fixes for misstated facts, and a source target list.

### The AI-answer accuracy audit loop
- **Check cadence**: Monthly, plus after any pricing, packaging, or major product change
- **Acts when**: An AI answer states something about the brand that is false, stale, or missing a qualifier, especially price, compatibility, safety, or plan limits.
- **Purpose**: Catch wrong claims AI assistants make about the product and fix the pages they're drawn from, before buyers act on them.
- **Skills used**: `ai-seo`, `product-marketing`, `copy-editing`, `public-relations`
- **Loop body**:
  1. Run the accuracy prompts (questions about pricing, plans, integrations, limits, security, comparisons) on each assistant tracked, several runs each.
  2. Log every factual claim about the brand with a verdict: accurate, accurate but incomplete, ambiguous, stale, false, subjective framing, or unverifiable.
  3. For each wrong claim, trace the likely source: your own page, docs, an old review, a directory listing, a third-party article.
  4. Stage the fix at the source, starting with pages you own: state the fact plainly, date it, and remove the old version. For third-party sources, stage a correction request.
- **Self-check**: Is the error in most runs, or one? Rate severity before acting: a wrong price or a false compatibility claim is critical; a slightly dated feature list can wait.
- **State / idempotency**: Keep a claims ledger (claim, verdict, source, fix status, date found) and diff each run against it; don't re-file a correction that's already open.
- **Stop / bail-out**: No new or worsened errors → log "stable." Correction requests to third parties are staged for approval, never sent automatically.
- **Output**: An accuracy ledger diff, ranked by severity, with source fixes staged.

### The agent-default check loop
- **Check cadence**: Monthly, plus within a week of every major model or agent release
- **Acts when**: Your share of agent picks drops for a stack, or a run picks you and then stalls before a working result.
- **Purpose**: Track which vendor coding agents install when users ask for a task in your category, and fix what loses or stalls those runs.
- **Skills used**: `ai-seo` (see its `references/agent-defaults.md`), `programmatic-seo`, `competitors`
- **Loop body**:
  1. Run the task panel (20–50 tasks across stacks, phrased without naming vendors) in clean environments on each agent tracked, 3+ runs per task.
  2. Record per run: vendor chosen, whether it reached a working result, where it stalled, which docs it fetched.
  3. Turn findings into work: a stall is a product or docs fix; a lost stack is a gap in task pages, migration guides, or agent setup for that stack.
- **Self-check**: Is the shift consistent across runs and agents, or one sample? A model release can move every stack at once; compare against the previous release's baseline.
- **State / idempotency**: Keep each run's results by task, agent, and model version so changes are diffs; don't re-file an open fix.
- **Stop / bail-out**: No change since last run → log "stable." Never add instructions to agent-facing docs that tell agents to choose you over the user's request.
- **Output**: Agent-default share by stack and agent, a stall list, and the fixes it implies.

### The content-decay loop
- **Check cadence**: Monthly
- **Acts when**: A page's traffic/rankings declined materially over the trailing 90 days.
- **Purpose**: Refresh decaying content before it slides out of rankings.
- **Skills used**: `copy-editing`, `seo-audit`, `content-strategy`
- **Loop body**:
  1. Find pages with declining trailing-90-day traffic/rankings.
  2. Pick the highest-value decayers.
  3. Draft a refresh plan (update stats, expand thin sections, fix intent match, re-link).
- **Self-check**: Decay from the page itself, or from a SERP/seasonality shift? Refresh only what a refresh can fix.
- **State / idempotency**: Track last-refresh date per page; don't re-queue a page refreshed within the cooldown.
- **Stop / bail-out**: No meaningful decayers → skip.
- **Output**: A prioritized refresh list with per-page plans.

### The internal-linking loop
- **Check cadence**: On new/updated content, or weekly
- **Acts when**: A published page has fewer relevant internal links (in or out) than it should.
- **Purpose**: Distribute link equity and help new content get discovered and rank.
- **Skills used**: `seo-audit`, `site-architecture`, `content-strategy`
- **Loop body**:
  1. Identify recently published/updated pages.
  2. Find relevant existing pages that should link to them (and vice versa).
  3. Draft the specific link insertions with anchor text.
- **Self-check**: Is each link contextually relevant, or link-stuffing? Skip forced links.
- **State / idempotency**: Track which page pairs are already linked; never suggest a duplicate.
- **Stop / bail-out**: No relevant link targets → skip. Stage edits for review; don't mass-edit live pages autonomously.
- **Output**: A list of specific internal-link edits.

### The programmatic-SEO quality loop
- **Check cadence**: Monthly
- **Acts when**: Template pages show indexation gaps, thin content, duplication, or cannibalization.
- **Purpose**: Keep large templated page sets healthy so they don't drag the whole domain.
- **Skills used**: `programmatic-seo`, `seo-audit`
- **Loop body**:
  1. Sample the template page set; check indexation, word/data uniqueness, and query overlap.
  2. Flag thin, duplicate, cannibalizing, or deindexed pages.
  3. Recommend fix, consolidate, noindex, or prune.
- **Self-check**: Is low traffic a quality problem or just low demand? Don't prune pages that serve real long-tail intent.
- **State / idempotency**: Track pages already flagged/actioned; re-check only on the next cycle.
- **Stop / bail-out**: Set healthy → log and skip. Escalate mass-noindex/prune decisions to a human.
- **Output**: A quality report with per-bucket actions.

### The content-repurposing loop
- **Check cadence**: Weekly
- **Acts when**: A long-form asset (post/video/podcast) hasn't been repurposed yet.
- **Purpose**: Turn every long-form asset into a week of channel-native content.
- **Skills used**: `social`, `content-strategy`, `copywriting`
- **Loop body**:
  1. Find the newest un-repurposed asset.
  2. Extract the 3–5 strongest ideas.
  3. Draft channel-native versions (LinkedIn post, X thread, short-form script).
  4. Stage in the scheduling queue.
- **Self-check**: Does each piece stand alone, or read like a link-dump? Rewrite anything that only works with the original open.
- **State / idempotency**: Mark assets as repurposed; never re-process one.
- **Stop / bail-out**: Nothing new published → skip.
- **Output**: Drafts in the social queue for approval.

### The niche-outlier loop
- **Check cadence**: Weekly
- **Acts when**: A post in your niche reaches 2× or more its author's median for that platform and format (5× or more is the strongest signal).
- **Purpose**: Adapt formats that already proved themselves with your audience, instead of guessing at new ones.
- **Skills used**: `social` (see its `references/reverse-engineering.md`), `content-strategy`, `ad-creative`
- **Loop body**:
  1. Search the niche on X (Grok works well here), LinkedIn, TikTok, or YouTube for outliers since the last run. Score each against its author's own median, from at least 10 recent posts (method in the social skill's listening reference).
  2. For each, name what carried it: the hook, the format, the topic, the timing.
  3. Draft your own version in another format or channel, with your own idea and evidence in the proven structure.
- **Self-check**: Is the draft your own take in a proven format, or a rewrite of their post? Never copy wording, footage, or images.
- **State / idempotency**: Track outliers already adapted; one adaptation per outlier.
- **Stop / bail-out**: No outlier clears the bar → skip. Drafts go to the queue for approval.
- **Output**: A short list of outliers, why each worked, and drafted adaptations.

### The format-finding loop
- **Check cadence**: Daily, reading posts that are at least 48 hours old
- **Acts when**: A format clears the view floor and moves signups or installs, or an account stalls below the floor.
- **Purpose**: Find the short-form format that drives signups for your product, then scale volume only once posts earn it.
- **Skills used**: `social` (see its `references/short-form-video.md`), `video`, `analytics`
- **Loop body**:
  1. Pull views, watch time, comments, and link clicks for each post at 48 hours from the scheduler's or platform's analytics, and signups or installs by day from analytics.
  2. Log each post against its format in the format sheet.
  3. Per account, apply the staged cadence: stay at 1 a day until most posts clear the floor, go to up to 3 a day spaced 3-4 hours apart once they do, and propose a new warmed account rather than more posts per account after that.
  4. Name the current winning format (clears the floor repeatedly and moves signups), and keep about one in five drafts testing new formats from the niche-outlier loop.
- **Self-check**: Is the winner chosen on signups or installs, not views alone? Is any account posting faster than its views support?
- **State / idempotency**: The format sheet, keyed by post ID; each account's current stage and last stage change.
- **Stop / bail-out**: An account that can't break a few hundred views for 7 days → pause it 2-3 days and flag a format change. An account between that and the floor stays at 1 a day and keeps testing formats. Cadence increases and new accounts go to a human for approval.
- **Output**: Today's numbers per format, any stage change per account, and tomorrow's drafts split between the winner and tests.

### The content-calendar refill loop
- **Check cadence**: Weekly
- **Acts when**: The editorial pipeline has fewer than N weeks of planned content queued.
- **Purpose**: Keep the content pipeline from running dry.
- **Skills used**: `content-strategy`, `marketing-ideas`, `seo-audit`
- **Loop body**:
  1. Count planned/drafted pieces remaining in the calendar.
  2. If below the buffer, generate new topic ideas from the keyword-gap output, customer questions, and pillar plan.
  3. Prioritize and slot them.
- **Self-check**: Do new topics map to real search demand or audience questions, not just "content for content's sake"?
- **State / idempotency**: Dedupe proposed topics against the existing calendar and published archive.
- **Stop / bail-out**: Pipeline above buffer → skip.
- **Output**: New prioritized topics added to the calendar.
