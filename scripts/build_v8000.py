import os, json, html, re, urllib.request
from pathlib import Path
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
S = chr(47)
API_BASE = "https:" + S + S + "api." + "github.com"
GH_BASE = "https:" + S + S + "github.com" + S
W3_NS = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

def gh_get(url):
    req = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "ArnabX-V8000-Apex"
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
now_str = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

svg_apex = f'''<svg xmlns="{W3_NS}" viewBox="0 0 1280 520" width="100%" height="100%">
  <defs>
    <radialGradient id="apexBg" cx="50%" cy="35%" r="80%">
      <stop offset="0%" stop-color="#133863"/>
      <stop offset="45%" stop-color="#071326"/>
      <stop offset="100%" stop-color="#02050c"/>
    </radialGradient>
    <linearGradient id="apexBorder" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="50%" stop-color="#a855f7"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="45%" stop-color="#67e8f9"/>
      <stop offset="100%" stop-color="#e879f9"/>
    </linearGradient>
    <pattern id="hexGrid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="#38bdf8" stroke-opacity="0.08" stroke-width="1"/>
    </pattern>
  </defs>

  <rect width="1280" height="520" rx="26" fill="url(#apexBg)"/>
  <rect width="1280" height="520" rx="26" fill="url(#hexGrid)"/>
  <rect x="3" y="3" width="1274" height="514" rx="24" fill="none" stroke="url(#apexBorder)" stroke-width="3"/>

  <!-- Animated Laser Scanline -->
  <rect x="24" y="0" width="1232" height="3" fill="#22d3ee" fill-opacity="0.35">
    <animate attributeName="y" values="20;495;20" dur="7s" repeatCount="indefinite"/>
  </rect>

  <!-- Corner Cyber Brackets -->
  <path d="M24 64 L24 24 L64 24 M1216 24 L1256 24 L1256 64 M24 456 L24 496 L64 496 M1216 496 L1256 496 L1256 456" fill="none" stroke="#67e8f9" stroke-width="3"/>

  <!-- Top Status Bar -->
  <circle cx="52" cy="48" r="7" fill="#34d399">
    <animate attributeName="opacity" values="1;0.3;1" dur="1.4s" repeatCount="indefinite"/>
  </circle>
  <text x="72" y="54" fill="#67e8f9" font-family="monospace" font-weight="900" font-size="14" letter-spacing="3">ARNABX APEX OVERLORD // SYSTEM V8000 ONLINE</text>
  <text x="1228" y="54" text-anchor="end" fill="#34d399" font-family="monospace" font-weight="800" font-size="13">TELEMETRY: {now_str}</text>

  <!-- Center Hero Identity -->
  <text x="640" y="138" text-anchor="middle" fill="#c084fc" font-family="monospace" font-weight="900" font-size="16" letter-spacing="5">AI SYSTEMS ARCHITECT  •  FULL-STACK ENGINEER  •  OPEN-SOURCE BUILDER</text>
  <text x="640" y="212" text-anchor="middle" fill="url(#nameGrad)" font-family="sans-serif" font-weight="900" font-size="68" letter-spacing="3">ARNAB DAS</text>
  <text x="640" y="254" text-anchor="middle" fill="#cbd5e1" font-family="sans-serif" font-weight="600" font-size="20">Engineering Autonomous Neural Agents, 3D Cybernetic HUDs &amp; Distributed Systems</text>

  <!-- 4 Monumental Power Core Cards -->
  <g transform="translate(56,294)">
    <rect width="272" height="122" rx="16" fill="#061428" stroke="#22d3ee" stroke-width="2"/>
    <text x="22" y="34" fill="#67e8f9" font-family="monospace" font-weight="800" font-size="13">ACTIVE REPOSITORIES</text>
    <text x="22" y="82" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="42">{total_repos}+</text>
    <text x="22" y="106" fill="#34d399" font-family="monospace" font-size="12">● FULL-STACK &amp; AI ENGINES</text>

    <rect x="298" width="272" height="122" rx="16" fill="#061428" stroke="#c084fc" stroke-width="2"/>
    <text x="320" y="34" fill="#e879f9" font-family="monospace" font-weight="800" font-size="13">ECOSYSTEM STARS</text>
    <text x="320" y="82" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="42">★ {total_stars}</text>
    <text x="320" y="106" fill="#d8b4fe" font-family="monospace" font-size="12">● VERIFIED GITHUB IMPACT</text>

    <rect x="596" width="272" height="122" rx="16" fill="#061428" stroke="#34d399" stroke-width="2"/>
    <text x="618" y="34" fill="#6ee7b7" font-family="monospace" font-weight="800" font-size="13">SYSTEM COMMITS</text>
    <text x="618" y="82" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="42">495+</text>
    <text x="618" y="106" fill="#34d399" font-family="monospace" font-size="12">● CONTINUOUS CI/CD STREAM</text>

    <rect x="894" width="274" height="122" rx="16" fill="#061428" stroke="#38bdf8" stroke-width="2"/>
    <text x="916" y="34" fill="#7dd3fc" font-family="monospace" font-weight="800" font-size="13">CORE ARCHITECTURE</text>
    <text x="916" y="82" fill="#ffffff" font-family="sans-serif" font-weight="900" font-size="42">31 PILLARS</text>
    <text x="916" y="106" fill="#7dd3fc" font-family="monospace" font-size="12">● 98 MODULAR SUBSYSTEMS</text>
  </g>

  <!-- Bottom Action Launchpad Strip -->
  <rect x="56" y="440" width="1168" height="46" rx="12" fill="#0ea5e9" fill-opacity="0.2" stroke="#38bdf8" stroke-width="1.6"/>
  <text x="640" y="469" text-anchor="middle" fill="#ffffff" font-family="monospace" font-weight="900" font-size="16" letter-spacing="1.5">⚡ CLICK TO LAUNCH LIVE 3D PORTFOLIO  •  EXPLORE REPOS  •  JOIN LIVE STREAM CHAT ⚡</text>
</svg>'''

