#!/usr/bin/env python3
"""ARNABX TITAN COMMANDER: creates isolated worker proposals only."""
import json
import hashlib
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "titan-data" / "proposals"

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    roles = [
        ("health-auditor", "Read-only worker health and status auditing"),
        ("security-auditor", "Read-only security and permission auditing"),
        ("ci-diagnostician", "Diagnose CI failures and propose safe fixes"),
        ("documentation-worker", "Documentation quality and consistency"),
        ("test-planner", "Create test plans without changing production code"),
        ("resource-planner", "Plan scalable logical-worker scheduling"),
    ]

    created = []
    for role, purpose in roles:
        worker_id = "titan-" + hashlib.sha256(role.encode()).hexdigest()[:12]
        proposal = {
            "worker_id": worker_id,
            "role": role,
            "purpose": purpose,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "status": "proposal_only",
            "permissions": ["read_repository", "write_own_proposal"],
            "may_modify_existing_workers": False,
            "may_delete_files": False,
            "may_execute_generated_code": False,
            "requires_human_approval_for_activation": True
        }
        path = OUT / f"{worker_id}.json"
        if not path.exists():
            path.write_text(json.dumps(proposal, indent=2) + "\n")
        created.append(worker_id)

    print("ARNABX TITAN COMMANDER: PASS")
    print("Worker proposals:", len(created))
    print("Existing workers modified: NO")
    print("Generated code executed: NO")

if __name__ == "__main__":
    main()
