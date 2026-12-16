---
name: feishu_bitable_daily_sync
description: '核对五家店飞书多维表格同步是否仍在运行、同步并重建检索库；同步已停时按冻结截止日回答，不假装数据新鲜。'
---

# Feishu Bitable Daily Sync

## Check the schedule still exists before you assume freshness

- Verify the daily sync job is still scheduled and enabled before you describe the library as current, because a deleted job leaves a frozen library that still answers queries.

- Treat a job the user deleted on purpose as deleted, and do not restore, recreate or re-pitch it unless the user asks for it back.

- State the frozen cutoff and record count on every data answer served from a library whose sync has stopped, and name which dates and columns are missing instead of implying coverage.

- Warn that restoring a long-stopped sync may need fresh device authorisation when its refresh token has lapsed, and check that before promising a catch-up run.

## Force refresh the current month

- Check that the live extraction script supports a force refresh flag before you trust a daily run.

- Treat a table marked done as still open when it belongs to the current month, because new records arrive in it every day.

- Apply the force refresh patch only when no sync is running, back up both scripts first, and verify with py_compile and sh -n.

## Run the sync and verify it landed

- Run the sync with credentials from environment variables only, and never print them or write them to a file or log.

- Record the stores.db count before and after the run, and expect it to stay the same or grow because upsert never duplicates a record.

- Check that the current month trend table holds the latest date present in Feishu.

- Treat missing August and September 1 to 15 data for Haiyuji and Zhixiaoguan as expected, and treat PARTYKING as Douyin only.

## Discover new month tables first

- The daily job's step 0 runs `discover_monthly.py`, which re-reads the five
  stores' 月份入口 tables (the Feishu monthly entry) and registers any
  unregistered month base (inventory + DB + schema) before the clear/extract
  steps run. Never conclude "no new month tables" from the local inventory
  alone, because a new month base can exist in Feishu before the inventory
  has an entry for it.
- Do not use Drive search for discovery: under the app identity the suite
  search only returns the app's own uploaded files, and
  /drive/v1/files/search answers 99991663 under the tenant token.
- A table that cannot be read yet goes to the `sync_retries` ledger
  (per-table: failure code/msg, role 门店月表/总览/总控， first/last attempt,
  attempts, pending/resolved). Never treat an old table's total row count as
  proof that store is synced.

## Resume after an interruption

- Resume from the last completed base and table in sync_log.md, and re-read a partial table because upsert by record ID is safe.

- When a new month starts, discovery (above) registers it automatically; a
  manual `--mode schema --only <token>` run is only a fallback.

## Answer only from the rebuilt library

- Rebuild the retrieval library after extraction, and do not answer from retrieval.db until a sync has rebuilt it after the latest backfill.

- For structured figures use `query_store.py` (store / platform / scope /
  explicit dates). It registers every batch in the `query_batches` ledger
  with source version, coverage days, rows actually read, missing days and a
  content checksum — cite the batch_id so daily, weekly and Feishu
  tables/docs/charts share one verified batch of numbers. An empty field is
  unknown / 平台未返回, never zero; split and merged scopes stay separate.
  Batch identity includes platform, host type and metric scope, so the same
  row set under different query ranges gets its own receipt.

- **Logical role 指标明细 switched physical table on 2026-10-24** (Windows
  monthly-table registration switch date): dates before it read the 指标明细
  table, from it read 经营指标明细 (different table IDs). A range straddling
  the switch reads both, split by row date — no double-count. The legacy
  table's last row is 2026-10-23; its history is kept, never re-pointed.
  The mapping lives in stores.db `table_roles`, written at discovery
  (new base registered) and at schema (sync) by
  `extract_all.record_table_roles`, and resolved by `query_store.fetch`
  (date-rule fallback when a base has no row).

## Available connectors

- [Feishu](~/workspace/custom-connectors/custom.feishu/CONNECTOR.md) for the app identity and the verified Bitable read operations.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Narrow the force refresh to the trend table only when a full current month refresh is too slow for the scheduled window.

> 许可：自研原创，无第三方许可问题。
