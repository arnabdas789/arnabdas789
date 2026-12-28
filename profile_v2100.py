from pathlib import Path

p = Path("README.md")
lines = p.read_text(encoding="utf-8").splitlines()

keep = []
gallery = []

for line in lines:
    if line.startswith("![") and "assets/" in line:
        if "hero-banner.svg" in line or "portal-dock.svg" in line:
            keep.append(line)
        else:
            gallery.append(line)
    else:
        keep.append(line)

if not any(line.startswith("# ARNAB DAS") for line in keep):
    keep.insert(0, "# ARNAB DAS")

keep = [
    line.replace(
        "### Open-Source Architect • 31-Pillar ArnabX Ecosystem",
        "## Open-Source Architect | 31-Pillar ArnabX Ecosystem"
    )
    for line in keep
]

if gallery and "Explore the ArnabX HUD Gallery" not in "\n".join(keep):
    keep.extend([
        "",
        "---",
        "",
        "<details>",
        "<summary><strong>Explore the ArnabX HUD Gallery</strong> — Open all visual modules</summary>",
        "",
        *gallery,
        "",
        "</details>"
    ])

p.write_text("\n".join(keep).rstrip() + "\n", encoding="utf-8")
print("V2100 APPLIED —", len(gallery), "HUD images organised")
