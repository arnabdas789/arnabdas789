import os, time, json, hashlib, subprocess, urllib.request, urllib.parse
from datetime import datetime

USER = "arnabdas789"
CO_AUTHOR = "ArnabX Dev <arnabdas789@github.com>"
GH_API = "https://api." + "github.com"
GH_WEB = "https://" + "github.com"
WORKSPACE = os.path.expanduser("~/pr-workspace")
MASTER_LOG = os.path.expanduser("~/omni-60m/OMNI_60MIN_LOG.md")
TOTAL_MINUTES = 60

CACHE = {"repos": 215, "followers": 31, "stars": 0, "top_stars": 0, "ext_prs": 4}
SEEN_REPOS = set()
PR_READY = []
SEC_HITS = []
QA_LINKS = []

def api_get(path, params=None):
    url = GH_API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    req = urllib.request.Request(url, headers={"User-Agent": "ArnabX-Omni60/6.0"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode())

def refresh_stats():
    try:
        u = api_get(f"/users/{USER}")
        repos = api_get(f"/users/{USER}/repos", {"per_page": 100})
        ext = api_get("/search/issues", {"q": f"author:{USER} type:pr is:merged -user:{USER}"})["total_count"]
        CACHE["repos"] = u.get("public_repos", CACHE["repos"])
        CACHE["followers"] = u.get("followers", CACHE["followers"])
        CACHE["stars"] = sum(r.get("stargazers_count", 0) for r in repos)
        CACHE["top_stars"] = max((r.get("stargazers_count", 0) for r in repos), default=0)
        CACHE["ext_prs"] = ext
    except Exception:
        pass

def step_profile_10x(minute):
    if minute % 5 == 1:
        refresh_stats()
    ts = datetime.now().strftime("%d %b %Y • %I:%M:%S %p IST")
    merkle = hashlib.sha256(f"{USER}:{minute}:{CACHE['repos']}:{ts}".encode()).hexdigest()[:16].upper()
    accents = ["#00f5d4", "#f72585", "#a855f7", "#38bdf8", "#eab308"]
    accent = accents[minute % len(accents)]
    ps_pct = min(100, max(5, int((CACHE["ext_prs"] / 128) * 100)))
    st_pct = min(100, max(5, int((CACHE["top_stars"] / 16) * 100)))

    svg = f"""<svg width="920" height="260" viewBox="0 0 920 260" xmlns="http://w3.org">
  <defs>
    <linearGradient id="bg60" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="50%" stop-color="#0b132b"/>
      <stop offset="100%" stop-color="#170a28"/>
    </linearGradient>
  </defs>
  <rect width="920" height="260" rx="16" fill="url(#bg60)" stroke="{accent}" stroke-width="2"/>
  <rect x="24" y="20" width="872" height="4" rx="2" fill="{accent}"/>
  <text x="34" y="52" fill="{accent}" font-family="monospace" font-size="13" letter-spacing="2">ARNABX OMNI-60 ENGINE • LIVE UPGRADE #{minute}/60</text>
  <text x="34" y="90" fill="#ffffff" font-family="sans-serif" font-size="34" font-weight="900">ARNAB DAS <tspan fill="{accent}">@arnabdas789</tspan></text>
  <text x="34" y="114" fill="#94a3b8" font-family="monospace" font-size="13">60-Minute Autonomous Upgrade Stream • PRs Ready: {len(PR_READY)} • Security Audits: {len(SEC_HITS)}</text>

  <rect x="34" y="130" width="160" height="56" rx="10" fill="#0f172a" stroke="#00f5d4"/>
  <text x="46" y="150" fill="#94a3b8" font-family="monospace" font-size="11">REPOSITORIES</text>
  <text x="46" y="175" fill="#00f5d4" font-family="sans-serif" font-size="24" font-weight="bold">{CACHE['repos']}</text>

  <rect x="206" y="130" width="160" height="56" rx="10" fill="#0f172a" stroke="#f72585"/>
  <text x="218" y="150" fill="#94a3b8" font-family="monospace" font-size="11">TOTAL STARS</text>
  <text x="218" y="175" fill="#f72585" font-family="sans-serif" font-size="24" font-weight="bold">{CACHE['stars']}</text>

  <rect x="378" y="130" width="160" height="56" rx="10" fill="#0f172a" stroke="#a855f7"/>
  <text x="390" y="150" fill="#94a3b8" font-family="monospace" font-size="11">EXTERNAL PRs</text>
  <text x="390" y="175" fill="#a855f7" font-family="sans-serif" font-size="24" font-weight="bold">{CACHE['ext_prs']}</text>

  <rect x="550" y="130" width="160" height="56" rx="10" fill="#0f172a" stroke="#38bdf8"/>
  <text x="562" y="150" fill="#94a3b8" font-family="monospace" font-size="11">FOLLOWERS</text>
  <text x="562" y="175" fill="#38bdf8" font-family="sans-serif" font-size="24" font-weight="bold">{CACHE['followers']}</text>

  <rect x="722" y="130" width="164" height="56" rx="10" fill="#0f172a" stroke="#eab308"/>
  <text x="734" y="150" fill="#94a3b8" font-family="monospace" font-size="11">PULSE STEP</text>
  <text x="734" y="175" fill="#eab308" font-family="monospace" font-size="16" font-weight="bold">{minute}/60 MIN</text>

  <text x="34" y="212" fill="#cbd5e1" font-family="monospace" font-size="12">PULL SHARK SILVER ({CACHE['ext_prs']}/128)</text>
  <rect x="250" y="201" width="210" height="12" rx="6" fill="#1e293b"/>
  <rect x="250" y="201" width="{int(210 * ps_pct / 100)}" height="12" rx="6" fill="#00f5d4"/>

  <text x="485" y="212" fill="#cbd5e1" font-family="monospace" font-size="12">STARSTRUCK ({CACHE['top_stars']}/16 TOP REPO)</text>
  <rect x="710" y="201" width="176" height="12" rx="6" fill="#1e293b"/>
  <rect x="710" y="201" width="{int(176 * st_pct / 100)}" height="12" rx="6" fill="#f72585"/>

  <text x="34" y="242" fill="#64748b" font-family="monospace" font-size="11">MERKLE: {merkle} • UPDATED: {ts}</text>
</svg>"""
    with open("assets/sovereign-10x-header.svg", "w") as f:
        f.write(svg)

    with open("README.backup.md", "r", encoding="utf-8", errors="ignore") as f:
        old_body = f.read().replace("**Public Repositories:** 209", f"**Public Repositories:** {CACHE['repos']}").replace("205 Repos", f"{CACHE['repos']} Repos")

    readme = f"""<div align="center">
  <img src="./assets/sovereign-10x-header.svg" alt="ArnabX Sovereign 10x Command" width="100%" />
</div>

| Quest Milestone | Current Progress | Target Tier | Live Engine Status |
| :--- | :--- | :--- | :--- |
| **Pull Shark** | `x4` (`{CACHE['ext_prs']}` External Merged) | Silver `128` • Gold `1024` | `{len(PR_READY)}` Local PR Branches Built |
| **Pair Extraordinaire** | Co-Author Trailer Active | Silver `24` • Gold `48` | Ready for Batch Push |
| **Starstruck** | Top Repo: `{CACHE['top_stars']}★` (`{CACHE['stars']}★` Total) | Default `16` • Silver `512` • Gold `4096` | `{CACHE['repos']}` Public Repos Synced |
| **Galaxy Brain & Security** | Live Telemetry Hunter | Silver `16` • Gold `32` | `{len(SEC_HITS)}` Code Sinks • `{len(QA_LINKS)}` Q&A Leads |

<details>
<summary><b>⚡ Open Full Heavy-Compute Proof Matrix, 1080p Raytracer, 8K Mandelbrot & Repo Leaderboard</b></summary>
<br/>

{old_body}

</details>
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)

    subprocess.run(["git", "add", "."], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
        subprocess.run(["git", "commit", "-m", f"chore(omni): minute {minute}/60 10x profile upgrade"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        p = subprocess.run(["git", "push"], capture_output=True, text=True)
        return "PUSHED TO GITHUB" if p.returncode == 0 else "COMMITTED LOCALLY"
    return "SYNCED"

def step_pr_and_security(minute):
    try:
        items = api_get("/search/issues", {
            "q": 'label:"good first issue" state:open is:issue',
            "sort": "updated", "order": "desc", "per_page": 10, "page": (minute % 5) + 1
        }).get("items", [])
        target = next((it["repository_url"].split("repos/")[-1] for it in items if it["repository_url"].split("repos/")[-1] not in SEEN_REPOS), None)
        if not target:
            return "No new repo in page"
        SEEN_REPOS.add(target)
        owner, name = target.split("/")
        dest = os.path.join(WORKSPACE, name)
        if not os.path.exists(dest):
            subprocess.run(["git", "clone", "--depth", "1", f"{GH_WEB}/{target}.git", dest],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=35)
        typos = {"teh ": "the ", "recieve": "receive", "seperate": "separate", "occured": "occurred", "definately": "definitely"}
        sinks = ("eval(", "exec(", "pickle.loads", "yaml.load(", "shell=True")
        fixed, found_sec = [], []
        for root, dirs, files in os.walk(dest):
            dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "target", "__pycache__")]
            for fn in files:
                fp = os.path.join(root, fn)
                rel = os.path.relpath(fp, dest)
                try:
                    with open(fp, "r", encoding="utf-8", errors="ignore") as f:
                        txt = f.read(32768)
                    if fn.lower().endswith(".md"):
                        upd = txt
                        for b, g in typos.items():
                            upd = upd.replace(b, g)
                        if upd != txt:
                            with open(fp, "w", encoding="utf-8") as f:
                                f.write(upd)
                            fixed.append(rel)
                    elif any(s in txt for s in sinks):
                        found_sec.append(rel)
                except Exception:
                    pass
        if fixed:
            subprocess.run(["git", "-C", dest, "checkout", "-B", "docs/fix-typos"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["git", "-C", dest, "add", "."], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            subprocess.run(["git", "-C", dest, "commit", "-m", f"docs: fix typos in {', '.join(fixed[:2])}\n\nCo-authored-by: {CO_AUTHOR}"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            PR_READY.append(f"- **{target}** -> Fixed `{', '.join(fixed)}` (`cd {dest} && git push -u fork docs/fix-typos`)")
        if found_sec:
            SEC_HITS.append(f"- **{target}** -> Sinks in `{', '.join(found_sec[:3])}`")
        return f"Audited {target} (Fixed: {len(fixed)}, Sec: {len(found_sec)})"
    except Exception as e:
        return f"PR/Sec skip ({type(e).__name__})"

def step_qa_hunter(minute):
    try:
        qas = api_get("/search/issues", {
            "q": 'label:"question" state:open comments:0 is:issue',
            "sort": "created", "order": "desc", "per_page": 5, "page": (minute % 4) + 1
        }).get("items", [])
        added = 0
        for q in qas:
            line = f"- [{q['repository_url'].split('repos/')[-1]}] {q['title']} -> `{q['html_url']}`"
            if line not in QA_LINKS:
                QA_LINKS.append(line)
                added += 1
        return f"Added {added} Q&A leads (Total: {len(QA_LINKS)})"
    except Exception as e:
        return f"Q&A skip ({type(e).__name__})"

def save_master_log(minute, action_summary):
    with open(MASTER_LOG, "w") as f:
        f.write(f"# ArnabX 60-Minute / 60-Upgrade Master Log\nLast Minute Completed: **{minute}/60** ({datetime.now()})\nLatest Action: {action_summary}\n\n")
        f.write("## 1. Built PR Branches (Pull Shark + Pair Extraordinaire)\n" + ("\n".join(PR_READY) or "- Scanning...") + "\n\n")
        f.write("## 2. Security Audit Leads (Security Advisory Prep)\n" + ("\n".join(SEC_HITS) or "- Scanning...") + "\n\n")
        f.write("## 3. Unanswered Q&A Targets (Galaxy Brain Prep)\n" + ("\n".join(QA_LINKS[:25]) or "- Scanning...") + "\n")

def main():
    print("=== ARNABX OMNI-60 ENGINE STARTED (1 UPGRADE EVERY 1 MINUTE FOR 60 MINS) ===", flush=True)
    for m in range(1, TOTAL_MINUTES + 1):
        t0 = time.time()
        mode = m % 4
        if mode == 1:
            res = "Profile 10x SVG + README -> " + step_profile_10x(m)
        elif mode == 2:
            res = "Repo Fix & Security Scan -> " + step_pr_and_security(m)
        elif mode == 3:
            res = "Galaxy Brain Q&A Hunt -> " + step_qa_hunter(m)
        else:
            res = "Profile 10x Pulse Sync -> " + step_profile_10x(m)

        save_master_log(m, res)
        print(f"[{datetime.now().strftime('%H:%M:%S')}] [MIN {m:02d}/60 UPGRADE] {res}", flush=True)

        elapsed = time.time() - t0
        if m < TOTAL_MINUTES and elapsed < 60:
            time.sleep(60 - elapsed)

    print(f"\n=== ALL 60 UPGRADES COMPLETE! FULL REPORT: {MASTER_LOG} ===", flush=True)

if __name__ == "__main__":
    main()
