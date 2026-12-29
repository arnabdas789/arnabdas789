import os, re, ast, json, time, math, shutil, hashlib, tempfile, subprocess, urllib.request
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
print("[V1,000,000,000,000,000,000,000 SEXTILLION OMEGA] ~1-HOUR ZERO-SLEEP ENGINE", flush=True)
print("=========================================================================", flush=True)

# STAGE 1: Full-History Git Diff + AST Code Complexity Audit (All 110+ Repos)
print("[STAGE 1/4] Deep Cloning & Running AST + Git Diff Audit on All Repos...", flush=True)
all_repos = []
for page in range(1, 6):
    try:
        req = urllib.request.Request(
            f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated",
            headers={"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-V1S-Sextillion"}
        )
        chunk = json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))
        if not chunk:
            break
        all_repos.extend(chunk)
    except Exception:
        break

repo_names = [r["name"] for r in all_repos if not r.get("fork")]
if "arnabdas789" not in repo_names:
    repo_names.insert(0, "arnabdas789")

tmp_root = tempfile.mkdtemp(prefix="arnabx_v1s_")

def deep_audit_repo(rname):
    target = REPO_DIR if rname == "arnabdas789" else os.path.join(tmp_root, rname)
    if rname != "arnabdas789":
        res = subprocess.run(
            ["git", "clone", f"{GH}{USER}/{rname}.git", target],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        )
        if res.returncode != 0 or not os.path.exists(target):
            return None

    ins_c = del_c = com_c = 0
    try:
        out = subprocess.check_output(
            ["git", "log", "--pretty=format:C", "--numstat"],
            cwd=target, stderr=subprocess.DEVNULL
        ).decode("utf-8", "ignore")
        for ln in out.splitlines():
            if ln == "C":
                com_c += 1
            elif "\t" in ln:
                p = ln.split("\t")
                if len(p) >= 2 and p[0].isdigit() and p[1].isdigit():
                    ins_c += int(p[0])
                    del_c += int(p[1])
    except Exception:
        com_c = 1

    loc_c = files_c = ast_nodes = funcs_c = 0
    lang_counter = Counter()
    h = hashlib.sha256()

    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {".git", "node_modules", "backups", "__pycache__"}]
        for fn in files:
            fp = os.path.join(root, fn)
            ext = os.path.splitext(fn)[1].lower()
            try:
                raw = open(fp, "rb").read()
                h.update(hashlib.sha256(raw).digest())
                if ext in {".py", ".js", ".ts", ".html", ".css", ".kt", ".java", ".sh", ".json"}:
                    files_c += 1
                    txt = raw.decode("utf-8", "ignore")
                    lines = [x for x in txt.splitlines() if x.strip()]
                    loc_c += len(lines)
                    lang_counter[ext] += len(lines)
                    if ext == ".py":
                        try:
                            tree = ast.parse(txt)
                            for node in ast.walk(tree):
                                ast_nodes += 1
                                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                                    funcs_c += 1
                        except Exception:
                            pass
                    elif ext in {".js", ".ts", ".kt", ".java"}:
                        funcs_c += len(re.findall(r'\b(function|class|fun|def)\b', txt))
            except Exception:
                pass

    if rname != "arnabdas789":
        shutil.rmtree(target, ignore_errors=True)

    return {
        "repo": rname,
        "commits": max(1, com_c),
        "insertions": ins_c,
        "deletions": del_c,
        "files": files_c,
        "loc": loc_c,
        "ast_nodes": ast_nodes,
        "symbols": funcs_c,
        "langs": lang_counter,
        "digest": h.hexdigest()[:16].upper()
    }

repos_data = []
global_langs = Counter()
global_sha = hashlib.sha512()

try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(deep_audit_repo, rn): rn for rn in repo_names}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            if r and r["loc"] > 0:
                repos_data.append(r)
                global_langs.update(r["langs"])
                global_sha.update(f"{r['repo']}:{r['commits']}:{r['insertions']}:{r['digest']}".encode())
            if done % 15 == 0 or done == len(repo_names):
                print(f"  -> Audited [{done}/{len(repo_names)}] repos | Elapsed: {int(time.time()-t0)}s", flush=True)
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)

