import os, json, time, base64, hashlib, urllib.request
from concurrent.futures import ProcessPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)

APPS = {
    "arnabx-markdown-pad": ("Pro Split-Screen Markdown Studio with Live Preview & .md Export",
        "<div style='display:grid;grid-template-columns:1fr 1fr;gap:14px'><textarea id='m' rows='12' oninput='r()'></textarea><div id='p' style='background:#0f172a;padding:12px;border-radius:8px'></div></div><button onclick=\"navigator.clipboard.writeText(m.value)\">Copy MD</button> <button onclick=\"let a=document.createElement('a');a.href='data:text/markdown,'+encodeURIComponent(m.value);a.download='doc.md';a.click()\">Download .md</button><script>m.value=localStorage.getItem('md')||'# Hello ArnabX\\nWrite **Markdown** here!';function r(){localStorage.setItem('md',m.value);p.innerHTML=m.value.replace(/^# (.*$)/gm,'<h1>$1</h1>').replace(/\\*\\*(.*?)\\*\\*/g,'<b>$1</b>').replace(/\\n/g,'<br>')}r()</script>"),
    "arnabx-json-studio": ("Pro JSON Formatter, Minifier & Copy Studio",
        "<textarea id='j' rows='10' style='width:100%' placeholder='{\"project\":\"ArnabX\"}'></textarea><button onclick=\"j.value=JSON.stringify(JSON.parse(j.value),null,2)\">Beautify</button> <button onclick=\"j.value=JSON.stringify(JSON.parse(j.value))\">Minify</button> <button onclick=\"navigator.clipboard.writeText(j.value)\">Copy</button>"),
    "arnabx-css-gradient": ("Live Dual-Tone CSS Gradient Generator & One-Click Copy",
        "<input type='color' id='c1' value='#00f5d4' oninput='g()'> <input type='color' id='c2' value='#a855f7' oninput='g()'><div id='v' style='height:150px;margin:14px 0;border-radius:10px'></div><code id='o'></code> <button onclick=\"navigator.clipboard.writeText(o.textContent)\">Copy CSS</button><script>function g(){let s=`linear-gradient(135deg,${c1.value},${c2.value})`;v.style.background=s;o.textContent='background: '+s+';'}g()</script>"),
    "arnabx-base64-codec": ("Instant Client-Side Base64 & URI Encoder/Decoder",
        "<textarea id='t' rows='7' style='width:100%'></textarea><button onclick=\"r.textContent=btoa(t.value)\">Base64 Encode</button> <button onclick=\"r.textContent=atob(t.value)\">Base64 Decode</button> <button onclick=\"navigator.clipboard.writeText(r.textContent)\">Copy</button><pre id='r'></pre>")
}

def sha512_bench(iters, seed):
    d = f"titan-{seed}".encode()
    for _ in range(iters):
        d = hashlib.sha512(d).digest()
    return d.hex()

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Titan-Worker", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def upsert_file(repo, file_path, content_str, msg):
    sha = None
    try:
        sha = api(f"/repos/{OWNER}/{repo}/contents/{file_path}").get("sha")
    except Exception:
        pass
    payload = {"message": msg, "content": base64.b64encode(content_str.encode()).decode()}
    if sha:
        payload["sha"] = sha
    api(f"/repos/{OWNER}/{repo}/contents/{file_path}", "PUT", payload)

def run_titan():
    t0 = time.time()
    chunk = 35_000_000 // CORES
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        proofs = list(ex.map(sha512_bench, [chunk]*CORES, range(CORES)))
    build_sig = hashlib.sha256("".join(proofs).encode()).hexdigest().upper()[:24]
    print(f"[TITAN] 35M SHA-512 Build Proof: {build_sig} ({time.time()-t0:.1f}s)")

    if not PAT:
        print("[TITAN] PAT_TOKEN missing.")
        return

    shipped = 0
    for slug, (desc, body_html) in APPS.items():
        try:
            api(f"/repos/{OWNER}/{slug}")
        except Exception:
            api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/"})
            time.sleep(1.5)
        page = f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{slug} | ArnabX</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:860px;margin:36px auto;padding:20px}}textarea,input{{background:#0f172a;color:#fff;border:1px solid #334155;border-radius:8px;padding:10px}}button{{background:#00f5d4;color:#060913;border:none;padding:9px 15px;border-radius:7px;font-weight:bold;cursor:pointer;margin:8px 6px 0 0}}</style></head><body><h1>⚡ {slug}</h1><p>{desc}</p>{body_html}<footer style='margin-top:28px;color:#64748b;font-size:12px'>Build Proof: {build_sig} • <a href='https://github.com/{OWNER}/{slug}' style='color:#38bdf8'>Star on GitHub ⭐</a></footer></body></html>"
        upsert_file(slug, "index.html", page, f"feat(titan): upgrade {slug} [build:{build_sig}]")
        api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "developer-tools", "open-source"]})
        try:
            api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
        except Exception:
            pass
        shipped += 1
        print(f"[TITAN] Upgraded & Live: https://{OWNER}.github.io/{slug}/")

    os.makedirs("data", exist_ok=True)
    with open("data/titan_state.json", "w") as f:
        json.dump({"apps_upgraded": shipped, "build_proof": build_sig}, f, indent=2)

if __name__ == "__main__":
    run_titan()
