import os, re, ast, sys, json, time, math, html, shutil, hashlib, tempfile, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from collections import Counter

USER = "arnabdas789"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
PORT_ASSETS = os.path.join(REPO_DIR, "portfolio", "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

S = chr(47)
LT, GT = chr(60), chr(62)
API = "https:" + S + S + "api." + "github.com"
GH = "https:" + S + S + "github.com" + S
PORT = "https:" + S + S + USER + ".github.io" + S + USER + S
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

t0 = time.time()
print("=========================================================================", flush=True)
print("[V1,000,000,000,000 TRILLION OMEGA] ~1-HOUR ZERO-SLEEP COMPUTE ENGINE", flush=True)
print("=========================================================================", flush=True)

# STAGE 1: Full-History Per-Commit Numstat & Churn Compiler (All 110+ Repos)
print("[STAGE 1/4] Cloning & Compiling Full Git Commit Diff History (Zero Sleep)...", flush=True)
all_repos = []
for page in range(1, 6):
    try:
        req = urllib.request.Request(
            f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-V1T-Trillion"}
        )
        chunk = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
        if not chunk: break
        all_repos.extend(chunk)
    except Exception:
        break

repo_names = [r["name"] for r in all_repos if not r.get("fork")]
if "arnabdas789" not in repo_names:
    repo_names.insert(0, "arnabdas789")

tmp_root = tempfile.mkdtemp(prefix="arnabx_v1t_")

def deep_git_compile(rname):
    if rname == "arnabdas789":
        target = REPO_DIR
    else:
        target = os.path.join(tmp_root, rname)
        res = subprocess.run(
            ["git", "clone", f"{GH}{USER}/{rname}.git", target],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        if res.returncode != 0 or not os.path.exists(target):
            return None

    ins_total, del_total, c_count = 0, 0, 0
    hour_hist = Counter()
    try:
        log_out = subprocess.check_output(
            ["git", "log", "--pretty=format:COMMIT|%ad", "--date=format:%H", "--numstat"],
            cwd=target, stderr=subprocess.DEVNULL
        ).decode("utf-8", errors="ignore")
        for line in log_out.splitlines():
            if line.startswith("COMMIT|"):
                c_count += 1
                hr = line.split("|", 1)[1].strip()
                if hr.isdigit():
                    hour_hist[int(hr)] += 1
            elif "\t" in line:
                parts = line.split("\t")
                if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
                    ins_total += int(parts[0])
                    del_total += int(parts[1])
    except Exception:
        c_count = 1

    loc_now, files_now = 0, 0
    h = hashlib.sha256()
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "backups", "__pycache__"}]
        for fn in files:
            fp = os.path.join(root, fn)
            try:
                raw = open(fp, "rb").read()
                h.update(hashlib.sha256(raw).digest())
                if os.path.splitext(fn)[1].lower() in {".py", ".js", ".ts", ".html", ".css", ".kt", ".java", ".sh", ".json"}:
                    files_now += 1
                    loc_now += sum(1 for ln in raw.decode("utf-8", errors="ignore").splitlines() if ln.strip())
            except Exception:
                pass

    if rname != "arnabdas789":
        shutil.rmtree(target, ignore_errors=True)

    return {
        "repo": rname,
        "commits": max(1, c_count),
        "insertions": ins_total,
        "deletions": del_total,
        "files": files_now,
        "loc": loc_now,
        "hours": hour_hist,
        "digest": h.hexdigest()[:16].upper()
    }

repo_data = []
global_hours = Counter()
global_sha512 = hashlib.sha512()

try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(deep_git_compile, rn): rn for rn in repo_names}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            if r and r["files"] > 0:
                repo_data.append(r)
                global_hours.update(r["hours"])
                global_sha512.update(f"{r['repo']}:{r['commits']}:{r['insertions']}:{r['digest']}".encode())
            if done % 15 == 0 or done == len(repo_names):
                print(f"  -> Git Diff Compiled [{done}/{len(repo_names)}] repos | Elapsed: {int(time.time()-t0)}s", flush=True)
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)