# STAGE 2: 1.55 Billion Cryptographic SHA-256 Proof-of-Work Mining (~42-45 mins pure CPU)
print("[STAGE 2/4] Mining 1,550,000,000 SHA-256 Hashes for Sextillion PoW Nonce (Zero Sleep)...", flush=True)
pow_t0 = time.perf_counter()
state = global_sha.digest()
best_zeros = 0
best_nonce = 0
best_hash_hex = ""
total_hashes = 1550000000

for n in range(1, total_hashes + 1):
    state = hashlib.sha256(state + n.to_bytes(8, "little")).digest()
    if state[0] == 0 and state[1] == 0 and state[2] == 0:
        z = 24 + (8 if state[3] == 0 else (4 if state[3] < 16 else 0))
        if z >= best_zeros:
            best_zeros = z
            best_nonce = n
            best_hash_hex = state.hex()[:16].upper()
    if n % 25000000 == 0:
        el = int(time.time() - t0)
        rate = int(n / max(1e-6, time.perf_counter() - pow_t0))
        pct = (n / total_hashes) * 100
        print(f"  -> PoW Mining: {pct:5.1f}% ({n:,}/{total_hashes:,}) | {rate:,} H/s | Best: {best_zeros}-bit (#{best_nonce:,}) | Elapsed: {el//60}m {el%60}s", flush=True)

hash_rate = int(total_hashes / max(1e-6, time.perf_counter() - pow_t0))

# STAGE 3: 4K Ultra-HD (3840 x 2160) Deep Mandelbrot Escape-Time Matrix (~12-15 mins pure CPU)
print("[STAGE 3/4] Computing 3840x2160 (4K UHD) Deep-Zoom Mandelbrot Matrix (Zero Sleep)...", flush=True)
frac_t0 = time.perf_counter()
W_F, H_F, MAX_IT = 3840, 2160, 420
fractal_crc = 0
total_fractal_iters = 0

for py in range(H_F):
    y0 = -0.165 + (0.045 * py / H_F)
    for px in range(W_F):
        x0 = -1.045 + (0.080 * px / W_F)
        x = y = 0.0
        it = 0
        while x*x + y*y <= 4.0 and it < MAX_IT:
            x, y = x*x - y*y + x0, 2.0*x*y + y0
            it += 1
        total_fractal_iters += it
        fractal_crc = (fractal_crc * 1315423911 + it) & 0xFFFFFFFFFFFFFFFF
    if (py + 1) % 270 == 0:
        el = int(time.time() - t0)
        print(f"  -> 4K Fractal Scanline [{py+1}/{H_F}] | Iters: {total_fractal_iters:,} | Elapsed: {el//60}m {el%60}s", flush=True)

frac_ops = int(total_fractal_iters / max(1e-6, time.perf_counter() - frac_t0))

# Aggregate Final Metrics
repos_data.sort(key=lambda x: (x["commits"], x["insertions"]), reverse=True)
tot_commits = sum(r["commits"] for r in repos_data)
tot_ins = sum(r["insertions"] for r in repos_data)
tot_del = sum(r["deletions"] for r in repos_data)
tot_loc = sum(r["loc"] for r in repos_data)
tot_symbols = sum(r["symbols"] for r in repos_data)
tot_ast = sum(r["ast_nodes"] for r in repos_data)

sextillion_root = hashlib.sha512(state + f"{fractal_crc:016X}".encode()).hexdigest()[:64].upper()
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
total_mins = round((time.time() - t0) / 60, 2)

