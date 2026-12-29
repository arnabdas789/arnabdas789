import os, re, subprocess
from datetime import datetime, timezone

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

S = chr(47)
LT, GT = chr(60), chr(62)
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

try:
    commits = subprocess.check_output(["git", "rev-list", "--count", "HEAD"], cwd=REPO_DIR).decode().strip()
except Exception:
    commits = "520+"

now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# Animated Spectrum Equalizer Bars
eq_bars = []
colors = ["#06b6d4", "#38bdf8", "#8b5cf6", "#a855f7", "#ec4899", "#10b981", "#34d399", "#f59e0b"]
for i in range(24):
    x = 740 + i * 17
    h1 = 18 + (i * 19) % 68
    h2 = 88 - (i * 13) % 60
    col = colors[i % len(colors)]
    eq_bars.append(f'''
    {LT}rect x="{x}" y="{185-h1}" width="11" height="{h1}" rx="3" fill="{col}" opacity="0.85"{GT}
      {LT}animate attributeName="height" values="{h1};{h2};{h1}" dur="{0.9 + (i%6)*0.18:.2f}s" repeatCount="indefinite"/{GT}
      {LT}animate attributeName="y" values="{185-h1};{185-h2};{185-h1}" dur="{0.9 + (i%6)*0.18:.2f}s" repeatCount="indefinite"/{GT}
    {LT}/rect{GT}''')

term_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="240" viewBox="0 0 1200 240"{GT}
  {LT}rect width="1200" height="240" rx="14" fill="#020617" stroke="#8b5cf6" stroke-opacity="0.55" stroke-width="2"/{GT}
  {LT}rect x="1" y="1" width="1198" height="34" rx="12" fill="#0f172a"/{GT}
  {LT}circle cx="24" cy="18" r="6" fill="#ef4444"/{GT}
  {LT}circle cx="44" cy="18" r="6" fill="#f59e0b"/{GT}
  {LT}circle cx="64" cy="18" r="6" fill="#10b981"/{GT}
  {LT}text x="88" y="23" fill="#94a3b8" font-family="monospace" font-size="13" font-weight="bold"{GT}arnabx@singularity-core:~# ./boot_v400000.sh --live-telemetry{LT}/text{GT}
  {LT}text x="1175" y="23" text-anchor="end" fill="#38bdf8" font-family="monospace" font-size="12"{GT}{now_utc}{LT}/text{GT}

  {LT}text x="28" y="68" fill="#10b981" font-family="monospace" font-size="14" font-weight="bold"{GT}$ arnabxctl status --all-pillars{LT}/text{GT}
  {LT}text x="28" y="94" fill="#e2e8f0" font-family="monospace" font-size="13"{GT}[OK] 112+ Production Repositories Indexed &amp; Cryptographically Signed{LT}/text{GT}
  {LT}text x="28" y="118" fill="#38bdf8" font-family="monospace" font-size="13"{GT}[OK] {commits} Verified Git Commits • 31-Pillar Autonomous Mesh ONLINE{LT}/text{GT}
  {LT}text x="28" y="142" fill="#c084fc" font-family="monospace" font-size="13"{GT}[OK] Kernels Active: WASM • ZKP • SQL • KV • CRDT • VM • RAFT • SWARM{LT}/text{GT}
  {LT}text x="28" y="166" fill="#fbbf24" font-family="monospace" font-size="13"{GT}[OK] Portfolio HUD + Verified Resume PDF Synced (arnabdas789.github.io){LT}/text{GT}
  {LT}text x="28" y="196" fill="#06b6d4" font-family="monospace" font-size="14" font-weight="bold"{GT}$ awaiting next autonomous directive_{LT}/text{GT}
  {LT}rect x="335" y="182" width="10" height="16" fill="#06b6d4"{GT}
    {LT}animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/{GT}
  {LT}/rect{GT}

  {LT}text x="740" y="68" fill="#a855f7" font-family="monospace" font-size="13" font-weight="bold"{GT}LIVE NEURAL COMPUTE SPECTRUM{LT}/text{GT}
  {"".join(eq_bars)}
  {LT}line x1="736" y1="190" x2="1152" y2="190" stroke="#334155" stroke-width="2"/{GT}
{LT}/svg{GT}'''

open(os.path.join(ASSETS_DIR, "v400000-command-terminal.svg"), "w", encoding="utf-8").write(term_svg)

# README.md mein V400000 Command Terminal jodein
readme_p = os.path.join(REPO_DIR, "README.md")
rm = open(readme_p, "r", encoding="utf-8").read()
term_tag = '<p align="center"><img src="assets/v400000-command-terminal.svg" width="100%" alt="V400000 Live Command Terminal"/></p>'
if "v400000-command-terminal.svg" not in rm and "<!-- V250000-QUANTUM-END -->" in rm:
    rm = rm.replace("<!-- V250000-QUANTUM-END -->", term_tag + "\n<!-- V250000-QUANTUM-END -->", 1)
    open(readme_p, "w", encoding="utf-8").write(rm)

# sync_ecosystem.py ko V300000 aur V400000 ke saath bhi hook karein
sync_p = os.path.join(REPO_DIR, "scripts", "sync_ecosystem.py")
sc = open(sync_p, "r", encoding="utf-8").read()
for extra in ["v300000_singularity_overdrive.py", "v400000_terminal_overdrive.py"]:
    if extra not in sc:
        sc += f'\nsubprocess.run(["python", os.path.join(os.path.dirname(__file__), "{extra}")], check=False)\n'
open(sync_p, "w", encoding="utf-8").write(sc)

print("[V400000 COMPLETE] Live Command Terminal SVG + Spectrum Equalizer deployed & wired to sync_ecosystem.py!")
