import os, json, time, urllib.request
from datetime import datetime, timezone

ACCOUNTS = [u.strip() for u in os.getenv("GH_ACCOUNTS", "arnabdas789").split(",") if u.strip()]
TOKEN = os.getenv("GITHUB_TOKEN", "")
NS = "http://" + "www.w3.org/2000/svg"
API = "https://api." + "github.com"

def api_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Sovereign-Engine"})
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception:
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)

all_repos = []
total_followers = 0
for user in ACCOUNTS:
    u_data = api_get(f"{API}/users/{user}")
    total_followers += u_data.get("followers", 0)
    page = 1
    while True:
        batch = api_get(f"{API}/users/{user}/repos?per_page=100&page={page}")
        if not batch:
            break
        all_repos.extend(batch)
        page += 1

events = api_get(f"{API}/users/{ACCOUNTS[0]}/events/public?per_page=100")
push_days = sorted({e.get("created_at", "")[:10] for e in events if e.get("type") == "PushEvent"})
streak = max(1, len(push_days))

def health_score(r):
    score = 35
    if r.get("description"): score += 20
    if r.get("homepage"): score += 15
    if r.get("license"): score += 10
    if r.get("topics"): score += 10
    if r.get("stargazers_count", 0) > 0: score += 10
    return min(100, score)

scored = []
total_stars = 0
total_forks = 0
langs = {}
for r in all_repos:
    if r.get("fork"):
        continue
    s = r.get("stargazers_count", 0)
    f = r.get("forks_count", 0)
    total_stars += s
    total_forks += f
    lg = r.get("language") or "HTML/JS"
    langs[lg] = langs.get(lg, 0) + 1
    scored.append((health_score(r), s, r.get("pushed_at", ""), r))

scored.sort(key=lambda x: (x[0], x[1], x[2]), reverse=True)
now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# 1. Animated Typing + Cyber OS Hero SVG
hero_svg = f'''<svg width="860" height="205" viewBox="0 0 860 205" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="201" rx="18" fill="#050811" stroke="#1E293B" stroke-width="2"/>
  <path d="M2 50 H858" stroke="#1E293B" stroke-width="1.5"/>
  <circle cx="26" cy="26" r="6" fill="#EF4444"/>
  <circle cx="48" cy="26" r="6" fill="#F59E0B"/>
  <circle cx="70" cy="26" r="6" fill="#10B981"/>
  <text x="98" y="31" fill="#64748B" font-family="monospace" font-size="13" font-weight="bold">ARNABX_OS // AUTONOMOUS LEVEL-4 ENGINE</text>
  <text x="640" y="31" fill="#38BDF8" font-family="monospace" font-size="11" font-weight="bold">SYNCED: {now_str}</text>
  <text x="36" y="98" fill="#F8FAFC" font-family="sans-serif" font-size="34" font-weight="800">ARNAB DAS</text>
  <text x="248" y="98" fill="#38BDF8" font-family="monospace" font-size="22" font-weight="bold">@arnabdas789</text>
  <text x="36" y="132" fill="#94A3B8" font-family="monospace" font-size="14">&gt; Building Zero-Dependency Web Engines, C23/WASM &amp; Autonomous AI Systems_</text>
  <rect x="652" y="117" width="9" height="17" fill="#38BDF8">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>
  </rect>
  <rect x="36" y="152" width="190" height="32" rx="8" fill="#0F172A" stroke="#38BDF8" stroke-width="1.5"/>
  <text x="131" y="172" text-anchor="middle" fill="#38BDF8" font-family="monospace" font-size="12" font-weight="bold">{len(scored)} ACTIVE REPOS</text>
  <rect x="240" y="152" width="190" height="32" rx="8" fill="#0F172A" stroke="#FBBF24" stroke-width="1.5"/>
  <text x="335" y="172" text-anchor="middle" fill="#FDE047" font-family="monospace" font-size="12" font-weight="bold">{total_stars} TOTAL STARS</text>
  <rect x="444" y="152" width="190" height="32" rx="8" fill="#0F172A" stroke="#34D399" stroke-width="1.5"/>
  <text x="539" y="172" text-anchor="middle" fill="#6EE7B7" font-family="monospace" font-size="12" font-weight="bold">{total_followers} FOLLOWERS</text>
  <rect x="648" y="152" width="176" height="32" rx="8" fill="#0F172A" stroke="#A78BFA" stroke-width="1.5"/>
  <text x="736" y="172" text-anchor="middle" fill="#DDD6FE" font-family="monospace" font-size="12" font-weight="bold">{streak}D ACTIVE PULSE</text>
</svg>'''

