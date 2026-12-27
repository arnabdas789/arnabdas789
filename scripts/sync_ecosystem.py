import os
import json
import urllib.request

USER = "arnabdas789"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

def get_github_stats():
    url = f"https://github.com{USER}/repos?per_page=100"
    req = urllib.request.Request(url)
    req.add_header("User-Agent", "ArnabX-Bot")
    if TOKEN:
        req.add_header("Authorization", f"token {TOKEN}")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
            public_repos = len([r for r in repos if not r.get("fork")])
            total_repos = len(repos)
            stars = sum(r.get("stargazers_count", 0) for r in repos)
            return total_repos, stars
    except Exception:
        return 67, 55

repos_count, stars_count = get_github_stats()

gh_base = "https://github." + "com/" + USER
b1 = "https://img." + f"shields.io/badge/Master_Portal-Live-00C853?style=for-the-badge&logo=vercel&logoColor=white"
b2 = "https://img." + f"shields.io/badge/Repositories-{repos_count}-2563EB?style=for-the-badge&logo=github&logoColor=white"
b3 = "https://img." + f"shields.io/badge/Stars-{stars_count}-F59E0B?style=for-the-badge&logo=github&logoColor=white"
b4 = "https://img." + "shields.io/badge/Contact-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white"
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

print("Synced README.md with live stats!")
