---
name: sponsorship-evaluator
description: "Judges a newsletter, podcast, YouTube or community sponsorship before any money changes hands: audience fit read from the content itself and the publisher's audience data, reach checked against dashboard evidence instead of the media kit, cost per qualified reader and per expected click, break-even against what a customer is worth to you, red flags, a verdict (pass, test or negotiate), a negotiation list, and a test-before-commit rule: one tracked placement with a pass mark written down in advance before any bundle or annual deal. Use when someone asks whether a newsletter sponsorship or podcast ad is worth it, to compare sponsorship offers or media kits, to price or negotiate a sponsorship, to vet a newsletter or YouTuber before sponsoring, or to plan a test placement."
license: MIT
compatibility: "Any AI agent. Web search and page reading help to read the publisher's archive, media kit and past sponsors. Subscriber, open, click and download numbers come from the publisher; results come from your analytics and signup data."
metadata:
  title: "Sponsorship evaluator"
  category: "Events, partnerships and affiliates"
  requires: "none"
  data-needed: "None"
  author: "Slate"
  version: "1.0.0"
---

# Sponsorship evaluator

Decides whether a sponsorship deserves your money, and how much of it, before you sign. It reads the publisher's recent issues, episodes or videos to judge who the audience really is, asks for dashboard evidence instead of trusting the media kit, turns the price into cost per qualified reader and cost per expected click, compares that with what a customer is worth to you and with your other channels, and ends with a verdict. The rule that saves the most money: test one tracked placement against a pass mark written down in advance before buying a bundle. Generic advice says "check audience fit"; this puts numbers and evidence on it. Subscriber, open, click and download numbers come from the publisher; results come from your analytics and signup data.

## When to use

- "Is this newsletter sponsorship worth it?", "should we sponsor this podcast", "compare these three sponsorship offers", "review this media kit", "how much should we pay for a sponsored slot", "plan a test placement", "the sponsorship didn't work, why".
- Newsletters (including Substack and beehiiv publications), podcasts, YouTube channels, community and Slack groups, and sponsored posts by creators sold at a flat fee.
- Not for conference or trade show sponsorship packages: use `event-playbook`.
- Not for finding creators or vetting their followers: use `influencer-discovery`; for briefing them, `creator-brief`.
- Not for commission-only deals: use `affiliate-program-design`.

## What you need

Required:
- **The offer**: price, format (primary slot, classified, dedicated send; host-read pre-roll or mid-roll, dynamic or baked in; integrated segment or dedicated video), dates, what's guaranteed, bundle terms.
- **Your buyer** (ICP): role, company type, market.
- **Your economics**: what a new customer is worth or the acquisition cost you accept, and your click-to-signup and signup-to-customer rates. Without them, the verdict is "directional".

Ask for, or assume and state:
- **The publisher's audience data** (step 3 list). If they won't share any, that is a finding.
- **Your benchmark from other channels**: cost per click and per qualified signup from paid social or search.
- **The goal**: signups, pipeline, or awareness for a launch. Awareness buys still need a measure (branded search, direct traffic, "how did you hear").

## Data and tools

- **Tools:** the agent's web search and page reading, YouTube pages, a spreadsheet, and your analytics and signup data for results. Subscriber counts, open and click rates and podcast downloads are only ever the publisher's numbers: ask for dashboard screenshots.

## Procedure

