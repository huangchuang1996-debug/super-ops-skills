---
name: ai-search-visibility
description: "AI search visibility: measure and improve whether ChatGPT, Gemini, Google AI Mode and Google AI Overviews cite or mention a business, with a fixed question set, share of voice against competitors with a margin of error, the pages AI answers cite and what to do with each, AI bot access in robots.txt, llms.txt and agent files, and Search Console's Generative AI report. Use when someone asks about AI visibility, AI search, ChatGPT SEO, GEO (generative engine optimization), AEO (answer engine optimization), LLM SEO, whether ChatGPT or AI Overviews recommend them, why AI answers cite a competitor, how to track AI share of voice, what AI gets wrong about their product, whether to add llms.txt or Markdown copies, or which AI crawlers to allow."
---

# AI search visibility

This skill measures whether ChatGPT search, the Gemini app, Google AI Mode and Google AI Overviews cite or mention a business, against its competitors, and turns the result into page fixes and outreach. You produce a dated check of a fixed question set, a share for each site with its margin of error, a list of the pages the answers cite with a next step for each, and an access check of what AI agents can read.

## What to ask or check first

- The site's domain, any other domains the brand uses, and the brand name when it differs from the domain (an answer that says "Acme" mentions acme-app.com only if you match "Acme").
- Up to 10 competitors, the ones buyers compare it with first.
- The country to ask from. A check in one country is never compared with a check in another.
- Whether a question set already exists. If it does, use it word for word.
- Search Console access, if the person has it. It supplies the best question wording and Google's own AI numbers.

## Method

### 1. Choose a fixed question set

A trend only means something when you ask the same questions every time. Draft about 30 buying questions with the person, and never fewer than 20. Take real buyer wording first, in this order:

1. Search Console queries that look like AI conversations, and long searches of five words or more that aren't about the brand.
2. The People Also Ask questions Google shows for the searches the business tracks.
3. Reddit and forum threads in the category, and the questions customers ask support or sales.

A buying question is one a person asks while choosing: "What is the best <category> for <use>?", "What is a cheaper alternative to <competitor>?", "Which <category> works with <tool>?". Write it the way a buyer asks, without the business name.

Keep one question per intent. "Where to buy running shoes" and "running shoes online store" get the same answers, so asking both costs twice and makes the margin of error look narrower than it is. The full keep and drop rules, and a sheet to record answers, are in [references/question-set.md](references/question-set.md).

Show the person the draft grouped by intent (best for the job, alternatives and comparisons, use cases and integrations) with each question's source. Save it only when they approve. After that the wording stays fixed, because a changed question starts a new trend.

### 2. Ask each engine and record one row per answer

Ask every question in each engine: ChatGPT with search, the Gemini app, Google AI Mode, and a Google search that shows an AI Overview. Use a new chat for each question so earlier turns don't steer the answer. Record one row per question and engine with exactly one result:

| Result | When |
| --- | --- |
| cited | The answer lists or links a page on one of the brand's domains or a subdomain. |
| mentioned | No such link, but the answer's text mentions a domain or brand name. |
| neither | An AI answer appeared and does neither. |
| no answer | The engine showed no AI answer (common for AI Overviews). |

Cited wins over mentioned. Also record, for each row, every other site the answer cites (one URL per site), the competitors it cites or mentions, and the order in which the answer first mentions the brand and each competitor. If ChatGPT shows the searches it ran, record them too.

Three things never count. A placeholder in an example, such as yourdomain.com or example.com, is never a citation or a mention. An image or thumbnail URL (images.openai.com, gstatic.com) is never a citation. The same URL with a `#:~:text=` fragment is the same page.

Each row is one sample of an answer that changes from run to run. To see how stable an answer is, ask the same question up to 5 times and report a rate ("cited or mentioned in 3 of 5"), with the questions where the samples disagreed.

### 3. Work out share of voice with its margin of error

For each engine, the share is the answers that cite or mention the site divided by the answers read. Answers read are cited, mentioned, neither and no answer. An answer you couldn't get (an error, a refused request) is left out, never counted as neither. Do the same for each competitor on the same answers, and count how often each is mentioned first.

Place within an answer, such as "2 of 3", is where the answer first mentions the site among the site and its competitors only. Other brands in the answer don't count, and place is empty when the site isn't mentioned.

