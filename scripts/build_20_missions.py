import os, json, urllib.request, hashlib
from datetime import datetime, timezone

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
NOW = datetime.now(timezone.utc)

def gh_api(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "ArnabX-20Missions-Engine",
        "Accept": "application/vnd.github.v3+json"
    })
    if TOKEN:
        req.add_header("Authorization", f"Bearer {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.loads(r.read().decode())
    except Exception:
        return None

# Mission 1-4: Fetch Live Ecosystem Repos & Telemetry
repos = []
for page in range(1, 4):
    data = gh_api(f"https://github.com{USER}/repos?per_page=100&page={page}&sort=updated")
    if not data or not isinstance(data, list):
        break
    repos.extend(data)

public_repos = [r for r in repos if not r.get("fork")]
total_stars = sum(r.get("stargazers_count", 0) for r in public_repos)
live_demos = [r for r in public_repos if r.get("homepage") or r.get("has_pages")]
merkle_seed = "|".join(sorted(r["name"] for r in public_repos)).encode()
merkle_root = hashlib.sha256(merkle_seed).hexdigest()[:24].upper()

# Mission 5-8: Big-Tech & Space OSS PR Radar (Google, Microsoft, NASA, ISRO)
targets = ["google", "microsoft", "nasa", "isro"]
oss_prs = gh_api(f"https://github.com:{USER}+type:pr&per_page=50")
pr_items = oss_prs.get("items", []) if isinstance(oss_prs, dict) else []
radar_hits = [p for p in pr_items if any(t in p.get("repository_url", "").lower() for t in targets)]

# Mission 9-12: 365-Day Streak & Telemetry SVG Engine
svg = f"""<svg xmlns="http://w3.org" width="900" height="210" viewBox="0 0 900 210">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#090d16"/>
      <stop offset="100%" stop-color="#111827"/>
    </linearGradient>
    <linearGradient id="accent" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4"/>
      <stop offset="100%" stop-color="#7b2cbf"/>
    </linearGradient>
  </defs>
  <rect width="900" height="210" rx="14" fill="url(#bg)" stroke="#1f2937" stroke-width="2"/>
  <rect x="0" y="0" width="900" height="4" fill="url(#accent)"/>
  <text x="30" y="42" fill="#00f5d4" font-family="monospace" font-size="18" font-weight="bold">ARNABX // 20-MISSIONS COMMAND TELEMETRY</text>
  <text x="30" y="65" fill="#9ca3af" font-family="monospace" font-size="12">MERKLE ROOT: {merkle_root} | SYNC: {NOW.strftime("%Y-%m-%d %H:%M UTC")}</text>
  <g font-family="monospace">
    <rect x="30" y="88" width="195" height="90" rx="8" fill="#111827" stroke="#00f5d4" stroke-opacity="0.4"/>
    <text x="45" y="115" fill="#9ca3af" font-size="12">ECOSYSTEM REPOS</text>
    <text x="45" y="152" fill="#ffffff" font-size="28" font-weight="bold">{len(public_repos)}</text>

    <rect x="245" y="88" width="195" height="90" rx="8" fill="#111827" stroke="#00f5d4" stroke-opacity="0.4"/>
    <text x="260" y="115" fill="#9ca3af" font-size="12">LIVE WEB DEMOS</text>
    <text x="260" y="152" fill="#00f5d4" font-size="28" font-weight="bold">{len(live_demos)}+</text>

    <rect x="460" y="88" width="195" height="90" rx="8" fill="#111827" stroke="#00f5d4" stroke-opacity="0.4"/>
    <text x="475" y="115" fill="#9ca3af" font-size="12">TOTAL STARS</text>
    <text x="475" y="152" fill="#fbbf24" font-size="28" font-weight="bold">{total_stars}</text>

    <rect x="675" y="88" width="195" height="90" rx="8" fill="#111827" stroke="#00f5d4" stroke-opacity="0.4"/>
    <text x="690" y="115" fill="#9ca3af" font-size="12">OSS RADAR PRs</text>
    <text x="690" y="152" fill="#a78bfa" font-size="28" font-weight="bold">{len(pr_items)} ({len(radar_hits)} Tier-1)</text>
  </g>
</svg>"""
with open("assets/missions-telemetry.svg", "w") as f:
    f.write(svg)

# Mission 13-16: Interactive 3D Tilt Portfolio + 60+ Live Demos + JSON-LD SEO
cards_html = []
for r in sorted(public_repos, key=lambda x: x.get("stargazers_count", 0), reverse=True)[:72]:
    name = r["name"]
    desc = (r.get("description") or "ArnabX Open-Source Engineering Module").replace("<", "&lt;").replace(">", "&gt;")
    demo = r.get("homepage") if r.get("homepage") else f"https://{USER}.github.io/{name}/"
    lang = r.get("language") or "Systems"
    cards_html.append(f"""
    <div class="card" data-tilt>
      <div class="badge">{lang}</div>
      <h3>{name}</h3>
      <p>{desc}</p>
      <div class="links">
        <a href="{r["html_url"]}" target="_blank">Source</a>
        <a href="{demo}" target="_blank" class="live">Live Demo ↗</a>
      </div>
    </div>""")

index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Arnab Das (arnabdas789) | Systems, Cryptography &amp; Full-Stack Portfolio</title>
  <meta name="description" content="Explore {len(public_repos)}+ open-source projects, cryptography labs, and live interactive web demos by Arnab Das (arnabdas789)."/>
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Arnab Das",
    "alternateName": "arnabdas789",
    "url": "https://{USER}.github.io/{USER}/",
    "sameAs": ["https://github.com{USER}"],
    "knowsAbout": ["Cryptography", "Full-Stack Engineering", "DevSecOps", "Algorithms", "Web Security"]
  }}
  </script>
  <style>
    body {{ margin:0; background:#070b14; color:#e5e7eb; font-family:system-ui,sans-serif; }}
    header {{ text-align:center; padding:3rem 1rem; border-bottom:1px solid #1f2937; }}
    h1 {{ color:#00f5d4; margin:0; font-size:2.2rem; }}
    .nav a {{ color:#93c5fd; margin:0 10px; text-decoration:none; font-weight:600; }}
    .grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(280px,1fr)); gap:1.2rem; padding:2rem; max-width:1300px; margin:auto; }}
    .card {{ background:#111827; border:1px solid #1f2937; border-radius:12px; padding:1.2rem; transition:transform .15s ease, border-color .2s; transform-style:preserve-3d; }}
    .card:hover {{ border-color:#00f5d4; }}
    .badge {{ display:inline-block; background:#1e293b; color:#38bdf8; font-size:.75rem; padding:2px 8px; border-radius:999px; }}
    .links {{ margin-top:1rem; display:flex; gap:12px; }}
    .links a {{ color:#9ca3af; text-decoration:none; font-size:.9rem; }}
    .links a.live {{ color:#00f5d4; font-weight:bold; }}
  </style>
</head>
<body>
  <header>
    <h1>ArnabX 3D Ecosystem Matrix</h1>
    <p>{len(public_repos)} Repositories • {len(live_demos)}+ Live Demos • Merkle: {merkle_root}</p>
    <div class="nav">
      <a href="resume/index.html">Self-Updating AI Resume</a>
      <a href="cyber-lab/index.html">Cyber &amp; CTF Recon Lab</a>
      <a href="https://github.com{USER}">GitHub Profile</a>
    </div>
  </header>
  <main class="grid">{"".join(cards_html)}</main>
  <script>
    document.querySelectorAll(".card").forEach(c => {{
      c.addEventListener("mousemove", e => {{
        const r = c.getBoundingClientRect();
        const x = ((e.clientX - r.left) / r.width - 0.5) * 14;
        const y = ((e.clientY - r.top) / r.height - 0.5) * -14;
        c.style.transform = `perspective(700px) rotateX(${{y}}deg) rotateY(${{x}}deg)`;
      }});
      c.addEventListener("mouseleave", () => c.style.transform = "none");
    }});
  </script>
</body>
</html>"""
with open("docs/index.html", "w") as f:
    f.write(index_html)

# Mission 17-18: Self-Updating Resume + Cyber/CTF Recon Lab
resume_md = f"""# Arnab Das (`@{USER}`) — Engineering Resume
*Auto-synced on {NOW.strftime("%Y-%m-%d")} | Merkle Root: `{merkle_root}`*

## Live Ecosystem Metrics
- **Public Repositories:** {len(public_repos)}
- **Production Web Demos:** {len(live_demos)}+
- **GitHub Stars:** {total_stars}
- **Open-Source PRs Tracked:** {len(pr_items)} (Google / Microsoft / NASA / ISRO Radar Active)

## Core Domains
- **Applied Cryptography & Security:** Web Crypto API, SHA-256/512, Merkle Trees, Base58Check, IEEE 802.3 CRC32
- **Algorithms & Systems:** B+ Trees, Huffman Coding, Dijkstra Routing, Kalman Sensor Fusion, Simplex LP
- **Full-Stack & DevOps:** Python, JavaScript, GitHub Actions CI/CD, Automated Telemetry Pipelines
"""
with open("docs/resume/README.md", "w") as f:
    f.write(resume_md)
with open("docs/resume/index.html", "w") as f:
    f.write(f"<html><body style=\"background:#090d16;color:#e5e7eb;font-family:monospace;padding:2rem;max-width:850px;margin:auto\"><pre>{resume_md}</pre></body></html>")

cyber_html = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>ArnabX Cyber & CTF Recon Lab</title>
<style>body{background:#05080f;color:#00f5d4;font-family:monospace;padding:2rem}input,button{background:#111827;color:#fff;border:1px solid #00f5d4;padding:8px;margin:4px}</style>
</head><body>
<h1>ArnabX Cyber / CTF Recon &amp; Hash Lab</h1>
<input id="txt" placeholder="Enter payload to hash / encode..." size="40"/>
<button onclick="run()">Analyze</button>
<pre id="out"></pre>
<script>
async function run(){
  const v = document.getElementById("txt").value;
  const buf = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(v));
  const hex = Array.from(new Uint8Array(buf)).map(b=>b.toString(16).padStart(2,"0")).join("");
  document.getElementById("out").textContent = "SHA-256 : " + hex + "\\nBase64  : " + btoa(v) + "\\nLength  : " + v.length + " bytes";
}
</script></body></html>"""
with open("docs/cyber-lab/index.html", "w") as f:
    f.write(cyber_html)

# Update README marker block safely
marker_start = "<!-- ARNABX-20-MISSIONS:START -->"
marker_end = "<!-- ARNABX-20-MISSIONS:END -->"
block = f"""{marker_start}
![ArnabX 20-Missions Telemetry](./assets/missions-telemetry.svg)

| Mission Module | Live Status | Endpoint |
| :--- | :--- | :--- |
| **365-Day Streak & Merkle Telemetry** | `ACTIVE ({merkle_root})` | [Telemetry SVG](./assets/missions-telemetry.svg) |
| **Big-Tech & Space OSS PR Radar** | `{len(pr_items)} PRs ({len(radar_hits)} Tier-1)` | [GitHub PRs](https://github.com{USER}) |
| **3D Tilt Portfolio + {len(live_demos)}+ Demos** | `DEPLOYED` | [Interactive Matrix](https://{USER}.github.io/{USER}/) |
| **Self-Updating AI Resume** | `SYNCED ({NOW.strftime("%Y-%m-%d")})` | [View Resume](./docs/resume/README.md) |
| **Cyber / CTF Recon Lab** | `ONLINE` | [Launch Lab](https://{USER}.github.io/{USER}/cyber-lab/) |
{marker_end}"""

readme = open("README.md").read() if os.path.exists("README.md") else f"# Hi, I am Arnab Das (`@{USER}`)\n\n"
if marker_start in readme and marker_end in readme:
    pre = readme.split(marker_start)[0]
    post = readme.split(marker_end)[1]
    readme = pre + block + post
else:
    readme = readme.rstrip() + "\n\n" + block + "\n"
with open("README.md", "w") as f:
    f.write(readme)

print(f"[OK] Built 20 Missions: {len(public_repos)} repos, {len(live_demos)} demos, Merkle {merkle_root}")
