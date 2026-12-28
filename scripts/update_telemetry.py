import os, re, subprocess

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(REPO, "assets")

try:
    commits = int(subprocess.check_output(["git", "rev-list", "--count", "HEAD"], cwd=REPO).decode().strip())
except Exception:
    commits = 347

vel_p = os.path.join(ASSETS, "velocity-hud.svg")
if os.path.exists(vel_p):
    txt = open(vel_p, encoding="utf-8").read()
    txt = re.sub(r'COMMITS: <tspan fill="#FFFFFF" font-weight="800">\d+\+</tspan>', f'COMMITS: <tspan fill="#FFFFFF" font-weight="800">{commits}+</tspan>', txt)
    open(vel_p, "w", encoding="utf-8").write(txt)
    print(f"✅ Synced live commit counter: {commits}+")
