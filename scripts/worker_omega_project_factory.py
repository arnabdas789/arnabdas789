import os, json, time, base64, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"

BLUEPRINTS = [
    ("arnabx-json-studio", "Fast client-side JSON formatter, validator & tree inspector.", "JSON Studio", "<textarea id='i' rows='8' style='width:100%' placeholder='Paste JSON...'></textarea><button onclick=\"o.textContent=JSON.stringify(JSON.parse(i.value),null,2)\">Format JSON</button><pre id='o'></pre>"),
    ("arnabx-qr-forge", "Instant client-side QR code & link generator web utility.", "QR Forge", "<input id='u' placeholder='Enter URL...' style='width:70%'><button onclick=\"img.src='https://api.qrserver.com'+encodeURIComponent(u.value)\">Generate</button><br><img id='img' style='margin-top:16px'/>"),
    ("arnabx-markdown-pad", "Real-time distraction-free Markdown editor & word counter.", "Markdown Pad", "<textarea id='m' rows='10' style='width:100%' oninput=\"c.textContent='Chars: '+this.value.length+' | Words: '+this.value.trim().split(/\\s+/).filter(Boolean).length\" placeholder='Write Markdown...'></textarea><p id='c'>Chars: 0 | Words: 0</p>"),
    ("arnabx-color-lab", "Interactive HEX/RGB color palette generator for UI designers.", "Color Lab", "<input type='color' id='p' value='#00f5d4' oninput=\"h.textContent=this.value\"><h2 id='h'>#00f5d4</h2>"),
    ("arnabx-base64-codec", "Zero-dependency Base64 & URL encoder/decoder developer tool.", "Base64 Codec", "<textarea id='t' rows='6' style='width:100%'></textarea><button onclick=\"r.textContent=btoa(t.value)\">Encode</button> <button onclick=\"r.textContent=atob(t.value)\">Decode</button><pre id='r'></pre>")
]

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Project-Factory", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def ship_project():
    if not PAT:
        print("[FACTORY] PAT_TOKEN not set; skipping repo creation.")
        return
    for slug, desc, title, widget in BLUEPRINTS:
        try:
            api(f"/repos/{OWNER}/{slug}")
            continue
        except Exception:
            pass
        api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/", "auto_init": False})
        time.sleep(2)
        html = f"<!doctype html><html><head><meta charset='utf-8'><title>{title} | ArnabX</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:760px;margin:40px auto;padding:20px}}button{{background:#00f5d4;border:none;padding:10px 16px;border-radius:6px;font-weight:bold;cursor:pointer;margin-top:10px}}</style></head><body><h1>⚡ {title}</h1><p>{desc}</p>{widget}</body></html>"
        readme = f"# ⚡ {title}\n\n{desc}\n\n- **Live Demo:** https://{OWNER}.github.io/{slug}/\n- **Author:** [@{OWNER}](https://github.com{OWNER})\n\n⭐ Star this repo if you find it useful!\n"
        api(f"/repos/{OWNER}/{slug}/contents/index.html", "PUT", {"message": "feat: ship interactive web app", "content": base64.b64encode(html.encode()).decode()})
        api(f"/repos/{OWNER}/{slug}/contents/README.md", "PUT", {"message": "docs: add README with live demo", "content": base64.b64encode(readme.encode()).decode()})
        api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "developer-tools", "open-source"]})
        try:
            api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
        except Exception:
            pass
        print(f"[FACTORY] Created & deployed live app: {slug}")
        break

if __name__ == "__main__":
    ship_project()
