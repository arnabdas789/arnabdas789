import os, json, math, time, hashlib, urllib.request
from datetime import datetime, timezone

USERS = [u.strip() for u in os.getenv("GH_ACCOUNTS", "arnabdas789").split(",") if u.strip()]
TOKEN = os.getenv("GITHUB_TOKEN", "")
NS = "http://" + "www.w3.org/2000/svg"
API_HOST = "api." + "github.com"
GQL_URL = f"https://{API_HOST}/graphql"
REST_BASE = f"https://{API_HOST}"
CACHE = "data/sovereign_cache.json"

PALETTES = [
    ("#38BDF8", "#0284C7", "#0369A1", "#818CF8"),
    ("#34D399", "#059669", "#065F46", "#38BDF8"),
    ("#F472B6", "#DB2777", "#9D174D", "#C084FC"),
    ("#FBBF24", "#D97706", "#92400E", "#F87171"),
]
c_top, c_left, c_right, c_acc = PALETTES[datetime.now(timezone.utc).timetuple().tm_yday % len(PALETTES)]

def post_gql(query, variables):
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(GQL_URL, data=body, headers={"User-Agent": "AX-10x", "Content-Type": "application/json"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=25) as r:
        return json.loads(r.read().decode())

def get_rest(path):
    req = urllib.request.Request(REST_BASE + path, headers={"User-Agent": "AX-10x"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

GQL_QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    followers { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { contributionCount date } }
      }
    }
    repositories(first: 100, after: $cursor, ownerAffiliations: OWNER, isFork: false, orderBy: {field: PUSHED_AT, direction: DESC}) {
      pageInfo { hasNextPage endCursor }
      nodes {
        name url description stargazerCount forkCount pushedAt
        homepageUrl licenseInfo { spdxId }
        repositoryTopics(first: 5) { nodes { topic { name } } }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
  }
}
"""

def fetch_all():
    repos, weeks, followers, total_contrib = [], [], 0, 0
    for idx, u in enumerate(USERS):
        cursor = None
        while True:
            res = post_gql(GQL_QUERY, {"login": u, "cursor": cursor})
            ud = res["data"]["user"]
            if cursor is None:
                followers += ud["followers"]["totalCount"]
                if idx == 0:
                    cal = ud["contributionsCollection"]["contributionCalendar"]
                    total_contrib = cal["totalContributions"]
                    weeks = cal["weeks"]
            repos.extend(ud["repositories"]["nodes"])
            pi = ud["repositories"]["pageInfo"]
            if not pi["hasNextPage"]:
                break
            cursor = pi["endCursor"]
    events = get_rest(f"/users/{USERS[0]}/events/public?per_page=100")
    data = {"repos": repos, "weeks": weeks, "followers": followers, "total_contrib": total_contrib, "events": events}
    open(CACHE, "w").write(json.dumps(data))
    return data

try:
    state = fetch_all()
except Exception:
    state = json.loads(open(CACHE).read()) if os.path.exists(CACHE) else {"repos": [], "weeks": [], "followers": 0, "total_contrib": 0, "events": []}

repos = state["repos"]
weeks = state["weeks"][-26:]
now = datetime.now(timezone.utc)
now_str = now.strftime("%Y-%m-%d %H:%M UTC")
hr = now.hour
greet = "GOOD MORNING" if 5 <= hr < 12 else ("GOOD AFTERNOON" if 12 <= hr < 18 else ("GOOD EVENING" if 18 <= hr < 22 else "NIGHT SHIFT"))

# 1. Isometric 3D Contribution City SVG
city_shapes = []
for wi, w in enumerate(weeks):
    for di, d in enumerate(w.get("contributionDays", [])):
        cnt = d.get("contributionCount", 0)
        h = 6 + min(72, cnt * 7)
        ix = 430 + (wi - di) * 14
        iy = 88 + (wi + di) * 7
        yt = iy - h
        top_c = c_top if cnt > 0 else "#1E293B"
        left_c = c_left if cnt > 0 else "#0F172A"
        right_c = c_right if cnt > 0 else "#090D16"
        city_shapes.append(
            f'<polygon points="{ix},{yt} {ix+12},{yt-6} {ix+24},{yt} {ix+12},{yt+6}" fill="{top_c}"/>'
            f'<polygon points="{ix},{yt} {ix+12},{yt+6} {ix+12},{iy+6} {ix},{iy}" fill="{left_c}"/>'
            f'<polygon points="{ix+12},{yt+6} {ix+24},{yt} {ix+24},{iy} {ix+12},{iy+6}" fill="{right_c}"/>'
        )

city_svg = f'''<svg width="860" height="310" viewBox="0 0 860 310" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="306" rx="18" fill="#050811" stroke="#1E293B" stroke-width="2"/>
  <text x="28" y="34" fill="{c_top}" font-family="monospace" font-size="13" font-weight="bold">{greet} // ISOMETRIC 3D CONTRIBUTION CITY</text>
  <text x="640" y="34" fill="#94A3B8" font-family="monospace" font-size="11">LIVE UTC: {now_str}</text>
  <line x1="28" y1="46" x2="832" y2="46" stroke="#1E293B" stroke-width="1.5"/>
  <text x="28" y="82" fill="#F8FAFC" font-family="sans-serif" font-size="26" font-weight="800">ARNAB DAS (@{USERS[0]})</text>
  <text x="28" y="108" fill="#94A3B8" font-family="monospace" font-size="12">26-WEEK SKYSCRAPER DENSITY • {state["total_contrib"]} YEARLY CONTRIBUTIONS</text>
  {"".join(city_shapes)}
</svg>'''

# 2. 7x24 Commit Heatmap + Animated DNA Helix SVG
grid = [[0]*24 for _ in range(7)]
for ev in state.get("events", []):
    if ev.get("type") == "PushEvent":
        ts = ev.get("created_at", "")
        if len(ts) >= 13:
            dt = datetime.fromisoformat(ts.replace("Z", "+00:00"))
            grid[dt.weekday()][dt.hour] += len(ev.get("payload", {}).get("commits", [1]))

heat_cells = []
days_lbl = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
for r in range(7):
    heat_cells.append(f'<text x="26" y="{76 + r*22}" fill="#64748B" font-family="monospace" font-size="10">{days_lbl[r]}</text>')
    for c in range(24):
        v = grid[r][c]
        col = "#0F172A" if v == 0 else (c_right if v == 1 else (c_left if v <= 3 else c_top))
        heat_cells.append(f'<rect x="{56 + c*19}" y="{65 + r*22}" width="15" height="15" rx="3" fill="{col}"/>')

dna_nodes = []
for i in range(14):
    y = 66 + i * 11
    ph = i * 0.55
    x1 = round(680 + math.sin(ph) * 58, 1)
    x2 = round(680 - math.sin(ph) * 58, 1)
    dna_nodes.append(
        f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1E293B" stroke-width="1.5"/>'
        f'<circle cx="{x1}" cy="{y}" r="4.5" fill="{c_top}"><animate attributeName="r" values="3.5;5.5;3.5" dur="2s" begin="{i*0.12}s" repeatCount="indefinite"/></circle>'
        f'<circle cx="{x2}" cy="{y}" r="4.5" fill="{c_acc}"/>'
    )

dna_svg = f'''<svg width="860" height="235" viewBox="0 0 860 235" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="231" rx="16" fill="#070B14" stroke="#1E293B" stroke-width="2"/>
  <text x="26" y="34" fill="{c_top}" font-family="monospace" font-size="13" font-weight="bold">24x7 COMMIT VELOCITY HEATMAP</text>
  <text x="565" y="34" fill="{c_acc}" font-family="monospace" font-size="13" font-weight="bold">ANIMATED COMMIT DNA HELIX</text>
  <line x1="26" y1="46" x2="834" y2="46" stroke="#1E293B" stroke-width="1.5"/>
  {"".join(heat_cells)}
  {"".join(dna_nodes)}
</svg>'''

# 3. Star-Weighted Repo Galaxy Map + Exact Byte Language Bar
lang_bytes = {}
scored = []
total_stars = 0
for r in repos:
    st = r.get("stargazerCount", 0)
    total_stars += st
    sc = 35 + (20 if r.get("description") else 0) + (15 if r.get("homepageUrl") else 0) + (10 if r.get("licenseInfo") else 0) + (10 if r.get("repositoryTopics", {}).get("nodes") else 0) + (10 if st > 0 else 0)
    scored.append((min(100, sc), st, r))
    for edge in r.get("languages", {}).get("edges", []):
        nm = edge["node"]["name"]
        lang_bytes[nm] = lang_bytes.get(nm, 0) + edge["size"]

scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
tot_b = max(1, sum(lang_bytes.values()))
top_langs = sorted(lang_bytes.items(), key=lambda x: x[1], reverse=True)[:5]

stars_svg = []
for idx, (sc, st, r) in enumerate(scored[:28]):
    h_int = int(hashlib.sha256(r["name"].encode()).hexdigest()[:8], 16)
    ang = (h_int % 360) * math.pi / 180
    rad = 36 + (idx % 4) * 26
    sx = round(230 + math.cos(ang) * rad * 1.45, 1)
    sy = round(142 + math.sin(ang) * rad * 0.78, 1)
    sr = min(11, 3.2 + st * 1.4)
    col = "#FACC15" if st >= 3 else (c_top if st > 0 else "#94A3B8")
    stars_svg.append(f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{col}" opacity="0.9"/>')
    if idx < 7:
        stars_svg.append(f'<text x="{sx+sr+4}" y="{sy+3}" fill="#E2E8F0" font-family="monospace" font-size="9">{r["name"][:14]}</text>')

lang_bars = []
bx = 470
for li, (ln, sz) in enumerate(top_langs):
    pct = round(sz * 100 / tot_b, 1)
    w = max(8, round(350 * sz / tot_b))
    col = [c_top, c_acc, "#34D399", "#FBBF24", "#F472B6"][li % 5]
    lang_bars.append(f'<rect x="{bx}" y="95" width="{w}" height="14" fill="{col}"/>')
    lang_bars.append(f'<circle cx="478" cy="{134 + li*22}" r="5" fill="{col}"/><text x="490" y="{138 + li*22}" fill="#E2E8F0" font-family="monospace" font-size="11">{ln}: {pct}% ({sz:,} B)</text>')
    bx += w

galaxy_svg = f'''<svg width="860" height="255" viewBox="0 0 860 255" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="251" rx="16" fill="#050811" stroke="#1E293B" stroke-width="2"/>
  <text x="26" y="34" fill="{c_top}" font-family="monospace" font-size="13" font-weight="bold">STAR-WEIGHTED REPO GALAXY MAP</text>
  <text x="470" y="34" fill="{c_acc}" font-family="monospace" font-size="13" font-weight="bold">EXACT BYTE-LEVEL LANGUAGE TELEMETRY</text>
  <line x1="26" y1="46" x2="834" y2="46" stroke="#1E293B" stroke-width="1.5"/>
  <ellipse cx="230" cy="142" rx="65" ry="34" stroke="#1E293B" stroke-dasharray="3 3"/>
  <ellipse cx="230" cy="142" rx="115" ry="60" stroke="#1E293B" stroke-dasharray="3 3"/>
  <ellipse cx="230" cy="142" rx="165" ry="86" stroke="#1E293B" stroke-dasharray="3 3"/>
  <circle cx="230" cy="142" r="10" fill="{c_top}"/>
  {"".join(stars_svg)}
  <text x="470" y="80" fill="#94A3B8" font-family="monospace" font-size="11">{len(scored)} REPOS • {total_stars} STARS • {state["followers"]} FOLLOWERS</text>
  {"".join(lang_bars)}
</svg>'''

open("assets/isometric-3d-city.svg", "w").write(city_svg)
open("assets/commit-heatmap-dna.svg", "w").write(dna_svg)
open("assets/repo-galaxy-map.svg", "w").write(galaxy_svg)

ts = int(time.time())
rows = [f"| [**{r['name']}**]({r['url']}) | {(r.get('description') or 'Zero-dependency tool')[:54].replace('|','-')} | ⭐ {st} | **{sc}/100** |" for sc, st, r in scored[:12]]
readme = f"""<p align="center"><img src="./assets/isometric-3d-city.svg?v={ts}" width="100%"/></p>
<p align="center"><img src="./assets/achievements-bar.svg?v=100" width="100%"/></p>
<p align="center"><img src="./assets/commit-heatmap-dna.svg?v={ts}" width="100%"/></p>
<p align="center"><img src="./assets/repo-galaxy-map.svg?v={ts}" width="100%"/></p>

### 🛡️ Auto-Audited Repository Health Leaderboard

| Repository | Architecture | Stars | Health |
| :--- | :--- | :---: | :---: |
{chr(10).join(rows)}

<p align="center"><sub>Autonomous GraphQL + Pure-Math SVG Engine • Synced {now_str}</sub></p>
"""
open("README.md", "w").write(readme)
print(f"10x Engine Built: {len(scored)} repos, {total_stars} stars, {tot_b:,} bytes analyzed.")