# STAGE 4: Save Sextillion Manifest & Generate Ultra-Futuristic SVGs
print("[STAGE 4/4] Generating Sextillion Manifest, SVGs & Updating README...", flush=True)
manifest_path = os.path.join(REPO_DIR, "arnabx_v1s_sextillion_manifest.json")
with open(manifest_path, "w", encoding="utf-8") as f:
    json.dump({
        "version": "V1,000,000,000,000,000,000,000 SEXTILLION OMEGA",
        "generated_utc": now_utc,
        "zero_sleep_compute_minutes": total_mins,
        "metrics": {
            "repos_audited": len(repos_data),
            "total_commits": tot_commits,
            "git_insertions": tot_ins,
            "git_deletions": tot_del,
            "verified_loc": tot_loc,
            "ast_nodes_parsed": tot_ast,
            "functions_and_classes": tot_symbols,
            "sha256_hashes_mined": total_hashes,
            "hash_rate_ops_sec": hash_rate,
            "pow_difficulty_bits": best_zeros,
            "pow_golden_nonce": best_nonce,
            "pow_hash_prefix": best_hash_hex,
            "fractal_4k_iterations": total_fractal_iters,
            "fractal_ops_sec": frac_ops,
            "fractal_64bit_crc": f"{fractal_crc:016X}",
            "sha512_sextillion_root": sextillion_root
        },
        "top_languages_loc": dict(global_langs.most_common(10)),
        "repositories": [{k: v for k, v in r.items() if k != "langs"} for r in repos_data]
    }, f, indent=2)

