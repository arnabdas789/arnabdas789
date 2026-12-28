import os, json, html, textwrap, urllib.request
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
API_BASE = "https://api." + "github.com"

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-CommLink-Sync"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

entries = []
seen = set()

# 1. Fetch public issue/PR comments across ALL GitHub repos
try:
    events = gh_get(f"{API_BASE}/users/{USER}/events/public?per_page=40")
    for ev in events:
        if ev.get("type") == "IssueCommentEvent":
            repo = ev.get("repo", {}).get("name", USER)
            p = ev.get("payload", {})
            c = p.get("comment", {})
            issue_title = (p.get("issue", {}).get("title") or "Discussion").strip()
            author = c.get("user", {}).get("login") or ev.get("actor", {}).get("login", "guest")
            body = (c.get("body") or "").replace("\r", " ").replace("\n", " ").strip()
            cid = str(c.get("id") or body[:30])
            if cid in seen or not body:
                continue
            seen.add(cid)
            ts = (c.get("updated_at") or ev.get("created_at") or "")[:10]
            entries.append((author, repo, issue_title, body, ts))
except Exception:
    pass

# 2. Fetch external threads & maintainer replies where arnabdas789 participated
if len(entries) < 6:
    try:
        data = gh_get(f"{API_BASE}/search/issues?q=involves:{USER}+is:issue&sort=updated&order=desc&per_page=10")
        for item in data.get("items", []):
            repo_parts = item.get("repository_url", "").split("/")
            repo = "/".join(repo_parts[-2:]) if len(repo_parts) >= 2 else USER
            title = (item.get("title") or "Issue Thread").strip()
            comments_url = item.get("comments_url", "")
            if comments_url and item.get("comments", 0) > 0:
                try:
                    clist = gh_get(comments_url + "?per_page=5")
                    for c in reversed(clist):
                        author = c.get("user", {}).get("login", "dev")
                        body = (c.get("body") or "").replace("\r", " ").replace("\n", " ").strip()
                        cid = str(c.get("id") or body[:30])
                        if cid in seen or not body:
                            continue
                        seen.add(cid)
                        ts = (c.get("updated_at") or item.get("updated_at") or "")[:10]
                        entries.append((author, repo, title, body, ts))
                        if len(entries) >= 6:
                            break
                except Exception:
                    pass
            if len(entries) >= 6:
                break
    except Exception:
        pass

if not entries:
    entries = [(USER, f"{USER}/{USER}", "ArnabX Public Guestbook", "Comm-Link Online! Click anywhere on this board to leave a public comment or @arnabdas789 mention.", datetime.now(timezone.utc).strftime("%Y-%m-%d"))]

cards = []
for idx, (author, repo, title, msg, ts) in enumerate(entries[:6]):
    y = 104 + idx * 88
    is_me = (author.lower() == USER.lower())
    border_col = "#38bdf8" if is_me else "#c084fc"
    badge_bg = "#0ea5e933" if is_me else "#a855f733"
    role_txt = "AUTHOR // OSS CONTRIBUTOR" if is_me else "MAINTAINER / COMMUNITY REPLY"

    wrapped = textwrap.wrap(msg, width=108)
    line1 = html.escape(wrapped[0] if len(wrapped) > 0 else "")
    line2 = html.escape((wrapped[1][:105] + "...") if len(wrapped) > 1 and len(wrapped[1]) > 108 else (wrapped[1] if len(wrapped) > 1 else ""))

    a_esc = html.escape(f"@{author}")
    r_esc = html.escape(repo if len(repo) <= 36 else "..." + repo[-33:])
    t_esc = html.escape(title[:46] + "..." if len(title) > 49 else title)
    d_esc = html.escape(ts)

    cards.append(f'''
    <g transform="translate(32,{y})">
      <rect width="1136" height="78" rx="12" fill="#071529" stroke="{border_col}" stroke-opacity="0.55" stroke-width="1.4"/>
      <rect x="14" y="10" width="210" height="20" rx="5" fill="{badge_bg}"/>
      <circle cx="26" cy="20" r="4" fill="{border_col}"/>
      <text x="38" y="24" fill="#f8fafc" font-family="monospace" font-weight="800" font-size="12">{a_esc}</text>
      <text x="236" y="24" fill="#7dd3fc" font-family="monospace" font-weight="700" font-size="11.5">REPO: {r_esc}</text>
      <text x="585" y="24" fill="#94a3b8" font-family="sans-serif" font-size="11.5">Thread: {t_esc}</text>
      <text x="1120" y="24" text-anchor="end" fill="#34d399" font-family="monospace" font-size="11">{role_txt} • {d_esc}</text>
      <text x="16" y="48" fill="#e2e8f0" font-family="sans-serif" font-size="13.5">"{line1}</text>
      <text x="16" y="67" fill="#cbd5e1" font-family="sans-serif" font-size="13.5">{line2 + ('"' if line2 else '"')}</text>
    </g>''')

now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
w3_ns = "http://www.w3." + "org/2000/svg"
svg = f'''<svg xmlns="{w3_ns}" viewBox="0 0 1200 680" width="100%" height="100%">
  <defs>
    <linearGradient id="bgBig" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050e1d"/><stop offset="50%" stop-color="#08142b"/><stop offset="100%" stop-color="#0d0924"/>
    </linearGradient>
    <linearGradient id="hdrBig" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/><stop offset="50%" stop-color="#67e8f9"/><stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="680" rx="22" fill="url(#bgBig)" stroke="#38bdf8" stroke-opacity="0.65" stroke-width="2.2"/>
  <circle cx="42" cy="42" r="7" fill="#34d399"/>
  <text x="62" y="48" fill="url(#hdrBig)" font-family="sans-serif" font-weight="900" font-size="22" letter-spacing="1.5">ARNABX GLOBAL COMM-LINK // LIVE OPEN-SOURCE COMMENTS &amp; REPLIES</text>
  <text x="62" y="70" fill="#94a3b8" font-family="monospace" font-size="11.5">REAL-TIME PUBLIC FEED OF @ARNABDAS789 DISCUSSIONS, MAINTAINER REPLIES &amp; GUESTBOOK MENTIONS</text>
  <text x="1166" y="46" text-anchor="end" fill="#67e8f9" font-family="monospace" font-weight="700" font-size="12">AUTO-SYNC: {now_str}</text>
  <text x="1166" y="68" text-anchor="end" fill="#34d399" font-family="monospace" font-size="11">● PUBLIC VISIBILITY: ENABLED</text>
  <line x1="32" y1="86" x2="1168" y2="86" stroke="#1e3a5f" stroke-width="1.5"/>
  {''.join(cards)}
  <rect x="32" y="638" width="1136" height="28" rx="8" fill="#0ea5e9" fill-opacity="0.18" stroke="#38bdf8" stroke-opacity="0.45"/>
  <text x="600" y="656" text-anchor="middle" fill="#e0f2fe" font-family="monospace" font-weight="700" font-size="12">+ CLICK THIS BOARD TO POST A PUBLIC COMMENT OR MENTION @ARNABDAS789 ON GITHUB</text>
</svg>'''

Path("assets/live-mentions-hud.svg").write_text(svg, encoding="utf-8")
print("Generated BIG Comm-Link HUD with", len(entries[:6]), "conversations.")
