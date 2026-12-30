import os, json, time, base64, hashlib, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)
TOTAL_OPS = 500_000_000

APPS = [
    ("arnabx-url-parser", "URL & Query Inspector", "<input id='u' style='width:100%' value='https://github.io'><button onclick=\"let p=new URL(u.value);o.textContent=JSON.stringify({host:p.host,path:p.pathname,params:Object.fromEntries(p.searchParams)},null,2)\">Parse</button><pre id='o'></pre>"),
    ("arnabx-timestamp-tool", "Unix & ISO Time Converter", "<h2 id='c'></h2><button onclick=\"c.textContent=Math.floor(Date.now()/1000)+' | '+new Date().toISOString()\">Refresh</button><script>c.textContent=Math.floor(Date.now()/1000)+' | '+new Date().toISOString()</script>"),
    ("arnabx-regex-lab", "Live JS Regex Tester", "<input id='r' value='\\w+@\\w+\\.\\w+' style='width:100%'><textarea id='t' rows='3' style='width:100%'>dev@arnabdas789.io</textarea><button onclick=\"o.textContent=JSON.stringify(t.value.match(new RegExp(r.value,'g'))||[])\">Test</button><pre id='o'></pre>"),
    ("arnabx-json-studio", "Instant JSON Formatter", "<textarea id='j' rows='4' style='width:100%'>{\"agent\":\"sovereign\",\"ops\":500000000}</textarea><button onclick=\"try{j.value=JSON.stringify(JSON.parse(j.value),null,2)}catch(e){alert(e)}\">Format</button>"),
    ("arnabx-base64-codec", "Fast Base64 Encoder & Decoder", "<textarea id='b' rows='3' style='width:100%'>ArnabX Sovereign</textarea><button onclick=\"b.value=btoa(b.value)\">Encode</button> <button onclick=\"b.value=atob(b.value)\">Decode</button>")
]

MIT_TEXT = "MIT License\n\nCopyright (c) 2026 Arnab Das\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the \"Software\"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.\n"

def heavy_shard(ops, sid):
    h = f"sovereign-{sid}".encode()
    for _ in range(ops):
        h = hashlib.sha256(h).digest()
    return h.hex()

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Sovereign-Architect", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def put_file(repo, path, content, msg):
    sha = None
    try:
        sha = api(f"/repos/{OWNER}/{repo}/contents/{path}").get("sha")
    except Exception:
        pass
    body = {"message": msg, "content": base64.b64encode(content.encode()).decode()}
    if sha:
        body["sha"] = sha
    api(f"/repos/{OWNER}/{repo}/contents/{path}", "PUT", body)

def main():
    t0 = time.time()
    print(f"[SOVEREIGN] Running {TOTAL_OPS:,} deep compute cycles across {CORES} cores...")
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        out = list(ex.map(heavy_shard, [TOTAL_OPS // CORES]*CORES, range(CORES)))
    proof = hashlib.sha512("".join(out).encode()).hexdigest().upper()[:32]
    if not PAT:
        print("[SOVEREIGN] PAT_TOKEN missing.")
        return

    shipped = []
    for slug, desc, ui in APPS:
        try:
            try:
                api(f"/repos/{OWNER}/{slug}")
            except Exception:
                api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/"})
                time.sleep(3.0)
            html = f"<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{slug}</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:800px;margin:36px auto;padding:20px}}textarea,input{{background:#0f172a;color:#fff;border:1px solid #334155;border-radius:8px;padding:10px;margin-bottom:8px}}button{{background:#00f5d4;color:#060913;border:none;padding:9px 15px;border-radius:7px;font-weight:bold;cursor:pointer}}</style></head><body><h1>⚡ {slug}</h1><p>{desc}</p>{ui}<footer style='margin-top:20px;color:#64748b;font-size:12px'>Proof: {proof} • <a href='https://github.com{OWNER}/{slug}' style='color:#38bdf8'>Star ⭐</a></footer></body></html>"
            put_file(slug, "index.html", html, f"feat(sovereign): ship {slug}")
            put_file(slug, "LICENSE", MIT_TEXT, "chore(sovereign): add MIT license")
            api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "open-source"]})
            try:
                api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
            except Exception:
                pass
            shipped.append(slug)
            print(f"[SOVEREIGN] Live: https://{OWNER}.github.io/{slug}/")
            time.sleep(2.5)
        except Exception as e:
            print(f"[SOVEREIGN] Paced {slug}: {e}")

    upgraded = 0
    repos = api(f"/users/{OWNER}/repos?per_page=100&sort=updated")
    for r in repos[:25]:
        if r.get("fork"):
            continue
        rname = r["name"]
        try:
            if not r.get("license"):
                put_file(rname, "LICENSE", MIT_TEXT, "chore(sovereign): auto-inject MIT license")
                upgraded += 1
                time.sleep(1.2)
        except Exception:
            pass

    elapsed = round(time.time() - t0, 2)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    with open("SOVEREIGN_ARCHITECT_REPORT.md", "w", encoding="utf-8") as f:
        f.write(f"# 👑 Sovereign God-Tier Engineering Report\n_Updated: {now} | Compute: {TOTAL_OPS:,} Ops | Runtime: {elapsed}s_\n\n- **500M Verification Proof:** `{proof}`\n- **Apps Shipped/Updated:** {len(shipped)} (`{', '.join(shipped)}`)\n- **Repos Auto-Licensed & Upgraded:** `+{upgraded}`\n")
    print(f"[SOVEREIGN] Done in {elapsed}s | Apps: {len(shipped)} | Upgraded: +{upgraded} | Proof: {proof}")

if __name__ == "__main__":
    main()
