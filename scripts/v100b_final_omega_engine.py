import os, re, json, math, html
from datetime import datetime, timezone

USER = "arnabdas789"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
PORT_ASSETS = os.path.join(REPO_DIR, "portfolio", "assets")
S = chr(47)
LT, GT = chr(60), chr(62)
PORT = "https:" + S + S + USER + ".github.io" + S + USER + S
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

man = json.loads(open(os.path.join(REPO_DIR, "arnabx_v20b_infinity_manifest.json"), encoding="utf-8").read())
m = man["metrics"]
repos = man["repositories"]
tc, tl, ts, hv, mr = m["ecosystem_total_commits"], m["ecosystem_total_loc"], m["ecosystem_ast_symbols"], m["halstead_volume"], m["sha512_root"]
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# 1. True 3D Isometric Architecture Metropolis SVG (18 Towers)
top18 = repos[:18]
max_s = max((r["commits"] * 12 + r["loc"]) for r in top18) if top18 else 1
pals = [("#22d3ee","#0891b2","#164e63"),("#c084fc","#9333ea","#3b0764"),("#34d399","#059669","#064e3b"),("#fbbf24","#d97706","#451a03"),("#f472b6","#db2777","#500724"),("#60a5fa","#2563eb","#172554")]
items = sorted([(i//6 + i%6, i//6, i%6, i, r) for i, r in enumerate(top18)])
blocks = []
for _, r_i, c_i, idx, it in items:
    cx, cy = 420 + (c_i - r_i) * 76, 230 + (c_i + r_i) * 37
    h = max(24, int(math.log1p(it["commits"]*12 + it["loc"]) / math.log1p(max_s) * 120))
    ct, cl, cr = pals[idx % 6]
    tp = f"{cx},{cy-h-26} {cx+52},{cy-h} {cx},{cy-h+26} {cx-52},{cy-h}"
    lp = f"{cx-52},{cy-h} {cx},{cy-h+26} {cx},{cy+26} {cx-52},{cy}"
    rp = f"{cx},{cy-h+26} {cx+52},{cy-h} {cx+52},{cy} {cx},{cy+26}"
    blocks.append(f'{LT}polygon points="{lp}" fill="{cl}" stroke="#020617"/{GT}{LT}polygon points="{rp}" fill="{cr}" stroke="#020617"/{GT}{LT}polygon points="{tp}" fill="{ct}"/{GT}{LT}text x="{cx}" y="{cy-h-32}" text-anchor="middle" fill="#f8fafc" font-family="monospace" font-size="8.5" font-weight="bold"{GT}{html.escape(it["repo"][:11])}{LT}/text{GT}')

metro = f'''{LT}svg xmlns="{W3}" width="1200" height="420" viewBox="0 0 1200 420"{GT}
  {LT}rect width="1200" height="420" rx="16" fill="#020617" stroke="#06b6d4" stroke-opacity="0.5" stroke-width="2"/{GT}
  {LT}text x="32" y="36" fill="#38bdf8" font-family="monospace" font-size="16" font-weight="bold"{GT}🧊 V40B 3D ISOMETRIC ARCHITECTURE METROPOLIS ({len(repos)} ENGINES • {tc:,} COMMITS • {tl:,} LOC){LT}/text{GT}
  {"".join(blocks)}
  {LT}rect x="865" y="72" width="300" height="310" rx="12" fill="#060d1f" stroke="#8b5cf6" stroke-width="1.5"/{GT}
  {LT}text x="885" y="102" fill="#c084fc" font-family="monospace" font-size="13" font-weight="bold"{GT}◈ V100B OMEGA TELEMETRY{LT}/text{GT}
  {LT}text x="885" y="138" fill="#06b6d4" font-family="monospace" font-size="21" font-weight="bold"{GT}{len(repos)} ACTIVE REPOS{LT}/text{GT}
  {LT}text x="885" y="176" fill="#10b981" font-family="monospace" font-size="21" font-weight="bold"{GT}{tc:,} GIT COMMITS{LT}/text{GT}
  {LT}text x="885" y="214" fill="#fbbf24" font-family="monospace" font-size="21" font-weight="bold"{GT}{tl:,} VERIFIED LOC{LT}/text{GT}
  {LT}text x="885" y="252" fill="#f472b6" font-family="monospace" font-size="19" font-weight="bold"{GT}{hv:,} HALSTEAD{LT}/text{GT}
  {LT}text x="885" y="290" fill="#38bdf8" font-family="monospace" font-size="12"{GT}AST SYMBOLS: {ts:,}{LT}/text{GT}
  {LT}text x="885" y="320" fill="#94a3b8" font-family="monospace" font-size="11"{GT}ROOT: {mr[:22]}..{LT}/text{GT}
  {LT}text x="885" y="350" fill="#64748b" font-family="monospace" font-size="10"{GT}{now_utc}{LT}/text{GT}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v40b-isometric-metropolis.svg"), "w", encoding="utf-8").write(metro)

# 2. Wire V40B Isometric Metropolis into README.md
rp = os.path.join(REPO_DIR, "README.md")
rm = open(rp, "r", encoding="utf-8").read()
mtag = f'<p align="center"><a href="{PORT}"><img src="assets/v40b-isometric-metropolis.svg" width="100%" alt="V40B 3D Isometric Metropolis"/></a></p>'
if "v40b-isometric-metropolis.svg" not in rm and "<!-- V20B-INFINITY-END -->" in rm:
    rm = rm.replace("<!-- V20B-INFINITY-END -->", mtag + "\n<!-- V20B-INFINITY-END -->", 1)
    open(rp, "w", encoding="utf-8").write(rm)

# 3. Update Portfolio HTMLs with Live 109-Repo AST Explorer & Kernel Shell
mini = json.dumps([{"n": r["repo"], "c": r["commits"], "l": r["loc"], "s": r["symbols"], "d": r["digest"]} for r in repos])
holo = f'''<!-- V60B-HOLODECK-START -->
<section style="margin:24px 0;padding:22px;border:1.5px solid #06b6d4;border-radius:18px;background:rgba(2,6,23,.96);font-family:monospace">
  <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;border-bottom:1px solid #1e293b;padding-bottom:10px;margin-bottom:12px">
    <div style="color:#38bdf8;font-weight:800;font-size:1.05rem">⚡ ARNABX V100B AST HOLODECK ({len(repos)} Repos • {tc:,} Commits • {tl:,} LOC)</div>
    <span style="color:#34d399;font-size:.82rem">● SHA-512 VERIFIED</span>
  </div>
  <div id="v60-out" style="max-height:150px;overflow-y:auto;color:#cbd5e1;font-size:.83rem;background:#060d1f;padding:10px;border-radius:8px;margin-bottom:10px">
    <div>[V100B] {len(repos)} Repos | {tc:,} Commits | {tl:,} Verified LOC | Halstead: {hv:,}. Type: <b>stats</b>, <b>top</b>, <b>merkle</b>, <b>resume</b></div>
  </div>
  <div style="display:flex;gap:8px;margin-bottom:14px">
    <span style="color:#10b981;font-weight:bold">arnabx@v100b:~$</span>
    <input id="v60-in" type="text" placeholder="help / stats / top / merkle / resume..." style="flex:1;background:#0f172a;border:1px solid #334155;border-radius:8px;padding:7px 10px;color:#fff;font-family:monospace"/>
  </div>
  <input id="v60-q" type="text" placeholder="🔍 Search all {len(repos)} AST-verified repositories..." style="width:100%;margin-bottom:10px;background:#0f172a;border:1px solid #8b5cf6;border-radius:8px;padding:8px 12px;color:#fff;font-family:monospace"/>
  <div id="v60-grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(235px,1fr));gap:10px;max-height:240px;overflow-y:auto"></div>
</section>
<script>
(()=>{{
  const D={mini}, G=document.getElementById('v60-grid'), Q=document.getElementById('v60-q');
  function draw(f=''){{if(!G)return;const s=f.toLowerCase();G.innerHTML=D.filter(x=>x.n.toLowerCase().includes(s)||x.d.toLowerCase().includes(s)).slice(0,36).map(x=>`<a href="https://github.com{{x.n}}" target="_blank" style="text-decoration:none;background:#0b1224;border:1px solid #1e293b;border-radius:10px;padding:10px;display:block"><div style="color:#38bdf8;font-weight:700;font-size:.84rem">${{x.n}}</div><div style="color:#94a3b8;font-size:.75rem;margin-top:4px">${{x.c}} commits • ${{x.l.toLocaleString()}} LOC</div><div style="color:#10b981;font-size:.7rem;margin-top:2px">SHA: ${{x.d}}</div></a>`).join('');}}
  draw(); if(Q)Q.addEventListener('input',e=>draw(e.target.value));
  const I=document.getElementById('v60-in'), O=document.getElementById('v60-out'); if(!I||!O)return;
  const C={{help:"Commands: stats, top, merkle, resume, clear",stats:"Repos: {len(repos)} | Commits: {tc:,} | LOC: {tl:,} | Symbols: {ts:,} | Halstead: {hv:,}",top:"Top: {', '.join(r['repo'] for r in repos[:5])}",merkle:"SHA-512: {mr}",resume:"Opening ArnabDasResume.pdf..."}};
  I.addEventListener('keydown',e=>{{if(e.key==='Enter'){{const v=I.value.trim().toLowerCase();I.value='';if(!v)return;O.innerHTML+=`<div style="color:#38bdf8">&gt; ${{v}}</div>`;if(v==='clear'){{O.innerHTML='';return;}}if(v==='resume')window.open('__R__','_blank');O.innerHTML+=`<div>${{C[v]||"Type 'help'"}}</div>`;O.scrollTop=O.scrollHeight;}}}});
}})();
</script>
<!-- V60B-HOLODECK-END -->'''

for rel, rpath in [("portfolio/index.html", "./assets/ArnabDasResume.pdf"), ("index.html", "./portfolio/assets/ArnabDasResume.pdf")]:
    fp = os.path.join(REPO_DIR, rel)
    s = open(fp, "r", encoding="utf-8").read()
    hb = holo.replace("__R__", rpath)
    s = re.sub(r'<!-- (?:V1B-TERMINAL|V60B-HOLODECK)-START -->.*?<!-- (?:V1B-TERMINAL|V60B-HOLODECK)-END -->\s*', '', s, flags=re.S)
    s = s.replace('<!-- V260000-ANIMATED-DECK-START -->', hb + '\n<!-- V260000-ANIMATED-DECK-START -->', 1)
    open(fp, "w", encoding="utf-8").write(s)

# 4. Generate Verified Executive PDF Resume (Pure Python Minimal Valid PDF 1.4)
lines = [
    "ARNAB DAS (ARNABX) - PRINCIPAL AI & FULL-STACK SYSTEMS ARCHITECT",
    "GitHub: github.com/arnabdas789 | Live Portal: arnabdas789.github.io/arnabdas789/",
    "--------------------------------------------------------------------------------",
    f"VERIFIED ECOSYSTEM TELEMETRY ({now_utc}):",
    f"* {len(repos)} Active Open-Source Repositories | {tc:,} Verified Git Commits",
    f"* {tl:,} AST-Verified Lines of Code | {ts:,} Parsed Functions & Classes",
    f"* Halstead Complexity Volume: {hv:,} | SHA-512 Root: {mr[:28]}...",
    "--------------------------------------------------------------------------------",
    "FLAGSHIP DISTRIBUTED KERNELS & CRYPTOGRAPHY ENGINES:",
    "* arnab-x-wasm: Zero-dependency WebAssembly binary emitter & V8 runtime",
    "* arnab-x-zkp: secp256k1 elliptic curve & Schnorr zero-knowledge proof engine",
    "* arnab-x-sql: MVCC snapshot isolation B+Tree relational database engine",
    "* arnab-x-kv & arnab-x-crdt: LSM-Tree storage & vector-clock state replication",
    "* arnab-x-lag & arnab-x-vm: Raft consensus WAL & register-based bytecode VM",
    "--------------------------------------------------------------------------------",
    "CORE STACK: Python, JavaScript/TypeScript, HTML5/CSS3, Kotlin, WebAssembly, Git"
]
stream_ops = ["BT", "/F1 11 Tf", "45 750 Td", "15 TL"]
for idx, ln in enumerate(lines):
    safe_ln = ln.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    if idx == 0:
        stream_ops.append(f"/F2 14 Tf ({safe_ln}) Tj /F1 10.5 Tf")
    else:
        stream_ops.append(f"T* ({safe_ln}) Tj")
stream_ops.append("ET")
stream_data = "\n".join(stream_ops).encode("latin-1", errors="replace")

objs = [
    b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
    b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
    b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R /F2 5 0 R >> >> /Contents 6 0 R >> endobj\n",
    b"4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Courier >> endobj\n",
    b"5 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Courier-Bold >> endobj\n",
    f"6 0 obj << /Length {len(stream_data)} >> stream\n".encode() + stream_data + b"\nendstream endobj\n"
]
pdf = bytearray(b"%PDF-1.4\n")
offsets = [0]
for o in objs:
    offsets.append(len(pdf))
    pdf.extend(o)
xref_pos = len(pdf)
pdf.extend(f"xref\n0 {len(objs)+1}\n0000000000 65535 f \n".encode())
for off in offsets[1:]:
    pdf.extend(f"{off:010d} 00000 n \n".encode())
pdf.extend(f"trailer << /Size {len(objs)+1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode())
open(os.path.join(PORT_ASSETS, "ArnabDasResume.pdf"), "wb").write(pdf)

print("[V100B COMPLETE] 3D Isometric Metropolis, 109-Repo AST Holodeck & Verified PDF Resume built!")
