#!/usr/bin/env python3
"""Call one harmless MCP tool: im_v1_chat_list page_size 1. Env credentials only."""
import json, os, subprocess, sys, select
APP_ID = os.environ.get("FEISHU_APP_ID", "")
APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "")
if not APP_ID or not APP_SECRET:
    print(json.dumps({"ok": False, "error": "missing credentials in env"})); sys.exit(1)
cmd = ["node", os.path.expanduser("~/workspace/feishu-mcp/node_modules/@larksuiteoapi/lark-mcp/dist/cli.js"),
       "mcp", "-t", "preset.default"]
# Credentials reach the child via its environment only (the lark-mcp CLI reads
# APP_ID/APP_SECRET from process.env) — never as -a/-s argv (ps-visible).
# Same pattern as run_mcp.sh (2026-12-02 remediation).
child_env = {**os.environ, "APP_ID": APP_ID, "APP_SECRET": APP_SECRET}
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1, env=child_env)
def send(o):
    proc.stdin.write(json.dumps(o)+"\n"); proc.stdin.flush()
def recv(timeout=30):
    r,_,_ = select.select([proc.stdout], [], [], timeout)
    if not r: return None
    line = proc.stdout.readline()
    return json.loads(line) if line else None
try:
    send({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"kavi-test","version":"1.0"}}})
    init = recv()
    assert init and "result" in init, f"init failed: {str(init)[:200]}"
    send({"jsonrpc":"2.0","method":"notifications/initialized"})
    send({"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"im_v1_chat_list","arguments":{"page_size":1}}})
    res = recv()
    if not res or "result" not in res:
        print(json.dumps({"ok": False, "step": "tools/call", "got": str(res)[:300]}, ensure_ascii=False)); sys.exit(1)
    result = res["result"]
    print(json.dumps({"ok": not result.get("isError", False), "step": "im_v1_chat_list", "isError": result.get("isError", False), "content_preview": str(result.get("content"))[:400]}, ensure_ascii=False))
finally:
    try: proc.stdin.close()
    except Exception: pass
    try: proc.terminate(); proc.wait(timeout=5)
    except Exception:
        try: proc.kill()
        except Exception: pass
