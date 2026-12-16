# Collector matrix (runtime detection)

Detection is **environment-specific**. Never assume Kimi, Capy Bridge, or Chrome extension exist.

## Detection script

```bash
python <skill>/scripts/detect_collectors.py
# or from skill dir:
python scripts/detect_collectors.py
```

Returns JSON flags used to build the gather plan.

## Collectors

| id | How to detect | Use for | Caps |
|----|---------------|---------|------|
| `web_search` | `~/.claude/skills/web-search/scripts/web_search.py` exists or `web-search` skill available | General discovery | count ≤ 15/query bursts |
| `http_curl` | `curl` in PATH | Official pages, public HTML/JSON | timeouts; no auth cookies unless user bridge |
| `youtube_transcript` | youtube-video-to-transcript skill/scripts or `youtube_transcript_api` | Captions | per-video |
| `browser_capy` | Capy/chrome-session bridge machines API shows browser client online | Login-walled IG/LI/ads UI | 1 agent ↔ 1 session; ≤2 tabs |
| `browser_kimi` | kimi-webbridge skill present AND daemon status extension_connected | Same as browser, user Chrome | 1 session name per agent; ≤2 tabs; no mass newTab |
| `device_bridge` | device bridge online (for terminal to localhost daemon) | Support kimi/local tools | no tab spam |

## Selection algorithm

```
plan = []
always add web_search if present else pure curl/search alternatives
always add http_curl if present
if module needs video captions and youtube_transcript: enable
browser_enrich_possible defaults FALSE from detect_collectors.py
only set true after live confirm (kimi extension_connected OR browser clientType)
if module in {social_instagram, social_linkedin, ads} and browser_enrich_possible:
  only use browser if web/archive path insufficient OR user requested logged-in depth
else:
  document login wall gaps in contract blockers
```

**Insufficiency heuristic (when to open browser):** zero items_captured on primary surface, or explicit login_wall on public fetch, and user asked standard/max depth — still require confirm.

## Hard bans

- Hardcoding kimi as required
- Starting browser when web satisfies the module at requested depth
- Parallel agents sharing one browser session name
- Unbounded navigate(newTab:true)

## User logged-in note

Browser paths use **the user's existing sessions** when bridges are connected. If not logged in, capture wall state and continue.
