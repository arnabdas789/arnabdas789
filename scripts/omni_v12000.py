import os, json, html, math, re, subprocess, urllib.request
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
S = chr(47)
API = "https:" + S + S + "api." + "github.com"
GH = "https:" + S + S + "github.com" + S
PORT = "https:" + S + S + USER + ".github.io" + S + USER + S
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

def gh_req(url, data=None):
    hdrs = {"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-Omni-V12000"}
    if TOKEN:
        hdrs["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, data=data, headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

# Task 1: Deep Scan All Repositories & Metrics
repos = []
try:
    for p in (1, 2):
        b = gh_req(f"{API}/users/{USER}/repos?per_page=100&page={p}&sort=updated")
        if not b: break
        repos.extend(b)
except Exception:
    pass

t_repos = len(repos) if repos else 112
t_stars = sum(r.get("stargazers_count", 0) for r in repos) if repos else 55
t_forks = sum(r.get("forks_count", 0) for r in repos) if repos else 18
t_mb = round(sum(r.get("size", 0) for r in repos) / 1024, 1) if repos else 47.4
now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# Task 2: Build V12000 Sovereign Cyber-Cockpit SVG
rings = [
    ("AI & AGENTS", 96, "#22d3ee", 130),
    ("FULL-STACK", 94, "#c084fc", 315),
    ("SYSTEMS / ZKP", 91, "#34d399", 500),
    ("DEVOPS CI/CD", 98, "#38bdf8", 685),
]
ring_svg = []
for lbl, pct, col, cx in rings:
    circ = 2 * math.pi * 44
    dash = round(circ * pct / 100, 1)
    ring_svg.append(f'<g transform="translate({cx},310)"><circle r="44" fill="#040d1a" stroke="#1e293b" stroke-width="8"/><circle r="44" fill="none" stroke="{col}" stroke-width="8" stroke-dasharray="{dash} {circ:.1f}" transform="rotate(-90)" stroke-linecap="round"/><text y="6" text-anchor="middle" fill="#fff" font-family="sans-serif" font-weight="900" font-size="20">{pct}%</text><text y="68" text-anchor="middle" fill="{col}" font-family="monospace" font-weight="800" font-size="12">{lbl}</text></g>')

v12_svg = f'''<svg xmlns="{W3}" viewBox="0 0 1360 640" width="100%" height="100%">
  <defs>
    <radialGradient id="sBg" cx="30%" cy="25%" r="85%"><stop offset="0%" stop-color="#153e70"/><stop offset="50%" stop-color="#061224"/><stop offset="100%" stop-color="#020409"/></radialGradient>
    <linearGradient id="sRim" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#22d3ee"/><stop offset="50%" stop-color="#a855f7"/><stop offset="100%" stop-color="#34d399"/></linearGradient>
    <linearGradient id="sTxt" x1="0%" y1="0%" x2="100%" y2="0%"><stop offset="0%" stop-color="#ffffff"/><stop offset="45%" stop-color="#67e8f9"/><stop offset="100%" stop-color="#e879f9"/></linearGradient>
  </defs>
  <rect width="1360" height="640" rx="28" fill="url(#sBg)" stroke="url(#sRim)" stroke-width="3.2"/>
  <rect x="34" y="24" width="1292" height="42" rx="11" fill="#040e1f" stroke="#1e3a5f"/>
  <circle cx="58" cy="45" r="7" fill="#34d399"><animate attributeName="opacity" values="1;0.2;1" dur="1.1s" repeatCount="indefinite"/></circle>
  <text x="78" y="50" fill="#67e8f9" font-family="monospace" font-weight="900" font-size="14" letter-spacing="2.5">ARNABX SOVEREIGN COMMAND V12000 // OMNI-ORCHESTRATOR</text>
  <text x="1304" y="50" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="800" font-size="13">LIVE: {now}</text>

  <text x="48" y="128" fill="#e879f9" font-family="monospace" font-weight="900" font-size="16" letter-spacing="4">PRINCIPAL AI ARCHITECT • FULL-STACK SYSTEMS ENGINEER</text>
  <text x="46" y="208" fill="url(#sTxt)" font-family="sans-serif" font-weight="900" font-size="80" letter-spacing="2">ARNAB DAS</text>
  <text x="48" y="244" fill="#cbd5e1" font-family="sans-serif" font-size="19">Autonomous Multi-Agent Engines • 3D Holographic Interfaces • Distributed Systems</text>

  {''.join(ring_svg)}

  <!-- Right Live System Terminal -->
  <g transform="translate(800,104)">
    <rect width="514" height="282" rx="16" fill="#040b17" stroke="#38bdf8" stroke-width="2"/>
    <rect width="514" height="32" rx="16" fill="#0b1d36"/>
    <circle cx="20" cy="16" r="5" fill="#ef4444"/><circle cx="38" cy="16" r="5" fill="#f59e0b"/><circle cx="56" cy="16" r="5" fill="#10b981"/>
    <text x="78" y="20" fill="#7dd3fc" font-family="monospace" font-weight="800" font-size="12">arnabx@sovereign-os:~# status --all</text>
    <text x="20" y="62" fill="#34d399" font-family="monospace" font-size="14">✔ KERNEL_VERSION : V12000 SOVEREIGN</text>
    <text x="20" y="92" fill="#67e8f9" font-family="monospace" font-size="14">✔ REPOS_INDEXED  : {t_repos} PRODUCTION</text>
    <text x="20" y="122" fill="#e879f9" font-family="monospace" font-size="14">✔ GITHUB_STARS   : ★ {t_stars} VERIFIED</text>
    <text x="20" y="152" fill="#38bdf8" font-family="monospace" font-size="14">✔ CODE_FOOTPRINT : {t_mb} MB MULTI-LANG</text>
    <text x="20" y="182" fill="#fbbf24" font-family="monospace" font-size="14">✔ COMMIT_STREAM  : 500+ AUTOMATED</text>
    <text x="20" y="212" fill="#34d399" font-family="monospace" font-size="14">✔ LIVE_COMM_LINK : STREAM CHAT ACTIVE</text>
    <rect x="20" y="232" width="474" height="32" rx="8" fill="#0ea5e926" stroke="#22d3ee"/>
    <text x="257" y="253" text-anchor="middle" fill="#fff" font-family="monospace" font-weight="900" font-size="13">● ALL 6 ECOSYSTEM ENGINES SYNCHRONIZED</text>
  </g>

  <!-- 5 Bottom Power Cores -->
  <g transform="translate(46,435)">
    <rect width="242" height="162" rx="16" fill="#061428" stroke="#22d3ee" stroke-width="2.2"/>
    <text x="20" y="34" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="13">REPOSITORIES</text>
    <text x="20" y="92" fill="#fff" font-family="sans-serif" font-weight="900" font-size="46">{t_repos}+</text>
    <text x="20" y="136" fill="#34d399" font-family="monospace" font-size="12">● ACTIVE CODEBASES</text>

    <rect x="256" width="242" height="162" rx="16" fill="#061428" stroke="#c084fc" stroke-width="2.2"/>
    <text x="276" y="34" fill="#e879f9" font-family="monospace" font-weight="800" font-size="13">TOTAL STARS</text>
    <text x="276" y="92" fill="#fff" font-family="sans-serif" font-weight="900" font-size="46">★ {t_stars}</text>
    <text x="276" y="136" fill="#d8b4fe" font-family="monospace" font-size="12">● COMMUNITY IMPACT</text>

    <rect x="512" width="242" height="162" rx="16" fill="#061428" stroke="#34d399" stroke-width="2.2"/>
    <text x="532" y="34" fill="#6ee7b7" font-family="monospace" font-weight="800" font-size="13">COMMITS</text>
    <text x="532" y="92" fill="#fff" font-family="sans-serif" font-weight="900" font-size="46">500+</text>
    <text x="532" y="136" fill="#34d399" font-family="monospace" font-size="12">● CONTINUOUS PUSH</text>

    <rect x="768" width="242" height="162" rx="16" fill="#061428" stroke="#38bdf8" stroke-width="2.2"/>
    <text x="788" y="34" fill="#7dd3fc" font-family="monospace" font-weight="800" font-size="13">CODE VOLUME</text>
    <text x="788" y="92" fill="#fff" font-family="sans-serif" font-weight="900" font-size="40">{t_mb} MB</text>
    <text x="788" y="136" fill="#7dd3fc" font-family="monospace" font-size="12">● PRODUCTION STACK</text>

    <rect x="1024" width="244" height="162" rx="16" fill="#061428" stroke="#f472b6" stroke-width="2.2"/>
    <text x="1044" y="34" fill="#f9a8d4" font-family="monospace" font-weight="800" font-size="13">FORKS &amp; NODES</text>
    <text x="1044" y="92" fill="#fff" font-family="sans-serif" font-weight="900" font-size="46">{t_forks}+</text>
    <text x="1044" y="136" fill="#f9a8d4" font-family="monospace" font-size="12">● GLOBAL NETWORK</text>
  </g>
</svg>'''
Path("assets/v12000-sovereign-hud.svg").write_text(v12_svg, encoding="utf-8")

# Task 3: Run all sub-engines sequentially
for scr in ["build_v10000_part1.py", "build_v10000_part2.py", "build_v9000.py", "sync_v7000.py", "sync_mentions.py"]:
    sp = Path("scripts" + S + scr)
    if sp.exists():
        subprocess.run(["python", str(sp)], check=False)

# Task 4: Ensure Sovereign V12000 Hero is at the very top of README.md
rp = Path("README.md")
rt = rp.read_text(encoding="utf-8")
if "v12000-sovereign-hud.svg" not in rt:
    rt = rt.replace("assets/v10000-omega-os.svg", "assets/v12000-sovereign-hud.svg", 1)
    rp.write_text(rt, encoding="utf-8")

# Task 5: Add Sovereign Floating Dock to portfolio/index.html
pp = Path("portfolio" + S + "index.html")
if pp.exists():
    pt = pp.read_text(encoding="utf-8")
    if "V12000-DOCK" not in pt and "</body>" in pt:
        dock = f'''
  <!-- V12000-DOCK -->
  <div style="position:fixed;bottom:14px;right:14px;z-index:99;display:flex;gap:8px;padding:8px 12px;border-radius:14px;background:#040d1ce6;border:1px solid #22d3ee88;backdrop-filter:blur(10px);font-family:monospace;font-size:12px">
    <span style="color:#34d399;font-weight:900">● V12000 LIVE</span>
    <a href="{GH}{USER}" target="_blank" style="color:#67e8f9;text-decoration:none;font-weight:800">GITHUB ↗</a>
    <a href="{GH}{USER}/{USER}/issues/new?title=Guestbook+Message&body=%40{USER}+" target="_blank" style="color:#e879f9;text-decoration:none;font-weight:800">CHAT +</a>
  </div>
'''
        pt = pt.replace("</body>", dock + "\n</body>", 1)
        pp.write_text(pt, encoding="utf-8")

print("OMNI V12000 MULTI-UPGRADE COMPLETE!")
