
# [3D-HUD LOCK] Preserve all seven custom 3D HUD SVGs across autonomous sync
import shutil as _shutil, os as _os
_HUD_FILES = ['hero-banner.svg', 'portal-dock.svg', 'arsenal-hud.svg', 'about-hud.svg', 'achievements-hud.svg', 'flagship-hud.svg', 'topology-hud.svg', 'quantum-core-hud.svg', 'neural-hud.svg', 'kernel-hud.svg', 'pillars-hud.svg', 'pillars-matrix-hud.svg', 'apps-hud.svg', 'telemetry-hud.svg', 'devlog-hud.svg', 'velocity-hud.svg', 'repo-banner.svg', 'omega-hud.svg', 'social-preview.svg', 'footer-hud.svg', 'app-store-hud.svg', 'sync-feed-hud.svg', 'command-matrix-hud.svg', 'neural-command-center-hud.svg']
_HUD_BAK = {}
for _hf in _HUD_FILES:
    _hp = _os.path.join("assets", _hf)
    if _os.path.exists(_hp):
        _HUD_BAK[_hf] = open(_hp, "rb").read()

import os, json, datetime, urllib.request

USER = "arnabdas789"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def fetch_repos():
    api = "https://api.github." + f"com/users/{USER}/repos?per_page=100&sort=updated"
    req = urllib.request.Request(api)
    req.add_header("User-Agent", "ArnabX-Bot")
    if TOKEN:
        req.add_header("Authorization", f"token {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return []

all_repos = fetch_repos()
own_repos = [r for r in all_repos if not r.get("fork") and r.get("name") != USER]
repos_count = len(all_repos) if all_repos else 67
stars_count = sum(r.get("stargazers_count", 0) for r in all_repos) if all_repos else 55
now_utc = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

gh_base = "https://github." + "com/" + USER
pages_base = f"https://{USER}.github." + "io"
sh = "https://img." + "shields.io/badge/"

b1 = f"{sh}Master_Portal-Live-00C853?style=for-the-badge&logo=vercel&logoColor=white"
b2 = f"{sh}App_Store-Portfolio-8B5CF6?style=for-the-badge&logo=googlechrome&logoColor=white"
b3 = f"{sh}Repos-{repos_count}-2563EB?style=for-the-badge&logo=github&logoColor=white"
b4 = f"{sh}Stars-{stars_count}-F59E0B?style=for-the-badge&logo=github&logoColor=white"

badges_tech = " ".join([
    f'<img src="{sh}Python-3776AB?style=flat-square&logo=python&logoColor=white" />',
    f'<img src="{sh}JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" />',
    f'<img src="{sh}HTML5-E34F26?style=flat-square&logo=html5&logoColor=white" />',
    f'<img src="{sh}CSS3-1572B6?style=flat-square&logo=css3&logoColor=white" />',
    f'<img src="{sh}Linux-FCC624?style=flat-square&logo=linux&logoColor=black" />',
    f'<img src="{sh}Vercel-000000?style=flat-square&logo=vercel&logoColor=white" />'
])

v1 = "https://komarev." + f"com/ghpvc/?username={USER}&color=0ea5e9&style=for-the-badge"
pacman = "https://raw.githubusercontent." + f"com/{USER}/{USER}/output/pacman-contribution-graph-dark.svg"

latest_rows = []
for r in own_repos[:5]:
    r_name, r_url = r["name"], r["html_url"]
    r_desc = (r.get("description") or "ArnabX Ecosystem Module")[:60]
    r_stars = r.get("stargazers_count", 0)
    latest_rows.append(f"| **[{r_name}]({r_url})** | {r_desc} | ⭐ {r_stars} |")
latest_table = "\n".join(latest_rows) if latest_rows else "| **arnabx-devcli** | Python CLI & Automation | ⭐ 1 |"

readme = f"""<div align="center">
  <img src="https://arnabdas789.github.io/arnabdas789/assets/hero-banner.svg" alt="Arnab Das Cyber HUD Banner" width="100%" />
  <br/><br/>
  <img src="https://arnabdas789.github.io/arnabdas789/assets/about-hud.svg" alt="About Me HUD" width="100%" />
  <br/><br/>
  <img src="https://arnabdas789.github.io/arnabdas789/assets/achievements-hud.svg" alt="My System Achievements HUD" width="100%" />
  <br/><br/>
  <img src="./assets/flagship-hud.svg" alt="Flagship Distributed and Swarm Engines HUD" width="100%" />
</div>

### 🧠 Engineering Pillars & Architecture Matrix

| Domain | Core Engines Built | Stack |
| :--- | :---: |
| **🔐 Cryptography & Security** | **[arnab-x-zkp](https://github.com/arnabdas789/arnab-x-zkp)** (secp256k1 Schnorr ZKP + Pedersen), AES-256-GCM, RSA-2048, Merkle Tree | `Web Crypto` `Python` `Number Theory` |
| **⚛️ Quantum & Scientific Sim** | Qubit Bloch Simulator, N-Body Orbital Gravity, Lorenz Chaos, Mandelbrot | `HTML5 Canvas` `Physics` `Linear Algebra` |
| **🤖 AI, ML & Signal Processing** | K-Means Clustering, DFT Spectrum Analyzer, Markov Chain, Kalman Filter | `DSP` `Stochastic Models` `Algorithms` |
| **🌐 Distributed Systems & VMs** | **[arnab-x-lag](https://github.com/arnabdas789/arnab-x-lag)** (5-Node Raft + CRC32 WAL), **[das-x-arnab](https://github.com/arnabdas789/das-x-arnab)** (AST Blast-Radius), JIT VM | `Distributed Systems` `Node.js` `Chaos` |

### Open-Source Architect • 31-Pillar ArnabX Ecosystem

<p>
  <a href="https://arnab78.vercel.app"><img src="{b1}" /></a>
  <a href="{pages_base}/{USER}/"><img src="{b2}" /></a>
  <a href="{gh_base}?tab=repositories"><img src="{b3}" /></a>
  <a href="{gh_base}?tab=stars"><img src="{b4}" /></a>
</p>

<p>{badges_tech}</p>

</div>

---

### 🚀 Featured Live Apps & Pillars

| Featured App / Pillar | Action |
| :--- | :---: |
| **🌐 Master Portal** — *31-Pillar Hub* | [Launch App](https://arnab78.vercel.app) |
| **💸 Expense Tracker** — *Finance & Budget* | [Open Repo]({gh_base}/expense-tracker) |
| **📋 Kanban Task Manager** — *Workflow* | [Open Repo]({gh_base}/kanban-task-manager) |
| **🌦️ Weather Pro** — *Live Telemetry & Forecast* | [Open Repo]({gh_base}/weather-pro) |
| **🖥️ Nexus Command Center** — *Developer Workspace* | [Open Repo]({gh_base}/nexus-dev-command-center) |
| **🛠️ ArnabX DevCLI** — *Python Automation CLI* | [Open Repo]({gh_base}/arnabx-devcli) |

---

### ⚡ Latest Auto-Synced Updates ([View Full DevLog](./DAILY.md))

| Repository & Overview | Stars |
| :--- | :---: |
{latest_table}

---

### 📊 Contribution Graph & Telemetry

<div align="center">
  <img src="{pacman}" alt="Pacman Contribution Graph" />
</div>

<div align="center">
  <img src="{v1}" alt="Profile Views" />
</div>
"""
open("README.md", "w", encoding="utf-8").write(readme)

# Update DAILY.md DevLog
daily_entry = f"\n- **{now_utc}**: Synced `{repos_count}` repositories & `{stars_count}` total stars across ArnabX Ecosystem."
daily_txt = open("DAILY.md", encoding="utf-8").read() if os.path.exists("DAILY.md") else "# 📅 ArnabX Autonomous DevLog\n"
if now_utc[:10] not in daily_txt:
    daily_txt += daily_entry
    open("DAILY.md", "w", encoding="utf-8").write(daily_txt)

# Build Glassmorphism App Store Portfolio
os.makedirs("portfolio", exist_ok=True)
cards = []
for r in own_repos[:36]:
    nm = r["name"]
    desc = (r.get("description") or f"{nm} web application").replace('"', "'")
    cat = "productivity" if any(k in nm.lower() for k in ["note","task","expense","todo","cloud","pomodoro","markdown","kanban"]) else ("games" if any(k in nm.lower() for k in ["game","snake","quiz","tic","dice","rock","typing"]) else "tools")
    live = r.get("homepage") or f"{pages_base}/{nm}/"
    cards.append({"name": nm, "desc": desc, "cat": cat, "repo": r["html_url"], "live": live, "stars": r.get("stargazers_count", 0)})

html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arnab Das • Cyber-HUD App Store ({len(own_repos)} Live Engines)</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,sans-serif;background:#030712;color:#f8fafc;background-image:linear-gradient(rgba(30,41,59,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(30,41,59,.35) 1px,transparent 1px);background-size:32px 32px;padding:20px}}
.wrap{{max-width:1200px;margin:auto}}
.hero{{background:linear-gradient(135deg,#060d1f,#0f172a);border:1.5px solid #00f0ff;border-radius:20px;padding:24px;display:flex;gap:22px;align-items:center;flex-wrap:wrap;box-shadow:0 0 30px rgba(0,240,255,.15);margin-bottom:20px}}
.av{{width:92px;height:92px;border-radius:50%;border:3px solid #a855f7;box-shadow:0 0 18px rgba(168,85,247,.6);object-fit:cover}}
.hero h1{{margin:0;font-size:2rem;background:linear-gradient(90deg,#fff,#38bdf8,#a855f7);-webkit-background-clip:text;-webkit-text-fill-color:transparent}}
.sub{{color:#94a3b8;margin:6px 0 12px;font-size:.95rem}}
.pills{{display:flex;gap:8px;flex-wrap:wrap}}
.btn{{padding:8px 14px;border-radius:10px;text-decoration:none;font-weight:700;font-size:.85rem;transition:.2s}}
.b1{{background:#0284c7;color:#fff}}.b2{{background:#7c3aed;color:#fff}}.b3{{background:#059669;color:#fff}}.b4{{background:#1e293b;color:#38bdf8;border:1px solid #334155}}
.btn:hover{{transform:translateY(-2px);filter:brightness(1.15)}}
.controls{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}}
input{{flex:1;min-width:240px;padding:12px 16px;border-radius:12px;border:1px solid #00f0ff;background:rgba(15,23,42,.9);color:#fff;font-size:1rem;outline:none}}
.tabs{{display:flex;gap:8px;flex-wrap:wrap}}
.tab{{background:#0f172a;color:#cbd5e1;border:1px solid #334155;padding:9px 14px;border-radius:10px;cursor:pointer;font-weight:700;font-size:.85rem}}
.tab.active,.tab:hover{{background:#0284c7;color:#fff;border-color:#38bdf8}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:15px}}
.card{{background:rgba(15,23,42,.88);backdrop-filter:blur(10px);border:1px solid #1e293b;border-radius:16px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;transition:.22s}}
.card:hover{{border-color:#00f0ff;transform:translateY(-4px);box-shadow:0 8px 24px rgba(0,240,255,.15)}}
.card h3{{margin:0 0 8px;color:#38bdf8;font-size:1.08rem}}
.card p{{margin:0 0 14px;color:#94a3b8;font-size:.88rem;line-height:1.45}}
.links{{display:flex;gap:8px}}
.links a{{flex:1;text-align:center;padding:8px;border-radius:8px;text-decoration:none;font-weight:700;font-size:.82rem}}
.live{{background:linear-gradient(90deg,#0284c7,#2563eb);color:#fff}}
.src{{background:#1e293b;color:#cbd5e1;border:1px solid #334155}}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <img class="av" src="https://avatars.githubusercontent.com" alt="Arnab Das"/>
    <div>
      <h1>Arnab Das • Cyber-HUD App Store</h1>
      <div class="sub">31-Pillar ArnabX Ecosystem • {len(own_repos)} Live Engines • {sum(r.get("stargazers_count", 0) for r in own_repos)} Stars</div>
      <div class="pills">
        <a class="btn b1" href="./quantum-zk/">⚛️ Quantum & ZKP v8</a><a class="btn b2" href="./ai-core/">🧠 AI Core v7</a><a class="btn b3" href="./telemetry/">📊 Telemetry</a><a class="btn b1" href="./terminal/">💻 Web Terminal</a><a class="btn b3" href="./nexus-3d/">🌐 3D Nexus (100)</a><a class="btn b1" href="./lab/">⚡ 15-Engine Super-Lab</a>
        <a class="btn b2" href="https://arnabdas789.github.io/arnabx-ops-tower/">🛰️ Live Ops Tower</a>
        <a class="btn b3" href="https://arnab78.vercel.app/">🌐 Master Portal</a>
        <a class="btn b4" href="https://github.com/arnabdas789">🐙 GitHub Profile</a>
      </div>
    </div>
  </div>
  <div class="controls">
    <input id="q" placeholder="🔍 Search {len(own_repos)} live engines (quantum, crypto, ai, graph, physics, tree)..." oninput="flt()"/>
    <div class="tabs">
      <button class="tab active" onclick="setCat('',this)">All ({len(own_repos)})</button>
      <button class="tab" onclick="setCat('crypto security aes rsa sha crc elliptic',this)">🔐 Crypto</button>
      <button class="tab" onclick="setCat('quantum physics gravity lorenz bloch black',this)">⚛️ Quantum & Physics</button>
      <button class="tab" onclick="setCat('ai ml kmeans markov kalman neural',this)">🤖 AI & ML</button>
      <button class="tab" onclick="setCat('tree graph dijkstra sort parser vm cli',this)">⚙️ CS & Systems</button>
    </div>
  </div>
  <div class="grid" id="grid">
    {"".join(f'<div class="card"><div><h3>{r["name"]}</h3><p>{r.get("description") or "Interactive ArnabX Engine"}</p></div><div class="links"><a class="live" href="https://arnabdas789.github.io/{r["name"]}/" target="_blank">🚀 Launch Live</a><a class="src" href="{r["html_url"]}" target="_blank">💻 Code</a></div></div>' for r in own_repos)}
  </div>
</div>
<script>
let cat="";
function setCat(c,el){{cat=c;document.querySelectorAll(".tab").forEach(b=>b.classList.remove("active"));el.classList.add("active");flt();}}
function flt(){{
  const v=document.getElementById("q").value.toLowerCase();
  const keys=cat?cat.split(" "):[];
  document.querySelectorAll(".card").forEach(c=>{{
    const txt=c.textContent.toLowerCase();
    const mSearch=!v||txt.includes(v);
    const mCat=!keys.length||keys.some(k=>txt.includes(k));
    c.style.display=(mSearch&&mCat)?"":"none";
  }});
}}
</script>
</body>
</html>"""
open("portfolio/index.html", "w", encoding="utf-8").write(html)
print("✅ Copy 1 Complete: README v3, DAILY.md & Glassmorphism Portfolio generated!")


# [3D-HUD LOCK] Restore preserved v35.0 3D HUD SVGs after sync
for _hf, _data in _HUD_BAK.items():
    _os.makedirs("assets", exist_ok=True)
    open(_os.path.join("assets", _hf), "wb").write(_data)
print("🔒 v35.0 3D HUD Banners locked & preserved!")
