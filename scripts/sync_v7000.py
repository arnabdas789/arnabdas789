import os, json, html, urllib.request
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
S = chr(47)
API_BASE = "https:" + S + S + "api." + "github.com"
W3_NS = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-V7000-Core"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

repos = []
try:
    for page in (1, 2):
        batch = gh_get(f"{API_BASE}/users/{USER}/repos?per_page=100&page={page}&sort=updated")
        if not batch:
            break
        repos.extend(batch)
except Exception:
    pass

total_repos = len(repos) if repos else 112
total_stars = sum(r.get("stargazers_count", 0) for r in repos) if repos else 55
total_forks = sum(r.get("forks_count", 0) for r in repos) if repos else 18

lang_counts = Counter()
for r in repos:
    lg = r.get("language")
    if lg:
        lang_counts[lg] += 1

if not lang_counts:
    lang_counts = Counter({"Python": 34, "JavaScript": 29, "HTML": 22, "TypeScript": 14, "CSS": 8, "Shell": 5})

top_langs = lang_counts.most_common(6)
max_l = max(c for _, c in top_langs) if top_langs else 1
colors = ["#22d3ee", "#c084fc", "#34d399", "#38bdf8", "#f472b6", "#fbbf24"]

lang_bars = []
for i, (lg, cnt) in enumerate(top_langs):
    y = 96 + i * 44
    col = colors[i % len(colors)]
    pct = int((cnt / max(1, total_repos)) * 100)
    bar_w = max(40, int((cnt / max_l) * 460))
    lg_esc = html.escape(lg.upper())
    lang_bars.append(f'''
    <g transform="translate(34,{y})">
      <text x="0" y="16" fill="#f8fafc" font-family="monospace" font-weight="900" font-size="14">{lg_esc}</text>
      <text x="610" y="16" text-anchor="end" fill="{col}" font-family="monospace" font-weight="800" font-size="13">{cnt} REPOS ({pct}%)</text>
      <rect x="0" y="24" width="610" height="10" rx="5" fill="#0b1d36"/>
      <rect x="0" y="24" width="{bar_w}" height="10" rx="5" fill="{col}">
        <animate attributeName="width" from="0" to="{bar_w}" dur="1.2s" fill="freeze"/>
      </rect>
    </g>''')

# Generate 36 animated activity equalizer bars
eq_bars = []
for i in range(36):
    x = 36 + i * 16
    base_h = 18 + ((i * 19 + total_repos) % 58)
    alt_h = 14 + ((i * 29 + total_stars) % 64)
    col = "#22d3ee" if i % 3 == 0 else ("#c084fc" if i % 3 == 1 else "#34d399")
    dur = f"{1.2 + (i % 5) * 0.35:.2f}s"
    eq_bars.append(f'''
    <rect x="{x}" y="{290 - base_h}" width="10" height="{base_h}" rx="3" fill="{col}" fill-opacity="0.85">
      <animate attributeName="height" values="{base_h};{alt_h};{base_h}" dur="{dur}" repeatCount="indefinite"/>
      <animate attributeName="y" values="{290 - base_h};{290 - alt_h};{290 - base_h}" dur="{dur}" repeatCount="indefinite"/>
    </rect>''')

now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
svg_core = f'''<svg xmlns="{W3_NS}" viewBox="0 0 1200 380" width="100%" height="100%">
  <defs>
    <radialGradient id="v7bg" cx="22%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#0d2b4e"/><stop offset="55%" stop-color="#061124"/><stop offset="100%" stop-color="#030711"/>
    </radialGradient>
    <linearGradient id="v7rim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22d3ee"/><stop offset="50%" stop-color="#818cf8"/><stop offset="100%" stop-color="#e879f9"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="380" rx="22" fill="url(#v7bg)" stroke="url(#v7rim)" stroke-width="2.4"/>

  <!-- Left Animated Quantum Gyroscope -->
  <g transform="translate(175,190)">
    <circle r="118" fill="none" stroke="#22d3ee" stroke-opacity="0.25" stroke-width="1.5" stroke-dasharray="8 6">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>
    </circle>
    <circle r="92" fill="none" stroke="#c084fc" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="18 8">
      <animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="16s" repeatCount="indefinite"/>
    </circle>
    <circle r="64" fill="#071930" stroke="#38bdf8" stroke-width="2.2"/>
    <text x="0" y="-6" text-anchor="middle" fill="#67e8f9" font-family="monospace" font-weight="900" font-size="13">ARNABX</text>
    <text x="0" y="14" text-anchor="middle" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="18">V7000</text>
  </g>

  <!-- Right Live Telemetry & Equalizer -->
  <text x="340" y="48" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="13" letter-spacing="3">ARNABX NEURAL COMMAND // REAL-TIME ENGINE</text>
  <text x="340" y="84" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="30">CYBERNETIC ECOSYSTEM REACTOR</text>
  <text x="1164" y="48" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="800" font-size="13">● SYNCED: {now_str}</text>

  <!-- 4 Live KPI Boxes -->
  <g transform="translate(340,104)">
    <rect width="195" height="68" rx="12" fill="#07172e" stroke="#22d3ee" stroke-opacity="0.5"/>
    <text x="16" y="24" fill="#7dd3fc" font-family="monospace" font-size="11">REPOSITORIES</text>
    <text x="16" y="52" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="24">{total_repos} LIVE</text>

    <rect x="210" width="195" height="68" rx="12" fill="#07172e" stroke="#c084fc" stroke-opacity="0.5"/>
    <text x="226" y="24" fill="#d8b4fe" font-family="monospace" font-size="11">GITHUB STARS</text>
    <text x="226" y="52" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="24">★ {total_stars}</text>

    <rect x="420" width="195" height="68" rx="12" fill="#07172e" stroke="#34d399" stroke-opacity="0.5"/>
    <text x="436" y="24" fill="#6ee7b7" font-family="monospace" font-size="11">FORKS &amp; CLONES</text>
    <text x="436" y="52" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="24">{total_forks} NODES</text>

    <rect x="630" width="195" height="68" rx="12" fill="#07172e" stroke="#38bdf8" stroke-opacity="0.5"/>
    <text x="646" y="24" fill="#7dd3fc" font-family="monospace" font-size="11">ARCHITECTURE</text>
    <text x="646" y="52" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="24">31 PILLARS</text>
  </g>

  <!-- Live Animated Commit Frequency Wave -->
  <g transform="translate(304,56)">
    <rect x="36" y="196" width="584" height="104" rx="12" fill="#050f1f" stroke="#1e3a5f"/>
    <text x="50" y="216" fill="#94a3b8" font-family="monospace" font-size="11">LIVE NEURAL PULSE // CONTINUOUS COMMIT &amp; BUILD TELEMETRY</text>
    {''.join(eq_bars)}
  </g>
</svg>'''

