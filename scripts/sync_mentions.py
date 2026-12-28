import re
import os, json, html, textwrap, hashlib, urllib.request
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
API_BASE = "https://api." + "github.com"

import base64
_AVATAR_CACHE = {}
def get_avatar_b64(username):
    if username in _AVATAR_CACHE:
        return _AVATAR_CACHE[username]
    try:
        u_img = "https://github.com/" + username + ".png?size=64"
        req = urllib.request.Request(u_img, headers={"User-Agent": "ArnabX-Avatar-Sync"})
        with urllib.request.urlopen(req, timeout=10) as r:
            ctype = r.headers.get("Content-Type", "image/png")
            b64 = base64.b64encode(r.read()).decode("ascii")
            data_uri = f"data:{ctype};base64,{b64}"
            _AVATAR_CACHE[username] = data_uri
            return data_uri
    except Exception:
        _AVATAR_CACHE[username] = ""
        return ""

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-CommLink-V2"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

entries = []
seen = set()

# 1. Public issue/PR comments across all repos
try:
    events = gh_get(f"{API_BASE}/users/{USER}/events/public?per_page=40")
    for ev in events:
        if ev.get("type") == "IssueCommentEvent":
            repo = ev.get("repo", {}).get("name", USER)
            p = ev.get("payload", {})
            c = p.get("comment", {})
            title = (p.get("issue", {}).get("title") or "Open-Source Discussion").strip()
            author = c.get("user", {}).get("login") or ev.get("actor", {}).get("login", "guest")
            body = (c.get("body") or "").replace("\r", " ").replace("\n", " ").strip()
            cid = str(c.get("id") or body[:30])
            if cid in seen or not body:
                continue
            seen.add(cid)
            ts = (c.get("updated_at") or ev.get("created_at") or "")[:10]
            entries.append((author, repo, title, body, ts))
except Exception:
    pass

# 2. External threads & maintainer replies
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
                    clist = gh_get(comments_url + "?per_page=6")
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
    entries = [(USER, f"{USER}/{USER}", "ArnabX Public Guestbook", "Comm-Link Online! Click anywhere on this board to post a public comment or @arnabdas789 mention.", datetime.now(timezone.utc).strftime("%Y-%m-%d"))]

display_entries = entries[:6]
unique_repos = len({e[1] for e in display_entries})
maintainers_count = sum(1 for e in display_entries if e[0].lower() != USER.lower())
digest = hashlib.sha256(str(display_entries).encode()).hexdigest()[:12].upper()

cards = []
for idx, (author, repo, title, msg, ts) in enumerate(display_entries):
    y = 166 + idx * 96
    is_me = (author.lower() == USER.lower())
    accent = "#22d3ee" if is_me else "#c084fc"
    card_bg = "url(#cardMe)" if is_me else "url(#cardOther)"
    pill_bg = "#0ea5e92b" if is_me else "#a855f72b"
    role_txt = "ARNABX AUTHOR" if is_me else "MAINTAINER REPLY"
    av_uri = get_avatar_b64(author)

    wrapped = textwrap.wrap(msg, width=102)
    line1 = html.escape(wrapped[0] if len(wrapped) > 0 else "")
    line2 = html.escape((wrapped[1][:99] + "...") if len(wrapped) > 1 and len(wrapped[1]) > 102 else (wrapped[1] if len(wrapped) > 1 else ""))

    a_esc = html.escape(f"@{author}")
    r_esc = html.escape(repo if len(repo) <= 34 else "..." + repo[-31:])
    t_esc = html.escape(title[:42] + "..." if len(title) > 45 else title)
    d_esc = html.escape(ts)

    cards.append(f'''
    <g transform="translate(34,{y})">
      <rect width="1132" height="84" rx="14" fill="{card_bg}" stroke="{accent}" stroke-opacity="0.48" stroke-width="1.3"/>
      <rect x="0" y="10" width="4.5" height="64" rx="2" fill="{accent}"/>
      <!-- Vector Holographic Avatar Badge (Camo-Safe) -->
      <circle cx="34" cy="42" r="20" fill="#040b17" stroke="{accent}" stroke-width="2"/>
      <circle cx="34" cy="42" r="15" fill="{accent}" fill-opacity="0.16"/>
      <text x="34" y="47" text-anchor="middle" fill="#ffffff" font-family="monospace" font-weight="900" font-size="13">{html.escape(author[:2].upper())}</text>
      <!-- Header Metadata -->
      <text x="66" y="25" fill="#f8fafc" font-family="monospace" font-weight="800" font-size="13">{a_esc}</text>
      <rect x="248" y="11" width="128" height="19" rx="5" fill="{pill_bg}" stroke="{accent}" stroke-opacity="0.4"/>
      <text x="312" y="24" text-anchor="middle" fill="{accent}" font-family="monospace" font-weight="800" font-size="10">{role_txt}</text>
      <text x="392" y="24" fill="#7dd3fc" font-family="monospace" font-weight="700" font-size="11.5">REPO // {r_esc}</text>
      <text x="745" y="24" fill="#94a3b8" font-family="sans-serif" font-size="11.5">#{t_esc}</text>
      <text x="1114" y="24" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="700" font-size="11">{d_esc}</text>
      <!-- Message Body -->
      <text x="66" y="49" fill="#f1f5f9" font-family="sans-serif" font-size="13.5">"{line1}</text>
      <text x="66" y="69" fill="#cbd5e1" font-family="sans-serif" font-size="13.5">{line2 + ('"' if line2 else '"')}</text>
    </g>''')

