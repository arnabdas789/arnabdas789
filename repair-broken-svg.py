from pathlib import Path
import re
import shutil
import xml.etree.ElementTree as ET

files = [
    "assets/v12000-sovereign-hud.svg",
    "assets/v1s-ast-telemetry.svg",
    "assets/v20000-top12-vault.svg",
    "assets/v20000-velocity-matrix.svg",
]

backup = Path("recovery-backup/svg-before-repair")
backup.mkdir(parents=True, exist_ok=True)

for name in files:
    path = Path(name)
    if not path.is_file():
        print("MISSING:", name)
        continue

    original = path.read_text(encoding="utf-8")
    shutil.copy2(path, backup / path.name)

    # Escape bare ampersands, preserving valid XML entities.
    fixed = re.sub(
        r"&(?!amp;|lt;|gt;|quot;|apos;|#\d+;|#x[0-9a-fA-F]+;)",
        "&amp;",
        original
    )

    try:
        ET.fromstring(fixed)
        path.write_text(fixed, encoding="utf-8")
        print("REPAIRED:", name)
    except ET.ParseError as e:
        print("NOT REPAIRED:", name, "|", e)
        print("Original backup preserved.")

print("\n===== FINAL VALIDATION =====")
for name in files:
    try:
        ET.parse(name)
        print("VALID:", name)
    except Exception as e:
        print("INVALID:", name, e)
