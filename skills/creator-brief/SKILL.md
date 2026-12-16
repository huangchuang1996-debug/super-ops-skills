---
name: creator-brief
description: "Writes a one-to-two-page brief for one creator or influencer: the single message, who it's for, what is fixed (product facts, up to three approved claims, never-says, disclosure, deliverables, dates, review, usage rights) and what stays the creator's call (format, hook, story, tone), with optional angles taken from the creator's own best posts, so the content sounds like them and still lands the point. Use when someone asks for a creator brief, influencer brief, UGC brief, sponsored post brief, creator campaign guidelines, or a brief for a LinkedIn creator, YouTuber, TikToker, Instagram creator or podcast host."
license: MIT
compatibility: "Any AI agent. The creator's posts are pasted or described, since most social platforms block plain web fetches. Rates, contract terms and legal sign-off stay with the user."
metadata:
  title: "Creator brief"
  category: "Social media and community"
  requires: "none"
  data-needed: "None"
  author: "Slate"
  version: "1.0.0"
---

# Creator brief

Writes a brief a creator can act on in five minutes and that protects the thing you're paying for: their voice. It fixes the few things that must be right (one message, product facts and approved claims, disclosure, deliverables, dates, usage rights) and hands everything else to the creator: format, hook, story and tone. Briefs from a generic prompt read like ad scripts, which creators either ignore or recite, and both sink the post. This one takes its optional angles from the creator's own best posts, caps must-say points at three, and leaves rates and contract terms as marked placeholders for whoever negotiates them. Paste your product facts and positioning.

## When to use

- "Write a brief for this creator", "influencer brief", "UGC brief", "sponsored post guidelines", "brief for a LinkedIn creator", "brief for a podcast ad read", "what do we send the creator?"
- One brief per creator, after the creator is chosen.
- Not for finding or vetting creators: use `influencer-discovery`.
- Not for scripted video ads the brand will run: use `ugc-video-ad-scripts`.
- Not for the whole campaign plan: use `integrated-campaign-plan`.
- Not for briefing designers or an agency: use `creative-brief`.
- Not for posts the team shares: use `employee-advocacy-kit`.

## What you need

Required:
- **The creator**: name or handle, platform, the format they're known for.
- **Three of their posts** that perform well or fit the brief: links plus captions or transcripts pasted.
- **The product or offer**, and what the campaign should make the creator's audience think or do.
- **Deliverables and dates**, or what's being negotiated.

Ask for, or assume and state:
- **Approved claims**: lines legal or product have signed off. Default: neutral product facts only (what it is, what it does, price if public).
- **Never-says**: topics, words, competitors. Default: no competitor names, no unapproved claims.
- **Partnership type**: gifted, paid, affiliate, ambassador, B2B thought leadership.
- **Market**: where the audience is, which sets the disclosure rules.
- **Usage rights wanted**: reposting on brand channels, running the post as a paid ad from the creator's handle, and for how long.
- **Tracking**: link, discount code, or both. **Product access**: sample, trial account, demo call.
- **Contact and review process**: who answers questions, who approves, how fast.

## Data and tools

- **Tools:** paste the creator's posts and the product facts; share the brief as a document.

## Procedure

