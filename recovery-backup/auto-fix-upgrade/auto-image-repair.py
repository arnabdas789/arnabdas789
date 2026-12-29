from pathlib import Path
import re
import csv
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
from datetime import datetime
from urllib.parse import urlparse

ROOT = Path(".")
ASSETS = ROOT / "assets"
BACKUP = ROOT / "recovery-backup/auto-image-repair"
REPORT = ROOT / "auto-image-reports"
BACKUP.mkdir(parents=True, exist_ok=True)
REPORT.mkdir(parents=True, exist_ok=True)

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
results = []

def record(kind, path, status, detail=""):
    results.append({
        "type": kind,
        "path": str(path),
        "status": status,
        "detail": detail
    })
    print(f"[{status}] {path} {detail}")

# 1. Repair invalid SVG XML entities safely
for file in ASSETS.rglob("*.svg"):
    try:
        original = file.read_text(encoding="utf-8")
        ET.fromstring(original)
        record("SVG", file, "VALID")
    except ET.ParseError:
        fixed = re.sub(
            r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)",
            "&amp;", original
        )
        try:
            ET.fromstring(fixed)
            backup = BACKUP / file.relative_to(ROOT)
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file, backup)
            file.write_text(fixed, encoding="utf-8")
            record("SVG", file, "REPAIRED")
        except Exception as e:
            record("SVG", file, "NEEDS_MANUAL_REPAIR", str(e))
    except Exception as e:
        record("SVG", file, "READ_ERROR", str(e))

# 2. Find local image references
targets = [
    ROOT / "README.md",
    ROOT / "portfolio/index.html",
    ROOT / "index.html"
]
patterns = [
    r'<img\b[^>]*?\bsrc=["\']([^"\']+)',
    r'!\[[^\]]*\]\(([^)]+)\)',
    r'<image\b[^>]*?\b(?:href|xlink:href)=["\']([^"\']+)',
    r'url\(["\']?([^)"\']+)'
]

urls = set()
for file in targets:
    if not file.exists():
        continue
    content = file.read_text(errors="replace")
    for pattern in patterns:
        for ref in re.findall(pattern, content, re.I):
            ref = ref.strip()
            if ref.startswith(("http://", "https://")):
                urls.add(ref)
            elif not ref.startswith(("data:", "#", "mailto:")):
                local = (file.parent / ref.split("#")[0].split("?")[0]).resolve()
                if not local.is_file():
                    record("LOCAL_IMAGE", ref, "MISSING", f"referenced by {file}")

# 3. Check external URLs (never rewrite URLs automatically)
for url in sorted(urls):
    try:
        p = subprocess.run(
            ["curl", "-L", "-s", "-o", "/dev/null",
             "-w", "%{http_code}", "--max-time", "12", url],
            capture_output=True, text=True, timeout=15
        )
        code = p.stdout.strip() or "UNKNOWN"
        status = "URL_OK" if code.startswith("2") else "URL_CHECK"
        record("URL", url, status, f"HTTP {code}")
    except Exception as e:
        record("URL", url, "CHECK_FAILED", str(e))

# 4. Save reports
json_file = REPORT / f"report-{stamp}.json"
csv_file = REPORT / f"report-{stamp}.csv"

json_file.write_text(json.dumps(results, indent=2), encoding="utf-8")
with csv_file.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["type", "path", "status", "detail"])
    writer.writeheader()
    writer.writerows(results)

print("\n===== ARNABX AUTO IMAGE REPAIR COMPLETE =====")
print("Total checks:", len(results))
print("Repaired:", sum(x["status"] == "REPAIRED" for x in results))
print("Missing:", sum(x["status"] == "MISSING" for x in results))
print("URL checks:", sum(x["type"] == "URL" for x in results))
print("JSON:", json_file)
print("CSV:", csv_file)
