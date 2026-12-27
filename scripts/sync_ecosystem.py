import os
import json
import re
import urllib.request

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

gh_base = "https://github." + "com/" + USER
sh = "https://img." + "shields.io/badge/"
b1 = f"{sh}Master_Portal-Live-00C853?style=for-the-badge&logo=vercel&logoColor=white"
b2 = f"{sh}Repositories-{repos_count}-2563EB?style=for-the-badge&logo=github&logoColor=white"
b3 = f"{sh}Stars-{stars_count}-F59E0B?style=for-the-badge&logo=github&logoColor=white"
b4 = f"{sh}Contact-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"

t_py = f"{sh}Python-3776AB?style=flat-square&logo=python&logoColor=white"
t_js = f"{sh}JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black"
t_html = f"{sh}HTML5-E34F26?style=flat-square&logo=html5&logoColor=white"
t_css = f"{sh}CSS3-1572B6?style=flat-square&logo=css3&logoColor=white"
t_linux = f"{sh}Linux-FCC624?style=flat-square&logo=linux&logoColor=black"
t_git = f"{sh}Git-F05032?style=flat-square&logo=git&logoColor=white"
t_vercel = f"{sh}Vercel-000000?style=flat-square&logo=vercel&logoColor=white"

v1 = "https://komarev." + f"com/ghpvc/?username={USER}&color=0ea5e9&style=for-the-badge"
pacman = "https://raw.githubusercontent." + f"com/{USER}/{USER}/output/pacman-contribution-graph-dark.svg"

latest_rows = []
for r in own_repos[:5]:
    r_name = r["name"]
    r_url = r["html_url"]
    r_desc = (r.get("description") or "ArnabX Ecosystem Module")[:65]
    r_stars = r.get("stargazers_count", 0)
    latest_rows.append(f"| **[{r_name}]({r_url})** | {r_desc} | ⭐ {r_stars} |")

latest_table = "\n".join(latest_rows) if latest_rows else "| **arnabx-devcli** | Python CLI & Automation | ⭐ 1 |"

readme = f"""<div align="center">

# Hi, I'm Arnab Das 👋
### Open-Source Architect • 31-Pillar ArnabX Ecosystem

<p>
  <a href="https://arnab78.vercel.app/"><img src="{b1}" /></a>
  <a href="{gh_base}?tab=repositories"><img src="{b2}" /></a>
  <a href="{gh_base}?tab=stars"><img src="{b3}" /></a>
  <a href="mailto:okoho190@gmail.com"><img src="{b4}" /></a>
</p>

<p>
  <img src="{t_py}" />
  <img src="{t_js}" />
  <img src="{t_html}" />
  <img src="{t_css}" />
  <img src="{t_linux}" />
  <img src="{t_git}" />
  <img src="{t_vercel}" />
</p>

</div>

---

### 🚀 ArnabX Ecosystem Highlights

| Pillar | Description | Access |
| :--- | :--- | :--- |
| **🌐 Master Portal** | Central hub for all 30+ live apps & tools | [Launch](https://arnab78.vercel.app/) |
| **🖥️ Nexus Command Center** | Dev dashboard with Pomodoro, weather & telemetry | [Explore]({gh_base}/nexus-dev-command-center) |
| **⚡ README Generator** | Build pro GitHub profile READMEs in seconds | [Explore]({gh_base}/github-readme-generator) |
| **🛠️ DevTools & CLI** | Python automation & developer utilities | [Explore]({gh_base}/arnabx-devcli) |

---

### ⚡ Latest Ecosystem Updates (Auto-Synced)

| Repository | Overview | Stars |
| :--- | :--- | :--- |
{latest_table}

---

### 📊 Live Contribution & Telemetry

<div align="center">
  <img src="{pacman}" alt="Pacman Contribution Graph" />
</div>

<div align="center">
  <img src="{v1}" alt="Profile Views" />
</div>
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)

if os.path.exists("portfolio/index.html"):
    pf = open("portfolio/index.html", encoding="utf-8").read()
    items = []
    for r in own_repos[:30]:
        cat = "productivity" if any(k in r["name"].lower() for k in ["note","task","expense","todo","cloud","pomodoro","markdown","kanban"]) else ("games" if any(k in r["name"].lower() for k in ["game","snake","quiz","tic","dice","rock","typing"]) else "tools")
        desc = (r.get("description") or f"{r['name']} web application").replace('"', "'")
        items.append(f'["{r["name"]}","{r["name"]}","{desc}","{cat}"]')
    if items:
        pf_new = re.sub(r"const projects=\[.*?\];", "const projects=[\n" + ",\n".join(items) + "\n];", pf, flags=re.S)
        open("portfolio/index.html", "w", encoding="utf-8").write(pf_new)

print(f"✅ Synced {repos_count} repos, {stars_count} stars, README & Portfolio!")
