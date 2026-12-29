import os, re, ast, sys, json, time, math, html, shutil, hashlib, tempfile, subprocess, urllib.request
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
print("[STAGE 1/5 • V20B] FULL-HISTORY MULTI-REPO GIT & HALSTEAD COMPILER", flush=True)
print("=========================================================================", flush=True)

# 1. Heavy CPU Stress Benchmark (2M SHA-512 + 2D Wave PDE Solver)
b1 = time.perf_counter()
digest = b"ARNABX-V20B-SINGULARITY"
for _ in range(2000000):
    digest = hashlib.sha512(digest).digest()
sha_ops = int(2000000 / max(1e-6, time.perf_counter() - b1))

b2 = time.perf_counter()
N = 64
u = [[math.sin(i * 0.2) * math.cos(j * 0.2) for j in range(N)] for i in range(N)]
u_prev = [row[:] for row in u]
for _ in range(180):
    u_next = [[0.0] * N for _ in range(N)]
    for i in range(1, N - 1):
        for j in range(1, N - 1):
            lap = u[i+1][j] + u[i-1][j] + u[i][j+1] + u[i][j-1] - 4.0 * u[i][j]
            u_next[i][j] = 1.98 * u[i][j] - 0.98 * u_prev[i][j] + 0.12 * lap
    u_prev, u = u, u_next
pde_ops = int((180 * N * N) / max(1e-6, time.perf_counter() - b2))
print(f"  -> CPU Benchmarks: SHA-512 {sha_ops:,} ops/s | 2D Wave PDE {pde_ops:,} cells/s", flush=True)

# 2. Fetch All Repositories & Full-History Clone + AST/Halstead Scan
all_repos = []
for page in range(1, 6):
    try:
        req = urllib.request.Request(
            f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-V20B-Compiler"}
        )
        chunk = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
        if not chunk: break
        all_repos.extend(chunk)
    except Exception:
        break

repo_names = [r["name"] for r in all_repos if not r.get("fork")]
if "arnabdas789" not in repo_names:
    repo_names.insert(0, "arnabdas789")

EXT_MAP = {
    ".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
    ".html": "HTML5", ".css": "CSS3", ".kt": "Kotlin", ".java": "Java", ".sh": "Shell", ".json": "JSON"
}

tmp_root = tempfile.mkdtemp(prefix="arnabx_v20b_")

def compile_repo(rname):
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

    try:
        c_cnt = int(subprocess.check_output(["git", "rev-list", "--count", "HEAD"], cwd=target, stderr=subprocess.DEVNULL).decode().strip())
    except Exception:
        c_cnt = 1

    loc_sum, file_sum, sym_sum, halstead_vol = 0, 0, 0, 0.0
    langs = Counter()
    h = hashlib.sha256()

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "backups", "__pycache__"}]
        for fn in files:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in EXT_MAP:
                continue
            fp = os.path.join(root, fn)
            try:
                raw = open(fp, "rb").read()
                h.update(hashlib.sha256(raw).digest())
                txt = raw.decode("utf-8", errors="ignore")
                loc = sum(1 for ln in txt.splitlines() if ln.strip())
                tokens = re.findall(r'[A-Za-z_]\w*|\d+|[^\s\w]', txt)
                n_tot = max(1, len(tokens))
                n_uniq = max(2, len(set(tokens)))
                halstead_vol += n_tot * math.log2(n_uniq)
                loc_sum += loc
                file_sum += 1
                langs[EXT_MAP[ext]] += loc

                if ext == ".py":
                    try:
                        tree = ast.parse(txt)
                        sym_sum += sum(1 for nd in ast.walk(tree) if isinstance(nd, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)))
                    except Exception:
                        pass
                else:
                    sym_sum += len(re.findall(r'\b(?:function|class|fun|const|let|=>)\b', txt))
            except Exception:
                pass

    if rname != "arnabdas789":
        shutil.rmtree(target, ignore_errors=True)

    return {
        "repo": rname,
        "commits": c_cnt,
        "files": file_sum,
        "loc": loc_sum,
        "symbols": sym_sum,
        "halstead": round(halstead_vol, 1),
        "langs": langs,
        "digest": h.hexdigest()[:16].upper()
    }

