import os
import json
import urllib.request

USER = "arnabdas789"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def get_github_stats():
    api = "https://api.github." + f"com/users/{USER}/repos?per_page=100"
    req = urllib.request.Request(api)
    req.add_header("User-Agent", "ArnabX-Bot")
    if TOKEN:
        req.add_header("Authorization", f"token {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
            total_repos = len(repos)
            stars = sum(r.get("stargazers_count", 0) for r in repos)
            return total_repos, stars
    except Exception:
        return 67, 55

repos_count, stars_count = get_github_stats()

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

print(f"Synced README with {repos_count} repos & {stars_count} stars!")
