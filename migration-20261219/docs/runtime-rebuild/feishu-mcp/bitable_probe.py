#!/usr/bin/env python3
"""Probe app-identity access to Bitable bases. Env credentials only.
Usage: python3 bitable_probe.py [app_token ...]
Prints only code/msg, table names, field counts, record counts. No tokens/secrets.
"""
import json, os, sys, urllib.request, urllib.error
APP_ID = os.environ.get("FEISHU_APP_ID", "")
APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "")
if not APP_ID or not APP_SECRET:
    print(json.dumps({"ok": False, "error": "missing credentials in env"})); sys.exit(1)
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler())
def req(method, url, token=None, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(url, data=data, method=method)
    r.add_header("Content-Type", "application/json; charset=utf-8")
    if token:
        r.add_header("Authorization", f"Bearer {token}")
    try:
        with OPENER.open(r, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode())
        except Exception:
            body = {}
        return e.code, body
    except Exception as e:
        return 0, {"error": str(e)[:200]}

status, body = req("POST", "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
                   payload={"app_id": APP_ID, "app_secret": APP_SECRET})
if body.get("code") != 0:
    print(json.dumps({"ok": False, "step": "tenant_token", "http": status, "code": body.get("code"), "msg": body.get("msg")}, ensure_ascii=False)); sys.exit(1)
token = body["tenant_access_token"]
print(json.dumps({"ok": True, "step": "tenant_token", "expire": body.get("expire")}, ensure_ascii=False))

for app_token in sys.argv[1:]:
    status, body = req("GET", f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables", token=token)
    tables = (body.get("data") or {}).get("items") or []
    out = {"app_token": app_token, "http": status, "code": body.get("code"), "msg": body.get("msg"),
           "tables": [{"table_id": t.get("table_id"), "name": t.get("name")} for t in tables]}
    print(json.dumps(out, ensure_ascii=False))
    for t in tables[:3]:
        tid = t.get("table_id")
        s2, b2 = req("GET", f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{tid}/fields", token=token)
        fields = (b2.get("data") or {}).get("items") or []
        s3, b3 = req("GET", f"https://open.feishu.cn/open-apis/bitable/v1/apps/{app_token}/tables/{tid}/records?page_size=1", token=token)
        total = (b3.get("data") or {}).get("total")
        print(json.dumps({"table": t.get("name"), "table_id": tid, "fields_http": s2, "fields_code": b2.get("code"),
                          "field_names": [f.get("field_name") for f in fields],
                          "records_http": s3, "records_code": b3.get("code"), "records_msg": b3.get("msg"), "total_records": total}, ensure_ascii=False))
