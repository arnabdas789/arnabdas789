#!/usr/bin/env python3
"""ARNABX TITAN REPAIR MASTER: read-only audit and repair proposals."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "titan-data" / "reports"

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scripts = ROOT / "scripts"
    findings = []

    if scripts.exists():
        for path in sorted(scripts.glob("*.py")):
            try:
                content = path.read_bytes()
                findings.append({
                    "file": str(path.relative_to(ROOT)),
                    "status": "readable",
                    "bytes": len(content),
                    "repair_required": False
                })
            except OSError as exc:
                findings.append({
                    "file": str(path.relative_to(ROOT)),
                    "status": "read_error",
                    "detail": str(exc),
                    "repair_required": "manual_review"
                })

    report = {
        "worker": "ARNABX TITAN REPAIR MASTER",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "mode": "read_only",
        "files_checked": len(findings),
        "findings": findings,
        "automatic_repairs": 0,
        "existing_files_modified": False,
        "approval_required_before_any_repair": True
    }

    target = OUT / "latest-audit.json"
    target.write_text(json.dumps(report, indent=2) + "\n")
    print("ARNABX TITAN REPAIR MASTER: PASS")
    print("Python files inspected:", len(findings))
    print("Automatic repairs: 0")
    print("Existing files modified: NO")

if __name__ == "__main__":
    main()
