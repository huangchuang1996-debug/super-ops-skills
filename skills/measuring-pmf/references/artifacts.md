# Measuring Product-Market Fit — Frameworks, Templates & Checklists

114 artifacts extracted from Lenny's Podcast and Newsletter: core frameworks, benchmarks, and tests here; full templates, checklists, extended frameworks, and company examples in the detail files listed at the end.

## What PMF is

PMF is a spectrum, not a binary, and always relative to a segment: you can have it with one group and not the next, and the group you lack is the one you want next. YouTube at 100M DAUs had teenagers, not adults; Databricks at $100M revenue still feared hitting a wall. "Anytime you raise, your product-market fit is gone. You now have to hit the next bar" (Persona). Linear and Gusto both describe it as gradual chipping-away, never a single "now we have it" moment. In the AI era it also decays: model capabilities and expectations shift roughly every 3 months, so fit must be recaptured continuously (Elena Verna's PMF treadmill).

True PMF is three fits together, not just demand:
1. Product-market fit — enough people want it.
2. Product-business-model fit — you can profit delivering it at scale (Shyp, Cherry, Exec, Luxe had demand without workable economics).
3. Product-growth-engine fit — you can acquire those people sustainably (Clubhouse, Vine, Yik Yak grew without retaining; Justin.tv had $8M revenue, $1M profit, 30M monthly viewers, but no repeatable growth or reliable monetization).

Unit-economics framing: PMF is repeatably acquiring customers for less than they're worth (Elizabeth Yin), with enough such customers reachable efficiently (Nikhyl Singhal), where retention generates enough money or content/virality to fund acquisition sustainably (Casey Winters). CAC < LTV alone is not enough.

The felt shift is push → pull: before PMF you nag people to use it; after, solving one problem makes users ask you to solve the second through fifth, and iteration becomes responding to requests (Segment). Emmett Shear's version: pushing a boulder uphill vs chasing it downhill — both demanding, completely different feel. Pull intensity depends on fit quality × initial market size: 10x-better in a huge market is sudden and broad (Dropbox, Netflix, Tinder); 10x-better in a narrow set is steady and compounding (Instacart, Superhuman, Substack).

Pre-PMF goal: make 10 customers very happy. If you can make 10 very happy you can probably make 100; if you can't make 10, you probably don't have a business. "Very happy" is PMF by another name — measure it with cohort retention once you have data.

## Signal hierarchy

Pre-product (2 signals):
1. Visible excitement — pupils dilate in demos, "where have you been all my life," literal love letters (Steve Blank, Elad Gil).
2. Willingness to pay now — invoice for early access before building; works even for consumer apps.

Post-product, most to least concrete:
1. Retention — cohort curve flattens above zero (Brian Balfour, Casey Winters, Jeff Chang).
2. Survey — 40%+ "very disappointed" on the Sean Ellis question; enterprise version: pull the trial and see if the customer screams (Sean Ellis/Rahul Vohra; Doug Leone/Andy Rachleff).
3. Exponential organic growth — word of mouth, spontaneous referrals, >50% organic/direct traffic (Andy Rachleff, Michael Seibel, Sam Altman, Merci Victoria Grace, Elad Gil).
4. Cost-efficient growth — low burn multiple, sales yield > 1.0 (David Sacks, Andy Rachleff).
5. CAC < LTV with sustainable acquisition (Yin, Singhal, Winters).
6. Customers clamor — buying as fast as you can make it, usage outpacing servers, reporters calling (Marc Andreessen, Steve Blank, Emmett Shear).
7. Used even when broken — high retention despite poor quality (Elad Gil, Brett Berson, Don Valentine).

Four signs in confidence order say the same thing: flattening retention > explosive word-of-mouth growth > Sean Ellis 40% > visceral excitement. PMF usually manifests as a sudden growth inflection, steady compounding growth/retention, or a crystallizing milestone; local marketplaces add a fourth: replicating in a second city.

Early conversation signals (before retention data): passion (visible excitement, asking how soon, offering money — find at least five such people; "100 people that love you" beats a million who sort of like you — Paul Graham), skin in the game (ask them to pay now, literally send an invoice), and a clear why (keep asking why until you reach the core pain).

### Weak and false signals
Polite interest is affirmation bias, not pull (Raaz Herzberg): "sounds interesting," "keep me updated" are weak. Strong pull sounds like pricing questions, POV timeline/process questions, immediate intros to the deployment team, fast detailed questionnaires, proactive next steps. Customers aren't incentivized to say they don't understand your pitch.

Support is not market signal: seed investor checks (a bet on the team), founder-relationship deals, and supporter enthusiasm prove nothing. Test: can the car move when founders stop pushing? If every deal needs a founder, or retention/growth needs founder involvement, or customers bought the relationship, it isn't signal. Broad value props and many use cases make this worse. All founders have "happy ears" — chronic confirmation bias. The dangerous middle is steady sales with no acceleration (the riptide): it feels like winning and isn't. Vanity metrics — headcount, press, amount raised, investor meetings — are not progress. Premature scaling, spending heavily on growth before PMF, is one of the most common ways startups die (Steve Blank's term; a16z, "12 Things About Product-Market Fit," 2017).

## Retention: the core measurement

Plot a cohort's active percentage over time. A deep month-1 drop is normal; what matters is whether the curve flattens above zero — a group finding sustained value — or decays to zero, in which case no one uses it on a long enough timeline. Benchmark the flattening level against comparable products in your vertical that scaled (Jeff Chang); true PMF is acquiring users for less than the value that curve generates. J-curve version (Robby Stein): check D7/D30/D90 flattening, then ask can you get more people through (growth), and how big can this get (TAM). Every product starts small — even viral ones started with 100 people internally.

6-month user retention benchmarks, good / great: consumer social ~25% / ~45%; consumer transactional ~30% / ~50%; consumer SaaS ~40% / ~70%; SMB/mid-market SaaS ~60% / ~80%; enterprise SaaS ~70% / ~90%.

Other retention yardsticks, by product type: high-frequency products, 30–50% at 3 months is a good sign, and users typically convert by the 3rd–4th use — no 4th use means not good enough (Uri Levine, who calls retention the single PMF metric; compare against a benchmark market as Waze compared all markets to Israel; Levine also holds that once PMF is achieved the product essentially stops changing — every major product today works the same as on first use). Pre-Series-A consumer: excellent is >50% DAU/MAU or >50% D30 retention; with both, focus on growth. Social apps should acquire almost entirely organically (watch D1/D7/D30, time on app, posting frequency; messaging should grow exponentially by default). Subscription apps hinge on the month-12 renewal inflection, with prior usage retention as leading indicator. Marketplaces need user and GMV retention on both sides. Non-transactional consumer needs a strong K-factor; transactional consumer, 20%+ MoM organic growth.

## Sean Ellis survey and the Superhuman engine

Ask: "How would you feel if you could no longer use [product]?" — Very / Somewhat / Not disappointed. 40%+ "very disappointed" indicates PMF; struggling companies almost always scored under 40%, strong ones over. Adjust for culture: Nubank uses 50% for Brazilian politeness/optimism. Run it separately on each side of a marketplace (supply and demand need dual PMF). Tool: pmfsurvey.com. Prefer it to NPS for PMF (Sarah Tavel); do not use NPS or "what should we build?" as PMF research — though NPS 80+ appears in the sources as corroborating pull evidence, it is not the test.

Superhuman engine (Rahul Vohra): survey; identify what the "very disappointed" love most (main benefit); segment the "somewhat disappointed" by whether that benefit resonates; politely disregard those it doesn't resonate with; ask the rest what they don't like; roadmap 50% doubling down on what's loved, 50% removing objections from the right somewhat-disappointed segment; re-measure each planning cycle. Segmenting can reveal a bullseye: Nubank's payments assistant was borderline 40% overall but 70% in a small multi-rail cohort, and iterating for that cohort grew it past 10M monthly actives.

Research method by base size: 100+ reachable active users → three-question survey (affection = Sean Ellis; relative utility vs alternatives; behavior = what they used last time and why). Fewer → 1:1 interviews with 6–12 users (workflow without naming your product; competitive preference; original motivation vs delivery). Triangulate affection, relative utility, and behavior — PMF needs some of all three, and no single question suffices. Exact wording is in `templates-checklists-reading.md`.

## Efficiency metrics

- Burn multiple = net burn / net new ARR. Lower = market pulling product out; higher = pushing it in. $1M ARR on $2M burn (2x) beats $1M on $5M (5x). VCs infer PMF from it.
- Sales yield = sales-team contribution margin / total cost to field the team (~$500–600K). Above 1.0 signals enterprise PMF.
- Enterprise trial-pull test: end the free trial and pull access. Screaming/protest = PMF; silence = they weren't going to buy.
- Marginal customer test (Todd Jackson): each next customer should get easier to acquire, serve, and support. Harder = stuck or regressing.

## Growth benchmarks

B2B SaaS by ARR stage, good / great: pre-$1M, reach $1M ARR within 12 months of launch / 9 months (MoM 15–25% is a rough guide; investors don't focus on it); $1–5M, 3x / 4–5x YoY; $5–10M, 2.5–3x / 3x+; $10–25M, 2x / 2.5x+; $25–50M, 1.8–2x / 2x+; $50–100M, 1.5–1.8x / 2x+. Classic path: triple, triple, double, double, double ($1M → $3M → $9M → $18M → $36M → $72M). By round: Series A (~$1–5M) good 2–3x, great 3x+; Series B (~$5–10M) good 2–2.5x, great 3x+; Series C (~$10M+) good 1.5–2x, great 2x+. Applies to B2B, B2C, and GMV businesses (GMV and take rate both growing).

When ARR growth is slow, investors accept: cohorted revenue retention (ideally U-shaped, NRR rising over a year), marketing efficiency, salesperson productivity, oddly short sales cycles, raving customers driving low CAC, high engagement intensity (10 uses/day), accelerating MoM growth (10% → 12% → 15%). "It's a huge mistake to focus on the growth number before getting retention" (Ellen Chisa). Speed from $500K to $5M ARR predicts more than $0 to $1M (Kanyi Maqubela).

## B2B progression and levels

Five steps (20+ successful founders): 1) one company loves it — obsess, forward-deploy engineers, spend 50% of founding-team time with customers; 2) one company pays meaningfully — target 5–6 figure annual deals, charge more than you think, customers asking to pay is a strong signal; 3) more than one loves and pays — 3–10 paid customers at rising prices; 4) push shifts to pull — cold inbound, word of mouth, feature-request documents; 5) consistent week/month-over-month growth. Subtypes on the way: message-market fit (positioning resonates first), product-user fit (loved, unpaid), product-buyer fit (paid; can lag user fit by a year).

