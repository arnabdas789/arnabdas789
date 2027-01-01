import json
import subprocess

GITHUB_USER = "arnabdas789"

def run_cmd(cmd):
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

code, out, err = run_cmd(f"gh repo list {GITHUB_USER} --limit 150 --json name")
if code != 0:
    print("GitHub CLI not logged in:", err)
    exit(1)

repos = [r["name"] for r in json.loads(out)]
repaired = 0

for repo in repos:
    full_repo = f"{GITHUB_USER}/{repo}"
    c, runs_out, _ = run_cmd(f"gh run list -R {full_repo} --status failure --limit 5 --json databaseId,workflowName")
    if c == 0 and runs_out:
        for run in json.loads(runs_out):
            run_id = run["databaseId"]
            wf_name = run["workflowName"]
            print(f"[REPAIRING] {full_repo} -> {wf_name} (Run ID: {run_id})")
            rc, _, rerr = run_cmd(f"gh run rerun {run_id} -R {full_repo} --failed")
            if rc == 0:
                repaired += 1
                print("  -> Re-triggered.")
            else:
                print(f"  -> Error: {rerr}")

print(f"\n[SUMMARY] Total failed builds re-triggered: {repaired}")
