import os, json, html, urllib.request
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")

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
try:
    comments = gh_get(f"https://github.com{USER}/{USER}/issues/comments?sort=updated&direction=desc&per_page=5")
    for c in comments:
        author = c.get("user", {}).get("login", "guest")
        body = (c.get("body") or "").replace("\n", " ").strip()
        if len(body) > 54:
            body = body[:51] + "..."
        ts = c.get("updated_at", "")[:10]
        entries.append((author, USER, body, ts))
except Exception:
    pass

if len(entries) < 5:
    try:
        data = gh_get(f"https://github.com:{USER}&sort=updated&order=desc&per_page=5")
        for item in data.get("items", []):
            repo = item.get("repository_url", "").split("/")[-1]
            author = item.get("user", {}).get("login", "guest")
            title = (item.get("body") or item.get("title") or "").replace("\n", " ").strip()
            if len(title) > 54:
                title = title[:51] + "..."
            ts = item.get("updated_at", "")[:10]
            entries.append((author, repo, title, ts))
    except Exception:
        pass

if not entries:
    entries = [(USER, USER, "Comm-Link Online! Click here to post a public comment or @arnabdas789 mention.", datetime.now(timezone.utc).strftime("%Y-%m-%d"))]

rows = []
for idx, (author, repo, msg, ts) in enumerate(entries[:5]):
    y = 112 + idx * 54
    a_esc = html.escape(f"@{author}")
    r_esc = html.escape(f"[{repo}]")
    m_esc = html.escape(msg)
    t_esc = html.escape(ts)
    rows.append(f'''
    <g transform="translate(36,{y})">
      <rect width="1128" height="44" rx="10" fill="#08162b" stroke="#38bdf8" stroke-opacity="0.38"/>
      <circle cx="20" cy="22" r="5" fill="#22d3ee"/>
      <text x="36" y="26" fill="#67e8f9" font-family="monospace" font-weight="700" font-size="13">{a_esc}</text>
      <text x="195" y="26" fill="#c084fc" font-family="monospace" font-size="12">{r_esc}</text>
      <text x="345" y="26" fill="#e2e8f0" font-family="sans-serif" font-size="13">{m_esc}</text>
      <text x="1108" y="26" text-anchor="end" fill="#34d399" font-family="monospace" font-size="11.5">{t_esc}</text>
    </g>''')

now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
svg = f'''<svg xmlns="http://w3.org" viewBox="0 0 1200 420" width="100%" height="100%">
  <defs>
    <linearGradient id="bgM" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#061224"/><stop offset="100%" stop-color="#0a0f24"/>
    </linearGradient>
    <linearGradient id="hdrM" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/><stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="420" rx="20" fill="url(#bgM)" stroke="#38bdf8" stroke-opacity="0.55" stroke-width="2"/>
  <circle cx="44" cy="44" r="6" fill="#34d399"/>
  <text x="62" y="49" fill="url(#hdrM)" font-family="sans-serif" font-weight="900" font-size="20" letter-spacing="1.5">ARNABX LIVE COMM-LINK // PUBLIC MENTIONS &amp; COMMENTS</text>
  <text x="1164" y="48" text-anchor="end" fill="#7dd3fc" font-family="monospace" font-size="12">SYNCED: {now_str}</text>
  <line x1="36" y1="72" x2="1164" y2="72" stroke="#1e3a5f" stroke-width="1.5"/>
  <text x="36" y="96" fill="#94a3b8" font-family="monospace" font-size="11">SENDER</text>
  <text x="195" y="96" fill="#94a3b8" font-family="monospace" font-size="11">REPOSITORY</text>
  <text x="345" y="96" fill="#94a3b8" font-family="monospace" font-size="11">LIVE MESSAGE / MENTION</text>
  <text x="1144" y="96" text-anchor="end" fill="#94a3b8" font-family="monospace" font-size="11">DATE</text>
  {''.join(rows)}
  <rect x="36" y="384" width="1128" height="22" rx="6" fill="#0ea5e9" fill-opacity="0.14"/>
  <text x="600" y="399" text-anchor="middle" fill="#67e8f9" font-family="monospace" font-size="11.5">CLICK THIS HUD TO LEAVE A PUBLIC COMMENT OR @ARNABDAS789 MENTION ON GITHUB</text>
</svg>'''

Path("assets/live-mentions-hud.svg").write_text(svg, encoding="utf-8")

readme_p = Path("README.md")
r = readme_p.read_text(encoding="utf-8")
block = '<p align="center">\n  <a href="https://github.com+">\n    <img src="assets/live-mentions-hud.svg" alt="ArnabX Live Mentions and Comments HUD" width="100%" />\n  </a>\n</p>\n\n'
if "assets/live-mentions-hud.svg" not in r:
    target = '</p>\n\n'
    if target in r:
        r = r.replace(target, target + block, 1)
    else:
        r = block + r
    readme_p.write_text(r, encoding="utf-8")
print("Synced mentions & embedded in README.md")