Todd Jackson's four levels, tracking satisfaction, demand, and efficiency in that sequence (L1 satisfaction, L2 add demand, L3 add efficiency, L4 hold all three and expand TAM; they trade off against each other):
- L1 Nascent: 3–5 customers, $0–500K ARR, <10 people, focus satisfaction.
- L2 Developing: 5–25 customers, $500K–5M ARR, up to 20 people, focus demand.
- L3 Strong: 25–100 customers, $5–25M ARR, 30–100 people, focus efficiency.
- L4 Extreme: 100+ customers, $25M+ ARR, 100+ people, focus TAM expansion.
Full metric dashboard, timelines (~4–6 years to L4; stuck 12–18 months at a level suggests a significant pivot), yellow flags per level, and the Four Ps diagnostic (persona/problem/promise/product) are in `extended-frameworks.md`.

## Consumer journey archetypes

1. Lightning in a bottle — immediate (Instagram, Tinder, Patreon, Robinhood, Dropbox).
2. Delayed lightning — clear after 6–18 months of iterating product, distribution, or model (Netflix, Uber, YouTube, Snapchat, Discord).
3. Foothold — clear in a narrow segment first, 3–18 months (Instacart, Lyft, Cameo, Superhuman, Product Hunt).
4. Milestone — glimmers, then steady growth to a proving milestone, 6–24 months (Substack, DoorDash, Duolingo, Outschool, Rover, Airbnb).
5. Grind — 2–10 years (Thumbtack, Coinbase, Udemy, OpenTable, Hipcamp).
6. 15 minutes of fame — looks like PMF, fizzles (Clubhouse, Yik Yak, Poparazzi, Path, Vine).
Over 80% found PMF within 2 years; under 20% felt it immediately. B2B median is ~2 years idea→PMF (9–18 months from working product; alpha in 1–3 months; Figma/Airtable/Slack 4+ years). Worry at 2+ years without feeling it, seriously at 3+. Company-by-company timelines are in `examples-and-timelines.md`.

