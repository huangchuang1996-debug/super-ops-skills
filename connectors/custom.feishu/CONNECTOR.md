# Feishu — custom connector (verified 2026-11-22)

App: **Kavi助手**, App ID `cli_ab89bf724e389cb3`, published 2026-11-22 23:06 CST, version 1.0.0, status 已启用.
Detail page: https://open.feishu.cn/app/cli_ab89bf724e389cb3/baseinfo

**App Secret is NOT stored anywhere in Muse** — not in this doc, not in memory, not in a file.
It is supplied per run only by the runtime environment (injected, never typed
on a command line, never printed, never written to a file/log/memory).
Remediation 2026-12-02: the inline `FEISHU_APP_ID=... FEISHU_APP_SECRET=...`
command-line pattern was removed from all scripts and docs below; earlier
copies live only in the runtime's stored command history, which cannot be
purged from here — credential rotation is handled separately. (Same evening:
`test_mcp.py` / `test_call.py` were also fixed — they had still passed the
secret as `-s` argv to the MCP child; they now pass it via the child env,
same as `run_mcp.sh`. No `-s` secret passing remains anywhere.) If the
environment has no credentials, retrieve the Secret again from the Feishu
developer console (Credentials page, eye icon) and inject it via the
runtime's env channel for that run only.

## What was verified

- Tenant token: `POST https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal`
  returned code 0, expire ~7186s. Harmless read `GET /open-apis/im/v1/chats?page_size=1`
  returned code 0, `success`, 0 items (bot is not in any chat yet).
- Official MCP `@larksuiteoapi/lark-mcp` **0.5.1**, installed locally at
  `~/workspace/feishu-mcp/node_modules/@larksuiteoapi/lark-mcp/`.
  Install needed `--ignore-scripts`: a plain `npm install` fails on this VM
  rebuilding `keytar` via node-gyp (`EPERM: fchown` extracting the Node headers tarball).
  Consequence: the built-in User Access Token store is disabled
  ("will be disabled. but you can still use it with memory store") — app-identity
  calls work; user-identity login via `lark-mcp login` was not verified here.
- MCP stdio `initialize` → server `Feishu/Lark MCP Server 0.5.1`.
  `tools/list` with `preset.default` → **19 tools**: bitable app/table/field/record
  create/list/search/update, contact user batchGetId, docx rawContent, drive
  permissionMember create, im chat create/list/members, im message create/list,
  wiki node search / space getNode, docx builtin search/import.
  `preset.light` → 10 tools.
- MCP `tools/call im_v1_chat_list {"page_size":1}` → `isError: false`,
  `{"has_more":false,"items":[],"page_token":""}`.

## Permissions granted (23, all 已开通, none pending approval)

- App identity (12): im:chat:create, im:chat, im:message, wiki:wiki, wiki:wiki:readonly,
  docx:document, bitable:app, drive:drive, docs:document:import,
  contact:user.id:readonly, calendar:calendar, task:task
- User identity (11): im:chat, im:message, wiki:wiki, wiki:wiki:readonly,
  docx:document, bitable:app, drive:drive, docs:document:import,
  contact:user.id:readonly, calendar:calendar, task:task
- Redirect URL: `http://localhost:3000/callback`
- Robot capability added; available scope: partial members (黄).

## How to run (cloud VM)

Credentials come from the runtime environment only (injected, never on a
command line). The scripts read `FEISHU_APP_ID` / `FEISHU_APP_SECRET` from
the environment and refuse to run without them:

```sh
~/workspace/feishu-mcp/run_mcp.sh
```

Or via the test helpers in `~/workspace/feishu-mcp/`:
`verify_tenant.py` (tenant token + chat list), `test_mcp.py` (initialize + tools/list),
`test_call.py` (one harmless tool call). All read credentials from env only.

## Limits / untested

- **Drive upload_all checksum is Adler-32 (decimal string), NOT SHA256** — sending a SHA256 hex string fails with 1062008 "checksum param Invalid" (learned 2026-12-02; `zlib.adler32(data) & 0xFFFFFFFF`, send as decimal). Also `GET /drive/v1/files/{token}/meta` 404'd for an uploaded file on 2026-12-02; verify uploads with the folder list `GET /drive/v1/files?folder_token=...` instead, which returns name/type/token/url. Uploaded .xlsx/.docx land as type `file` in Drive (openable in Feishu's viewers; not auto-converted to native Sheet/Doc).

- Muse's Secure Vault declined this provider as `multi_secret` (one connector holds
  exactly one secret), so there is no registered `custom.feishu` vault connector.
- User-identity (`user_access_token`) flows, calendar/task writes, sending a message,
  and inviting the bot to a group were **not** run. Sending a message needs the user
  to add the bot to a chat first (chat list is currently empty).
- The tenant token expires in ~2 hours; the MCP server refreshes it from the
  App ID/Secret each run.
