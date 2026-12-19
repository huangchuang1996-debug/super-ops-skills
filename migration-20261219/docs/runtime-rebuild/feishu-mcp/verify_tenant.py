#!/usr/bin/env python3
"""Verify Feishu app credentials transiently: get tenant_access_token, then a harmless read.
Reads FEISHU_APP_ID / FEISHU_APP_SECRET from the environment only.
Prints only status codes, counts and non-sensitive fields. Never prints tokens or secrets.
"""
import json, os, sys, urllib.request, urllib.error

APP_ID = os.environ.get("FEISHU_APP_ID", "")
APP_SECRET = os.environ.get("FEISHU_APP_SECRET", "")
if not APP_ID or not APP_SECRET:
    print(json.dumps({"ok": False, "step": "env", "error": "missing credentials in env"}))
    sys.exit(1)

def _opener():
    # This VM reaches the internet via its egress proxy (HTTPS_PROXY in env);
    # urllib does not reliably pick that up on its own, so wire it explicitly.
    return urllib.request.build_opener(urllib.request.ProxyHandler())

_OPENER = _opener()

def post(url, payload, token=None):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with _OPENER.open(req, timeout=20) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode())
        except Exception:
            body = {}
        return e.code, body

def get(url, token):
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", f"Bearer {token}")
    try:
        with _OPENER.open(req, timeout=20) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            body = json.loads(e.read().decode())
        except Exception:
            body = {}
        return e.code, body

status, body = post("https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal",
                    {"app_id": APP_ID, "app_secret": APP_SECRET})
code = body.get("code")
if status != 200 or code != 0:
    print(json.dumps({"ok": False, "step": "tenant_access_token", "http": status, "code": code, "msg": body.get("msg")}, ensure_ascii=False))
    sys.exit(1)
token = body.get("tenant_access_token", "")
print(json.dumps({"ok": True, "step": "tenant_access_token", "http": status, "code": code, "expire_seconds": body.get("expire"), "token_present": bool(token)}, ensure_ascii=False))

# Harmless read: list chats, page_size 1, app identity
status2, body2 = get("https://open.feishu.cn/open-apis/im/v1/chats?page_size=1", token)
data = body2.get("data") or {}
items = data.get("items") or []
print(json.dumps({"ok": status2 == 200 and body2.get("code") == 0, "step": "im_v1_chats_list", "http": status2, "code": body2.get("code"), "msg": body2.get("msg"), "returned_items": len(items), "has_more": data.get("has_more")}, ensure_ascii=False))