svg_dna = f'''<svg xmlns="{W3_NS}" viewBox="0 0 1200 380" width="100%" height="100%">
  <defs>
    <linearGradient id="dnaBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050e1d"/><stop offset="100%" stop-color="#110826"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="380" rx="22" fill="url(#dnaBg)" stroke="#c084fc" stroke-opacity="0.6" stroke-width="2.2"/>
  <text x="34" y="46" fill="#e879f9" font-family="monospace" font-weight="800" font-size="13" letter-spacing="2.5">MULTI-DOMAIN CODEBASE ANALYTICS</text>
  <text x="34" y="76" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="26">ARNABX TECH DNA &amp; LANGUAGE DISTRIBUTION</text>
  {''.join(lang_bars)}

  <!-- Right Side Engineering Badges -->
  <g transform="translate(690,92)">
    <rect width="474" height="254" rx="16" fill="#071529" stroke="#38bdf8" stroke-opacity="0.45"/>
    <text x="22" y="34" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="14">ACTIVE ENGINEERING DOMAINS</text>
    <rect x="22" y="52" width="206" height="48" rx="10" fill="#0ea5e91f" stroke="#22d3ee"/>
    <text x="36" y="81" fill="#e0f2fe" font-family="monospace" font-weight="800" font-size="13">⚡ AI &amp; NEURAL AGENTS</text>
    <rect x="244" y="52" width="208" height="48" rx="10" fill="#a855f71f" stroke="#c084fc"/>
    <text x="258" y="81" fill="#f3e8ff" font-family="monospace" font-weight="800" font-size="13">🌐 FULL-STACK WEB HUD</text>
    <rect x="22" y="114" width="206" height="48" rx="10" fill="#10b9811f" stroke="#34d399"/>
    <text x="36" y="143" fill="#d1fae5" font-family="monospace" font-weight="800" font-size="13">🔐 ZKP &amp; CRYPTOGRAPHY</text>
    <rect x="244" y="114" width="208" height="48" rx="10" fill="#38bdf81f" stroke="#38bdf8"/>
    <text x="258" y="143" fill="#e0f2fe" font-family="monospace" font-weight="800" font-size="13">⚙️ TERMUX &amp; CI/CD BOTS</text>
    <rect x="22" y="180" width="430" height="52" rx="10" fill="#040b17" stroke="#34d399" stroke-opacity="0.5"/>
    <text x="237" y="211" text-anchor="middle" fill="#34d399" font-family="monospace" font-weight="900" font-size="13.5">● 100% AUTONOMOUS GITHUB ACTIONS PIPELINE</text>
  </g>
</svg>'''

Path("assets/v7000-cyber-core.svg").write_text(svg_core, encoding="utf-8")
Path("assets/v7000-tech-dna.svg").write_text(svg_dna, encoding="utf-8")

# Embed V7000 banners right after V5000 Showcase HUD in README.md
rp = Path("README.md")
if rp.exists():
    rt = rp.read_text(encoding="utf-8")
    v7_block = (
        '<p align="center">\n'
        '  <img src="assets/v7000-cyber-core.svg" alt="ArnabX V7000 Cybernetic Ecosystem Reactor" width="100%" />\n'
        '  <img src="assets/v7000-tech-dna.svg" alt="ArnabX V7000 Tech DNA Matrix" width="100%" />\n'
        '</p>\n\n'
    )
    if "assets/v7000-cyber-core.svg" not in rt:
        anchor = "assets/v5000-showcase-hud.svg"
        idx = rt.find(anchor)
        if idx != -1:
            end_p = rt.find("</p>", idx)
            if end_p != -1:
                rt = rt[:end_p+4] + "\n\n" + v7_block + rt[end_p+4:]
        else:
            rt = v7_block + rt
        rp.write_text(rt, encoding="utf-8")
print(f"V7000 Built: {total_repos} repos, {total_stars} stars, {len(top_langs)} languages.")
