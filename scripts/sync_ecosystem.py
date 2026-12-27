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
  <img src="https://raw.githubusercontent.com/arnabdas789/arnabdas789/main/assets/hero-banner.svg" alt="Arnab Das Cyber HUD Banner" width="100%" />
  <br/><br/>
  <img src="https://raw.githubusercontent.com/arnabdas789/arnabdas789/main/assets/about-hud.svg" alt="About Me HUD" width="100%" />
  <br/><br/>
  <img src="https://raw.githubusercontent.com/arnabdas789/arnabdas789/main/assets/achievements-hud.svg" alt="My System Achievements HUD" width="100%" />
</div>

### 🧠 Engineering Pillars & Architecture Matrix

| Domain | Core Engines Built | Stack |
| :--- | :--- | :--- |
| **🔐 Cryptography & Security** | 256-Bit AES-GCM Vault, 2048-Bit RSA Keygen, SHA-256 Merkle Tree, CRC-32 | `Web Crypto` `Python` `Number Theory` |
| **⚛️ Quantum & Scientific Sim** | Qubit Bloch Simulator, N-Body Orbital Gravity, Lorenz Chaos, Mandelbrot | `HTML5 Canvas` `Physics` `Linear Algebra` |
| **🤖 AI, ML & Signal Processing** | K-Means Clustering, DFT Spectrum Analyzer, Markov Chain, Kalman Filter | `DSP` `Stochastic Models` `Algorithms` |
| **🌐 Distributed Systems & VMs** | Raft Consensus, Consistent Hash Ring, O(1) LRU Cache, Brainfuck JIT VM | `Systems` `Data Structures` `CLI` |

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

| App / Pillar | Category | Live / Repo |
| :--- | :--- | :--- |
| **🌐 Master Portal** | Central 31-Pillar Hub | [Launch App](https://arnab78.vercel.app) |
| **💸 Expense Tracker** | Personal Finance & Budget | [Open Repo]({gh_base}/expense-tracker) |
| **📋 Kanban Task Manager** | Productivity & Workflow | [Open Repo]({gh_base}/kanban-task-manager) |
| **🌦️ Weather Pro** | Live Telemetry & Forecast | [Open Repo]({gh_base}/weather-pro) |
| **🖥️ Nexus Command Center** | Developer Workspace | [Open Repo]({gh_base}/nexus-dev-command-center) |
| **🛠️ ArnabX DevCLI** | Python Automation CLI | [Open Repo]({gh_base}/arnabx-devcli) |

---

### ⚡ Latest Auto-Synced Updates ([View Full DevLog](./DAILY.md))

| Repository | Overview | Stars |
| :--- | :--- | :--- |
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
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ArnabX App Store & Portfolio</title>
<style>
  body{{margin:0;font-family:system-ui,-apple-system,sans-serif;background:#090d16;color:#f1f5f9;padding:20px}}
  .wrap{{max-width:1050px;margin:auto}}
  header{{text-align:center;padding:24px 0}}
  h1{{margin:0;background:linear-gradient(90deg,#38bdf8,#818cf8);-webkit-background-clip:text;-webkit-text-fill-color:transparent;font-size:2rem}}
  .controls{{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;margin:20px 0}}
  input{{padding:10px 16px;border-radius:10px;border:1px solid #1e293b;background:#0f172a;color:#fff;width:260px}}
  button{{padding:9px 16px;border-radius:10px;border:1px solid #1e293b;background:#0f172a;color:#94a3b8;cursor:pointer;font-weight:600}}
  button.active,button:hover{{background:#38bdf8;color:#090d16;border-color:#38bdf8}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px}}
  .card{{background:rgba(15,23,42,.85);border:1px solid #1e293b;border-radius:14px;padding:18px;display:flex;flex-direction:column;justify-content:space-between}}
  .card:hover{{border-color:#38bdf8;transform:translateY(-2px);transition:.2s}}
  .badge{{font-size:11px;padding:3px 8px;border-radius:6px;background:#1e293b;color:#38bdf8;text-transform:uppercase}}
  .links{{display:flex;gap:10px;margin-top:14px}}
  .links a{{flex:1;text-align:center;padding:8px;border-radius:8px;text-decoration:none;font-size:13px;font-weight:600}}
  .btn-live{{background:#38bdf8;color:#090d16}}
  .btn-code{{background:#1e293b;color:#f8fafc}}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>⚡ ArnabX Ecosystem Hub</h1>
    <p style="color:#94a3b8">{repos_count} Repositories • {stars_count} Stars • Synced {now_utc}</p>
  </header>
  <div class="controls">
    <input id="q" placeholder="Search apps & tools..." oninput="render()" />
    <button class="active" onclick="setCat('all',this)">All</button>
    <button onclick="setCat('productivity',this)">Productivity</button>
    <button onclick="setCat('tools',this)">DevTools</button>
    <button onclick="setCat('games',this)">Games</button>
  </div>
  <div class="grid" id="grid"></div>
</div>
<script>
const DATA = {json.dumps(cards)};
let cat = 'all';
function setCat(c, el){{ cat=c; document.querySelectorAll('button').forEach(b=>b.classList.remove('active')); el.classList.add('active'); render(); }}
function render(){{
  const q = document.getElementById('q').value.toLowerCase();
  const list = DATA.filter(x => (cat==='all'||x.cat===cat) && (x.name.toLowerCase().includes(q)||x.desc.toLowerCase().includes(q)));
  document.getElementById('grid').innerHTML = list.map(x => `
    <div class="card">
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span class="badge">${{x.cat}}</span><span>⭐ ${{x.stars}}</span>
        </div>
        <h3 style="margin:10px 0 6px;font-size:1.1rem">${{x.name}}</h3>
        <p style="margin:0;color:#94a3b8;font-size:0.88rem;line-height:1.4">${{x.desc}}</p>
      </div>
      <div class="links">
        <a class="btn-live" href="${{x.live}}" target="_blank">Live Demo</a>
        <a class="btn-code" href="${{x.repo}}" target="_blank">Source</a>
      </div>
    </div>`).join('');
}}
render();
</script>
</body>
</html>"""
open("portfolio/index.html", "w", encoding="utf-8").write(html)
print("✅ Copy 1 Complete: README v3, DAILY.md & Glassmorphism Portfolio generated!")
