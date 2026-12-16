---
name: ai-tells
description: Reads a text for signs that it was written by an AI and for readability, then proposes fixes as a table and changes nothing until the user approves each fix. Use for a CV, portfolio, cover letter, LinkedIn post, README or any text the user wants to sound human and plain, or when the user types /ai-tells.
---

# AI-written tells and readability

Read the text the user gives (pasted, a file, or a document they named). Check two things.

## AI-written tells
- Em dashes: none in short copy (CV, site, post); one or two in a long text, only where a comma or period reads worse.
- "Not X but Y", "X — and that is the point", and the negative list "No slides. No meetings. Just code."
- Lists of exactly three, again and again.
- Inflated or promotional words. Examples, not a full list: leverage, delve, seamless, robust, showcase, spearheaded, cutting-edge, passionate, journey, utilize, harness, foster, elevate, streamline, unlock, empower, pivotal, crucial, landscape, realm, tapestry, testament, navigate, ever-evolving, game-changer, synergy, holistic, meticulous, innovative. Flag any other word of the same kind, and phrases that inflate importance: "plays a key role in", "a turning point for the team".
- "Serves as", "acts as", "stands as" where "is" says the same.
- Moreover / Furthermore / Additionally as openers.
- "Not only X but also Y".
- Empty openers and closers: "In today's fast-paced world", "To be frank", "Here is what matters", "In summary", "Overall", "I hope this helps", and a last line that is a slogan or aphorism ("Data tells a story — if you listen.").
- A setup that sells a plain point as a secret: "What most teams miss…", "The part nobody talks about…".
- A colon that stages a reveal in running text: "The trick: one shared backlog." Colons before a list, a label or a quote are fine.
- A trailing -ing clause that claims a meaning: "…, highlighting our focus on quality", "…, reflecting the team's growth".
- A line that tells the reader what to notice instead of showing it: "The takeaway is…", "This matters because…" with no fact after it, "Needless to say".
- A question that sets up its own answer: "The result? …", "Why does this matter? Because …".
- Short dramatic fragments: "That's it.", "Simple.", "And it worked."
- Every bullet starting with a bold label and a colon; bold words scattered inside sentences; emoji in headings.
- One thing named by several words in turn (the tool, the assistant, the platform) when one word would do.
- A claim credited to unnamed people: "experts say", "many believe", "studies show", with no source.
- Every sentence the same length and rhythm.
- Headings with a colon and a subtitle.
- A sentence that claims more than the product or the work does, or that could move unchanged to another person or company because it says nothing specific about this one.

## Readability — skimmable, plain for a non-native reader
- The main point is not first in the text or in its paragraph. Skip this check for a text the user calls a story (a personal-story post, an essay): a story may open with the situation and end with the point.
- A paragraph over four lines, or a list written as a paragraph.
- A sentence over about 20 words.
- A rare word, an idiom or a phrasal verb where a common word exists.

## Output, in chat
1. One line: how many findings, which kinds are most frequent.
2. A table: the quote as it stands | the proposed text | which check.
3. Keep the author's voice and facts. A fix changes wording only; it never adds a claim, a number or a skill.

Change nothing — no file, no doc, no slide — until the user says yes to that exact fix. One yes covers only what was shown.
