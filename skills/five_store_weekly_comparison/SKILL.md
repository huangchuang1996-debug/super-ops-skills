---
name: five_store_weekly_comparison
description: '按同一口径对比五家店两周经营：先对齐天数，再看曝光和退款，最后报净额。'
---

# Five Store Weekly Comparison

## Compare the same days, not the same totals

- Fix the two windows first and state them up front with the store names and the source tables behind the figures.

- Count the days each store actually has in each window and divide totals by those days before you compare weeks.

- Treat a week with fewer covered days as a shorter week and say so instead of reporting its raw total as a fall.

- Check which days each single channel column actually covers and use the combined Meituan plus Dianping total when the single columns are sparse.

- Answer only from the rebuilt retrieval library and name the sync date and record count behind every figure you report.

## Check exposure before you blame sales

- Pull paid exposure and paid orders for 推广通 alongside turnover before you judge whether demand fell.

- Pull natural orders per day and average order value so a paid traffic change does not read as a demand change.

- Pull live stream sessions and turnover per session so a fall in session count does not read as a fall in session quality.

- Check ranking and local promotion snapshots only inside the dates they actually cover and name their last covered date when the window runs past it.

- Give the exposure verdict first and let it decide whether the advice targets traffic, conversion or operations.

## Quote net amounts alongside gross amounts

- Report turnover minus refunds beside every gross figure and lead with the net change when the two disagree.

- Treat refunds as lagging because a refund in this week can belong to a coupon sold in an earlier week.

- Check the coupon counts behind a refund spike before you claim that the coupons sold this week were the ones refunded.

- Report refunds per store and per channel so one store refund spike does not read as a five store fall.

## Re-add the daily rows before you send

- Re-add the daily rows for every total before you send anything and use the daily sum as the total.

- Never trust a summary row or a total row and never use a total that covers fewer days than the window.

- Check that the last day of the window is present in every daily series before you report a weekly total.

- Never state a single platform total as an all platform total and never add single platform figures into a merged figure.

- Never copy a number from a screenshot without re-querying the library for the same table and date range and list every discrepancy by table, date range and count.

- Deliver the weekly report as Feishu tables and documents with charts and not as slides unless the user explicitly asks for slides.

## Name what is missing before you advise

- List the days and channels still missing for each store before you give advice and adjust the comparison for them.

- Treat the August and early September absence for 海屿季 and 芝小官 as expected rather than a gap to backfill.

- Treat PARTYKING as Douyin only and never report a Meituan or Dianping zero for it as a missing day.

- State the blind spots plainly when a table ends early, such as a ranking table that stops before the comparison window ends.

- Ask the user about a backfill decision only once and keep the pending gap visible in the answer until they decide.

## Available connectors

- [Feishu](~/workspace/custom-connectors/custom.feishu/CONNECTOR.md) for the verified Bitable reads behind the figures.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Compare a single store against its own earlier weeks when the five stores covered different days.

- Split Douyin, Meituan and Dianping before you combine them when one channel drives the whole change.

- Rebuild the retrieval library after any backfill and recheck the missing days before you reuse an earlier comparison.

> 许可：自研原创（本机创建，无第三方许可问题；2026-12-11 许可补核第四批登记）。
