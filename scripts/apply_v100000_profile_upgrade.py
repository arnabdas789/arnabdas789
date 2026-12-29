from pathlib import Path
from datetime import datetime
import shutil
import xml.etree.ElementTree as ET

ROOT = Path.cwd()
STAMP = datetime.now().strftime("%Y%m%d-%H%M%S")
BACKUP = ROOT / "backups" / f"profile-v100000-{STAMP}"
BACKUP.mkdir(parents=True, exist_ok=True)

CSS = r"""
/* ARNABX-V100000-START */
.v100k-hero{
  position:relative;isolation:isolate;overflow:hidden;
  display:grid;grid-template-columns:minmax(0,1.12fr) minmax(260px,.88fr);
  gap:24px;align-items:center;margin:0 0 24px;padding:clamp(22px,4vw,46px);
  min-height:340px;border:1px solid #38bdf866;border-radius:26px;
  background:radial-gradient(ellipse at 78% 48%,#12345a 0%,#0a1730 35%,#050b18 76%);
  box-shadow:0 24px 70px #0008,inset 0 0 40px #38bdf80b;
}
.v100k-hero:before{
  content:"";position:absolute;inset:0;z-index:-1;opacity:.23;
  background-image:linear-gradient(#38bdf822 1px,transparent 1px),
  linear-gradient(90deg,#38bdf822 1px,transparent 1px);
  background-size:28px 28px;mask-image:linear-gradient(90deg,#000,transparent);
}
.v100k-copy{position:relative;z-index:2;min-width:0}
.v100k-eyebrow{display:flex;align-items:center;gap:9px;color:#67e8f9;
  font:800 .68rem/1.4 ui-monospace,monospace;letter-spacing:.2em}
.v100k-led{width:8px;height:8px;border-radius:50%;background:#4ade80;
  box-shadow:0 0 14px #4ade80;flex:none}
.v100k-name{margin:17px 0 8px;font-size:clamp(2.6rem,7vw,5.5rem);
  line-height:.96;letter-spacing:-.065em;font-weight:950;
  color:#f8fafc;background:linear-gradient(100deg,#fff 10%,#67e8f9 52%,#c4b5fd 95%);
  -webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
.v100k-role{margin:14px 0 0;color:#cbd5e1;font-size:clamp(.92rem,1.6vw,1.08rem);
  line-height:1.7;max-width:620px}
.v100k-tags{display:flex;flex-wrap:wrap;gap:8px;margin-top:19px}
.v100k-tag{padding:7px 10px;border:1px solid #334e70;border-radius:7px;
  background:#0b1b31;color:#bae6fd;font:750 .65rem ui-monospace,monospace;
  letter-spacing:.07em}
.v100k-actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:23px}
.v100k-link{display:inline-flex;align-items:center;justify-content:center;
  padding:11px 16px;border-radius:10px;text-decoration:none;font-size:.78rem;
  font-weight:850;letter-spacing:.04em;transition:transform .2s,border-color .2s}
.v100k-link.primary{color:#04111e;background:linear-gradient(100deg,#67e8f9,#a5b4fc)}
.v100k-link.secondary{color:#dbeafe;background:#0b1b31;border:1px solid #426080}
.v100k-link:hover{transform:translateY(-3px)}
.v100k-visual{position:relative;display:grid;place-items:center;min-height:260px}
.v100k-orbit{position:absolute;width:min(90%,300px);aspect-ratio:1;border:1px solid #38bdf855;
  border-radius:50%;animation:v100kSpin 24s linear infinite}
.v100k-orbit:before,.v100k-orbit:after{content:"";position:absolute;inset:13%;
  border:1px dashed #a78bfa88;border-radius:50%}
.v100k-orbit:after{inset:29%;border-style:solid;border-color:#22d3ee55}
.v100k-orbit.two{width:min(96%,330px);height:130px;aspect-ratio:auto;
  border-color:#a78bfa66;transform:rotate(-32deg);animation:v100kSpin 17s linear infinite reverse}
.v100k-core{position:relative;z-index:2;width:112px;height:112px;border-radius:50%;
  display:grid;place-items:center;text-align:center;
  background:radial-gradient(circle at 32% 25%,#a5f3fc,#2563eb 42%,#581c87 82%);
  border:2px solid #a5f3fc;box-shadow:0 0 25px #22d3ee99,0 0 75px #7c3aed66;
  animation:v100kFloat 4s ease-in-out infinite}
.v100k-core strong{font:950 1.55rem ui-monospace,monospace;color:white;letter-spacing:.04em}
.v100k-core small{display:block;color:#e0f2fe;font:750 .48rem ui-monospace,monospace;letter-spacing:.16em}
.v100k-node{position:absolute;width:8px;height:8px;border-radius:50%;
  background:#67e8f9;box-shadow:0 0 15px #22d3ee}
.v100k-node.n1{top:12%;left:24%}.v100k-node.n2{top:25%;right:12%;background:#c4b5fd}
.v100k-node.n3{bottom:13%;left:18%;background:#34d399}.v100k-node.n4{bottom:17%;right:20%;background:#c084fc}
.v100k-caption{position:absolute;bottom:3px;color:#64748b;text-align:center;
  font:700 .58rem ui-monospace,monospace;letter-spacing:.17em}
@keyframes v100kSpin{to{rotate:360deg}}
@keyframes v100kFloat{50%{transform:translateY(-8px) scale(1.04)}}
@media(max-width:720px){
  .v100k-hero{grid-template-columns:1fr;gap:5px;padding:23px;min-height:0}
  .v100k-visual{min-height:230px;grid-row:1}
  .v100k-name{font-size:clamp(2.8rem,13vw,4.5rem)}
  .v100k-caption{bottom:0}
}
@media(prefers-reduced-motion:reduce){
  .v100k-orbit,.v100k-core{animation:none}
  .v100k-link{transition:none}
}
/* ARNABX-V100000-END */
"""

