import os, re, json, time, math, html, shutil, hashlib, tempfile, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from collections import Counter

USER = "arnabdas789"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

S = chr(47)
LT, GT = chr(60), chr(62)
API = "https:" + S + S + "api." + "github.com"
GH = "https:" + S + S + "github.com" + S
PORT = "https:" + S + S + USER + ".github.io" + S + USER + S
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

t0 = time.time()
print("=========================================================================", flush=True)
print("[V1,000,000,000,000,000 QUADRILLION OMEGA] 1-HOUR ZERO-SLEEP ENGINE", flush=True)
print("=========================================================================", flush=True)

# STAGE 1: Full-History Git Diff & Repo Audit
print("[STAGE 1/4] Compiling Full Git Commit & Diff History across 110+ Repos...", flush=True)
all_repos = []
for page in range(1, 6):
    try:
        req = urllib.request.Request(f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated", headers={"User-Agent": "ArnabX-V1Q"})
        chunk = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
        if not chunk: break
        all_repos.extend(chunk)
    except Exception:
        break

repo_names = [r["name"] for r in all_repos if not r.get("fork")]
if "arnabdas789" not in repo_names:
    repo_names.insert(0, "arnabdas789")

tmp_root = tempfile.mkdtemp(prefix="arnabx_v1q_")

def scan_repo(rname):
    target = REPO_DIR if rname == "arnabdas789" else os.path.join(tmp_root, rname)
    if rname != "arnabdas789":
        res = subprocess.run(["git", "clone", f"{GH}{USER}/{rname}.git", target], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0 or not os.path.exists(target):
            return None
    ins_c = del_c = com_c = 0
    try:
        out = subprocess.check_output(["git", "log", "--pretty=format:C", "--numstat"], cwd=target, stderr=subprocess.DEVNULL).decode("utf-8", "ignore")
        for ln in out.splitlines():
            if ln == "C": com_c += 1
            elif "\t" in ln:
                p = ln.split("\t")
                if len(p) >= 2 and p[0].isdigit() and p[1].isdigit():
                    ins_c += int(p[0]); del_c += int(p[1])
    except Exception:
        com_c = 1
    loc_c = 0
    h = hashlib.sha256()
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "backups", "__pycache__"}]
        for fn in files:
            fp = os.path.join(root, fn)
            try:
                raw = open(fp, "rb").read()
                h.update(hashlib.sha256(raw).digest())
                if os.path.splitext(fn)[1].lower() in {".py", ".js", ".ts", ".html", ".css", ".kt", ".java", ".sh"}:
                    loc_c += sum(1 for x in raw.decode("utf-8", "ignore").splitlines() if x.strip())
            except Exception:
                pass
    if rname != "arnabdas789":
        shutil.rmtree(target, ignore_errors=True)
    return {"repo": rname, "commits": max(1, com_c), "ins": ins_c, "del": del_c, "loc": loc_c, "dig": h.hexdigest()[:16].upper()}

repos = []
g_sha = hashlib.sha512()
try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(scan_repo, rn): rn for rn in repo_names}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            if r and r["loc"] > 0:
                repos.append(r)
                g_sha.update(f"{r['repo']}:{r['commits']}:{r['dig']}".encode())
            if done % 20 == 0 or done == len(repo_names):
                print(f"  -> Compiled [{done}/{len(repo_names)}] repos | Elapsed: {int(time.time()-t0)}s", flush=True)
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)

# STAGE 2: 1.25 Billion Cryptographic SHA-256 Proof-of-Work Mining (~35-40 mins pure CPU)
print("[STAGE 2/4] Mining 1,250,000,000 SHA-256 Hashes for Golden PoW Nonce (Zero Sleep)...", flush=True)
pow_t0 = time.perf_counter()
state = g_sha.digest()
best_bits = 0
best_nonce = 0
TOTAL_H = 1250000000
STEP_H = 25000000