now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
w3_ns = "http://www.w3.org/2000/svg"
svg = f'''<svg xmlns="{w3_ns}" viewBox="0 0 1200 795" width="100%" height="100%">
  <defs>
    <radialGradient id="bgHolo" cx="25%" cy="15%" r="90%">
      <stop offset="0%" stop-color="#0d2544"/>
      <stop offset="52%" stop-color="#061022"/>
      <stop offset="100%" stop-color="#030712"/>
    </radialGradient>
    <linearGradient id="borderHolo" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#818cf8"/>
      <stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <linearGradient id="titleHolo" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#e0f2fe"/>
      <stop offset="50%" stop-color="#67e8f9"/>
      <stop offset="100%" stop-color="#d8b4fe"/>
    </linearGradient>
    <linearGradient id="cardMe" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0a223d" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#061224" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="cardOther" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#1b1136" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#090d21" stop-opacity="0.95"/>
    </linearGradient>
    <pattern id="cyberGrid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#38bdf8" stroke-opacity="0.06" stroke-width="1"/>
    </pattern>
  </defs>

  <rect width="1200" height="795" rx="24" fill="url(#bgHolo)"/>
  <rect width="1200" height="795" rx="24" fill="url(#cyberGrid)"/>
  <rect x="2" y="2" width="1196" height="791" rx="23" fill="none" stroke="url(#borderHolo)" stroke-width="2.4"/>

  <!-- Top HUD Header -->
  <circle cx="44" cy="42" r="7" fill="#34d399"/>
  <circle cx="44" cy="42" r="12" fill="none" stroke="#34d399" stroke-opacity="0.4"/>
  <text x="68" y="48" fill="url(#titleHolo)" font-family="sans-serif" font-weight="900" font-size="22" letter-spacing="1.6">ARNABX GLOBAL COMM-LINK // HOLOGRAPHIC CONVERSATION MATRIX</text>
  <text x="68" y="69" fill="#94a3b8" font-family="monospace" font-size="11.5">PUBLIC OPEN-SOURCE DISCUSSIONS • MAINTAINER REPLIES • @ARNABDAS789 LIVE GUESTBOOK</text>
  <text x="1164" y="45" text-anchor="end" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="12">SYNC: {now_str}</text>
  <text x="1164" y="67" text-anchor="end" fill="#34d399" font-family="monospace" font-size="11">● LIVE STREAM ACTIVE</text>

  <!-- 4 Telemetry KPI Strip Cards -->
  <g transform="translate(34,88)">
    <rect width="270" height="56" rx="12" fill="#07162b" stroke="#22d3ee" stroke-opacity="0.45"/>
    <text x="16" y="22" fill="#7dd3fc" font-family="monospace" font-size="10.5">LIVE THREADS DISPLAYED</text>
    <text x="16" y="44" fill="#f8fafc" font-family="sans-serif" font-weight="900" font-size="18">{len(display_entries)} CONVERSATIONS</text>

    <rect x="287" width="270" height="56" rx="12" fill="#07162b" stroke="#c084fc" stroke-opacity="0.45"/>
    <text x="303" y="22" fill="#d8b4fe" font-family="monospace" font-size="10.5">COMMUNITY / MAINTAINERS</text>
    <text x="303" y="44" fill="#f8fafc" font-family="sans-serif" font-weight="900" font-size="18">{maintainers_count} EXTERNAL REPLIES</text>

    <rect x="574" width="270" height="56" rx="12" fill="#07162b" stroke="#38bdf8" stroke-opacity="0.45"/>
    <text x="590" y="22" fill="#7dd3fc" font-family="monospace" font-size="10.5">REPOSITORIES INDEXED</text>
    <text x="590" y="44" fill="#f8fafc" font-family="sans-serif" font-weight="900" font-size="18">{unique_repos} ACTIVE PROJECTS</text>

    <rect x="861" width="271" height="56" rx="12" fill="#07162b" stroke="#34d399" stroke-opacity="0.45"/>
    <text x="877" y="22" fill="#6ee7b7" font-family="monospace" font-size="10.5">STREAM INTEGRITY HASH</text>
    <text x="877" y="44" fill="#34d399" font-family="monospace" font-weight="800" font-size="16">SHA256:{digest}</text>
  </g>

  {''.join(cards)}

  <!-- Bottom Interactive CTA Bar -->
  <rect x="34" y="748" width="1132" height="32" rx="9" fill="#0ea5e9" fill-opacity="0.2" stroke="#38bdf8" stroke-opacity="0.55"/>
  <text x="600" y="768" text-anchor="middle" fill="#e0f2fe" font-family="monospace" font-weight="800" font-size="12">+ CLICK ANYWHERE ON THIS BOARD TO POST A PUBLIC COMMENT OR MENTION @ARNABDAS789 ON GITHUB</text>
</svg>'''