HTML = r"""
<!-- ARNABX-V100000-START -->
<section class="v100k-hero" aria-label="Arnab Das portfolio identity">
  <div class="v100k-copy">
    <div class="v100k-eyebrow"><span class="v100k-led"></span> ARNABX // INFINITY INTERFACE V100000</div>
    <h1 class="v100k-name">ARNAB DAS</h1>
    <div class="v100k-eyebrow">INDEPENDENT BUILDER · OPEN-SOURCE EXPLORER</div>
    <p class="v100k-role">
      Exploring AI systems, full-stack engineering and next-generation
      digital experiences. Building ideas into practical software.
    </p>
    <div class="v100k-tags">
      <span class="v100k-tag">AI SYSTEMS</span>
      <span class="v100k-tag">WEB ENGINEERING</span>
      <span class="v100k-tag">OPEN SOURCE</span>
      <span class="v100k-tag">EXPERIMENTAL BUILDS</span>
    </div>
    <div class="v100k-actions">
      <a class="v100k-link primary" href="https://github.com/arnabdas789?tab=repositories">EXPLORE REPOSITORIES ↗</a>
      <a class="v100k-link secondary" href="https://github.com/arnabdas789">GITHUB PROFILE ↗</a>
    </div>
  </div>
  <div class="v100k-visual" aria-hidden="true">
    <div class="v100k-orbit"></div>
    <div class="v100k-orbit two"></div>
    <span class="v100k-node n1"></span><span class="v100k-node n2"></span>
    <span class="v100k-node n3"></span><span class="v100k-node n4"></span>
    <div class="v100k-core"><div><strong>AX</strong><small>CORE ONLINE</small></div></div>
    <div class="v100k-caption">NEURAL DESIGN · SYSTEMS · CREATION</div>
  </div>
</section>
<!-- ARNABX-V100000-END -->
"""

SVG = r"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1440 560" role="img" aria-labelledby="t d">
<title id="t">Arnab Das — ArnabX Infinity Interface</title>
<desc id="d">Futuristic identity banner for AI systems, web engineering and open source.</desc>
<defs>
 <radialGradient id="bg"><stop stop-color="#12345a"/><stop offset="1" stop-color="#030712"/></radialGradient>
 <linearGradient id="rim"><stop stop-color="#22d3ee"/><stop offset=".5" stop-color="#8b5cf6"/><stop offset="1" stop-color="#34d399"/></linearGradient>
 <linearGradient id="txt"><stop stop-color="#fff"/><stop offset=".55" stop-color="#67e8f9"/><stop offset="1" stop-color="#c4b5fd"/></linearGradient>
 <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#38bdf8" stroke-opacity=".1"/></pattern>
</defs>
<rect width="1440" height="560" rx="28" fill="url(#bg)"/>
<rect width="1440" height="560" rx="28" fill="url(#grid)"/>
<rect x="3" y="3" width="1434" height="554" rx="25" fill="none" stroke="url(#rim)" stroke-width="3"/>
<text x="58" y="68" fill="#67e8f9" font-family="monospace" font-size="17" font-weight="bold" letter-spacing="4">ARNABX // INFINITY INTERFACE V100000</text>
<circle cx="63" cy="110" r="6" fill="#4ade80"/>
<text x="82" y="116" fill="#86efac" font-family="monospace" font-size="13" letter-spacing="3">INDEPENDENT BUILDER • OPEN-SOURCE EXPLORER</text>
<text x="58" y="258" fill="url(#txt)" font-family="Arial,sans-serif" font-size="112" font-weight="900" letter-spacing="-4">ARNAB DAS</text>
<text x="64" y="316" fill="#cbd5e1" font-family="Arial,sans-serif" font-size="25">AI Systems · Web Engineering · Open Source</text>
<g font-family="monospace" font-size="15" font-weight="bold" letter-spacing="2">
 <rect x="62" y="365" width="190" height="42" rx="8" fill="#0b1b31" stroke="#38bdf8"/><text x="82" y="392" fill="#bae6fd">AI SYSTEMS</text>
 <rect x="267" y="365" width="250" height="42" rx="8" fill="#0b1b31" stroke="#8b5cf6"/><text x="286" y="392" fill="#ddd6fe">WEB ENGINEERING</text>
 <rect x="532" y="365" width="205" height="42" rx="8" fill="#0b1b31" stroke="#34d399"/><text x="551" y="392" fill="#bbf7d0">OPEN SOURCE</text>
