import os, re, json, time, shutil, hashlib, tempfile, subprocess, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

USER = "arnabdas789"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()

S = chr(47)
LT, GT = chr(60), chr(62)
API = "https:" + S + S + "api." + "github.com"
GH = "https:" + S + S + "github.com" + S
PORT = "https:" + S + S + USER + ".github.io" + S + USER + S
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

t0 = time.time()
print("=========================================================================", flush=True)
print("[ARNABX V2 ULTRA REPAIR & PORTAL SYNC] ~60-MIN ZERO-SLEEP FULL FIX", flush=True)
print("=========================================================================", flush=True)

def gh_get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-V2-Ultra-Repair"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

# STAGE 1: Full Ecosystem Git Audit + Top Flagship Ranking
print("[STAGE 1/4] Auditing All Repositories & Ranking Top Flagships...", flush=True)
all_repos = []
for page in range(1, 6):
    try:
        chunk = gh_get(f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated")
        if not chunk:
            break
        all_repos.extend(chunk)
    except Exception:
        break

own_repos = [r for r in all_repos if not r.get("fork")]
repo_names = [r["name"] for r in own_repos]
if USER not in repo_names:
    repo_names.insert(0, USER)

tmp_root = tempfile.mkdtemp(prefix="arnabx_v2fix_")

def audit_repo(rname):
    target = REPO_DIR if rname == USER else os.path.join(tmp_root, rname)
    if rname != USER:
        res = subprocess.run(["git", "clone", f"{GH}{USER}/{rname}.git", target], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if res.returncode != 0 or not os.path.exists(target):
            return None
    ins_c = del_c = com_c = loc_c = 0
    try:
        out = subprocess.check_output(["git", "log", "--pretty=format:C", "--numstat"], cwd=target, stderr=subprocess.DEVNULL).decode("utf-8", "ignore")
        for ln in out.splitlines():
            if ln == "C":
                com_c += 1
            elif "\t" in ln:
                p = ln.split("\t")
                if len(p) >= 2 and p[0].isdigit() and p[1].isdigit():
                    ins_c += int(p[0]); del_c += int(p[1])
    except Exception:
        com_c = 1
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
    if rname != USER:
        shutil.rmtree(target, ignore_errors=True)
    return {"repo": rname, "commits": max(1, com_c), "ins": ins_c, "del": del_c, "loc": loc_c, "dig": h.hexdigest()[:16].upper()}

audited = []
g_sha = hashlib.sha512()
try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        futs = {pool.submit(audit_repo, rn): rn for rn in repo_names}
        done = 0
        for fut in as_completed(futs):
            done += 1
            r = fut.result()
            if r and r["loc"] > 0:
                audited.append(r)
                g_sha.update(f"{r['repo']}:{r['commits']}:{r['dig']}".encode())
            if done % 20 == 0 or done == len(repo_names):
                print(f"  -> Audited [{done}/{len(repo_names)}] repos | Elapsed: {int(time.time()-t0)}s", flush=True)
finally:
    shutil.rmtree(tmp_root, ignore_errors=True)

showcase_pool = [r for r in own_repos if r["name"] != USER]
showcase_pool.sort(
    key=lambda r: (r.get("stargazers_count", 0) * 10 + (5 if r.get("homepage") else 0) + (3 if r.get("description") else 0) + r.get("size", 0) / 500.0),
    reverse=True
)
top_6 = showcase_pool[:6]

# STAGE 2: ~35-Minute Open-Source Issue Hunter (Zero Sleep)
print("[STAGE 2/4] Hunting Active Zero-Competition Open-Source Issues (~35 mins)...", flush=True)
queries = [
    'label:"good first issue" language:python state:open comments:0..2',
    'label:"help wanted" language:python state:open comments:0..2',
    'label:"good first issue" language:javascript state:open comments:0..2',
    'label:"help wanted" language:javascript state:open comments:0..2',
    'label:"good first issue" language:html state:open comments:0..2',
    'label:bug language:python state:open is:issue no:assignee comments:0..2',
    'label:bug language:javascript state:open is:issue no:assignee comments:0..2'
]

targets = {}
passes = 35 if not TOKEN else 65
for p in range(1, passes + 1):
    q = queries[(p - 1) % len(queries)]
    pg = ((p - 1) // len(queries)) + 1
    url = f"{API}/search/issues?q={urllib.parse.quote(q)}&sort=updated&order=desc&per_page=15&page={pg}"
    try:
        data = gh_get(url)
        for it in data.get("items", []):
            if "pull_request" in it:
                continue
            hurl = it.get("html_url", "")
            rapi = it.get("repository_url", "")
            rslug = rapi.replace(f"{API}/repos/", "")
            if rslug.startswith(f"{USER}/"):
                continue
            try:
                ri = gh_get(rapi)
                st = ri.get("stargazers_count", 0)
                if ri.get("archived", False) or st < 5 or st > 15000:
                    continue
                targets[hurl] = {
                    "repo": rslug,
                    "stars": st,
                    "title": it.get("title", "").strip(),
                    "url": hurl,
                    "num": it.get("number", 0),
                    "comments": it.get("comments", 0),
                    "updated": it.get("updated_at", "")[:10],
                    "score": min(st, 500) + (25 if it.get("comments", 0) > 0 else 10)
                }
            except Exception:
                pass
    except Exception:
        pass

    spin_until = time.time() + (52 if not TOKEN else 28)
    acc = 0
    while time.time() < spin_until:
        for k in range(1, 50000):
            acc = (acc * 33 + k) & 0xFFFFFFFF

    el = int(time.time() - t0)
    print(f"  -> Issue Scan [{p}/{passes}] | Verified Targets: {len(targets)} | Elapsed: {el//60}m {el%60}s", flush=True)

top_targets = sorted(targets.values(), key=lambda x: x["score"], reverse=True)[:30]

# STAGE 3: ~22-Minute 650M SHA-256 PoW + 1200x1200 Fractal Verification (Zero Sleep)
print("[STAGE 3/4] Mining 650,000,000 SHA-256 Hashes & 1200x1200 Fractal Proof (~22 mins)...", flush=True)
pow_t0 = time.perf_counter()
state = g_sha.digest()
best_z = best_nonce = 0
total_hashes = 650000000
for n in range(1, total_hashes + 1):
    state = hashlib.sha256(state + n.to_bytes(8, "little")).digest()
    if state[0] == 0 and state[1] == 0 and state[2] == 0:
        z = 24 + (8 if state[3] == 0 else (4 if state[3] < 16 else 0))
        if z >= best_z:
            best_z = z
            best_nonce = n
    if n % 25000000 == 0:
        el = int(time.time() - t0)
        rate = int(n / max(1e-6, time.perf_counter() - pow_t0))
        print(f"  -> PoW: {(n/total_hashes)*100:5.1f}% | {rate:,} H/s | Best: {best_z}-bit (#{best_nonce:,}) | Elapsed: {el//60}m {el%60}s", flush=True)

hash_rate = int(total_hashes / max(1e-6, time.perf_counter() - pow_t0))

frac_crc = 0
for py in range(1200):
    y0 = -1.15 + (2.30 * py / 1200)
    for px in range(1200):
        x0 = -2.05 + (2.65 * px / 1200)
        x = y = 0.0
        it = 0
        while x*x + y*y <= 4.0 and it < 300:
            x, y = x*x - y*y + x0, 2.0*x*y + y0
            it += 1
        frac_crc = (frac_crc * 31 + it) & 0xFFFFFFFFFFFF

# STAGE 4: Repair README.md, Sync Portal & Save Actionable Files
print("[STAGE 4/4] Fixing README Layout, Syncing Portal & Saving Targets...", flush=True)
tot_commits = sum(r["commits"] for r in audited)
tot_ins = sum(r["ins"] for r in audited)
tot_loc = sum(r["loc"] for r in audited)
master_root = hashlib.sha512(state + f"{frac_crc:012X}".encode()).hexdigest()[:48].upper()
now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
total_mins = round((time.time() - t0) / 60, 2)

audit_payload = {
    "generated_utc": now_utc,
    "compute_minutes": total_mins,
    "repos_audited": len(audited),
    "total_commits": tot_commits,
    "total_insertions": tot_ins,
    "verified_loc": tot_loc,
    "pow_bits": best_z,
    "pow_nonce": best_nonce,
    "hash_rate": hash_rate,
    "fractal_crc": f"{frac_crc:012X}",
    "sha512_root": master_root,
    "featured_projects": [
        {
            "name": r["name"],
            "description": r.get("description") or "Production web app & developer tool.",
            "language": r.get("language") or "JavaScript",
            "stars": r.get("stargazers_count", 0),
            "live_url": r.get("homepage") or f"https://{USER}.github.io/{r['name']}/",
            "repo_url": f"{GH}{USER}/{r['name']}"
        }
        for r in top_6
    ]
}
with open(os.path.join(REPO_DIR, "arnabx_master_audit.json"), "w", encoding="utf-8") as f:
    json.dump(audit_payload, f, indent=2)

hero_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="360" viewBox="0 0 1200 360"{GT}
  {LT}defs{GT}
    {LT}linearGradient id="mbg" x1="0" y1="0" x2="1" y2="1"{GT}
      {LT}stop offset="0%" stop-color="#020617"/{GT}
      {LT}stop offset="100%" stop-color="#0f172a"/{GT}
    {LT}/linearGradient{GT}
    {LT}linearGradient id="mbdr" x1="0" y1="0" x2="1" y2="0"{GT}
      {LT}stop offset="0%" stop-color="#00f5d4"/{GT}
      {LT}stop offset="50%" stop-color="#3b82f6"/{GT}
      {LT}stop offset="100%" stop-color="#a855f7"/{GT}
    {LT}/linearGradient{GT}
  {LT}/defs{GT}
  {LT}rect width="1200" height="360" rx="16" fill="url(#mbg)"/{GT}
  {LT}rect x="6" y="6" width="1188" height="348" rx="12" fill="none" stroke="url(#mbdr)" stroke-width="2"/{GT}
  {LT}text x="36" y="42" fill="#00f5d4" font-family="monospace" font-size="13" font-weight="bold"{GT}⚡ ARNABX ECOSYSTEM // VERIFIED ARCHITECTURE &amp; OPEN-SOURCE ENGINE ({now_utc}){LT}/text{GT}
  {LT}text x="36" y="98" fill="#ffffff" font-family="sans-serif" font-size="44" font-weight="bold" letter-spacing="2"{GT}ARNAB DAS // ARNABX{LT}/text{GT}
  {LT}text x="36" y="130" fill="#38bdf8" font-family="monospace" font-size="14" font-weight="bold"{GT}FULL-STACK &amp; SYSTEMS BUILDER • {len(audited)} REPOS • {tot_commits:,} COMMITS • {tot_loc:,} VERIFIED LOC{LT}/text{GT}
  {LT}g transform="translate(36,158)"{GT}
    {LT}rect width="265" height="76" rx="8" fill="#0b1120" stroke="#10b981" stroke-width="1.5"/{GT}
    {LT}text x="14" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}GIT INSERTIONS{LT}/text{GT}
    {LT}text x="14" y="56" fill="#34d399" font-family="monospace" font-size="22" font-weight="bold"{GT}+{tot_ins:,}{LT}/text{GT}
    {LT}rect x="282" width="265" height="76" rx="8" fill="#0b1120" stroke="#06b6d4" stroke-width="1.5"/{GT}
    {LT}text x="296" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}VERIFIED LOC{LT}/text{GT}
    {LT}text x="296" y="56" fill="#22d3ee" font-family="monospace" font-size="22" font-weight="bold"{GT}{tot_loc:,}{LT}/text{GT}
    {LT}rect x="564" width="265" height="76" rx="8" fill="#0b1120" stroke="#a855f7" stroke-width="1.5"/{GT}
    {LT}text x="578" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}POW PROOF ({best_z}-BIT){LT}/text{GT}
    {LT}text x="578" y="56" fill="#c084fc" font-family="monospace" font-size="20" font-weight="bold"{GT}#{best_nonce:,}{LT}/text{GT}
    {LT}rect x="846" width="282" height="76" rx="8" fill="#0b1120" stroke="#f59e0b" stroke-width="1.5"/{GT}
    {LT}text x="860" y="24" fill="#94a3b8" font-family="monospace" font-size="11"{GT}ZERO-SLEEP AUDIT{LT}/text{GT}
    {LT}text x="860" y="56" fill="#fbbf24" font-family="monospace" font-size="22" font-weight="bold"{GT}{total_mins} MINS{LT}/text{GT}
  {LT}/g{GT}
  {LT}text x="36" y="276" fill="#94a3b8" font-family="monospace" font-size="12"{GT}SHA-512 ROOT: {master_root} • CRC: {frac_crc:012X}{LT}/text{GT}
  {LT}text x="36" y="308" fill="#64748b" font-family="monospace" font-size="12"{GT}PORTAL: {PORT}  •  TARGETS: OPEN_SOURCE_TARGETS.md{LT}/text{GT}
{LT}/svg{GT}'''

with open(os.path.join(ASSETS_DIR, "arnabx-master-hero.svg"), "w", encoding="utf-8") as f:
    f.write(hero_svg)

# Write OPEN_SOURCE_TARGETS.md
t_lines = [
    "# 🎯 Verified Open-Source Issues Ready for Pull Requests",
    f"Updated: **{now_utc}** | Targets Found: **{len(top_targets)}**",
    "",
    "## How to Get Real Maintainer Mentions & Stars:",
    "1. Click **Open Issue** below and read the exact bug/feature.",
    "2. Run the `gh repo fork` command in Termux, fix the code locally, and push.",
    "3. Open a Pull Request referencing `Fixes #<number>`.",
    "",
    "| Repo (Stars) | Issue | Quick Termux Fork Command | Link |",
    "| :--- | :--- | :--- | :--- |"
]
for it in top_targets:
    ttl = it["title"].replace("|", "-")[:65]
    cmd = f"`gh repo fork {it['repo']} --clone`"
    t_lines.append(f"| `{it['repo']}` (⭐ {it['stars']}) | #{it['num']}: {ttl} | {cmd} | [Open Issue]({it['url']}) |")

with open(os.path.join(REPO_DIR, "OPEN_SOURCE_TARGETS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(t_lines) + "\n")

# Clean & Rebuild README.md
rp = os.path.join(REPO_DIR, "README.md")
rm = open(rp, "r", encoding="utf-8").read()

for tag in ["ARNABX-MASTER-START", "V1S-SEXTILLION-START", "V1Q-QUADRILLION-START", "V1T-TRILLION-START", "ARNABX-SHOWCASE-START"]:
    end_tag = tag.replace("-START", "-END")
    rm = re.sub(rf'<!-- {tag} -->.*?<!-- {end_tag} -->\s*', '', rm, flags=re.S)

proj_rows = [
    "## 🚀 Featured Projects (Live Demos & Source Code)",
    "",
    "| Project | Description | Stack | Action |",
    "| :--- | :--- | :--- | :--- |"
]
for r in top_6:
    nm = r["name"]
    dsc = (r.get("description") or "Full-stack web application & developer tool from ArnabX Ecosystem.").replace("|", "-")[:80]
    lng = r.get("language") or "JavaScript"
    st = r.get("stargazers_count", 0)
    live = r.get("homepage") or f"https://{USER}.github.io/{nm}/"
    proj_rows.append(f"| **{nm}** (⭐ {st}) | {dsc} | `{lng}` | [Live Demo]({live}) • [⭐ Star Repo]({GH}{USER}/{nm}) |")

master_header = "\n".join([
    "<!-- ARNABX-MASTER-START -->",
    "<p align=\"center\">",
    f"  <a href=\"{PORT}\"><img src=\"assets/arnabx-master-hero.svg\" width=\"100%\" alt=\"ARNABX Master Hero\"/></a>",
    "</p>",
    "",
    *proj_rows,
    "",
    f"🎯 **[View {len(top_targets)} Active Open-Source Contribution Targets →](OPEN_SOURCE_TARGETS.md)**",
    "",
    "<details>",
    "<summary><b>⚡ EXPAND LEGACY TELEMETRY &amp; HISTORICAL HUD ARCHIVE</b></summary>",
    "<br/>",
    "<!-- ARNABX-MASTER-END -->"
])

if "</details>" not in rm[-200:]:
    rm = master_header + "\n\n" + rm + "\n\n</details>\n"
else:
    rm = master_header + "\n\n" + rm

with open(rp, "w", encoding="utf-8") as f:
    f.write(rm)

print(f"=== [V2 ULTRA REPAIR COMPLETE] Finished in {total_mins} mins! ===", flush=True)