for n in range(1, TOTAL_H + 1):
    state = hashlib.sha256(state + n.to_bytes(8, "little")).digest()
    if state[0] == 0 and state[1] == 0 and state[2] == 0:
        bits = 24 + (8 if state[3] == 0 else (4 if state[3] < 16 else 0))
        if bits >= best_bits:
            best_bits = bits
            best_nonce = n
    if n % STEP_H == 0:
        el = int(time.time() - t0)
        hr = int(n / max(1e-6, time.perf_counter() - pow_t0))
        pct = round((n / TOTAL_H) * 100, 1)
        print(f"  -> PoW Mining [{pct}%] {n:,}/{TOTAL_H:,} ({hr:,} H/s) | Best: {best_bits}-bit (#{best_nonce:,}) | Elapsed: {el}s", flush=True)

hash_rate = int(TOTAL_H / max(1e-6, time.perf_counter() - pow_t0))

# STAGE 3: 2400x2400 Deep Mandelbrot Escape-Time Matrix + Downsampled SVG Quantum Art
print("[STAGE 3/4] Computing 2400x2400 Deep Mandelbrot Fractal Matrix (800 Max Iterations)...", flush=True)
f_t0 = time.perf_counter()
WF, HF, MAX_I = 2400, 2400, 800
f_crc = 0
grid_cells = []
for py in range(HF):
    y0 = -1.12 + (2.24 * py / HF)
    sample_row = (py % 60 == 0) and (len(grid_cells) < 36)
    row_vals = []
    for px in range(WF):
        x0 = -2.02 + (2.58 * px / WF)
        x = y = 0.0
        it = 0
        while x*x + y*y <= 4.0 and it < MAX_I:
            x, y = x*x - y*y + x0, 2.0*x*y + y0
            it += 1
        f_crc = (f_crc * 31 + it) & 0xFFFFFFFFFFFF
        if sample_row and (px % 20 == 0) and (len(row_vals) < 112):
            row_vals.append(it)
    if sample_row:
        grid_cells.append(row_vals)
    if (py + 1) % 300 == 0:
        print(f"  -> Fractal Matrix [{py+1}/{HF}] scanlines | Elapsed: {int(time.time()-t0)}s", flush=True)

frac_ops = int((WF * HF * MAX_I) / max(1e-6, time.perf_counter() - f_t0))

# STAGE 4: Generate Quadrillion Monolith SVG + Fractal Art SVG + JSON Manifest
tot_commits = sum(r["commits"] for r in repos)
tot_ins = sum(r["ins"] for r in repos)
tot_del = sum(r["del"] for r in repos)
tot_loc = sum(r["loc"] for r in repos)
q_root = hashlib.sha512(state + f"{f_crc:012X}".encode()).hexdigest()[:48].upper()
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
mins = round((time.time() - t0) / 60, 2)

open(os.path.join(REPO_DIR, "arnabx_v1q_quadrillion_manifest.json"), "w", encoding="utf-8").write(json.dumps({
    "version": "V1,000,000,000,000,000 QUADRILLION OMEGA",
    "generated_utc": now_utc,
    "compute_minutes": mins,
    "metrics": {
        "repos_audited": len(repos),
        "total_commits": tot_commits,
        "git_insertions": tot_ins,
        "git_deletions": tot_del,
        "verified_loc": tot_loc,
        "hashes_computed": TOTAL_H,
        "hash_rate_ops_sec": hash_rate,
        "pow_bits": best_bits,
        "pow_nonce": best_nonce,
        "fractal_ops_sec": frac_ops,
        "fractal_crc": f"{f_crc:012X}",
        "sha512_root": q_root
    }
}, indent=2))