Give every share its margin of error, which depends on the number of different questions (SISTRIX's [study of AI visibility measurement](https://www.sistrix.com/blog/measuring-ai-visibility/) puts it at about ±10 points at 20 prompts and ±4.2 at 100). 本方法取 43 除以问题数的平方根:

| Questions | Margin |
| --- | --- |
| 10 | ±14 points |
| 20 | ±10 points |
| 30 | ±8 points |
| 70 | ±5 points |
| 100 | ±4 points |

Write it as "13% ±8 points (4 of 30)". More questions narrow the margin. Asking the same questions again doesn't, because the error comes from which questions you picked.

### 4. Turn the cited pages into a work list

Pool every page on another site that the answers cite, most cited first, with the count against the check before. For each, decide what kind of page it is (list, review, directory, app store, forum thread, video, a competitor's own page) and whether it already mentions the business. Then pick the next step. Pitch a list's editor with a real reason to add the business, keep a list that mentions it accurate, complete a directory listing, answer a thread openly as yourself, or build the business's own page when the answers cite a competitor's. The page types, steps and the facts check are in [references/cited-pages-and-facts.md](references/cited-pages-and-facts.md).

Google's post on [the AI search conversation](https://developers.google.com/search/blog/2026/12/the-ai-search-conversation) asks businesses to take part openly. Never pay for a mention or for secret praise.

ChatGPT's own searches (Google calls this [query fan-out](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide#is-seo-still-relevant)) show what a page needs to cover. A search that keeps coming back becomes a section of the page that answers the question. Don't build a page for each one, because Google says making pages for fan-out queries to manipulate its results [breaks its scaled content abuse policy](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide#create-valuable-content).

### 5. Check what AI agents can read

Run the free crawl. It needs no account:

用浏览器或 curl 手工读取目标站的 robots.txt、/llms.txt、/.well-known/ 下的 agent 文件，并检查页面是否含 nosnippet 或 max-snippet:0：手工检查报告搜索机器人与训练机器人 robots.txt 各自放行了哪些（两者分开列，因为屏蔽训练是选择、屏蔽搜索会让站点进不了 AI 答案），页面是否有 Markdown 副本、/llms.txt 是否存在且链接可达、agent 文件是否可读、以及哪些页面含 nosnippet 或 max-snippet:0（按 Google AI features 指南，此类页面进不了 AI Overviews 与 AI Mode）。要比较竞品的 robots.txt 与 llms.txt，逐站手工读取对比。机器人清单与每项发现的读法见 [references/agent-access.md](references/agent-access.md)。

Be straight about llms.txt. Google says its Search, AI features included, [doesn't use llms.txt or Markdown files](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide#mythbusting), and that adding them neither helps nor harms. They can help other agents read the site. Never promise a Google ranking or citation from them.

### 6. Read Search Console's AI numbers

Google's Generative AI performance report is not in the Search Console API, so ask the person to export it as CSV (Performance, Generative AI features, web search, the last full month, with clicks, impressions and CTR on), and to share the Generative AI query groups from the Insights report if they have them. Then do the checks Google's guide [suggests](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide#searchconsole):

- Set each page's AI impressions beside its web impressions for the same dates.
- Read the pages with the highest AI click-through rate, and the pages that earn clicks every month rather than in one spike, for what they share.
- Treat a query group for a topic the business sells with an impression share of 0 to 20% as a job for the page that should answer it.

If the export has no AI rows, ask the person to check that the site is [included in Search generative AI features](https://support.google.com/webmasters/answer/16908024) in Search Console's settings.

## How to read the result

- A change smaller than the margin isn't a trend yet. At 30 questions, 13% to 18% is noise.
- Compare only checks of the same question set in the same country. If the set changed, say the trend restarts.
- No answer and neither are different. An AI Overview that didn't appear says nothing about the site.
- Neither today isn't proof the site will never be cited. Each row is one sample.
- Mentioned is a text match. A brand named after an ordinary word can match by accident, so read the excerpt.
- A page that couldn't be read is "unknown", never "doesn't mention you". Pitching an editor whose list already includes the business wastes the pitch.
- AI Overview and AI Mode presence in Search Console is Google's measure. Your hand check is a sample. Report them apart and never add them together, or add engines together.
- Don't claim a page change caused a citation unless the same questions moved by more than the margin.

## What to deliver

1. The question set, its date and country.
2. A table per engine: site and each competitor, share with margin, cited and mentioned counts, times mentioned first.
3. The rows where the samples disagreed, if you took more than one.
4. The cited pages work list: URL, type, answers citing it, mentions the business (yes, no, unknown), next step.
5. The access findings, with search bots and training bots apart.
6. Search Console's AI pages and topics, if exported.
7. The date of the next check, with the same questions.
