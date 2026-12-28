import os, json, html, textwrap, urllib.request, re
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
S = chr(47)
API_BASE = "https:" + S + S + "api." + "github.com"
GH_BASE = "https:" + S + S + "github.com" + S
W3_NS = "http:" + S + S + "www.w3.org" + S + "2000" + S + "svg"

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-LiveStream-Chat"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

entries = []
seen = set()

# 1. Fetch public issue/PR comments across ALL GitHub repos
try:
    events = gh_get(f"{API_BASE}/users/{USER}/events/public?per_page=50")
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

# 2. Fetch external threads & maintainer replies
if len(entries) < 10:
    try:
        data = gh_get(f"{API_BASE}/search/issues?q=involves:{USER}+is:issue&sort=updated&order=desc&per_page=12")
        for item in data.get("items", []):
            repo_parts = item.get("repository_url", "").split("/")
            repo = "/".join(repo_parts[-2:]) if len(repo_parts) >= 2 else USER
            title = (item.get("title") or "Issue Thread").strip()
            comments_url = item.get("comments_url", "")
            if comments_url and item.get("comments", 0) > 0:
                try:
                    clist = gh_get(comments_url + "?per_page=8")
                    for c in reversed(clist):
                        author = c.get("user", {}).get("login", "dev")
                        body = (c.get("body") or "").replace("\r", " ").replace("\n", " ").strip()
                        cid = str(c.get("id") or body[:30])
                        if cid in seen or not body:
                            continue
                        seen.add(cid)
                        ts = (c.get("updated_at") or item.get("updated_at") or "")[:10]
                        entries.append((author, repo, title, body, ts))
                        if len(entries) >= 10:
                            break
                except Exception:
                    pass
            if len(entries) >= 10:
                break
    except Exception:
        pass

if not entries:
    entries = [(USER, f"{USER}/{USER}", "Live Stream Chat", "Stream Chat Online! Tap below to post a live comment or @arnabdas789 mention.", datetime.now(timezone.utc).strftime("%Y-%m-%d"))]

stream_entries = entries[:10]
loop_items = stream_entries + stream_entries
row_h = 118
scroll_dist = len(stream_entries) * row_h
dur_sec = max(18, len(stream_entries) * 3)

bubbles = []
for idx, (author, repo, title, msg, ts) in enumerate(loop_items):
    y = idx * row_h
    is_me = (author.lower() == USER.lower())
    accent = "#22d3ee" if is_me else "#e879f9"
    pill_bg = "#0ea5e933" if is_me else "#d946ef33"
    badge = "OWNER" if is_me else "MAINTAINER"
    initials = html.escape(author[:2].upper())

    wrapped = textwrap.wrap(msg, width=66)
    l1 = html.escape(wrapped[0] if len(wrapped) > 0 else "")
    l2 = html.escape((wrapped[1][:63] + "...") if len(wrapped) > 1 and len(wrapped[1]) > 66 else (wrapped[1] if len(wrapped) > 1 else ""))

    a_esc = html.escape(f"@{author}")
    r_esc = html.escape(repo if len(repo) <= 30 else "..." + repo[-27:])
    d_esc = html.escape(ts)

    bubbles.append(f'''
    <g transform="translate(26,{y})">
      <rect width="1048" height="104" rx="18" fill="#08162b" fill-opacity="0.92" stroke="{accent}" stroke-opacity="0.55" stroke-width="1.8"/>
      <circle cx="44" cy="52" r="24" fill="#030812" stroke="{accent}" stroke-width="2.4"/>
      <text x="44" y="58" text-anchor="middle" fill="#ffffff" font-family="monospace" font-weight="900" font-size="16">{initials}</text>
      <text x="82" y="33" fill="{accent}" font-family="monospace" font-weight="900" font-size="19">{a_esc}</text>
      <rect x="415" y="15" width="128" height="23" rx="6" fill="{pill_bg}"/>
      <text x="479" y="31" text-anchor="middle" fill="{accent}" font-family="monospace" font-weight="900" font-size="12.5">{badge}</text>
      <text x="560" y="31" fill="#94a3b8" font-family="monospace" font-size="14">in {r_esc}</text>
      <text x="1026" y="31" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="700" font-size="14">{d_esc}</text>
      <text x="82" y="62" fill="#f8fafc" font-family="sans-serif" font-weight="600" font-size="18.5">{l1}</text>
      <text x="82" y="86" fill="#cbd5e1" font-family="sans-serif" font-size="17.5">{l2}</text>
    </g>''')

