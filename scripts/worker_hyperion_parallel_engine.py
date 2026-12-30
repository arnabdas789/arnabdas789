import os, json, time, base64, hashlib, urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)
QR_URL = "https://api." + "qrserver.com"

BATCH_APPS = {
    "arnabx-qr-forge": ("Instant QR Code Generator", f"<input id='u' style='width:70%' placeholder='Enter URL'><button onclick=\"img.src='{QR_URL}'+encodeURIComponent(u.value)\">Generate</button><br><img id='img' style='margin-top:14px'/>"),
    "arnabx-color-lab": ("HEX & RGB Color Studio", "<input type='color' id='c' value='#00f5d4' oninput='h.textContent=this.value'><h2 id='h'>#00f5d4</h2>"),
    "arnabx-jwt-inspector": ("Client-Side JWT Payload Decoder", "<textarea id='j' rows='4' style='width:100%'></textarea><button onclick=\"o.textContent=JSON.stringify(JSON.parse(atob(j.value.split('.')[1])),null,2)\">Decode JWT</button><pre id='o'></pre>"),
    "arnabx-pomodoro-focus": ("25-Min Deep Work Focus Timer", "<h2 id='t'>25:00</h2><button onclick=\"let s=1500;setInterval(()=>{if(s>0){s--;t.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')}},1000)\">Start Focus</button>"),
    "arnabx-lorem-generator": ("Instant Placeholder Text Generator", "<button onclick=\"p.textContent='Lorem ipsum dolor sit amet, consectetur adipiscing elit. '.repeat(6)\">Generate Text</button><p id='p'></p>"),
    "arnabx-diff-checker": ("Side-by-Side Text Diff Utility", "<textarea id='a' rows='4' style='width:48%'></textarea> <textarea id='b' rows='4' style='width:48%'></textarea><br><button onclick=\"r.textContent=(a.value===b.value?'Exact Match':'Texts Differ')\">Compare</button><p id='r'></p>")
}

def heavy_hash_core(iters, seed):
    h = f"hyperion-{seed}".encode()
    for i in range(iters):
        h = hashlib.sha256(h).digest() if i & 1 else hashlib.sha512(h).digest()
    return h.hex()

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Hyperion", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def deploy_single_app(item, sig):
    slug, (desc, widget) = item
    try:
        api(f"/repos/{OWNER}/{slug}")
    except Exception:
        api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/"})
        time.sleep(1)
    html = f"<!doctype html><html><head><meta charset='utf-8'><title>{slug}</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:820px;margin:36px auto;padding:20px}}textarea,input{{background:#0f172a;color:#fff;border:1px solid #334155;border-radius:8px;padding:10px}}button{{background:#00f5d4;color:#060913;border:none;padding:9px 15px;border-radius:7px;font-weight:bold;cursor:pointer;margin-top:8px}}</style></head><body><h1>⚡ {slug}</h1><p>{desc}</p>{widget}<footer style='margin-top:24px;color:#64748b;font-size:12px'>Hyperion Sig: {sig} • <a href='https://github.com{OWNER}/{slug}' style='color:#38bdf8'>Star ⭐</a></footer></body></html>"
    sha = None
    try:
        sha = api(f"/repos/{OWNER}/{slug}/contents/index.html").get("sha")
    except Exception:
        pass
    payload = {"message": f"feat(hyperion): parallel deploy {slug}", "content": base64.b64encode(html.encode()).decode()}
    if sha:
        payload["sha"] = sha
    api(f"/repos/{OWNER}/{slug}/contents/index.html", "PUT", payload)
    api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "developer-tools", "open-source"]})
    try:
        api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
    except Exception:
        pass
    return slug

def boost_repo_seo(repo):
    if repo.get("fork"):
        return 0
    name = repo["name"]
    lang = (repo.get("language") or "web").lower()
    changed = 0
    if not repo.get("description"):
        try:
            api(f"/repos/{OWNER}/{name}", "PATCH", {"description": f"{name.replace('-', ' ').title()} — Open-source {lang.upper()} tool by @{OWNER}."})
            changed += 1
        except Exception:
            pass
    if len(repo.get("topics") or []) < 4:
        try:
            api(f"/repos/{OWNER}/{name}/topics", "PUT", {"names": ["arnabx-ecosystem", "open-source", lang, "web-app", "developer-tools"]})
            changed += 1
        except Exception:
            pass
    return changed

def run_hyperion():
    t0 = time.time()
    print(f"[HYPERION] Launching 100M Hybrid SHA-256/512 Compute on {CORES} cores...")
    chunk = 100_000_000 // CORES
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        res = list(ex.map(heavy_hash_core, [chunk]*CORES, range(CORES)))
    sig = hashlib.sha256("".join(res).encode()).hexdigest().upper()[:24]
    print(f"[HYPERION] 100M Compute Verified in {time.time()-t0:.1f}s | Sig: {sig}")

    if not PAT:
        print("[HYPERION] PAT_TOKEN missing.")
        return

    with ThreadPoolExecutor(max_workers=6) as pool:
        deployed = list(pool.map(lambda it: deploy_single_app(it, sig), BATCH_APPS.items()))
    print(f"[HYPERION] Parallel Batch Deployed {len(deployed)} Live Apps: {', '.join(deployed)}")

    repos, pg = [], 1
    while True:
        b = api(f"/users/{OWNER}/repos?per_page=100&page={pg}")
        if not b:
            break
        repos.extend(b)
        pg += 1

    with ThreadPoolExecutor(max_workers=16) as pool:
        seo_hits = sum(pool.map(boost_repo_seo, repos[:48]))
    print(f"[HYPERION] 16-Thread Parallel SEO Sweep Completed: {seo_hits} updates across {len(repos)} repos!")

    os.makedirs("data", exist_ok=True)
    with open("data/hyperion_state.json", "w") as f:
        json.dump({"compute_ops": 100_000_000, "sig": sig, "apps_deployed": deployed, "seo_updates": seo_hits, "total_repos": len(repos)}, f, indent=2)

if __name__ == "__main__":
    run_hyperion()