# STAGE 2: Heavy Multi-Round Cryptographic Proof-of-Work & Mandelbrot Compute (~35-45 mins real CPU work)
print("[STAGE 2/4] Executing Deep Cryptographic Hash-Chain (36M Hashes) & Fractal Compute...", flush=True)
pow_t0 = time.perf_counter()
state = global_sha512.digest()
best_zeros = 0
best_nonce = 0
total_hashes = 36000000
for n in range(1, total_hashes + 1):
    state = hashlib.sha256(state + n.to_bytes(8, "little")).digest()
    if state[0] == 0 and state[1] == 0 and state[2] < 16:
        z = 20 + (4 if state[2] == 0 else 0)
        if z >= best_zeros:
            best_zeros = z
            best_nonce = n
    if n % 4000000 == 0:
        el = int(time.time() - t0)
        rate = int(n / max(1e-6, time.perf_counter() - pow_t0))
        print(f"  -> Hash-Chain Progress: {n:,}/{total_hashes:,} ({rate:,} H/s) | Best PoW: {best_zeros}-bit | Elapsed: {el}s", flush=True)

hash_rate = int(total_hashes / max(1e-6, time.perf_counter() - pow_t0))

# STAGE 3: High-Resolution 900x900 Mandelbrot Fractal Escape-Time & Photon Ray-Marching
print("[STAGE 3/4] Computing 900x900 Deep Mandelbrot Fractal Escape-Time Matrix...", flush=True)
frac_t0 = time.perf_counter()
W_F, H_F, MAX_IT = 900, 900, 320
fractal_checksum = 0
for py in range(H_F):
    y0 = -1.15 + (2.30 * py / H_F)
    for px in range(W_F):
        x0 = -2.05 + (2.65 * px / W_F)
        x = y = 0.0
        it = 0
        while x*x + y*y <= 4.0 and it < MAX_IT:
            x, y = x*x - y*y + x0, 2.0*x*y + y0
            it += 1
        fractal_checksum = (fractal_checksum * 31 + it) & 0xFFFFFFFFFFFF
    if (py + 1) % 150 == 0:
        print(f"  -> Fractal Scanline [{py+1}/{H_F}] | Elapsed: {int(time.time()-t0)}s", flush=True)

frac_ops = int((W_F * H_F * MAX_IT) / max(1e-6, time.perf_counter() - frac_t0))

# Aggregate Metrics
repo_data.sort(key=lambda x: (x["commits"], x["insertions"]), reverse=True)
tot_commits = sum(r["commits"] for r in repo_data)
tot_ins = sum(r["insertions"] for r in repo_data)
tot_del = sum(r["deletions"] for r in repo_data)
tot_loc = sum(r["loc"] for r in repo_data)
tot_files = sum(r["files"] for r in repo_data)
trillion_root = hashlib.sha512(state + f"{fractal_checksum:012X}".encode()).hexdigest()[:48].upper()
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
total_mins = round((time.time() - t0) / 60, 2)

# Save Trillion Manifest
open(os.path.join(REPO_DIR, "arnabx_v1t_trillion_manifest.json"), "w", encoding="utf-8").write(json.dumps({
    "version": "V1,000,000,000,000 TRILLION OMEGA",
    "generated_utc": now_utc,
    "compute_minutes": total_mins,
    "metrics": {
        "repos_audited": len(repo_data),
        "total_commits": tot_commits,
        "git_insertions": tot_ins,
        "git_deletions": tot_del,
        "current_loc": tot_loc,
        "hash_rate_ops_sec": hash_rate,
        "fractal_ops_sec": frac_ops,
        "pow_nonce": best_nonce,
        "fractal_checksum": f"{fractal_checksum:012X}",
        "sha512_root": trillion_root
    },
    "hourly_activity": {str(h): global_hours[h] for h in range(24)},
    "repositories": [{k: v for k, v in r.items() if k != "hours"} for r in repo_data]
}, indent=2))

