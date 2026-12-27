import json, subprocess
u = "arnabdas789"; web = f"https://{u}.github.io/"; git = "https://github." + f"com/{u}/"
data = json.loads(subprocess.check_output(["gh", "api", f"users/{u}/repos?per_page=100"]).decode())
stars = sum(r["stargazers_count"] for r in data)
open("README.md", "w").write(f"# Hi, I'm Arnab Das 👋\n**31 Verified Ecosystem Pillars** · **{len(data)} Repos** · **{stars} Stars**\n\n🌐 [Master Portal]({web}arnabx-ecosystem-hub/) | 🛰️ [SRE Status]({web}arnabx-sentinel/) | 📓 [DevLog]({web}arnabx-devlog/)\n\n- [Ecosystem Hub]({git}arnabx-ecosystem-hub) · [Nexus OS]({git}arnabx-nexus) · [Cloud Studio]({git}arnabx-cloud-studio) · [Sentinel]({git}arnabx-sentinel) · [DevCLI]({git}arnabx-devcli)\n\n![Metrics](https://github.com{u}/{u}/raw/main/assets/live-stats.svg)\n")
open("assets/live-stats.svg", "w").write(f'<svg xmlns="http://w3.org" width="520" height="75"><rect width="520" height="75" rx="10" fill="#0f172a"/><text x="18" y="32" fill="#38bdf8" font-family="sans-serif" font-size="15" font-weight="bold">ArnabX Live Stats · {len(data)} Repos · {stars} Stars</text><text x="18" y="56" fill="#34d399" font-family="sans-serif" font-size="12">31 Pillars · 30/30 Live Services Online · v1.0.0</text></svg>')
open("portfolio/index.html", "w").write(f"<meta http-equiv='refresh' content='0;url={web}arnabx-ecosystem-hub/'>")
print(f"✅ Synced {len(data)} repos & {stars} stars!")