now_str = datetime.now(timezone.utc).strftime("%H:%M UTC")
svg = f'''<svg xmlns="{W3_NS}" viewBox="0 0 1100 660" width="100%" height="100%">
  <defs>
    <linearGradient id="bgStream" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#040b18"/><stop offset="100%" stop-color="#0d0722"/>
    </linearGradient>
    <linearGradient id="fadeTop" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#040b18" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#040b18" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="chatClip">
      <rect x="18" y="88" width="1064" height="496" rx="14"/>
    </clipPath>
  </defs>

  <rect width="1100" height="660" rx="22" fill="url(#bgStream)" stroke="#22d3ee" stroke-width="2.4"/>

  <!-- Live Stream Header Bar -->
  <rect x="26" y="20" width="116" height="36" rx="8" fill="#ef4444" fill-opacity="0.22" stroke="#ef4444" stroke-width="1.6"/>
  <circle cx="46" cy="38" r="6" fill="#ef4444">
    <animate attributeName="opacity" values="1;0.2;1" dur="1.1s" repeatCount="indefinite"/>
  </circle>
  <text x="60" y="44" fill="#fca5a5" font-family="monospace" font-weight="900" font-size="16">LIVE</text>
  <text x="158" y="45" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="24" letter-spacing="0.8">ARNABX STREAM CHAT // ALL COMMENTS &amp; REPLIES</text>
  <text x="1072" y="44" text-anchor="end" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="15">{len(stream_entries)} MSGS • {now_str}</text>
  <line x1="26" y1="72" x2="1074" y2="72" stroke="#1e3a5f" stroke-width="1.8"/>

  <!-- Continuous Upward Scrolling Stream Chat -->
  <g clip-path="url(#chatClip)">
    <g>
      {''.join(bubbles)}
      <animateTransform attributeName="transform" type="translate" from="0 96" to="0 {96 - scroll_dist}" dur="{dur_sec}s" repeatCount="indefinite"/>
    </g>
    <rect x="18" y="88" width="1064" height="32" fill="url(#fadeTop)"/>
  </g>

  <!-- Live Chat Input Bar Footer -->
  <rect x="26" y="598" width="1048" height="44" rx="12" fill="#0ea5e9" fill-opacity="0.22" stroke="#38bdf8" stroke-width="1.6"/>
  <text x="48" y="626" fill="#94a3b8" font-family="monospace" font-size="16">Say something to @arnabdas789...</text>
  <rect x="860" y="605" width="202" height="30" rx="8" fill="#22d3ee"/>
  <text x="961" y="625" text-anchor="middle" fill="#020617" font-family="monospace" font-weight="900" font-size="14">SEND MESSAGE ➤</text>
</svg>'''

Path("assets/live-mentions-hud.svg").write_text(svg, encoding="utf-8")

# Full readable log of all fetched comments in README.md so visitors can read every single comment
readme_p = Path("README.md")
if readme_p.exists():
    r_txt = readme_p.read_text(encoding="utf-8")
    rows_md = [
        "<!-- MENTIONS-DIR-START -->",
        f"### 💬 All Live Stream Comments &amp; Open-Source Replies ({len(stream_entries)} Recent Messages)",
        "| User &amp; Project | Full Comment / Reply |",
        "| :--- | :--- |"
    ]
    for author, repo, title, msg, ts in stream_entries:
        clean_msg = msg.replace("|", "\\|").replace("\n", " ")
        user_cell = f'<a href="{GH_BASE}{author}"><img src="{GH_BASE}{author}.png?size=32" width="22" height="22" valign="middle"/> <b>@{author}</b></a><br/><sub><a href="{GH_BASE}{repo}">{repo}</a> • {ts}</sub>'
        rows_md.append(f"| {user_cell} | {clean_msg} |")
    rows_md.append("<!-- MENTIONS-DIR-END -->")
    block_md = "\n".join(rows_md)
    if "<!-- MENTIONS-DIR-START -->" in r_txt:
        r_txt = re.sub(r"<!-- MENTIONS-DIR-START -->.*?<!-- MENTIONS-DIR-END -->", block_md, r_txt, flags=re.S)
        readme_p.write_text(r_txt, encoding="utf-8")

print("Generated Live Stream Chat HUD with", len(stream_entries), "real messages.")