results = []
ext_loc = Counter()
global_sha = hashlib.sha512()

try:
    with ThreadPoolExecutor(max_workers=6) as pool:
        futs = {pool.submit(compile_repo, rn): rn for rn in repo_names}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            if r and r["files"] > 0:
                results.append(r)
                ext_loc.update(r["langs"])
                global_sha.update(f"{r['repo']}:{r['commits']}:{r['digest']}".encode())
            if done % 15 == 0 or done == len(repo_names):
                print(f"  -> Full-History Compiled [{done}/{len(repo_names)}] repos | Elapsed: {int(time.time()-t0)}s", flush=True)
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)

results.sort(key=lambda x: (x["commits"], x["loc"]), reverse=True)
tot_commits = sum(r["commits"] for r in results)
tot_loc = sum(r["loc"] for r in results)
tot_files = sum(r["files"] for r in results)
tot_syms = sum(r["symbols"] for r in results)
tot_halstead = int(sum(r["halstead"] for r in results))
merkle_root = global_sha.hexdigest()[:44].upper()
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
elapsed = round(time.time() - t0, 2)

manifest = {
    "version": "V20,000,000,000 OMEGA INFINITY",
    "generated_utc": now_utc,
    "elapsed_sec": elapsed,
    "metrics": {
        "repos_compiled": len(results),
        "ecosystem_total_commits": tot_commits,
        "ecosystem_total_loc": tot_loc,
        "ecosystem_total_files": tot_files,
        "ecosystem_ast_symbols": tot_syms,
        "halstead_volume": tot_halstead,
        "sha512_ops_sec": sha_ops,
        "pde_cells_sec": pde_ops,
        "sha512_root": merkle_root
    },
    "language_loc": dict(ext_loc.most_common(10)),
    "repositories": [{k: v for k, v in r.items() if k != "langs"} for r in results]
}
open(os.path.join(REPO_DIR, "arnabx_v20b_infinity_manifest.json"), "w", encoding="utf-8").write(json.dumps(manifest, indent=2))

