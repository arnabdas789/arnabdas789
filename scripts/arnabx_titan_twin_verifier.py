#!/usr/bin/env python3
"""Cross-check Titan Commander and Repair Master outputs."""
import json
import sys
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
PROPOSALS = ROOT / "titan-data" / "proposals"
REPORT = ROOT / "titan-data" / "reports" / "latest-audit.json"
OUT = ROOT / "titan-data" / "reports" / "twin-verification.json"

def main():
    errors = []
    files = sorted(PROPOSALS.glob("*.json")) if PROPOSALS.exists() else []
    workers = []

    for path in files:
        try:
            item = json.loads(path.read_text())
            workers.append(item)
            if item.get("status") != "proposal_only":
                errors.append(f"{path.name}: invalid status")
            if item.get("may_modify_existing_workers") is not False:
                errors.append(f"{path.name}: unsafe modification permission")
            if item.get("may_delete_files") is not False:
                errors.append(f"{path.name}: unsafe deletion permission")
            if item.get("may_execute_generated_code") is not False:
                errors.append(f"{path.name}: unsafe execution permission")
            if item.get("requires_human_approval_for_activation") is not True:
                errors.append(f"{path.name}: approval gate missing")
        except Exception as exc:
            errors.append(f"{path.name}: invalid JSON: {exc}")

    ids = [w.get("worker_id") for w in workers]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate worker IDs detected")

    try:
        audit = json.loads(REPORT.read_text())
        if audit.get("mode") != "read_only":
            errors.append("Repair Master is not in read-only mode")
        if audit.get("automatic_repairs") != 0:
            errors.append("Unexpected automatic repair count")
        if audit.get("existing_files_modified") is not False:
            errors.append("Audit reports existing file modification")
        if audit.get("files_checked", 0) < 1:
            errors.append("No Python files inspected")
    except Exception as exc:
        errors.append(f"Repair Master report missing/invalid: {exc}")

    result = {
        "verifier": "ARNABX TITAN TWIN VERIFIER",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "commander_proposals_checked": len(workers),
        "repair_master_report_checked": REPORT.exists(),
        "unique_worker_ids": len(set(ids)),
        "passed": not errors,
        "errors": errors,
        "activation_performed": False,
        "existing_workers_modified": False
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")

    print("TITAN TWIN VERIFIER:", "PASS" if not errors else "FAIL")
    print("Proposals checked:", len(workers))
    print("Errors:", len(errors))
    print("Activation performed: NO")
    if errors:
        for error in errors:
            print("ERROR:", error)
        sys.exit(1)

if __name__ == "__main__":
    main()