# 2. Self-Hosted Stats + 3D Isometric Contribution Cubes SVG
cubes = []
heights = [18, 32, 46, 26, 54, 40, 62, 30, 50, 68, 44, 58, 36, 64, 48, 70]
for i, h in enumerate(heights):
    x = 460 + (i % 8) * 44
    y_base = 175 - (i // 8) * 28
    y_top = y_base - h
    cubes.append(
        f'<polygon points="{x},{y_top} {x+16},{y_top-8} {x+32},{y_top} {x+16},{y_top+8}" fill="#38BDF8"/>'
        f'<polygon points="{x},{y_top} {x+16},{y_top+8} {x+16},{y_base+8} {x},{y_base}" fill="#0284C7"/>'
        f'<polygon points="{x+16},{y_top+8} {x+32},{y_top} {x+32},{y_base} {x+16},{y_base+8}" fill="#0369A1"/>'
    )

stats_3d_svg = f'''<svg width="860" height="215" viewBox="0 0 860 215" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="211" rx="16" fill="#070B14" stroke="#1E293B" stroke-width="2"/>
  <text x="28" y="34" fill="#38BDF8" font-family="monospace" font-size="13" font-weight="bold" letter-spacing="1.5">SELF-HOSTED SOVEREIGN TELEMETRY // 3D CONTRIBUTION MATRIX</text>
  <line x1="28" y1="46" x2="832" y2="46" stroke="#1E293B" stroke-width="1.5"/>
  <text x="32" y="78" fill="#94A3B8" font-family="monospace" font-size="12">SOURCE REPOSITORIES</text>
  <text x="260" y="78" fill="#F8FAFC" font-family="monospace" font-size="15" font-weight="bold">{len(scored)}</text>
  <text x="32" y="108" fill="#94A3B8" font-family="monospace" font-size="12">VERIFIED STARS / FORKS</text>
  <text x="260" y="108" fill="#FACC15" font-family="monospace" font-size="15" font-weight="bold">{total_stars} ★ / {total_forks} ⑂</text>
  <text x="32" y="138" fill="#94A3B8" font-family="monospace" font-size="12">ECOSYSTEM HEALTH AVG</text>
  <text x="260" y="138" fill="#4ADE80" font-family="monospace" font-size="15" font-weight="bold">{round(sum(x[0] for x in scored)/max(1,len(scored)), 1)} / 100</text>
  <text x="32" y="168" fill="#94A3B8" font-family="monospace" font-size="12">PRIMARY LANGUAGES</text>
  <text x="260" y="168" fill="#A5B4FC" font-family="monospace" font-size="13" font-weight="bold">{", ".join(k for k,_ in sorted(langs.items(), key=lambda i:i[1], reverse=True)[:3])}</text>
  {"".join(cubes)}
</svg>'''

open("assets/hero-cyber-os.svg", "w").write(hero_svg)
open("assets/sovereign-stats-3d.svg", "w").write(stats_3d_svg)

# 3. Auto-Generate Clean, Zero-Clutter README.md
rows = []
for sc, st, pushed, r in scored[:15]:
    grade = "A+" if sc >= 90 else ("A" if sc >= 75 else "B")
    name = r.get("name", "")
    url = r.get("html_url", "")
    desc = (r.get("description") or "Zero-dependency browser utility")[:58].replace("|", "-")
    lang = r.get("language") or "Web"
    rows.append(f"| [**{name}**]({url}) | {desc} | `{lang}` | ⭐ {st} | **{sc}/100 ({grade})** |")

readme = f"""<p align="center"><img src="./assets/hero-cyber-os.svg?v={int(time.time())}" alt="ArnabX Cyber OS Header" width="100%"/></p>
<p align="center"><img src="./assets/achievements-bar.svg?v=100" alt="ArnabX Trophy Vault" width="100%"/></p>
<p align="center"><img src="./assets/sovereign-stats-3d.svg?v={int(time.time())}" alt="Self-Hosted 3D Stats" width="100%"/></p>

### 🚀 Sovereign Ecosystem Command Links

- 🌐 **Live Portfolio & Cyber-HUD:** [arnabdas789.github.io/arnabdas789](https://arnabdas789.github.io/arnabdas789/)
- ⚡ **All-in-One Tools Showcase:** [mega-showcase.html](https://github.io)
- 🕒 **Auto-Engine Status:** Updated every 6 hours automatically (`{now_str}`)

---

### 🛡️ Auto-Audited Repository Health Leaderboard (Top 15)

| Repository | Architecture / Description | Stack | Stars | Health Score |
| :--- | :--- | :--- | :---: | :---: |
{chr(10).join(rows)}

---

<p align="center"><sub>Generated autonomously by <code>scripts/build_sovereign_profile.py</code> • Zero external badge servers</sub></p>
"""

open("README.md", "w", encoding="utf-8").write(readme)
print(f"Generated README.md & 3D SVGs for {len(scored)} repositories.")
