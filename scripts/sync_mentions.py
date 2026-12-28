import os, json, html, textwrap, urllib.request, re
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
S = chr(47)
API_BASE = "https:" + S + S + "github.com"
GH_BASE = "https:" + S + S + "github.com" + S
W3_NS = "http:" + S + S + "www.w3.org" + S + "2000" + S + "svg"

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-LiveTicker-V3"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

entries = []
seen = set()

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
    entries = [(USER, f"{USER}/{USER}", "ArnabX Live Guestbook", "Comm-Link Online! Click here to post a public comment or @arnabdas789 mention.", datetime.now(timezone.utc).strftime("%Y-%m-%d"))]

display_entries = entries[:6]
# Duplicate list for seamless continuous up-down scrolling animation
scroll_items = display_entries + display_entries
card_h = 138
total_scroll_h = len(display_entries) * card_h

cards_svg = []
for idx, (author, repo, title, msg, ts) in enumerate(scroll_items):
    y = idx * card_h
    is_me = (author.lower() == USER.lower())
    accent = "#22d3ee" if is_me else "#c084fc"
    role = "ARNABX AUTHOR" if is_me else "MAINTAINER REPLY"
    initials = html.escape(author[:2].upper())

    wrapped = textwrap.wrap(msg, width=62)
    l1 = html.escape(wrapped[0] if len(wrapped) > 0 else "")
    l2 = html.escape((wrapped[1][:59] + "...") if len(wrapped) > 1 and len(wrapped[1]) > 62 else (wrapped[1] if len(wrapped) > 1 else ""))

    a_esc = html.escape(f"@{author}")
    r_esc = html.escape(repo if len(repo) <= 32 else "..." + repo[-29:])
    d_esc = html.escape(ts)

    cards_svg.append(f'''
    <g transform="translate(28,{y})">
      <rect width="1044" height="122" rx="16" fill="#08182e" stroke="{accent}" stroke-opacity="0.65" stroke-width="2"/>
      <rect x="0" y="14" width="6" height="94" rx="3" fill="{accent}"/>
      <circle cx="46" cy="61" r="26" fill="#040b17" stroke="{accent}" stroke-width="2.5"/>
      <text x="46" y="68" text-anchor="middle" fill="#ffffff" font-family="monospace" font-weight="900" font-size="18">{initials}</text>
      <text x="88" y="36" fill="#ffffff" font-family="monospace" font-weight="900" font-size="20">{a_esc}</text>
      <rect x="440" y="16" width="185" height="26" rx="6" fill="{accent}" fill-opacity="0.2"/>
      <text x="532" y="34" text-anchor="middle" fill="{accent}" font-family="monospace" font-weight="900" font-size="14">{role}</text>
      <text x="1022" y="35" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="800" font-size="16">{d_esc}</text>
      <text x="88" y="62" fill="#7dd3fc" font-family="monospace" font-weight="700" font-size="15">REPO: {r_esc}</text>
      <text x="88" y="90" fill="#f8fafc" font-family="sans-serif" font-weight="600" font-size="19">"{l1}</text>
      <text x="88" y="112" fill="#cbd5e1" font-family="sans-serif" font-size="18">{l2 + '"'}</text>
    </g>''')

now_str = datetime.now(timezone.utc).strftime("%H:%M UTC")
svg = f'''<svg xmlns="{W3_NS}" viewBox="0 0 1100 620" width="100%" height="100%">
  <defs>
    <linearGradient id="bgLive" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#040d1c"/><stop offset="100%" stop-color="#0b0821"/>
    </linearGradient>
    <linearGradient id="hdrLive" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee"/><stop offset="100%" stop-color="#c084fc"/>
    </linearGradient>
    <clipPath id="viewportClip">
      <rect x="20" y="96" width="1060" height="456" rx="14"/>
    </clipPath>
  </defs>

  <rect width="1100" height="620" rx="22" fill="url(#bgLive)" stroke="#38bdf8" stroke-width="2.5"/>

  <!-- Big Readable Header -->
  <circle cx="42" cy="48" r="9" fill="#34d399">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/>
  </circle>
  <text x="64" y="55" fill="url(#hdrLive)" font-family="sans-serif" font-weight="900" font-size="25" letter-spacing="1">ARNABX LIVE FEED // COMMENTS &amp; MENTIONS</text>
  <text x="1068" y="54" text-anchor="end" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="16">● LIVE {now_str}</text>
  <line x1="28" y1="80" x2="1072" y2="80" stroke="#1e3a5f" stroke-width="2"/>

  <!-- Live Up-Down Scrolling Ticker Viewport -->
  <g clip-path="url(#viewportClip)">
    <g>
      {''.join(cards_svg)}
      <animateTransform attributeName="transform" type="translate" from="0 104" to="0 {104 - total_scroll_h}" dur="22s" repeatCount="indefinite"/>
    </g>
  </g>

  <!-- Bottom Action Bar -->
  <rect x="28" y="564" width="1044" height="40" rx="10" fill="#0ea5e9" fill-opacity="0.22" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="550" y="590" text-anchor="middle" fill="#ffffff" font-family="monospace" font-weight="900" font-size="16">+ CLICK HERE TO POST A COMMENT OR MENTION @ARNABDAS789</text>
</svg>'''

Path("assets/live-mentions-hud.svg").write_text(svg, encoding="utf-8")

# Update compact mobile-friendly directory in README.md
readme_p = Path("README.md")
if readme_p.exists():
    r_txt = readme_p.read_text(encoding="utf-8")
    rows_md = [
        "<!-- MENTIONS-DIR-START -->",
        "### 🌐 Live Contributors & Maintainers *(Tap `@username` for Profile)*",
        "| User & Repo | Live Message |",
        "| :--- | :--- |"
    ]
    for author, repo, title, msg, ts in display_entries:
        clean_msg = msg.replace("|", "\\|").replace("\n", " ")
        if len(clean_msg) > 75:
            clean_msg = clean_msg[:72] + "..."
        user_cell = f'<a href="{GH_BASE}{author}"><img src="{GH_BASE}{author}.png?size=32" width="22" height="22" valign="middle"/> <b>@{author}</b></a><br/><sub><a href="{GH_BASE}{repo}">{repo}</a> • {ts}</sub>'
        rows_md.append(f"| {user_cell} | {clean_msg} |")
    rows_md.append("<!-- MENTIONS-DIR-END -->")
    block_md = "\n".join(rows_md)
    if "<!-- MENTIONS-DIR-START -->" in r_txt:
        r_txt = re.sub(r"<!-- MENTIONS-DIR-START -->.*?<!-- MENTIONS-DIR-END -->", block_md, r_txt, flags=re.S)
        readme_p.write_text(r_txt, encoding="utf-8")

print("Updated Live Up-Down Scrolling Ticker & Mobile-Friendly Directory.")
