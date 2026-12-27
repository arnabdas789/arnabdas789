import os, urllib.request, json, datetime, re

user = "arnabdas789"
api_url = "https://" + "api.github." + f"com/users/{user}/repos?per_page=100&sort=updated"
req = urllib.request.Request(api_url, headers={"User-Agent": "ArnabX-Ecosystem-Bot", "Authorization": f"Bearer {os.environ.get('GITHUB_TOKEN', '')}"})
repos = [r for r in json.loads(urllib.request.urlopen(req).read().decode()) if not r["fork"] and r["name"] != user]

total_repos = len(repos)
total_stars = sum(r["stargazers_count"] for r in repos)
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

svg = f'''<svg width="520" height="110" xmlns="http://www.w3.org/2000/svg">
  <rect width="520" height="110" rx="12" fill="#0f172a" stroke="#38bdf8" stroke-width="1.5"/>
  <text x="24" y="36" fill="#38bdf8" font-family="system-ui,sans-serif" font-size="16" font-weight="bold">⚡ ARNABX LIVE ECOSYSTEM METRICS</text>
  <text x="24" y="68" fill="#f8fafc" font-family="system-ui,sans-serif" font-size="14">📦 Public Repos: {total_repos}   |   ⭐ Total Stars: {total_stars}</text>
  <text x="24" y="92" fill="#94a3b8" font-family="system-ui,sans-serif" font-size="11">Auto-synced via GitHub Actions CI/CD · {now}</text>
</svg>'''
open("assets/live-stats.svg", "w").write(svg)

top5 = repos[:6]
lines = ["<!-- AUTO-REPOS-START -->\n### 🔄 Live Auto-Updated Ecosystem\n\n![Live Metrics](assets/live-stats.svg)\n"]
for r in top5:
    lines.append(f"- **[{r['name']}]({r['html_url']})** — {r['description'] or 'Open-source project'} (⭐ {r['stargazers_count']})")
lines.append("\n<!-- AUTO-REPOS-END -->")
block = "\n".join(lines)

txt = open("README.md").read()
if "<!-- AUTO-REPOS-START -->" in txt:
    txt = txt.split("<!-- AUTO-REPOS-START -->")[0] + block + txt.split("<!-- AUTO-REPOS-END -->")[1]
else:
    txt = txt.replace("## 📊 GITHUB ANALYTICS", block + "\n\n## 📊 GITHUB ANALYTICS")
open("README.md", "w").write(txt)

pf = open("portfolio/index.html").read()
items = []
for r in repos[:24]:
    cat = "productivity" if any(k in r["name"].lower() for k in ["note","task","expense","todo","cloud","pomodoro","markdown"]) else ("games" if any(k in r["name"].lower() for k in ["game","snake","quiz","tic","dice","rock","typing"]) else "tools")
    desc = (r["description"] or f"{r['name']} web application").replace('"', "'")
    items.append(f'["{r["name"]}","{r["name"]}","{desc}","{cat}"]')
pf_new = re.sub(r"const projects=\[.*?\];", "const projects=[\n" + ",\n".join(items) + "\n];", pf, flags=re.S)
open("portfolio/index.html", "w").write(pf_new)
print(f"✅ Synced {total_repos} repos & {total_stars} stars across README, SVG & Portfolio!")
