import urllib.request, json, datetime

user = "arnabdas789"
url = f"https://api.github.com/users/{user}/repos?sort=updated&per_page=5"
req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Bot"})
repos = json.loads(urllib.request.urlopen(req).read().decode())

lines = ["<!-- AUTO-REPOS-START -->\n### 🔄 Live Auto-Updated Repositories\n"]
for r in repos:
    if not r["fork"]:
        lines.append(f"- **[{r['name']}]({r['html_url']})** — {r['description'] or 'Open-source project'} (⭐ {r['stargazers_count']})")
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
lines.append(f"\n*Last auto-synced by ArnabX Bot: {now}*\n<!-- AUTO-REPOS-END -->")
block = "\n".join(lines)

txt = open("README.md").read()
if "<!-- AUTO-REPOS-START -->" in txt:
    pre = txt.split("<!-- AUTO-REPOS-START -->")[0]
    post = txt.split("<!-- AUTO-REPOS-END -->")[1]
    txt = pre + block + post
else:
    txt = txt.replace("## 📊 GITHUB ANALYTICS", block + "\n\n## 📊 GITHUB ANALYTICS")

open("README.md", "w").write(txt)
print("✅ README dynamically updated!")