## When it isn't working: four iteration paths

1. Wrong product → iterate product: add core features (Duolingo streaks), essential missing functionality (Coinbase buy-Bitcoin, Superhuman mobile + calendar), marketplace supply (Instacart retailers, Lyft/Airbnb/Thumbtack supply), or change the model (Netflix no due dates/late fees + subscription; Udemy charging).
2. Right product, wrong distribution → find the channel (YouTube via MySpace embeds, Discord via Reddit, Snapchat via high-school word of mouth). Warning: don't assume the product is right and only distribution is missing.
3. Right product, wrong onboarding → manual 1:1 onboarding (Superhuman), faster time-to-value, less friction; month 1–3 churn is often activation failure.
4. Right product, wrong audience → change the who (Pinterest: tech friends → female bloggers); ask which super-specific segment benefits most.

Stuck diagnostic: Is the problem important and underserved? Is the solution delta-4 better than the status quo? Have you rethought the ICP, the idea itself, and whether it's venture-scale? Most startups don't escape this phase.

## Detail Files

- `references/extended-frameworks.md` — open for pre-PMF prioritization (80/10/10, SUSS, four phases, reference customers, opposites testing), fit subtypes and mental models (drug-discovery, latent demand, zone of benefit, wave/riptide, ex-growth), confidence progressions, and Todd Jackson's full level dashboard, timelines, yellow flags, and Four Ps.
- `references/templates-checklists-reading.md` — open for exact survey and interview wording, questions not to ask, full B2B/organic/pull signal checklists, stuck diagnostics, vanity metrics, failure modes, metrics lists, and the merged reading list with URLs.
- `references/examples-and-timelines.md` — open for company stories (Carta, Census, Coda, Databricks, Gong, Netflix, Nextdoor, Nubank, Retool, Superhuman, TaskRabbit, Waze, and more), archetype and marketplace time-to-PMF tables, $1M ARR benchmarks, and prosumer wandering periods.
- `references/guest-insights.md` — sourced guest insights; open for attributed quotes behind these frameworks.