Path("assets/live-mentions-hud.svg").write_text(svg, encoding="utf-8")
print("Generated Holographic Conversation Matrix HUD with", len(display_entries), "cards.")

# --- AUTO-INJECT CLICKABLE PROFILE LINKS INTO README.MD ---
try:
    readme_p = Path("README.md")
    if readme_p.exists():
        r_txt = readme_p.read_text(encoding="utf-8")
        gh_host = "https://github.com/"
        rows_md = [
            "<!-- MENTIONS-DIR-START -->",
            "### 🌐 Live Open-Source Contributors & Maintainers Directory *(Click any `@username` to view their GitHub Profile)*",
            "| User Profile | Role | Project Repository | Latest Message / Reply | Thread |",
            "| :--- | :--- | :--- | :--- | :--- |"
        ]
        for author, repo, title, msg, ts in display_entries:
            role = "`ARNABX AUTHOR`" if author.lower() == USER.lower() else "`MAINTAINER / DEV`"
            clean_msg = msg.replace("|", "\\|").replace("\n", " ")
            if len(clean_msg) > 85:
                clean_msg = clean_msg[:82] + "..."
            user_link = f'<a href="{gh_host}{author}"><img src="{gh_host}{author}.png?size=24" width="20" height="20" valign="middle"/> <b>@{author}</b></a>'
            repo_link = f'[`{repo}`]({gh_host}{repo})'
            rows_md.append(f"| {user_link} | {role} | {repo_link} | {clean_msg} | `{ts}` |")
        rows_md.append("<!-- MENTIONS-DIR-END -->")
        block_md = "\n".join(rows_md)

        if "<!-- MENTIONS-DIR-START -->" in r_txt:
            r_txt = re.sub(r"<!-- MENTIONS-DIR-START -->.*?<!-- MENTIONS-DIR-END -->", block_md, r_txt, flags=re.S)
        else:
            anchor = "assets/live-mentions-hud.svg"
            idx = r_txt.find(anchor)
            if idx != -1:
                end_p = r_txt.find("</p>", idx)
                if end_p != -1:
                    r_txt = r_txt[:end_p+4] + "\n\n" + block_md + r_txt[end_p+4:]
        readme_p.write_text(r_txt, encoding="utf-8")
        print("Injected clickable @username profile directory into README.md")
except Exception as _e:
    print("README directory injection skipped:", _e)