# Generate V20B Infinity Monolith SVG + Commit Leaderboard SVG
monolith_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="400" viewBox="0 0 1200 400"{GT}
  {LT}defs{GT}
    {LT}linearGradient id="v20bg" x1="0" y1="0" x2="1" y2="1"{GT}
      {LT}stop offset="0%" stop-color="#010205"/{GT}
      {LT}stop offset="50%" stop-color="#060b19"/{GT}
      {LT}stop offset="100%" stop-color="#0e162e"/{GT}
    {LT}/linearGradient{GT}
    {LT}linearGradient id="v20bdr" x1="0" y1="0" x2="1" y2="0"{GT}
      {LT}stop offset="0%" stop-color="#06b6d4"/{GT}
      {LT}stop offset="25%" stop-color="#a855f7"/{GT}
      {LT}stop offset="50%" stop-color="#f59e0b"/{GT}
      {LT}stop offset="75%" stop-color="#ec4899"/{GT}
      {LT}stop offset="100%" stop-color="#10b981"/{GT}
    {LT}/linearGradient{GT}
    {LT}pattern id="v20grid" width="24" height="24" patternUnits="userSpaceOnUse"{GT}
      {LT}path d="M 24 0 L 0 0 0 24" fill="none" stroke="#38bdf8" stroke-opacity="0.08" stroke-width="1"/{GT}
    {LT}/pattern{GT}
  {LT}/defs{GT}
  {LT}rect width="1200" height="400" rx="18" fill="url(#v20bg)"/{GT}
  {LT}rect width="1200" height="400" rx="18" fill="url(#v20grid)"/{GT}
  {LT}rect x="8" y="8" width="1184" height="384" rx="14" fill="none" stroke="url(#v20bdr)" stroke-width="2.5"/{GT}

  {LT}g transform="translate(1010,200)"{GT}
    {LT}circle r="150" fill="none" stroke="#06b6d4" stroke-width="1.2" stroke-dasharray="18 8" opacity="0.55"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="30s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="120" fill="none" stroke="#f59e0b" stroke-width="1.8" stroke-dasharray="30 12" opacity="0.75"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="20s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="90" fill="none" stroke="#ec4899" stroke-width="2" stroke-dasharray="22 10" opacity="0.85"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="13s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="60" fill="none" stroke="#a855f7" stroke-width="2.2" stroke-dasharray="14 6" opacity="0.95"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="8s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="32" fill="#06b6d4" fill-opacity="0.22" stroke="#38bdf8" stroke-width="2"{GT}
      {LT}animate attributeName="r" values="28;36;28" dur="1.6s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}text y="-2" text-anchor="middle" fill="#ffffff" font-family="monospace" font-size="12" font-weight="bold"{GT}V20B{LT}/text{GT}
    {LT}text y="11" text-anchor="middle" fill="#38bdf8" font-family="monospace" font-size="8" font-weight="bold"{GT}OMEGA{LT}/text{GT}
  {LT}/g{GT}

  {LT}circle cx="38" cy="38" r="6" fill="#10b981"{GT}
    {LT}animate attributeName="opacity" values="1;0.15;1" dur="0.8s" repeatCount="indefinite"/{GT}
  {LT}/circle{GT}
  {LT}text x="54" y="43" fill="#34d399" font-family="monospace" font-size="13" font-weight="bold"{GT}ARNABX V20,000,000,000 OMEGA INFINITY // FULL-HISTORY GIT COMPILER ({now_utc}){LT}/text{GT}

  {LT}text x="36" y="102" fill="#ffffff" font-family="sans-serif" font-size="46" font-weight="bold" letter-spacing="3"{GT}ARNAB DAS // ARNABX{LT}/text{GT}
  {LT}text x="36" y="136" fill="#fbbf24" font-family="monospace" font-size="15" font-weight="bold"{GT}PRINCIPAL ARCHITECT • {tot_commits:,} ECOSYSTEM COMMITS • {tot_loc:,} LOC • {len(results)} REPOS{LT}/text{GT}

  {LT}g transform="translate(36,164)"{GT}
    {LT}rect width="160" height="78" rx="9" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/{GT}
    {LT}text x="12" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}TOTAL COMMITS{LT}/text{GT}
    {LT}text x="12" y="56" fill="#34d399" font-family="monospace" font-size="23" font-weight="bold"{GT}{tot_commits:,}{LT}/text{GT}

    {LT}rect x="172" width="160" height="78" rx="9" fill="#0f172a" stroke="#06b6d4" stroke-width="1.5"/{GT}
    {LT}text x="184" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}VERIFIED LOC{LT}/text{GT}
    {LT}text x="184" y="56" fill="#06b6d4" font-family="monospace" font-size="22" font-weight="bold"{GT}{tot_loc:,}{LT}/text{GT}

    {LT}rect x="344" width="160" height="78" rx="9" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/{GT}
    {LT}text x="356" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}HALSTEAD VOL{LT}/text{GT}
    {LT}text x="356" y="56" fill="#c084fc" font-family="monospace" font-size="21" font-weight="bold"{GT}{tot_halstead//1000:,}K{LT}/text{GT}

    {LT}rect x="516" width="160" height="78" rx="9" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/{GT}
    {LT}text x="528" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}SHA-512 OPS/S{LT}/text{GT}
    {LT}text x="528" y="56" fill="#fbbf24" font-family="monospace" font-size="21" font-weight="bold"{GT}{sha_ops//1000:,}K/s{LT}/text{GT}

    {LT}rect x="688" width="165" height="78" rx="9" fill="#0f172a" stroke="#ec4899" stroke-width="1.5"/{GT}
    {LT}text x="700" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}2D WAVE PDE{LT}/text{GT}
    {LT}text x="700" y="56" fill="#f472b6" font-family="monospace" font-size="21" font-weight="bold"{GT}{pde_ops//1000:,}K/s{LT}/text{GT}
  {LT}/g{GT}

  {LT}text x="36" y="282" fill="#e2e8f0" font-family="monospace" font-size="13"{GT}MANIFEST: arnabx_v20b_infinity_manifest.json ({len(results)} Full-History Repos in {elapsed}s){LT}/text{GT}
  {LT}text x="36" y="312" fill="#38bdf8" font-family="monospace" font-size="12"{GT}SHA-512 GLOBAL MERKLE: {merkle_root}{LT}/text{GT}
  {LT}text x="36" y="342" fill="#64748b" font-family="monospace" font-size="12"{GT}LIVE PORTAL: {PORT}  •  AST SYMBOLS: {tot_syms:,}  •  ZERO-SLEEP COMPILER{LT}/text{GT}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v20b-infinity-monolith.svg"), "w", encoding="utf-8").write(monolith_svg)

# Commit Leaderboard SVG (Top 10 Repositories by Total Git Commits)
top10_c = results[:10]
max_c = top10_c[0]["commits"] if top10_c else 1
c_rows = []
c_pal = ["#10b981", "#06b6d4", "#a855f7", "#f59e0b", "#ec4899"]
for idx, it in enumerate(top10_c):
    y = 62 + idx * 24
    w = max(28, int((it["commits"] / max_c) * 650))
    col = c_pal[idx % len(c_pal)]
    c_rows.append(f'''
    {LT}text x="34" y="{y+14}" fill="#e2e8f0" font-family="monospace" font-size="12" font-weight="bold"{GT}#{idx+1:02d} {html.escape(it['repo'][:24])}{LT}/text{GT}
    {LT}rect x="290" y="{y+2}" width="650" height="15" rx="4" fill="#0f172a"/{GT}
    {LT}rect x="290" y="{y+2}" width="{w}" height="15" rx="4" fill="{col}" opacity="0.9"{GT}
      {LT}animate attributeName="width" from="0" to="{w}" dur="{0.6+idx*0.08:.2f}s" fill="freeze"/{GT}
    {LT}/rect{GT}
    {LT}text x="1165" y="{y+14}" text-anchor="end" fill="{col}" font-family="monospace" font-size="12" font-weight="bold"{GT}{it['commits']:,} commits • {it['loc']:,} LOC{LT}/text{GT}''')

lb_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="320" viewBox="0 0 1200 320"{GT}
  {LT}rect width="1200" height="320" rx="14" fill="#020617" stroke="#10b981" stroke-opacity="0.45" stroke-width="2"/{GT}
  {LT}text x="34" y="36" fill="#34d399" font-family="monospace" font-size="16" font-weight="bold"{GT}🏆 V20B FULL-HISTORY COMMIT LEADERBOARD ({tot_commits:,} TOTAL ECOSYSTEM COMMITS){LT}/text{GT}
  {"".join(c_rows)}
{LT}/svg{GT}'''
open(os.path.join(ASSETS_DIR, "v20b-commit-leaderboard.svg"), "w", encoding="utf-8").write(lb_svg)

# Wire V20B at top of README.md
readme_p = os.path.join(REPO_DIR, "README.md")
rm = open(readme_p, "r", encoding="utf-8").read()
for old_m in ["V1B-TITANIUM", "V50M-COSMIC"]:
    rm = re.sub(rf'<!-- {old_m}-START -->.*?<!-- {old_m}-END -->\s*', '', rm, flags=re.S)

v20b_top = f'''<!-- V20B-INFINITY-START -->
<p align="center">
  <a href="{PORT}"><img src="assets/v20b-infinity-monolith.svg" width="100%" alt="ARNABX V20B Infinity Monolith"/></a>
</p>
<p align="center">
  <a href="{GH}{USER}/{USER}/blob/main/arnabx_v20b_infinity_manifest.json"><img src="assets/v20b-commit-leaderboard.svg" width="100%" alt="V20B Full-History Commit Leaderboard"/></a>
</p>
<p align="center">
  <img src="assets/v1b-isometric-cityscape.svg" width="100%" alt="V1B Ecosystem Code Skyline"/>
</p>
<p align="center">
  <img src="assets/v10m-neural-radar.svg" width="100%" alt="Multi-Domain Radar"/>
</p>
<!-- V20B-INFINITY-END -->'''

if "<!-- V20B-INFINITY-START -->" in rm:
    rm = re.sub(r'<!-- V20B-INFINITY-START -->.*?<!-- V20B-INFINITY-END -->', v20b_top, rm, flags=re.S)
else:
    rm = v20b_top + "\n\n" + rm
open(readme_p, "w", encoding="utf-8").write(rm)

print(f"=== [STAGE 1 COMPLETE] {len(results)} Repos | {tot_commits:,} Total Commits | {tot_loc:,} LOC | {elapsed}s ===", flush=True)