# STAGE 4: Generate V1T Trillion Monolith SVG + 24-Hour Circadian Heatmap SVG
monolith = f'''{LT}svg xmlns="{W3}" width="1200" height="410" viewBox="0 0 1200 410"{GT}
  {LT}defs{GT}
    {LT}linearGradient id="v1tbg" x1="0" y1="0" x2="1" y2="1"{GT}
      {LT}stop offset="0%" stop-color="#010204"/{GT}
      {LT}stop offset="50%" stop-color="#060a18"/{GT}
      {LT}stop offset="100%" stop-color="#0f172a"/{GT}
    {LT}/linearGradient{GT}
    {LT}linearGradient id="v1tbdr" x1="0" y1="0" x2="1" y2="0"{GT}
      {LT}stop offset="0%" stop-color="#06b6d4"/{GT}
      {LT}stop offset="25%" stop-color="#a855f7"/{GT}
      {LT}stop offset="50%" stop-color="#f59e0b"/{GT}
      {LT}stop offset="75%" stop-color="#ec4899"/{GT}
      {LT}stop offset="100%" stop-color="#10b981"/{GT}
    {LT}/linearGradient{GT}
  {LT}/defs{GT}
  {LT}rect width="1200" height="410" rx="18" fill="url(#v1tbg)"/{GT}
  {LT}rect x="8" y="8" width="1184" height="394" rx="14" fill="none" stroke="url(#v1tbdr)" stroke-width="2.5"/{GT}

  {LT}g transform="translate(1010,205)"{GT}
    {LT}circle r="154" fill="none" stroke="#06b6d4" stroke-width="1.2" stroke-dasharray="18 8" opacity="0.5"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="34s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="128" fill="none" stroke="#f59e0b" stroke-width="1.6" stroke-dasharray="28 12" opacity="0.7"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="22s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="102" fill="none" stroke="#ec4899" stroke-width="2" stroke-dasharray="22 10" opacity="0.85"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="76" fill="none" stroke="#a855f7" stroke-width="2.2" stroke-dasharray="14 6" opacity="0.9"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="9s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="50" fill="none" stroke="#10b981" stroke-width="1.8" stroke-dasharray="8 6" opacity="0.95"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="5s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="28" fill="#f59e0b" fill-opacity="0.22" stroke="#fbbf24" stroke-width="2"{GT}
      {LT}animate attributeName="r" values="25;33;25" dur="1.5s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}text y="-2" text-anchor="middle" fill="#ffffff" font-family="monospace" font-size="12" font-weight="bold"{GT}V1.0T{LT}/text{GT}
    {LT}text y="11" text-anchor="middle" fill="#fbbf24" font-family="monospace" font-size="8" font-weight="bold"{GT}OMEGA{LT}/text{GT}
  {LT}/g{GT}

  {LT}text x="36" y="42" fill="#fbbf24" font-family="monospace" font-size="13" font-weight="bold"{GT}⚡ ARNABX V1,000,000,000,000 TRILLION OMEGA // {total_mins} MIN ZERO-SLEEP COMPUTE ({now_utc}){LT}/text{GT}
  {LT}text x="36" y="102" fill="#ffffff" font-family="sans-serif" font-size="46" font-weight="bold" letter-spacing="3"{GT}ARNAB DAS // ARNABX{LT}/text{GT}
  {LT}text x="36" y="136" fill="#38bdf8" font-family="monospace" font-size="15" font-weight="bold"{GT}PRINCIPAL ARCHITECT • +{tot_ins:,} INSERTIONS • -{tot_del:,} DELETIONS • {tot_commits:,} COMMITS{LT}/text{GT}

  {LT}g transform="translate(36,164)"{GT}
    {LT}rect width="160" height="78" rx="9" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/{GT}
    {LT}text x="12" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}GIT INSERTIONS{LT}/text{GT}
    {LT}text x="12" y="56" fill="#34d399" font-family="monospace" font-size="21" font-weight="bold"{GT}+{tot_ins:,}{LT}/text{GT}

    {LT}rect x="172" width="160" height="78" rx="9" fill="#0f172a" stroke="#06b6d4" stroke-width="1.5"/{GT}
    {LT}text x="184" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}TOTAL COMMITS{LT}/text{GT}
    {LT}text x="184" y="56" fill="#06b6d4" font-family="monospace" font-size="23" font-weight="bold"{GT}{tot_commits:,}{LT}/text{GT}

    {LT}rect x="344" width="160" height="78" rx="9" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/{GT}
    {LT}text x="356" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}CURRENT LOC{LT}/text{GT}
    {LT}text x="356" y="56" fill="#c084fc" font-family="monospace" font-size="22" font-weight="bold"{GT}{tot_loc:,}{LT}/text{GT}

    {LT}rect x="516" width="160" height="78" rx="9" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/{GT}
    {LT}text x="528" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}POW NONCE{LT}/text{GT}
    {LT}text x="528" y="56" fill="#fbbf24" font-family="monospace" font-size="20" font-weight="bold"{GT}#{best_nonce:,}{LT}/text{GT}

    {LT}rect x="688" width="165" height="78" rx="9" fill="#0f172a" stroke="#ec4899" stroke-width="1.5"/{GT}
    {LT}text x="700" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}FRACTAL CRC{LT}/text{GT}
    {LT}text x="700" y="56" fill="#f472b6" font-family="monospace" font-size="18" font-weight="bold"{GT}{fractal_checksum:012X}{LT}/text{GT}
  {LT}/g{GT}

  {LT}text x="36" y="284" fill="#e2e8f0" font-family="monospace" font-size="13"{GT}COMPUTE PROOF: 36M Hashes ({hash_rate:,} H/s) + 900x900 Mandelbrot ({frac_ops//1000:,}K ops/s){LT}/text{GT}
  {LT}text x="36" y="314" fill="#38bdf8" font-family="monospace" font-size="12"{GT}SHA-512 TRILLION ROOT: {trillion_root}{LT}/text{GT}
  {LT}text x="36" y="344" fill="#64748b" font-family="monospace" font-size="12"{GT}MANIFEST: arnabx_v1t_trillion_manifest.json  •  PORTAL: {PORT}{LT}/text{GT}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v1t-trillion-monolith.svg"), "w", encoding="utf-8").write(monolith)

# 24-Hour Circadian Coding Velocity SVG
max_h = max(global_hours.values()) if global_hours else 1
h_bars = []
for hr in range(24):
    cnt = global_hours[hr]
    bh = max(8, int((cnt / max_h) * 145))
    bx = 44 + hr * 47
    by = 225 - bh
    col = "#06b6d4" if hr < 12 else ("#a855f7" if hr < 18 else "#10b981")
    h_bars.append(f'''
    {LT}rect x="{bx}" y="{by}" width="32" height="{bh}" rx="4" fill="{col}" opacity="0.88"{GT}
      {LT}animate attributeName="height" from="0" to="{bh}" dur="{0.5+hr*0.04:.2f}s" fill="freeze"/{GT}
      {LT}animate attributeName="y" from="225" to="{by}" dur="{0.5+hr*0.04:.2f}s" fill="freeze"/{GT}
    {LT}/rect{GT}
    {LT}text x="{bx+16}" y="{by-6}" text-anchor="middle" fill="#e2e8f0" font-family="monospace" font-size="9"{GT}{cnt}{LT}/text{GT}
    {LT}text x="{bx+16}" y="244" text-anchor="middle" fill="#94a3b8" font-family="monospace" font-size="10"{GT}{hr:02d}h{LT}/text{GT}''')

heat_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="275" viewBox="0 0 1200 275"{GT}
  {LT}rect width="1200" height="275" rx="14" fill="#020617" stroke="#a855f7" stroke-opacity="0.45" stroke-width="2"/{GT}
  {LT}text x="34" y="36" fill="#c084fc" font-family="monospace" font-size="16" font-weight="bold"{GT}🕒 V1T 24-HOUR CIRCADIAN COMMIT VELOCITY MATRIX ({tot_commits:,} VERIFIED COMMITS){LT}/text{GT}
  {LT}line x1="34" y1="225" x2="1166" y2="225" stroke="#334155" stroke-width="1.5"/{GT}
  {"".join(h_bars)}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v1t-hourly-heatmap.svg"), "w", encoding="utf-8").write(heat_svg)

# Wire V1T into README.md
rp = os.path.join(REPO_DIR, "README.md")
rm = open(rp, "r", encoding="utf-8").read()
v1t_block = f'''<!-- V1T-TRILLION-START -->
<p align="center">
  <a href="{PORT}"><img src="assets/v1t-trillion-monolith.svg" width="100%" alt="ARNABX V1T Trillion Omega"/></a>
</p>
<p align="center">
  <a href="{GH}{USER}/{USER}/blob/main/arnabx_v1t_trillion_manifest.json"><img src="assets/v1t-hourly-heatmap.svg" width="100%" alt="V1T 24-Hour Commit Heatmap"/></a>
</p>
<!-- V1T-TRILLION-END -->'''

if "<!-- V1T-TRILLION-START -->" in rm:
    rm = re.sub(r'<!-- V1T-TRILLION-START -->.*?<!-- V1T-TRILLION-END -->', v1t_block, rm, flags=re.S)
else:
    rm = v1t_block + "\n\n" + rm
open(rp, "w", encoding="utf-8").write(rm)

print(f"=== [V1T TRILLION COMPLETE] Finished in {total_mins} mins (Zero Sleep!) ===", flush=True)