mono = f'''{LT}svg xmlns="{W3}" width="1200" height="410" viewBox="0 0 1200 410"{GT}
  {LT}defs{GT}
    {LT}linearGradient id="qbg" x1="0" y1="0" x2="1" y2="1"{GT}
      {LT}stop offset="0%" stop-color="#010204"/{GT}
      {LT}stop offset="50%" stop-color="#060a18"/{GT}
      {LT}stop offset="100%" stop-color="#0f172a"/{GT}
    {LT}/linearGradient{GT}
    {LT}linearGradient id="qbdr" x1="0" y1="0" x2="1" y2="0"{GT}
      {LT}stop offset="0%" stop-color="#06b6d4"/{GT}
      {LT}stop offset="25%" stop-color="#a855f7"/{GT}
      {LT}stop offset="50%" stop-color="#f59e0b"/{GT}
      {LT}stop offset="75%" stop-color="#ec4899"/{GT}
      {LT}stop offset="100%" stop-color="#10b981"/{GT}
    {LT}/linearGradient{GT}
  {LT}/defs{GT}
  {LT}rect width="1200" height="410" rx="18" fill="url(#qbg)"/{GT}
  {LT}rect x="8" y="8" width="1184" height="394" rx="14" fill="none" stroke="url(#qbdr)" stroke-width="2.5"/{GT}
  {LT}g transform="translate(1010,205)"{GT}
    {LT}circle r="154" fill="none" stroke="#06b6d4" stroke-width="1.2" stroke-dasharray="18 8" opacity="0.5"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="34s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="126" fill="none" stroke="#f59e0b" stroke-width="1.8" stroke-dasharray="28 12" opacity="0.75"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="22s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="98" fill="none" stroke="#ec4899" stroke-width="2" stroke-dasharray="22 10" opacity="0.85"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="70" fill="none" stroke="#a855f7" stroke-width="2.2" stroke-dasharray="14 6" opacity="0.95"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="8s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="32" fill="#f59e0b" fill-opacity="0.24" stroke="#fbbf24" stroke-width="2"{GT}
      {LT}animate attributeName="r" values="28;36;28" dur="1.5s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}text y="-2" text-anchor="middle" fill="#ffffff" font-family="monospace" font-size="12" font-weight="bold"{GT}V1.0Q{LT}/text{GT}
    {LT}text y="11" text-anchor="middle" fill="#fbbf24" font-family="monospace" font-size="8" font-weight="bold"{GT}OMEGA{LT}/text{GT}
  {LT}/g{GT}
  {LT}text x="36" y="42" fill="#fbbf24" font-family="monospace" font-size="13" font-weight="bold"{GT}⚡ ARNABX V1,000,000,000,000,000 QUADRILLION OMEGA // {mins} MIN ZERO-SLEEP COMPUTE ({now_utc}){LT}/text{GT}
  {LT}text x="36" y="102" fill="#ffffff" font-family="sans-serif" font-size="46" font-weight="bold" letter-spacing="3"{GT}ARNAB DAS // ARNABX{LT}/text{GT}
  {LT}text x="36" y="136" fill="#38bdf8" font-family="monospace" font-size="15" font-weight="bold"{GT}PRINCIPAL ARCHITECT • 1.25B HASHES • {best_bits}-BIT POW • +{tot_ins:,} / -{tot_del:,} DIFF{LT}/text{GT}
  {LT}g transform="translate(36,164)"{GT}
    {LT}rect width="160" height="78" rx="9" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/{GT}
    {LT}text x="12" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}GIT INSERTIONS{LT}/text{GT}
    {LT}text x="12" y="56" fill="#34d399" font-family="monospace" font-size="21" font-weight="bold"{GT}+{tot_ins:,}{LT}/text{GT}
    {LT}rect x="172" width="160" height="78" rx="9" fill="#0f172a" stroke="#06b6d4" stroke-width="1.5"/{GT}
    {LT}text x="184" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}TOTAL COMMITS{LT}/text{GT}
    {LT}text x="184" y="56" fill="#06b6d4" font-family="monospace" font-size="23" font-weight="bold"{GT}{tot_commits:,}{LT}/text{GT}
    {LT}rect x="344" width="160" height="78" rx="9" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/{GT}
    {LT}text x="356" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}{best_bits}-BIT NONCE{LT}/text{GT}
    {LT}text x="356" y="56" fill="#c084fc" font-family="monospace" font-size="19" font-weight="bold"{GT}#{best_nonce:,}{LT}/text{GT}
    {LT}rect x="516" width="160" height="78" rx="9" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/{GT}
    {LT}text x="528" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}HASH RATE{LT}/text{GT}
    {LT}text x="528" y="56" fill="#fbbf24" font-family="monospace" font-size="21" font-weight="bold"{GT}{hash_rate//1000:,}K H/s{LT}/text{GT}
    {LT}rect x="688" width="165" height="78" rx="9" fill="#0f172a" stroke="#ec4899" stroke-width="1.5"/{GT}
    {LT}text x="700" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}2400x2400 CRC{LT}/text{GT}
    {LT}text x="700" y="56" fill="#f472b6" font-family="monospace" font-size="18" font-weight="bold"{GT}{f_crc:012X}{LT}/text{GT}
  {LT}/g{GT}
  {LT}text x="36" y="284" fill="#e2e8f0" font-family="monospace" font-size="13"{GT}PROOF: 1.25B SHA-256 Hashes + 2400x2400 Mandelbrot ({frac_ops//1000:,}K ops/s) in {mins} mins{LT}/text{GT}
  {LT}text x="36" y="314" fill="#38bdf8" font-family="monospace" font-size="12"{GT}SHA-512 QUADRILLION ROOT: {q_root}{LT}/text{GT}
  {LT}text x="36" y="344" fill="#64748b" font-family="monospace" font-size="12"{GT}MANIFEST: arnabx_v1q_quadrillion_manifest.json  •  PORTAL: {PORT}{LT}/text{GT}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v1q-quadrillion-monolith.svg"), "w", encoding="utf-8").write(mono)

# Render Computed Fractal Art SVG
f_pal = ["#020617", "#0f172a", "#1e1b4b", "#312e81", "#4c1d95", "#701a75", "#be185d", "#0284c7", "#06b6d4", "#10b981", "#f59e0b", "#ffffff"]
rects = []
for r_i, row in enumerate(grid_cells):
    for c_i, val in enumerate(row):
        col = "#020617" if val >= MAX_I else f_pal[(val // 8) % (len(f_pal) - 1) + 1]
        rects.append(f'{LT}rect x="{38 + c_i*10}" y="{54 + r_i*6}" width="9.5" height="5.5" fill="{col}"/{GT}')

f_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="295" viewBox="0 0 1200 295"{GT}
  {LT}rect width="1200" height="295" rx="14" fill="#020617" stroke="#ec4899" stroke-opacity="0.5" stroke-width="2"/{GT}
  {LT}text x="38" y="36" fill="#f472b6" font-family="monospace" font-size="15" font-weight="bold"{GT}🌌 V1Q COMPUTED 2400x2400 MANDELBROT QUANTUM FIELD (CHECKSUM: {f_crc:012X}){LT}/text{GT}
  {"".join(rects)}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v1q-fractal-quantum-art.svg"), "w", encoding="utf-8").write(f_svg)

# Promote V1Q at top of README.md
rp = os.path.join(REPO_DIR, "README.md")
rm = open(rp, "r", encoding="utf-8").read()
rm = re.sub(r'<!-- V1T-TRILLION-START -->.*?<!-- V1T-TRILLION-END -->\s*', '', rm, flags=re.S)
v1q_top = f'''<!-- V1Q-QUADRILLION-START -->
<p align="center">
  <a href="{PORT}"><img src="assets/v1q-quadrillion-monolith.svg" width="100%" alt="ARNABX V1Q Quadrillion Omega"/></a>
</p>
<p align="center">
  <a href="{PORT}"><img src="assets/v1q-fractal-quantum-art.svg" width="100%" alt="V1Q Computed Mandelbrot Quantum Field"/></a>
</p>
<p align="center">
  <img src="assets/v1t-hourly-heatmap.svg" width="100%" alt="24-Hour Commit Velocity Matrix"/>
</p>
<!-- V1Q-QUADRILLION-END -->'''

if "<!-- V1Q-QUADRILLION-START -->" in rm:
    rm = re.sub(r'<!-- V1Q-QUADRILLION-START -->.*?<!-- V1Q-QUADRILLION-END -->', v1q_top, rm, flags=re.S)
else:
    rm = v1q_top + "\n\n" + rm
open(rp, "w", encoding="utf-8").write(rm)

print(f"=== [V1Q QUADRILLION COMPLETE] Finished in {mins} mins (Zero Sleep!) ===", flush=True)
