#!/usr/bin/env python3
"""Test lark-mcp stdio server transiently: initialize + tools/list with preset.light.
Reads FEISHU_APP_ID / FEISHU_APP_SECRET from env only. Prints only tool names/counts.
"""
import json, os, subprocess, sys

APP_ID = os.environ.get("FEISHU_APP_ID", "")
APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "")
if not APP_ID or not APP_SECRET:
    print(json.dumps({"ok": False, "error": "missing credentials in env"}))
    sys.exit(1)

cmd = ["node", os.path.expanduser("~/workspace/feishu-mcp/node_modules/@larksuiteoapi/lark-mcp/dist/cli.js"),
       "mcp", "-t", "preset.light"]
# Credentials reach the child via its environment only (the lark-mcp CLI reads
# APP_ID/APP_SECRET from process.env) — never as -a/-s argv (ps-visible).
# Same pattern as run_mcp.sh (2026-12-02 remediation).
child_env = {**os.environ, "APP_ID": APP_ID, "APP_SECRET": APP_SECRET}
proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, bufsize=1, env=child_env)

def send(obj):
    proc.stdin.write(json.dumps(obj) + "\n")
    proc.stdin.flush()

def recv(timeout=30):
    import select
    r, _, _ = select.select([proc.stdout], [], [], timeout)
    if not r:
        return None
    line = proc.stdout.readline()
    if not line:
        return None
    try:
        return json.loads(line)
    except Exception:
        return {"raw": line[:200]}

try:
    send({"jsonrpc": "2.0", "id": 1, "method": "initialize",
          "params": {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "kavi-test", "version": "1.0"}}})
    init = recv()
    if not init or "result" not in init:
        print(json.dumps({"ok": False, "step": "initialize", "got": str(init)[:300]}, ensure_ascii=False))
        sys.exit(1)
    print(json.dumps({"ok": True, "step": "initialize", "server": (init.get("result") or {}).get("serverInfo")}, ensure_ascii=False))
    send({"jsonrpc": "2.0", "method": "notifications/initialized"})
    send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
    lst = recv()
    if not lst or "result" not in lst:
        print(json.dumps({"ok": False, "step": "tools/list", "got": str(lst)[:300]}, ensure_ascii=False))
        sys.exit(1)
    tools = (lst.get("result") or {}).get("tools") or []
    names = [t.get("name") for t in tools]
    print(json.dumps({"ok": True, "step": "tools/list", "tool_count": len(names), "tools": names}, ensure_ascii=False))
finally:
    try:
        proc.stdin.close()
    except Exception:
        pass
    try:
        proc.terminate()
        proc.wait(timeout=5)
    except Exception:
        try:
            proc.kill()
        except Exception:
            pass
    err = ""
    try:
        err = proc.stderr.read() or ""
    except Exception:
        pass
    if err.strip():
        print(json.dumps({"stderr_tail": err.strip()[-500:]}, ensure_ascii=False))