</g>
<g transform="translate(1100 275)" fill="none">
 <circle r="170" stroke="#22d3ee" stroke-opacity=".5" stroke-width="2" stroke-dasharray="12 9"/>
 <circle r="130" stroke="#a78bfa" stroke-opacity=".65" stroke-width="2" stroke-dasharray="5 10"/>
 <circle r="88" stroke="#34d399" stroke-opacity=".6" stroke-width="2"/>
 <ellipse rx="190" ry="72" transform="rotate(-32)" stroke="#67e8f9" stroke-opacity=".6" stroke-width="2"/>
 <ellipse rx="190" ry="72" transform="rotate(32)" stroke="#c084fc" stroke-opacity=".6" stroke-width="2"/>
 <circle r="52" fill="#123d70" stroke="#a5f3fc" stroke-width="3"/>
 <text y="12" text-anchor="middle" fill="#fff" stroke="none" font-family="monospace" font-size="36" font-weight="bold">AX</text>
 <g fill="#67e8f9" stroke="none"><circle cx="0" cy="-170" r="7"/><circle cx="147" cy="85" r="6"/><circle cx="-145" cy="90" r="6"/></g>
</g>
<text x="64" y="505" fill="#64748b" font-family="monospace" font-size="14" letter-spacing="3">BUILDING IDEAS INTO PRACTICAL SOFTWARE</text>
<text x="1374" y="520" text-anchor="end" fill="#64748b" font-family="monospace" font-size="12">ARNABX.DEV</text>
</svg>
"""

def replace_once(source, old, new, label):
    count = source.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly one insertion point, found {count}")
    return source.replace(old, new, 1)

# Verify all required files before changing anything.
targets = [ROOT / "index.html", ROOT / "portfolio/index.html", ROOT / "README.md"]
for p in targets:
    if not p.is_file():
        raise FileNotFoundError(p)

# Validate generated SVG before writing.
ET.fromstring(SVG)

# Prepare and validate changes in memory first.
updated = {}
for p in targets[:2]:
    src = p.read_text(encoding="utf-8")
    if "ARNABX-V100000-START" in src:
        print(f"Already upgraded: {p.relative_to(ROOT)}")
        updated[p] = None
        continue
    src = replace_once(src, "</style>", CSS + "\n</style>", str(p))
    src = replace_once(src, "<body>", "<body>\n" + HTML, str(p))
    updated[p] = src

readme = targets[2]
readme_src = readme.read_text(encoding="utf-8")
if "assets/v100000-infinity-hero.svg" not in readme_src:
    readme_src = replace_once(
        readme_src,
        "assets/v20000-singularity-hero.svg",
        "assets/v100000-infinity-hero.svg",
        "README hero reference"
    )

# Back up exact originals before writing.
for p in targets:
    dest = BACKUP / p.relative_to(ROOT)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(p, dest)

# Write new asset and updated pages.
asset = ROOT / "assets/v100000-infinity-hero.svg"
if asset.exists():
    shutil.copy2(asset, BACKUP / asset.relative_to(ROOT))
asset.write_text(SVG, encoding="utf-8")

for p, content in updated.items():
    if content is not None:
        p.write_text(content, encoding="utf-8")
readme.write_text(readme_src, encoding="utf-8")

# Post-write checks.
ET.parse(asset)
for p in targets[:2]:
    data = p.read_text(encoding="utf-8")
    if data.count("ARNABX-V100000-START") != 2 or data.count("ARNABX-V100000-END") != 2:
        raise RuntimeError(f"Marker validation failed: {p}")
    if "</html>" not in data.lower():
        raise RuntimeError(f"HTML closing tag missing: {p}")

if "assets/v100000-infinity-hero.svg" not in readme.read_text(encoding="utf-8"):
    raise RuntimeError("README hero reference validation failed")

print("\nV100000 PROFILE UPGRADE APPLIED")
print(f"Backup: {BACKUP.relative_to(ROOT)}")
print("Updated: index.html, portfolio/index.html, README.md")
print("Created: assets/v100000-infinity-hero.svg")
print("Validation: SVG XML + HTML markers + README asset reference passed")
print("No commit or push was performed.")
