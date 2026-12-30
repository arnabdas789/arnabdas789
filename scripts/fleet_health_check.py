import os, json, subprocess, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
REPO = "arnabdas789"
TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"

def check_local_daemons():
    print("=== 1. LOCAL TERMUX PROCESSES ===")
    try:
        out = subprocess.check_output(["pgrep", "-af", "python3"], text=True)
        for line in out.strip().splitlines():
            if "v1z_" in line or "worker_" in line:
                print(f"  [ACTIVE] {line}")
    except subprocess.CalledProcessError:
        print("  [IDLE] No heavy local Python workers running (Cloud workers handle 24/7).")

def check_artifacts():
    print("\n=== 2. GENERATED FLEET ARTIFACTS ===")
    files = [
        "assets/v1z-live-pulse.svg",
        "assets/v1z-100k-swarm.svg",
        "assets/v1z-omega-workers.svg",
        "LIVE_DIRECTORY.md",
        "OPEN_SOURCE_TARGETS.md",
        "SECURITY_AND_HEALTH_AUDIT.md",
        "TRENDING_RADAR.md",
        "data/portfolio_projects.json"
    ]
    for f in files:
        if os.path.exists(f):
            mtime = datetime.fromtimestamp(os.path.getmtime(f), tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
            size = os.path.getsize(f)
            print(f"  [OK] {f} ({size} bytes • {mtime})")
        else:
            print(f"  [PENDING] {f} (will generate on next cloud run)")

def check_cloud_workflows():
    print("\n=== 3. GITHUB ACTIONS CLOUD RUNS (ONLINE/OFFLINE ENGINE) ===")
    hdrs = {"User-Agent": "ArnabX-Health-Check", "Accept": "application/vnd.github+json"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    req = urllib.request.Request(f"{API}/repos/{OWNER}/{REPO}/actions/runs?per_page=8", headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            runs = json.loads(r.read().decode()).get("workflow_runs", [])
        for run in runs:
            name = run.get("name", "Workflow")
            status = run.get("conclusion") or run.get("status")
            created = run.get("created_at", "")
            print(f"  [{status.upper()}] {name} • {created}")
    except Exception as e:
        print(f"  [WARN] Could not fetch Actions runs: {e}")

if __name__ == "__main__":
    print(f"⚡ ARNABX MASTER FLEET DIAGNOSTIC ({datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')})\n")
    check_local_daemons()
    check_artifacts()
    check_cloud_workflows()
