from pathlib import Path
from datetime import datetime
import re, json, csv, shutil, subprocess
import xml.etree.ElementTree as ET

ROOT = Path(".")
BACKUP = ROOT / "recovery-backup/arnabx-auto-fix"
REPORT = ROOT / "auto-image-reports"
BACKUP.mkdir(parents=True, exist_ok=True)
REPORT.mkdir(parents=True, exist_ok=True)

stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
results = []

def log(kind, path, status, detail=""):
    results.append({
        "type": kind, "path": str(path),
        "status": status, "detail": detail
    })
    print(f"[{status}] {path} {detail}")

def backup_file(path):
    dest = BACKUP / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        shutil.copy2(path, dest)

# 1. SVG validation and safe entity repair
for file in (ROOT / "assets").rglob("*.svg"):
    try:
        original = file.read_text(encoding="utf-8")
        ET.fromstring(original)
        log("SVG", file, "VALID")
    except ET.ParseError as error:
        try:
            fixed = re.sub(
                r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)",
                "&amp;", original
            )
            ET.fromstring(fixed)
            backup_file(file)
            file.write_text(fixed, encoding="utf-8")
            log("SVG", file, "REPAIRED", str(error))
        except Exception as e:
            log("SVG", file, "MANUAL_REVIEW", str(e))
    except Exception as e:
        log("SVG", file, "READ_ERROR", str(e))

# 2. GitHub avatar fallback in active HTML files
old = '<img src="https://github.com/${u}.png?size=32" width="18" height="18" style="border-radius:50%;border:1px solid #38bdf8"/>'
new = '<img src="https://github.com/${u}.png?size=32" width="18" height="18" style="border-radius:50%;border:1px solid #38bdf8" onerror="this.onerror=null;this.src=\'https://github.com/identicons/${u}.png\'"/>'

for file in [ROOT / "index.html", ROOT / "portfolio/index.html"]:
    if not file.exists():
        log("AVATAR", file, "SKIPPED", "File not found")
        continue

    content = file.read_text(encoding="utf-8")
    if new in content:
        log("AVATAR", file, "ALREADY_FIXED")
    elif old in content:
        backup_file(file)
        file.write_text(content.replace(old, new, 1), encoding="utf-8")
        log("AVATAR", file, "REPAIRED")
    else:
        log("AVATAR", file, "NOT_MATCHED", "No known avatar pattern")

# 3. Check local image references (read-only)
targets = [
    ROOT / "README.md",
    ROOT / "index.html",
    ROOT / "portfolio/index.html"
]
patterns = [
    r'<img\b[^>]*?\bsrc=["\']([^"\']+)',
    r'!\[[^\]]*\]\(([^)]+)\)',
    r'<image\b[^>]*?\b(?:href|xlink:href)=["\']([^"\']+)',
    r'url\(["\']?([^)"\']+)'
]

for file in targets:
    if not file.exists():
        continue
    content = file.read_text(errors="replace")
    for pattern in patterns:
        for ref in re.findall(pattern, content, re.I):
            ref = ref.strip()
            if ref.startswith(("http://", "https://", "data:", "#", "mailto:")):
                continue
            local = (file.parent / ref.split("#")[0].split("?")[0]).resolve()
            if not local.is_file():
                log("LOCAL_IMAGE", ref, "MISSING", f"Referenced by {file}")

# 4. Save reports
json_file = REPORT / f"auto-fix-{stamp}.json"
csv_file = REPORT / f"auto-fix-{stamp}.csv"

json_file.write_text(json.dumps(results, indent=2), encoding="utf-8")
with csv_file.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["type", "path", "status", "detail"])
    writer.writeheader()
    writer.writerows(results)

print("\n===== ARNABX AUTO FIX COMPLETE =====")
print("Total:", len(results))
print("Repaired:", sum(x["status"] == "REPAIRED" for x in results))
print("Missing:", sum(x["status"] == "MISSING" for x in results))
print("Manual review:", sum(x["status"] == "MANUAL_REVIEW" for x in results))
print("JSON:", json_file)
print("CSV:", csv_file)