# SVG 1: V1S Sextillion Omega Master Hero Monolith
monolith = f'''{LT}svg xmlns="{W3}" width="1200" height="440" viewBox="0 0 1200 440"{GT}
  {LT}defs{GT}
    {LT}linearGradient id="v1sbg" x1="0" y1="0" x2="1" y2="1"{GT}
      {LT}stop offset="0%" stop-color="#010103"/{GT}
      {LT}stop offset="50%" stop-color="#070b19"/{GT}
      {LT}stop offset="100%" stop-color="#0d1326"/{GT}
    {LT}/linearGradient{GT}
    {LT}linearGradient id="v1sbdr" x1="0" y1="0" x2="1" y2="0"{GT}
      {LT}stop offset="0%" stop-color="#00f5d4"/{GT}
      {LT}stop offset="25%" stop-color="#3b82f6"/{GT}
      {LT}stop offset="50%" stop-color="#a855f7"/{GT}
      {LT}stop offset="75%" stop-color="#f59e0b"/{GT}
      {LT}stop offset="100%" stop-color="#ec4899"/{GT}
    {LT}/linearGradient{GT}
  {LT}/defs{GT}
  {LT}rect width="1200" height="440" rx="18" fill="url(#v1sbg)"/{GT}
  {LT}rect x="8" y="8" width="1184" height="424" rx="14" fill="none" stroke="url(#v1sbdr)" stroke-width="2.5"/{GT}

  {LT}g transform="translate(1015,220)"{GT}
    {LT}circle r="160" fill="none" stroke="#00f5d4" stroke-width="1.2" stroke-dasharray="20 8" opacity="0.5"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="36s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="134" fill="none" stroke="#3b82f6" stroke-width="1.6" stroke-dasharray="28 10" opacity="0.7"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="24s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="108" fill="none" stroke="#a855f7" stroke-width="2.0" stroke-dasharray="22 9" opacity="0.85"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="15s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="80" fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="14 6" opacity="0.9"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="10s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="52" fill="none" stroke="#ec4899" stroke-width="1.8" stroke-dasharray="9 5" opacity="0.95"{GT}
      {LT}animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="6s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}circle r="30" fill="#00f5d4" fill-opacity="0.18" stroke="#00f5d4" stroke-width="2"{GT}
      {LT}animate attributeName="r" values="26;34;26" dur="1.6s" repeatCount="indefinite"/{GT}
    {LT}/circle{GT}
    {LT}text y="-2" text-anchor="middle" fill="#ffffff" font-family="monospace" font-size="13" font-weight="bold"{GT}V1.0S{LT}/text{GT}
    {LT}text y="11" text-anchor="middle" fill="#00f5d4" font-family="monospace" font-size="8" font-weight="bold"{GT}OMEGA{LT}/text{GT}
  {LT}/g{GT}

  {LT}text x="36" y="42" fill="#00f5d4" font-family="monospace" font-size="13" font-weight="bold"{GT}⚡ ARNABX V1,000,000,000,000,000,000,000 SEXTILLION OMEGA // {total_mins} MIN ZERO-SLEEP COMPUTE ({now_utc}){LT}/text{GT}
  {LT}text x="36" y="102" fill="#ffffff" font-family="sans-serif" font-size="46" font-weight="bold" letter-spacing="3"{GT}ARNAB DAS // ARNABX{LT}/text{GT}
  {LT}text x="36" y="136" fill="#38bdf8" font-family="monospace" font-size="14" font-weight="bold"{GT}PRINCIPAL ARCHITECT • {len(repos_data)} REPOS • +{tot_ins:,} INS • {tot_commits:,} COMMITS • {tot_symbols:,} FUNCTIONS/CLASSES{LT}/text{GT}

  {LT}g transform="translate(36,162)"{GT}
    {LT}rect width="158" height="78" rx="9" fill="#0f172a" stroke="#10b981" stroke-width="1.5"/{GT}
    {LT}text x="12" y="24" fill="#94a3b8" font-family="monospace" font-size="10"{GT}GIT INSERTIONS{LT}/text{GT}
    {LT}text x="12" y="56" fill="#34d399" font-family="monospace" font-size="20" font-weight="bold"{GT}+{tot_ins:,}{LT}/text{GT}

    {LT}rect x="168" width="158" height="78" rx="9" fill="#0f172a" stroke="#06b6d4" stroke-width="1.5"/{GT}
    {LT}text x="180" y="24" fill="#94a3b8" font-family="monospace" font-size="10"{GT}VERIFIED LOC{LT}/text{GT}
    {LT}text x="180" y="56" fill="#22d3ee" font-family="monospace" font-size="21" font-weight="bold"{GT}{tot_loc:,}{LT}/text{GT}

    {LT}rect x="336" width="158" height="78" rx="9" fill="#0f172a" stroke="#a855f7" stroke-width="1.5"/{GT}
    {LT}text x="348" y="24" fill="#94a3b8" font-family="monospace" font-size="10"{GT}SHA-256 MINED{LT}/text{GT}
    {LT}text x="348" y="56" fill="#c084fc" font-family="monospace" font-size="21" font-weight="bold"{GT}1.55 BILLION{LT}/text{GT}

    {LT}rect x="504" width="166" height="78" rx="9" fill="#0f172a" stroke="#f59e0b" stroke-width="1.5"/{GT}
    {LT}text x="516" y="24" fill="#94a3b8" font-family="monospace" font-size="10"{GT}POW ({best_zeros}-BIT){LT}/text{GT}
    {LT}text x="516" y="56" fill="#fbbf24" font-family="monospace" font-size="17" font-weight="bold"{GT}#{best_nonce:,}{LT}/text{GT}

    {LT}rect x="680" width="175" height="78" rx="9" fill="#0f172a" stroke="#ec4899" stroke-width="1.5"/{GT}
    {LT}text x="692" y="24" fill="#94a3b8" font-family="monospace" font-size="10"{GT}4K FRACTAL CRC{LT}/text{GT}
    {LT}text x="692" y="56" fill="#f472b6" font-family="monospace" font-size="15" font-weight="bold"{GT}{fractal_crc:016X}{LT}/text{GT}
  {LT}/g{GT}

  {LT}text x="36" y="280" fill="#e2e8f0" font-family="monospace" font-size="13"{GT}PROOF: 1.55B Hashes ({hash_rate:,} H/s) + 3840x2160 4K Mandelbrot ({total_fractal_iters:,} iters @ {frac_ops//1000:,}K/s){LT}/text{GT}
  {LT}text x="36" y="310" fill="#38bdf8" font-family="monospace" font-size="11"{GT}SHA-512 ROOT: {sextillion_root}{LT}/text{GT}
  {LT}text x="36" y="340" fill="#94a3b8" font-family="monospace" font-size="12"{GT}AST NODES PARSED: {tot_ast:,}  •  POW PREFIX: {best_hash_hex}  •  MANIFEST: arnabx_v1s_sextillion_manifest.json{LT}/text{GT}
  {LT}text x="36" y="370" fill="#64748b" font-family="monospace" font-size="12"{GT}PORTAL: {PORT}{LT}/text{GT}
{LT}/svg{GT}'''

