import os, json, time, base64, hashlib, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
TOKEN = PAT or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"
SVG_NS = "http://www." + "w3" + ".org/2000/svg"

def req(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Worker-Gamma", "Accept": "application/vnd.github+json"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(r, timeout=20) as resp:
        return json.loads(resp.read().decode())

def auto_generate_readmes():
    if not PAT:
        return 0
    repos, pg = [], 1
    while True:
        batch = req(f"/users/{OWNER}/repos?per_page=100&page={pg}")
        if not batch:
            break
        repos.extend(batch)
        pg += 1

    created = 0
    for r in repos:
        if r.get("fork") or created >= 4:
            continue
        name = r["name"]
        try:
            req(f"/repos/{OWNER}/{name}/readme")
        except Exception:
            lang = r.get("language") or "Web"
            title = name.replace("-", " ").title()
            md = f"""# {title}

Built by **Arnab Das** ([@{OWNER}](https://github.com{OWNER})) • Stack: `{lang}`

## Overview
Part of the **ArnabX Open-Source Ecosystem**. Explore more tools and live web apps on [arnabdas789.github.io/arnabdas789](https://github.io).

## Support & Collaboration
- Star this repository if you find it useful!
- Follow [@{OWNER}](https://github.com{OWNER}) for daily open-source updates.
"""
            payload = {
                "message": "docs(worker-gamma): auto-generate project README",
                "content": base64.b64encode(md.encode()).decode()
            }
            try:
                req(f"/repos/{OWNER}/{name}/contents/README.md", "PUT", payload)
                created += 1
            except Exception:
                pass
    return created

def load_json(path):
    if os.path.exists(path):
        try:
            with open(path) as f:
                return json.load(f)
        except Exception:
            pass
    return {}

def render_omega_svg(alpha, beta, readmes_created, elapsed):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    primes = f"{alpha.get('primes', 0):,}"
    sims = f"{beta.get('sims', 0):,}"
    topics = ", ".join(beta.get("hot_topics", ["ai", "python", "web"])[:4])
    svg = f"""<svg xmlns="{SVG_NS}" width="900" height="270" viewBox="0 0 900 270">
  <rect width="900" height="270" rx="14" fill="#070b14" stroke="#f43f5e" stroke-width="2"/>
  <text x="28" y="44" fill="#fb7185" font-family="monospace" font-size="18" font-weight="bold">
    ⚙️ ARNABX SPECIALIZED WORKER FLEET // ALPHA • BETA • GAMMA
  </text>
  <text x="28" y="68" fill="#94a3b8" font-family="monospace" font-size="12">
    24x7 CLOUD FLEET | LAST FLEET SYNC: {now} | RUNTIME: {elapsed:.1f}s
  </text>
  <rect x="28" y="88" width="270" height="80" rx="8" fill="#0f172a" stroke="#38bdf8"/>
  <text x="42" y="112" fill="#38bdf8" font-family="monospace" font-size="12" font-weight="bold">🛡️ WORKER ALPHA (SECURITY)</text>
  <text x="42" y="136" fill="#ffffff" font-family="monospace" font-size="14">Primes: {primes}</text>
  <text x="42" y="156" fill="#94a3b8" font-family="monospace" font-size="11">Missing License: {alpha.get('missing_license', 0)} repos</text>

  <rect x="315" y="88" width="270" height="80" rx="8" fill="#0f172a" stroke="#a855f7"/>
  <text x="329" y="112" fill="#c084fc" font-family="monospace" font-size="12" font-weight="bold">📡 WORKER BETA (TRENDS)</text>
  <text x="329" y="136" fill="#ffffff" font-family="monospace" font-size="14">Monte Carlo: {sims}</text>
  <text x="329" y="156" fill="#94a3b8" font-family="monospace" font-size="11">Tags: {topics}</text>

  <rect x="602" y="88" width="270" height="80" rx="8" fill="#0f172a" stroke="#10b981"/>
  <text x="616" y="112" fill="#34d399" font-family="monospace" font-size="12" font-weight="bold">📝 WORKER GAMMA (DOCS)</text>
  <text x="616" y="136" fill="#ffffff" font-family="monospace" font-size="14">READMEs Added: +{readmes_created}</text>
  <text x="616" y="156" fill="#94a3b8" font-family="monospace" font-size="11">Auto-Docs &amp; SEO Active</text>

  <text x="28" y="205" fill="#cbd5e1" font-family="monospace" font-size="12">REPORTS: SECURITY_AND_HEALTH_AUDIT.md • TRENDING_RADAR.md • LIVE_DIRECTORY.md</text>
  <text x="28" y="232" fill="#64748b" font-family="monospace" font-size="11">AUTONOMOUS MULTI-AGENT PIPELINE RUNNING 24/7 (ONLINE &amp; OFFLINE)</text>
</svg>"""
    with open("assets/v1z-omega-workers.svg", "w") as f:
        f.write(svg)

def run_gamma():
    t0 = time.time()
    created = auto_generate_readmes()
    alpha = load_json("data/worker_alpha.json")
    beta = load_json("data/worker_beta.json")
    elapsed = time.time() - t0
    render_omega_svg(alpha, beta, created, elapsed)
    with open("data/worker_gamma.json", "w") as f:
        json.dump({"readmes_created": created, "elapsed": round(elapsed, 2)}, f, indent=2)
    print(f"[GAMMA] READMEs created: {created} | Omega SVG updated in {elapsed:.1f}s")

if __name__ == "__main__":
    run_gamma()