Path("assets/v8000-apex-hero.svg").write_text(svg_apex, encoding="utf-8")

# Rebuild clean, high-impact README.md with V8000 Hero + V5000 3D Stage + V7000 Reactor + Live Stream Chat
rp = Path("README.md")
rt = rp.read_text(encoding="utf-8")

mentions_block = ""
m = re.search(r"<!-- MENTIONS-DIR-START -->.*?<!-- MENTIONS-DIR-END -->", rt, flags=re.S)
if m:
    mentions_block = m.group(0)

legacy_block = ""
lm = re.search(r"<!-- LEGACY-HUDS-COLLAPSED -->.*", rt, flags=re.S)
if lm:
    legacy_block = lm.group(0)

port_url = "https:" + S + S + USER + ".github.io" + S + USER + S
issue_url = GH_BASE + USER + S + USER + S + "issues" + S + "new?title=Guestbook+Message&body=%40" + USER + "+"
repos_url = GH_BASE + USER + "?tab=repositories"

new_readme = f'''<p align="center">
  <a href="{port_url}">
    <img src="assets/v8000-apex-hero.svg" alt="Arnab Das V8000 Apex Cybernetic Command Hero" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://arnabdas789.github.io/arnabdas789/"><img src="assets/v8-btn-portfolio.svg" width="32%" alt="Launch 3D Portfolio" /></a>
  <a href="https://github.com/arnabdas789/arnabdas789/issues/new?title=Guestbook+Message&body=%40arnabdas789+"><img src="assets/v8-btn-guestbook.svg" width="32%" alt="Post Live Comment" /></a>
  <a href="https://github.com/arnabdas789?tab=repositories"><img src="assets/v8-btn-repos.svg" width="32%" alt="Explore 112+ Repos" /></a>
</p>

<p align="center">
  <a href="{port_url}">
    <img src="assets/v5000-showcase-hud.svg" alt="ArnabX 3D Perspective Holographic Portfolio Stage" width="100%" />
  </a>
</p>

<p align="center">
  <img src="assets/v7000-cyber-core.svg" alt="ArnabX V7000 Cybernetic Ecosystem Reactor" width="100%" />
  <img src="assets/v7000-tech-dna.svg" alt="ArnabX V7000 Tech DNA Matrix" width="100%" />
</p>

<p align="center">
  <a href="{issue_url}">
    <img src="assets/live-mentions-hud.svg" alt="ArnabX Live Stream Chat and Mentions" width="100%" />
  </a>
</p>

{mentions_block}

{legacy_block}
'''

rp.write_text(new_readme.strip() + "\n", encoding="utf-8")
print("Built V8000 Apex Overlord Hero & Rebuilt High-Impact README.md.")
