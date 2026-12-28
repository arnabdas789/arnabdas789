import os, re, subprocess
from datetime import datetime, timezone

repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    commits = subprocess.check_output(["git", "rev-list", "--count", "HEAD"], cwd=repo).decode().strip()
except Exception:
    commits = "400+"

for name in ("ai-dev-suite-hud.svg", "velocity-hud.svg", "AUDIT.md"):
    p = os.path.join(repo, "assets", name) if name.endswith(".svg") else os.path.join(repo, name)
    if os.path.exists(p):
        txt = open(p, encoding="utf-8").read()
        txt = re.sub(r"\b\d{3,4}\+ Verified Commits", f"{commits}+ Verified Commits", txt)
        open(p, "w", encoding="utf-8").write(txt)
print("Synced commit pulse:", commits)