1. **Read the content.** The last 10 issues, episodes or videos: who it's written for, the topics, the tone, how sponsors are presented and labelled, and how readers respond (replies, comments, community activity). Write one paragraph on who the audience is, with quotes or examples as evidence.
2. **Score audience fit**: share of the audience that matches your ICP (from the publisher's survey, or estimated from the content and labelled as an estimate), topic fit (would your message look natural there), and buying stage (practitioners who choose tools, or a general audience). Low fit ends the evaluation regardless of price.
3. **Get evidence for reach.** Ask for dashboard screenshots, not typed numbers. Newsletters: subscribers, unique opens and clicks over the last 90 days, with machine opens removed where the platform can (privacy features in some email apps inflate opens), and the clicks each of the last five sponsor slots received. Podcasts: downloads per episode at 30 days from the hosting dashboard, from a host that follows the IAB podcast measurement guidelines where possible. YouTube: median views of the last 10 videos at 30 days (a median ignores the one viral hit). All: audience survey by role, company size and country, and the list of past sponsors.
4. **Do the maths** with the worksheet in `references/sponsor-scorecard.md`: qualified reach = verified reach × ICP share; cost per qualified reader = price ÷ qualified reach; expected clicks from the publisher's recent sponsor average; cost per click = price ÷ expected clicks; expected customers = clicks × click-to-signup × signup-to-customer; break-even customers = price ÷ what a customer may cost you. Example with made-up numbers: a $2,000 slot, 20,000 subscribers, 40% unique opens, 35% ICP share = 2,800 qualified readers at $0.71 each; 160 expected clicks at $12.50 each; at 10% click-to-signup and 15% signup-to-customer, about 2.4 customers; with $1,000 allowed per customer, break-even is 2 customers. Close: test it.
5. **Check the red flags** in the reference: no public archive, round numbers with no dashboard, high open rates with no word about machine opens, sudden subscriber jumps, sponsors who never return, five sponsors per issue, a survey more than a year old, refusal of tracked links or codes, podcast "listeners" or all-time downloads instead of per-episode downloads, average views pulled up by one video. Two or more flags: pass, or test only with a make-good.
6. **Check brand safety and disclosure**: 12 months of content for anything you wouldn't stand next to, and whether the publisher labels sponsored content clearly ("Sponsored", "Ad", a spoken "this episode is sponsored by"). A publisher who hides sponsorships puts you at risk too.
7. **Give the verdict**: pass, test, or negotiate then test. Compare the cost per click and expected cost per customer with your paid channels. Awareness reasons are allowed but must be written down with how they'll be measured.
8. **Apply the test-before-commit rule.** No bundle, quarter or annual deal until one placement has met a pass mark written before it ran. The pass mark comes from the break-even: for example, cost per qualified signup no higher than paid social's, or clicks at least 70% of the publisher's stated average. Track with a UTM-tagged link, a short vanity URL or code for audio and video, a dedicated landing page, and a "how did you hear about us" field. Measure newsletters for 14 days, podcasts and YouTube for 30–45 days (listening and viewing lag, and codes come in late). For podcasts, test two episodes in a month; one read rarely shows the effect.
9. **Negotiate** with the list in the reference: a first-run price, a make-good (a free rerun if clicks fall below the stated average), placement position, exclusivity in that issue or episode, a host read in the host's own words, a delivery report, payment after delivery, and a discount on the bundle if the test passes. If a publisher won't sell a single placement, ask for the make-good or pass.
10. **Brief the placement**: one message, one call to action, written for that audience, in the publisher's style. For host reads, give facts and let the host speak in their voice (`creator-brief`).

## Output

```markdown
## Sponsorship evaluation: <publication>, <format>, <price>, <date>
Verdict: <pass / test / negotiate then test>. Reason in one line.

### Audience
<who it is, with evidence>; ICP share: <n>% (<source or estimate>)

### Evidence received
| Number | Value | Source (screenshot / survey / public) | Date |

### Maths
| Line | Value |
(qualified reach, cost per qualified reader, expected clicks, cost per click, expected customers, break-even customers, vs paid channels)

### Red flags and brand safety
<list or none>

### Test plan
Placement, date, pass mark, tracking (link, code, landing page, survey field), measurement window, decision date.

### Negotiation asks
<list>
```

## Quality checks

- Every reach number names its source and date; numbers the publisher only typed are labelled unverified.
- The ICP share has a source, or is labelled an estimate with its reasoning.
- The maths uses the publisher's recent sponsor clicks or downloads, not total subscribers or all-time figures.
- The verdict compares cost per click and per customer with at least one other channel.
- The pass mark is written before the test runs, and the measurement window fits the format.
- Tracking covers both the link and a code or vanity URL for audio and video.
- No bundle or long-term commitment is recommended before a passed test.

## Common mistakes

- **Buying the media kit.** Subscriber counts and open rates without a dashboard are claims. Ask for screenshots and recent sponsor clicks.
- **Paying for the whole list.** Only the readers who match your ICP count; work out cost per qualified reader.
- **The quarterly bundle discount.** It's cheap per slot and expensive if the first slot doesn't work. Test first.
- **Judging a podcast after a week.** Listening and code use lag; give it 30–45 days and two episodes.
- **Raw clicks as success.** Some clicks are bots or accidental. Look at engaged visits, signups and customers.
- **Rewriting the host's voice.** A sponsor read that sounds like an ad underperforms; give facts and let the host talk.

## Related skills

- `creator-brief`: brief the host or creator for the placement.
- `influencer-discovery`: find and vet creators for paid campaigns.
- `newsletter-growth-plan`: newsletter swaps and partnerships for your own list.
- `podcast-guest-pitching`: appear on podcasts as a guest instead of paying.
- `utm-governance`: links and codes for each placement.
- `channel-mix-planner`: decide how much budget sponsorships deserve against other channels.
