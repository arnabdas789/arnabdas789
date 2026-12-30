import os, json, time, base64, hashlib, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)

NEW_PROJECTS = [
    ("arnabx-uuid-gen", "Instant Cryptographic UUID v4 Generator", "<button onclick=\"u.textContent=crypto.randomUUID()\">Generate UUID v4</button> <button onclick=\"navigator.clipboard.writeText(u.textContent)\">Copy</button><h2 id='u'>Click Generate</h2>"),
    ("arnabx-sha256-hasher", "Client-Side SHA-256 Hash Studio", "<textarea id='t' rows='4' style='width:100%' placeholder='Enter text...'></textarea><button onclick=\"crypto.subtle.digest('SHA-256',new TextEncoder().encode(t.value)).then(b=>h.textContent=[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join(''))\">Hash SHA-256</button><pre id='h'></pre>"),
    ("arnabx-url-parser", "Interactive URL & Query Parameter Inspector", "<input id='u' style='width:100%' value='https://github.io'><button onclick=\"let p=new URL(u.value);o.textContent=JSON.stringify({host:p.host,path:p.pathname,params:Object.fromEntries(p.searchParams)},null,2)\">Parse URL</button><pre id='o'></pre>"),
    ("arnabx-timestamp-tool", "Live Unix Epoch & ISO-8601 Time Converter", "<h2 id='now'></h2><button onclick=\"now.textContent='Unix: '+Math.floor(Date.now()/1000)+' | ISO: '+new Date().toISOString()\">Refresh Clock</button><script>now.textContent='Unix: '+Math.floor(Date.now()/1000)+' | ISO: '+new Date().toISOString()</script>"),
    ("arnabx-regex-lab", "Real-Time JavaScript Regex Pattern Tester", "<input id='rx' value='\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b' style='width:100%'><textarea id='tx' rows='4' style='width:100%'>Contact: dev@arnabdas789.io</textarea><button onclick=\"o.textContent=JSON.stringify(tx.value.match(new RegExp(rx.value,'gi'))||[])\">Test Match</button><pre id='o'></pre>")
]

def compute_proof(iters, seed):
    h = f"apex-{seed}".encode()
    for _ in range(iters):
        h = hashlib.sha256(h).digest()
    return h.hex()

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Apex-Supervisor", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def upsert(repo, fpath, content, msg):
    sha = None
    try:
        sha = api(f"/repos/{OWNER}/{repo}/contents/{fpath}").get("sha")
    except Exception:
        pass
    payload = {"message": msg, "content": base64.b64encode(content.encode()).decode()}
    if sha:
        payload["sha"] = sha
    api(f"/repos/{OWNER}/{repo}/contents/{fpath}", "PUT", payload)

def run_apex():
    t0 = time.time()
    chunk = 60_000_000 // CORES
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        res = list(ex.map(compute_proof, [chunk]*CORES, range(CORES)))
    sig = hashlib.sha256("".join(res).encode()).hexdigest().upper()[:24]

    if not PAT:
        print("[APEX] PAT_TOKEN missing.")
        return

    shipped = []
    for slug, desc, widget in NEW_PROJECTS:
        try:
            try:
                api(f"/repos/{OWNER}/{slug}")
            except Exception:
                api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/"})
                time.sleep(2.0)
            html = f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{slug} | ArnabX</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:820px;margin:36px auto;padding:20px}}textarea,input{{background:#0f172a;color:#fff;border:1px solid #334155;border-radius:8px;padding:10px;margin-bottom:8px}}button{{background:#00f5d4;color:#060913;border:none;padding:9px 15px;border-radius:7px;font-weight:bold;cursor:pointer}}</style></head><body><h1>⚡ {slug}</h1><p>{desc}</p>{widget}<footer style='margin-top:24px;color:#64748b;font-size:12px'>Apex Proof: {sig} • <a href='https://github.com/{OWNER}/{slug}' style='color:#38bdf8'>Star Repo ⭐</a></footer></body></html>"
            readme = f"# ⚡ {slug}\n\n{desc}\n\n- **Live App:** https://{OWNER}.github.io/{slug}/\n- **Engineered By:** ArnabX Apex Autonomous Supervisor\n"
            upsert(slug, "index.html", html, f"feat(apex): autonomous build {slug}")
            upsert(slug, "README.md", readme, "docs(apex): add live demo README")
            api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "developer-tools", "open-source"]})
            try:
                api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
            except Exception:
                pass
            shipped.append(slug)
            print(f"[APEX] Shipped & Live: https://{OWNER}.github.io/{slug}/")
            time.sleep(1.5)
        except Exception as e:
            print(f"[APEX] Skipped {slug}: {e}")

    elapsed = round(time.time() - t0, 2)
    log = [
        "# 🧠 ArnabX Apex Autonomous Supervisor Log",
        f"_Last Cycle: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | 60M Proof: `{sig}` | Time: {elapsed}s_\n",
        f"- **Full-Stack Apps Shipped / Upgraded:** {len(shipped)} (`{', '.join(shipped)}`)",
        "- **Mode:** 24/7 Autonomous Multi-Project Execution"
    ]
    with open("APEX_OPERATIONS_LOG.md", "w", encoding="utf-8") as f:
        f.write("\n".join(log) + "\n")
    print(f"[APEX] Completed in {elapsed}s | Shipped: {len(shipped)} | Proof: {sig}")

if __name__ == "__main__":
    run_apex()
