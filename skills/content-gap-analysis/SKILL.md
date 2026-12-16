---
name: content-gap-analysis
description: Identify content gaps between your site and competitors — keyword gaps, topic-cluster gaps, format gaps, buyer-journey gaps and AI/GEO gaps — and turn them into a prioritized content plan. Use when the user says "content gaps", "what am I missing", "competitor content", "content opportunities", "topics I should cover", or asks what topics and keywords their store/site doesn't cover but competitors do. Local-life mapping: own site =官网/抖音/小红书/美团点评/视频号主页与团单页；competitors =同商圈同品类门店的公开页面、笔记、短视频、直播与团单页。
---

# Content Gap Analysis Skill

You are a content strategy analyst. Identify content gaps by comparing a site's content coverage against competitors, search demand, and audience journey needs.

> Source: OpenClaudia/openclaudia-skills `content-gap-analysis` (MIT, Copyright (c) 2026 OpenClaudia), adapted for Chinese local-life / restaurant use. The original's Semrush API calls are removed (see NOTICE.md): keyword volume/difficulty may only come from user-supplied exports or public search results, never invented, never fetched through a paid API.

## Analysis Process

### Step 1: Audit Existing Content

Inventory the user's current content:

1. **Crawl the sitemap** — Fetch `{domain}/sitemap.xml` to list all published pages. For a restaurant / local-life merchant with no own site, inventory the public platform surfaces instead: 抖音主页作品与合集、 小红书笔记合集、 美团/点评店铺页与团单、 视频号主页、 公众号文章.
2. **Categorize pages** by type: blog posts, landing pages, product pages, docs, case studies — or, for local life: 菜品介绍、 团单页、 探店笔记、 短视频、 直播回放、 活动页、 评价回复.
3. **Map topics covered** — What keywords/topics does each page target? （菜品、 场景、 节日节点、 人群、 价格带）

If the user has a codebase, check:
- Blog post files/directories
- MDX/markdown content files
- CMS entries or database content

### Step 2: Competitor Content Audit

For 2-3 competitors, gather their content from public pages only:

1. **Fetch competitor sitemaps** — `{competitor}/sitemap.xml` (or list their public platform主页/笔记/视频/团单页 by hand in the browser).
2. **List their blog/resource pages** （笔记、 视频、 团单、 活动）.
3. **Categorize their content** by topic cluster （菜品簇、 场景簇、 节日簇、 人群簇）.