with open(os.path.join(ASSETS_DIR, "v1s-sextillion-monolith.svg"), "w", encoding="utf-8") as f:
    f.write(monolith)

# SVG 2: Language & AST Complexity Telemetry Matrix
top_langs = global_langs.most_common(8)
max_l = top_langs[0][1] if top_langs else 1
colors = ["#00f5d4", "#3b82f6", "#a855f7", "#f59e0b", "#ec4899", "#10b981", "#38bdf8", "#f43f5e"]
bars_svg = []
for idx, (ext, cnt) in enumerate(top_langs):
    bw = max(24, int((cnt / max_l) * 820))
    by = 62 + idx * 28
    col = colors[idx % len(colors)]
    bars_svg.append(f'''
    {LT}text x="36" y="{by+15}" fill="#e2e8f0" font-family="monospace" font-size="12" font-weight="bold"{GT}{ext.upper():<6}{LT}/text{GT}
    {LT}rect x="115" y="{by}" width="{bw}" height="19" rx="4" fill="{col}" opacity="0.88"{GT}
      {LT}animate attributeName="width" from="0" to="{bw}" dur="{0.6+idx*0.1:.2f}s" fill="freeze"/{GT}
    {LT}/rect{GT}
    {LT}text x="{125+bw}" y="{by+14}" fill="#94a3b8" font-family="monospace" font-size="11"{GT}{cnt:,} LOC{LT}/text{GT}''')

lang_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="305" viewBox="0 0 1200 305"{GT}
  {LT}rect width="1200" height="305" rx="14" fill="#020617" stroke="#00f5d4" stroke-opacity="0.45" stroke-width="2"/{GT}
  {LT}text x="36" y="36" fill="#00f5d4" font-family="monospace" font-size="16" font-weight="bold"{GT}🧬 V1S ECOSYSTEM CODEBASE & AST TELEMETRY ({tot_loc:,} VERIFIED LOC • {tot_ast:,} AST NODES){LT}/text{GT}
  {"".join(bars_svg)}
{LT}/svg{GT}'''

with open(os.path.join(ASSETS_DIR, "v1s-ast-telemetry.svg"), "w", encoding="utf-8") as f:
    f.write(lang_svg)

# Wire V1S as Sole Top Hero in README.md (and clean older duplicate top hero blocks)
rp = os.path.join(REPO_DIR, "README.md")
rm = open(rp, "r", encoding="utf-8").read()
rm = re.sub(r'<!-- V1Q-QUADRILLION-START -->.*?<!-- V1Q-QUADRILLION-END -->\s*', '', rm, flags=re.S)
rm = re.sub(r'<!-- V1T-TRILLION-START -->.*?<!-- V1T-TRILLION-END -->\s*', '', rm, flags=re.S)

v1s_block = f'''<!-- V1S-SEXTILLION-START -->
<p align="center">
  <a href="{PORT}"><img src="assets/v1s-sextillion-monolith.svg" width="100%" alt="ARNABX V1S Sextillion Omega"/></a>
</p>
<p align="center">
  <a href="{GH}{USER}/{USER}/blob/main/arnabx_v1s_sextillion_manifest.json"><img src="assets/v1s-ast-telemetry.svg" width="100%" alt="V1S AST & Codebase Telemetry"/></a>
</p>
<!-- V1S-SEXTILLION-END -->'''

if "<!-- V1S-SEXTILLION-START -->" in rm:
    rm = re.sub(r'<!-- V1S-SEXTILLION-START -->.*?<!-- V1S-SEXTILLION-END -->', v1s_block, rm, flags=re.S)
else:
    rm = v1s_block + "\n\n" + rm

open(rp, "w", encoding="utf-8").write(rm)
print(f"=== [V1S SEXTILLION COMPLETE] Finished in {total_mins} mins (Zero Sleep!) ===", flush=True)
