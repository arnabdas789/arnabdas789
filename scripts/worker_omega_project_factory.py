import os, json, time, base64, urllib.request

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
QR_EP = "https://api." + "qrserver.com"

BLUEPRINTS = [
    ("arnabx-json-studio", "Client-side JSON formatter & validator.", "JSON Studio",
     "<textarea id='i' rows='7' style='width:100%'></textarea><button onclick=\"o.textContent=JSON.stringify(JSON.parse(i.value),null,2)\">Format</button><pre id='o'></pre>"),
    ("arnabx-qr-forge", "Instant URL to QR code generator.", "QR Forge",
     f"<input id='u' style='width:70%'><button onclick=\"img.src='{QR_EP}'+encodeURIComponent(u.value)\">Make QR</button><br><img id='img'/>"),
    ("arnabx-markdown-pad", "Distraction-free Markdown word counter.", "Markdown Pad",
     "<textarea id='m' rows='8' style='width:100%' oninput=\"c.textContent='Words: '+this.value.trim().split(/\\s+/).filter(Boolean).length\"></textarea><p id='c'>Words: 0</p>"),
    ("arnabx-color-lab", "Interactive HEX color picker studio.", "Color Lab",
     "<input type='color' value='#00f5d4' oninput=\"h.textContent=this.value\"><h2 id='h'>#00f5d4</h2>"),
    ("arnabx-base64-codec", "Zero-dependency Base64 encoder/decoder.", "Base64 Codec",
     "<textarea id='t' rows='6' style='width:100%'></textarea><button onclick=\"r.textContent=btoa(t.value)\">Encode</button> <button onclick=\"r.textContent=atob(t.value)\">Decode</button><pre id='r'></pre>"),
    ("arnabx-css-gradient", "Live CSS linear-gradient generator.", "CSS Gradient",
     "<input type='color' id='c1' value='#00f5d4' oninput='u()'><input type='color' id='c2' value='#a855f7' oninput='u()'><div id='b' style='height:120px;margin:12px 0;border-radius:8px'></div><code id='out'></code><script>function u(){let g=`linear-gradient(135deg,${c1.value},${c2.value})`;b.style.background=g;out.textContent='background: '+g+';'}u()</script>"),
    ("arnabx-jwt-inspector", "Client-side JWT header & payload decoder.", "JWT Inspector",
     "<textarea id='j' rows='4' style='width:100%' placeholder='Paste JWT...'></textarea><button onclick=\"o.textContent=JSON.stringify(JSON.parse(atob(j.value.split('.')[1])),null,2)\">Decode</button><pre id='o'></pre>"),
    ("arnabx-pomodoro-focus", "25-minute deep work focus timer.", "Pomodoro Focus",
     "<h2 id='tm'>25:00</h2><button onclick=\"let s=1500;setInterval(()=>{if(s>0){s--;tm.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')}},1000)\">Start</button>"),
    ("arnabx-lorem-generator", "Instant placeholder text generator.", "Lorem Studio",
     "<button onclick=\"p.textContent='Lorem ipsum dolor sit amet, consectetur adipiscing elit. '.repeat(5)\">Generate</button><p id='p'></p>"),
    ("arnabx-diff-checker", "Side-by-side text comparison utility.", "Diff Checker",
     "<textarea id='a' rows='4' style='width:48%'></textarea> <textarea id='b' rows='4' style='width:48%'></textarea><br><button onclick=\"r.textContent=(a.value===b.value?'Exact Match':'Texts Differ')\">Compare</button><p id='r'></p>")
]

def api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Factory", "Accept": "application/vnd.github+json", "Authorization": f"token {PAT}"}
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def ship_project():
    if not PAT:
        print("[FACTORY] PAT_TOKEN missing.")
        return
    for slug, desc, title, widget in BLUEPRINTS:
        try:
            api(f"/repos/{OWNER}/{slug}")
            continue
        except Exception:
            pass
        api("/user/repos", "POST", {"name": slug, "description": desc, "homepage": f"https://{OWNER}.github.io/{slug}/", "auto_init": False})
        time.sleep(2)
        html = f"<!doctype html><html><head><meta charset='utf-8'><title>{title}</title><style>body{{background:#060913;color:#e2e8f0;font-family:sans-serif;max-width:760px;margin:40px auto;padding:20px}}button{{background:#00f5d4;border:none;padding:10px 16px;border-radius:6px;font-weight:bold;cursor:pointer;margin-top:8px}}</style></head><body><h1>⚡ {title}</h1><p>{desc}</p>{widget}</body></html>"
        readme = f"# ⚡ {title}\n\n{desc}\n\n- **Live Demo:** https://{OWNER}.github.io/{slug}/\n- **Author:** [@{OWNER}](https://github.com{OWNER})\n"
        api(f"/repos/{OWNER}/{slug}/contents/index.html", "PUT", {"message": "feat: deploy app", "content": base64.b64encode(html.encode()).decode()})
        api(f"/repos/{OWNER}/{slug}/contents/README.md", "PUT", {"message": "docs: add README", "content": base64.b64encode(readme.encode()).decode()})
        api(f"/repos/{OWNER}/{slug}/topics", "PUT", {"names": ["arnabx-ecosystem", "javascript", "html5", "web-app", "developer-tools", "open-source"]})
        try:
            api(f"/repos/{OWNER}/{slug}/pages", "POST", {"source": {"branch": "main", "path": "/"}})
        except Exception:
            pass
        print(f"[FACTORY] Shipped: {slug}")
        break

if __name__ == "__main__":
    ship_project()