1. **Read the creator before writing.** From the three posts: format and length, how they open, how they talk to their audience, how they've handled sponsors before (if they have), what their audience asks in the comments, what they never do. Write a four-line creator card. The brief must fit this person, not the brand's ad style.
2. **Set the one message.** "After this post, <their audience> should <think or do> <one thing>." Add the problem in customers' words. One message only; a second message belongs in a second post.
3. **Split fixed from free.** Fixed: product name and facts; up to three must-say points, each an approved claim quoted exactly with its source; never-says (unapproved claims, competitor names, words like "guaranteed" or "cure" in regulated categories, prices or offers that aren't confirmed); disclosure; deliverables; dates; link or code; usage rights; review rounds. Free: the hook, story, structure, setting, tone, humour, how the product appears, whether they show their face. Say in the brief that the free column is theirs.
4. **Suggest angles, not lines.** Three optional angles, each tied to something the creator already does ("your 'tools I actually use' series: the product as one of the tools, shown in a real task"). Never a script, never a sentence to read out. For B2B creators, offer a 20-minute product walkthrough so they speak from use, not from the brief.
5. **Write the disclosure section.** The platform's paid-partnership label wherever the platform has one, plus a plain disclosure in words at the start of the post ("Ad", "Paid partnership with <brand>"), and said aloud in the first seconds of a video or podcast read. Gifted products need disclosure in most markets too. Not at the end, not hidden among hashtags. Rules vary by market (the FTC in the US, the ASA and CMA in the UK, and local equivalents): the brief names the market and asks the user's legal contact to confirm. It is not legal advice.
6. **Fill the logistics.** Platform, format, count, length, posting window, draft due date, review (one round, for factual and compliance corrections only, answered within two working days), link or code, tags, product access, payment terms `[to agree]`, usage rights `[proposed, pending contract]` with duration, exclusivity `[to agree]`.
7. **Choose examples.** One or two of the creator's own posts that show the tone you hope for, and at most one post from the category that shows a format working. Never a brand ad to copy.
8. **Ask for results.** List what you'd like after seven days (screenshots of reach, views, saves, shares, link clicks), since you can't see their insights, and say what you'll share back (code or link results).
9. **Check the brief** against the quality checks, then keep it to two pages.
10. **Draft the first message (optional).** Short: one specific post of theirs that made you think of them, the ask in one line, no price, the brief attached. The user sends it.

## Decision rules

| Partnership type | Brief depth |
|---|---|
| Gifted or seeding | Half a page: product facts, disclosure, no required deliverable. Say that plainly. |
| Paid post or video | The full brief. |
| Affiliate | The full brief plus the code, commission terms `[to agree]` and how sales are tracked. |
| Ambassador (months) | The full brief plus a monthly rhythm and themes; one brief per quarter, not per post. |
| B2B thought leadership (LinkedIn, newsletters, podcasts) | Tighter on facts and naming, looser on creative. A product walkthrough call. Technical claims checked by product. |

## Output

```markdown
# Brief: <creator> x <brand> · <platform> · go-live <date>

## The one thing
After this post, <audience> should <think or do> <one thing>.
The problem in customers' words: "<quote or paraphrase, source>"

## Yours to decide
Format within the deliverable, hook, story, tone, setting, how the product appears.

## Angles you could use (optional)
1. <angle tied to their content>
2. …
3. …

## Fixed
- Product name and facts: <list>
- Must-say (max 3, approved): 1. "<claim>" (source) …
- Never say: <list>
- Disclosure: <platform label> + "<words>" at the start; said aloud in video
- Link / code: <…>

## Deliverables and dates
| Platform | Format | Count | Length | Draft due | Review back by | Posting window |

## Commercial terms
Payment: [to agree] · Usage rights: [proposed, pending contract] <scope, duration> · Exclusivity: [to agree]

## Examples
- Your post: <link>, because <why>
- Category example: <link>, for <format only>

## After posting
Please share after 7 days: <metrics>. We'll share: <code or link results>.
Questions: <contact>
```

## Quality checks

- The creator card came from their real posts; angles tie to their content.
- One message; no more than three must-says, each approved and quoted with a source.
- No script, no lines to read out, no brand ad to copy.
- Disclosure is at the start, uses the platform label, and names the market.
- Every date, deliverable, link and code is concrete or marked `[to agree]`.
- Payment, rights and exclusivity are placeholders, never invented.
- It fits on two pages, and the headings alone tell the creator what to make and when.

## Common mistakes

- **Scripting the creator.** Their audience follows them for how they talk. A read-out script sounds like an ad and performs like one.
- **Ten must-say points.** The creator will cram them in or drop most. Three at most.
- **Hiding the disclosure.** A label at the end or buried in hashtags risks fines and the creator's trust.
- **Brand ads as examples.** Creators copy the example. Show their own best work.
- **Vague dates.** "Sometime in March" means the post lands when the launch is over.
- **Unapproved claims sneaking in.** "Saves you hours" needs a source or it goes on the never-say list.

## Related skills

- `influencer-discovery`: find and vet creators before briefing them.
- `ugc-video-ad-scripts`: scripted creator-style video for paid ads.
- `integrated-campaign-plan`: the campaign the creators are part of.
- `ad-claims-compliance-check`: check the must-say claims before they go out.
- `instagram-content`: the brand's own posts around the partnership.
