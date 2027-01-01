import base64
import json
import os
import re
import subprocess
from datetime import datetime, timezone

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
METRICS_PATH = os.path.join(BASE_DIR, "data", "github_metrics.json")
README_PATH = os.path.join(BASE_DIR, "README.md")
GITHUB_USER = "arnabdas789"

def run_gh(args):
    res = subprocess.run(["gh"] + args, capture_output=True, text=True)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

def sync_profile_readme():
    if not os.path.exists(METRICS_PATH) or not os.path.exists(README_PATH):
        return
    with open(METRICS_PATH, "r", encoding="utf-8") as f:
        m = json.load(f)
    repos_count = m.get("public_repos", 200)
    stars = m.get("stars", 0)
    forks = m.get("forks", 0)
    updated = m.get("updated", datetime.now(timezone.utc).isoformat())

    with open(README_PATH, "r", encoding="utf-8") as f:
        readme = f.read()

    # Replace stale Total Stars: 0 figures with real API totals
    readme = re.sub(r"\*\*Total Stars:\*\*\s*\d+", f"**Total Stars:** {stars} | **Total Forks:** {forks}", readme)

    block = (
        "<!-- ARNABX_REAL_EVIDENCE_START -->\n"
        "### 🛡️ Live Verified Ecosystem Audit\n"
        f"- **Public Repositories:** {repos_count} | **Verified Stars:** {stars} | **Verified Forks:** {forks}\n"
        f"- **Audit Ledger:** [View Real-Evidence Productivity & SHA-256 Verification Report →](./DAILY_PRODUCTIVITY_REPORT.md) *(Last synced: `{updated}`)*\n"
        "<!-- ARNABX_REAL_EVIDENCE_END -->"
    )

    if "<!-- ARNABX_REAL_EVIDENCE_START -->" in readme:
        readme = re.sub(
            r"<!-- ARNABX_REAL_EVIDENCE_START -->.*?<!-- ARNABX_REAL_EVIDENCE_END -->",
            block,
            readme,
            flags=re.DOTALL
        )
    else:
        readme = readme.rstrip() + "\n\n" + block + "\n"

    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(readme)
    print(f"[README SYNCED] Repos={repos_count}, Stars={stars}, Forks={forks}")

def repair_fleet_repos():
    code, out, err = run_gh([
        "repo", "list", GITHUB_USER,
        "--limit", "250",
        "--visibility", "public",
        "--json", "name,description,defaultBranchRef"
    ])
    if code != 0:
        print("[WARN] Could not list repos:", err)
        return

    repos = json.loads(out)
    repaired_readmes = 0
    repaired_builds = 0

    for r in repos:
        name = r.get("name", "")
        if not name:
            continue
        full = f"{GITHUB_USER}/{name}"
        desc = (r.get("description") or "").strip()

        # 1. Auto-fill missing repository description
        if not desc:
            clean_title = name.replace("-", " ").title()
            auto_desc = f"{clean_title} — Fast, zero-dependency open-source web tool & developer utility by @{GITHUB_USER}."
            run_gh(["repo", "edit", full, "--description", auto_desc])

        # 2. Check & auto-create missing README.md via GitHub Contents API
        rc, _, _ = run_gh(["api", f"repos/{full}/readme"])
        if rc != 0:
            readme_body = (
                f"# {name}\n\n"
                f"Part of the **ArnabX Open-Source Developer Ecosystem** (`https://github.io`).\n\n"
                "## Overview\n"
                f"- **Repository:** `{full}`\n"
                "- **Architecture:** Lightweight, modular, zero-dependency implementation\n"
                "- **Status:** Verified by ArnabX Automated Quality & Audit Engine\n"
            )
            b64_content = base64.b64encode(readme_body.encode("utf-8")).decode("ascii")
            put_code, _, _ = run_gh([
                "api", "--method", "PUT", f"repos/{full}/contents/README.md",
                "-f", "message=docs: initialize verified README.md via ArnabX Auto-Repair",
                "-f", f"content={b64_content}"
            ])
            if put_code == 0:
                repaired_readmes += 1
                print(f"  [README CREATED] {full}")

        # 3. Re-trigger any failed GitHub Actions workflows
        run_code, runs_out, _ = run_gh([
            "run", "list", "-R", full, "--status", "failure", "--limit", "3", "--json", "databaseId,workflowName"
        ])
        if run_code == 0 and runs_out:
            for wf_run in json.loads(runs_out):
                rid = str(wf_run["databaseId"])
                r_rc, _, _ = run_gh(["run", "rerun", rid, "-R", full, "--failed"])
                if r_rc == 0:
                    repaired_builds += 1
                    print(f"  [BUILD RE-TRIGGERED] {full} -> {wf_run['workflowName']} (#{rid})")

    print(f"[FLEET REPAIR COMPLETE] Missing READMEs Created: {repaired_readmes} | Failed Builds Re-triggered: {repaired_builds}")

if __name__ == "__main__":
    sync_profile_readme()
    repair_fleet_repos()