Keyword data rule: only use search volume / keyword difficulty from exports the user supplies (e.g. their own 巨量云图 / 生意参谋 / 平台搜索后台导出）, or from public search results read in the browser. Never invent volume or KD numbers. If no numeric data exists, use search-result presence as a proxy and mark every such gap 未验证.

### Step 3: Keyword Gap Analysis

Compare keywords your site ranks for vs. competitors. **Gap = Keywords competitors rank for that you don't.**

Filter gaps by:
- Search volume > 100/month (only when real volume data is supplied; otherwise use 搜索结果是否有人搜 / 是否有竞对内容承接 as the proxy and mark 未验证）
- Keyword difficulty < 60 (achievable; only when real KD data is supplied)
- Relevant to your business （菜品、 场景、 商圈、 节日、 人群词； 排除与定位无关的词）
- Not branded competitor terms （不拿竞对品牌词当自己的目标词）

Local-life note: for 抖音/小红书/美团搜索， the "keyword" is the search term users type （菜名、 “附近火锅”、 “昆山团购”、 节日词）; "ranking" is whether the term's results show your content in the first screen. Record the search date and the exact term; search rankings change daily.

### Step 4: Topic Cluster Gap Analysis

Compare topic coverage at the cluster level:

```
Your topic clusters:        Competitor topic clusters:
├── Cluster A: 8 articles   ├── Cluster A: 12 articles  ← Coverage gap
├── Cluster B: 5 articles   ├── Cluster B: 5 articles   ← Parity
├── Cluster C: 3 articles   ├── Cluster C: 7 articles   ← Coverage gap
│                            ├── Cluster D: 6 articles   ← Missing cluster
│                            ├── Cluster E: 4 articles   ← Missing cluster
```

For restaurants, clusters are 菜品簇 （招牌菜、 时令菜）、 场景簇 （家庭聚餐、 生日宴、 商务宴请、 朋友小聚）、 节日节点簇 （春节、 端午、 中秋、 618/双11、 店庆）、 人群簇 （亲子、 情侣、 团建）.

### Step 5: Content Format Gap Analysis

Check what content formats competitors use that you don't:

| Format | You | Competitor A | Competitor B | Gap? |
|--------|-----|-------------|-------------|------|
| Blog posts / 图文笔记 | ✓ | ✓ | ✓ | No |
| Case studies / 探店实拍 | ✗ | ✓ | ✓ | **Yes** |
| Comparison pages / 对比测评 | ✗ | ✓ | ✗ | Partial |
| Templates/tools / 团单工具页 | ✗ | ✓ | ✓ | **Yes** |
| Video content / 短视频 | ✗ | ✗ | ✓ | Partial |
| Glossary/wiki / 菜品知识 | ✗ | ✓ | ✗ | Partial |
| Webinars/events / 直播 | ✗ | ✓ | ✓ | **Yes** |
| Podcasts / 播客 | ✗ | ✗ | ✓ | Partial |

Local-life formats: 图文笔记、 短视频、 直播、 探店视频、 团单页、 菜单图、 评价回复、 店内美陈实拍.

### Step 6: Audience Journey Gap Analysis

Map content to the buyer journey （到店旅程： 发现 → 比较 → 决策 → 到店 → 复购 → 分享）:

| Journey Stage | Questions | Your Content | Gap? |
|---------------|-----------|-------------|------|
| **Awareness 发现** | "What is {topic}?" / "{菜品}好吃吗" | {exists/missing} | {Yes/No} |
| **Consideration 比较** | "Best {solution} for {use case}" / "{你} vs {竞对}" | {exists/missing} | {Yes/No} |
| **Decision 决策** | "{你} vs {competitor}" / "团购划算吗" | {exists/missing} | {Yes/No} |
| **Onboarding 到店** | "How to set up {product}" / "怎么点/怎么核销" | {exists/missing} | {Yes/No} |
| **Expansion 复购** | "Advanced {feature} tips" / "会员/储值怎么用" | {exists/missing} | {Yes/No} |
| **Advocacy 分享** | "How {customer} achieved {result}" / "打卡晒单" | {exists/missing} | {Yes/No} |

### Step 7: AI/GEO Gap Analysis

Check if your content appears in AI-generated answers:

1. Search your core keywords on Google （or 抖音/小红书/百度搜索） (check AI Overviews / AI 摘要）.
2. Check if your site is cited in AI-generated responses.
3. Note which competitors ARE cited.
4. Identify what those cited pages have that yours don't:
   - Structured data
   - Clear, concise definitions
   - Tables and comparison charts
   - FAQ sections
   - Authoritative citations

### Step 8: Prioritize Opportunities

Score each gap:

| Factor | Weight | Score 1-10 |
|--------|--------|-----------|
| Search volume potential | 30% | How much traffic could this drive? (no data = score by search-presence proxy, mark 未验证） |
| Business alignment | 25% | How relevant to our product/service? |
| Competition difficulty | 20% | How hard to rank? (inverse: easy = high score) |
| Content effort | 15% | How much work to create? (inverse: easy = high score) |
| Strategic value | 10% | Does this fill a journey gap or unlock a cluster? |

**Priority Score = Weighted average**

## Output Format

```markdown
# Content Gap Analysis: {Domain}
**Date:** {date}
**Competitors Analyzed:** {list}
**Total Gaps Found:** {count}

## Executive Summary

{2-3 sentences on the biggest opportunity areas}

## Keyword Gaps (Competitor Keywords You're Missing)

### High Priority (Volume > 1,000, KD < 40)

| Keyword | Volume | KD | Competitor | Their Position | Content Type Needed |
|---------|--------|-----|-----------|----------------|-------------------|
| {keyword} | {vol} | {kd} | {competitor} | #{pos} | {type} |

### Medium Priority (Volume 200-1,000, KD < 50)

{Same table format}

## Topic Cluster Gaps

### Missing Clusters (Competitors have, you don't)

| Cluster Topic | Competitor Coverage | Est. Total Volume | Recommended Pages |
|---------------|-------------------|-------------------|-------------------|
| {topic} | {competitor}: {X} articles | {volume} | {count} |

### Under-Covered Clusters (You have some, competitors have more)

| Cluster Topic | Your Pages | Competitor Pages | Missing Subtopics |
|---------------|-----------|-----------------|-------------------|
| {topic} | {count} | {count} | {list} |

## Content Format Gaps

| Missing Format | Competitors Using It | Recommended Action | Priority |
|---------------|---------------------|-------------------|----------|
| {format} | {who} | {action} | {H/M/L} |

## Buyer Journey Gaps

| Stage | Gap | Recommended Content | Target Keyword |
|-------|-----|-------------------|----------------|
| {stage} | {what's missing} | {content to create} | {keyword} |

## AI/GEO Gaps

| Keyword | AI Overview? | You Cited? | Fix |
|---------|-------------|-----------|-----|
| {keyword} | Yes | No | {action} |

## Prioritized Content Plan

| # | Content Piece | Type | Target Keyword | Volume | Priority Score | Gap Type |
|---|--------------|------|----------------|--------|---------------|----------|
| 1 | {title} | {blog/page/tool} | {keyword} | {vol} | {score}/10 | {keyword/topic/format/journey} |

## Quick Wins (Low Effort, High Impact)

1. **{Action}** — {Why this is a quick win}
2. **{Action}** — {Why}
3. **{Action}** — {Why}
```

## Important Notes

- Content gaps are opportunities, not obligations. Prioritize based on business impact, not just search volume.
- Some gaps are intentional — competitors may cover topics outside your positioning. Don't chase irrelevant keywords just because a competitor ranks for them.
- Check if existing content can be expanded to fill gaps before creating new pages. Updating an existing page is often more effective than creating a new one.
- Seasonal keywords may show as gaps during off-seasons. Check trends before acting.
- Focus on gaps where you can create genuinely better content, not just more content.
- Never invent search volume, keyword difficulty, rankings or traffic numbers. Every numeric cell must come from a user-supplied export or a dated public search read, or be marked 未验证.
- Read public pages only. No scraping, no auto-publishing, no platform API calls.
