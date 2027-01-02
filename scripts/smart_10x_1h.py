import os, time, json, hashlib, subprocess, urllib.request
from datetime import datetime

USER = "arnabdas789"
GH_API = "https://api." + "github.com"
GH_WEB = "https://" + "github.com"
DURATION = 3600
INTERVAL = 600

def api_get(path):
    req = urllib.request.Request(GH_API + path, headers={"User-Agent": "ArnabX-Smart10x/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def generate_top_cards(stats):
    ts = datetime.now().strftime("%d %b %Y • %I:%M %p IST")
    merkle = hashlib.sha256(f"{USER}:{stats['repos']}:{stats['stars']}:{stats['ext_prs']}:{ts}".encode()).hexdigest()[:16].upper()
    ps_pct = min(100, max(4, int((stats["ext_prs"] / 128) * 100)))
    st_pct = min(100, max(4, int((stats["top_stars"] / 16) * 100)))

    card = f"""<svg width="920" height="260" viewBox="0 0 920 260" xmlns="http://w3.org">
  <defs>
    <linearGradient id="bg10x" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#030712"/>
      <stop offset="50%" stop-color="#0b132b"/>
      <stop offset="100%" stop-color="#1a0b2e"/>
    </linearGradient>
    <linearGradient id="bar10x" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4"/>
      <stop offset="50%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#f72585"/>
    </linearGradient>
  </defs>
  <rect width="920" height="260" rx="16" fill="url(#bg10x)" stroke="#1e293b" stroke-width="2"/>
  <rect x="24" y="20" width="872" height="4" rx="2" fill="url(#bar10x)"/>

  <text x="34" y="54" fill="#00f5d4" font-family="monospace" font-size="13" letter-spacing="2">ARNABX SOVEREIGN COMMAND • LIVE TELEMETRY &amp; QUEST MATRIX</text>
  <text x="34" y="92" fill="#ffffff" font-family="sans-serif" font-size="34" font-weight="900">ARNAB DAS <tspan fill="#f72585">@arnabdas789</tspan></text>
  <text x="34" y="116" fill="#94a3b8" font-family="monospace" font-size="13">Full-Stack Engineer • 60+ Zero-Dependency Tools • Heavy-Compute &amp; Open-Source Contributor</text>

  <rect x="34" y="132" width="160" height="58" rx="10" fill="#0f172a" stroke="#00f5d4"/>
  <text x="46" y="152" fill="#94a3b8" font-family="monospace" font-size="11">LIVE REPOS</text>
  <text x="46" y="178" fill="#00f5d4" font-family="sans-serif" font-size="24" font-weight="bold">{stats['repos']}</text>

  <rect x="206" y="132" width="160" height="58" rx="10" fill="#0f172a" stroke="#f72585"/>
  <text x="218" y="152" fill="#94a3b8" font-family="monospace" font-size="11">EARNED STARS</text>
  <text x="218" y="178" fill="#f72585" font-family="sans-serif" font-size="24" font-weight="bold">{stats['stars']}</text>

  <rect x="378" y="132" width="160" height="58" rx="10" fill="#0f172a" stroke="#a855f7"/>
  <text x="390" y="152" fill="#94a3b8" font-family="monospace" font-size="11">EXTERNAL PRs</text>
  <text x="390" y="178" fill="#a855f7" font-family="sans-serif" font-size="24" font-weight="bold">{stats['ext_prs']}</text>

  <rect x="550" y="132" width="160" height="58" rx="10" fill="#0f172a" stroke="#38bdf8"/>
  <text x="562" y="152" fill="#94a3b8" font-family="monospace" font-size="11">FOLLOWERS</text>
  <text x="562" y="178" fill="#38bdf8" font-family="sans-serif" font-size="24" font-weight="bold">{stats['followers']}</text>

  <rect x="722" y="132" width="164" height="58" rx="10" fill="#0f172a" stroke="#eab308"/>
  <text x="734" y="152" fill="#94a3b8" font-family="monospace" font-size="11">UNLOCKED</text>
  <text x="734" y="176" fill="#eab308" font-family="monospace" font-size="13" font-weight="bold">SHARKx4•YOLO</text>

  <text x="34" y="214" fill="#cbd5e1" font-family="monospace" font-size="12">PULL SHARK SILVER ({stats['ext_prs']}/128)</text>
  <rect x="250" y="203" width="210" height="12" rx="6" fill="#1e293b"/>
  <rect x="250" y="203" width="{int(210 * ps_pct / 100)}" height="12" rx="6" fill="#00f5d4"/>

  <text x="485" y="214" fill="#cbd5e1" font-family="monospace" font-size="12">STARSTRUCK ({stats['top_stars']}/16 TOP REPO)</text>
  <rect x="710" y="203" width="176" height="12" rx="6" fill="#1e293b"/>
  <rect x="710" y="203" width="{int(176 * st_pct / 100)}" height="12" rx="6" fill="#f72585"/>

  <text x="34" y="242" fill="#64748b" font-family="monospace" font-size="11">MERKLE SEAL: {merkle} • AUTO-SYNC: {ts}</text>
</svg>"""
    with open("assets/sovereign-10x-header.svg", "w") as f:
        f.write(card)

def update_readme(stats):
    with open("README.backup.md", "r", encoding="utf-8", errors="ignore") as f:
        old_body = f.read()

    # Preserve all existing heavy-compute galleries while fixing stale 209/205 repo counts
    cleaned_body = old_body.replace("**Public Repositories:** 209", f"**Public Repositories:** {stats['repos']}")
    cleaned_body = cleaned_body.replace("205 Repos", f"{stats['repos']} Repos")

    header_block = f"""<!-- ARNABX-10X-START -->
<div align="center">
  <img src="./assets/sovereign-10x-header.svg" alt="ArnabX Sovereign 10x Command" width="100%" />
</div>

| Quest Milestone | Current Progress | Target Tier | Focus Strategy |
| :--- | :--- | :--- | :--- |
| **Pull Shark** | `x4` (`{stats['ext_prs']}` External Merged) | Silver `128` • Gold `1024` | Daily real bug-fix & feature PRs in external repos |
| **Pair Extraordinaire** | Active Co-Author Pipeline | Silver `24` • Gold `48` | `Co-authored-by` trailers on merged PRs |
| **Starstruck** | Top Repo: `{stats['top_stars']}★` (`{stats['stars']}★` Total) | Default `16` • Silver `512` • Gold `4096` | Flagship zero-dependency web tools & awesome-lists |
| **Galaxy Brain** | Active Q&A Hunter | Silver `16` • Gold `32` | Verified accepted answers in repo Q&A discussions |

<details>
<summary><b>⚡ Open Full Heavy-Compute Proof Matrix, 1080p Raytracer, 8K Mandelbrot & 215-Repo Leaderboard</b></summary>
<br/>

{cleaned_body}

</details>
<!-- ARNABX-10X-END -->
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(header_block)

def run_cycle(idx):
    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] === SMART 10X SYNC {idx}/6 ===", flush=True)
    try:
        u = api_get(f"/users/{USER}")
        repos = api_get(f"/users/{USER}/repos?per_page=100")
        ext_prs = api_get(f"/search/issues?q=author:{USER}+type:pr+is:merged+-user:{USER}")["total_count"]
        total_stars = sum(r.get("stargazers_count", 0) for r in repos)
        top_stars = max((r.get("stargazers_count", 0) for r in repos), default=0)
        stats = {
            "repos": u.get("public_repos", len(repos)),
            "followers": u.get("followers", 0),
            "stars": total_stars,
            "top_stars": top_stars,
            "ext_prs": ext_prs,
        }
        generate_top_cards(stats)
        update_readme(stats)
        subprocess.run(["git", "add", "."], check=True)
        if subprocess.run(["git", "diff", "--cached", "--quiet"]).returncode != 0:
            subprocess.run(["git", "commit", "-m", f"feat(profile): smart 10x executive telemetry sync #{idx}"], check=True)
            p = subprocess.run(["git", "push"], capture_output=True, text=True)
            if p.returncode == 0:
                print(f"[SUCCESS] Live on GitHub! Repos={stats['repos']}, Stars={stats['stars']}, ExtPRs={stats['ext_prs']}", flush=True)
            else:
                print(f"[AUTH NEEDED] {p.stderr.strip()}", flush=True)
    except Exception as e:
        print(f"[WAIT] Cycle {idx} retry: {e}", flush=True)

def main():
    start = time.time()
    c = 1
    print("=== ARNABX SMART 10X PROFILE ENGINE RUNNING (1 HOUR) ===", flush=True)
    while time.time() - start < DURATION:
        run_cycle(c)
        rem = DURATION - (time.time() - start)
        if rem <= 0:
            break
        time.sleep(min(INTERVAL, rem))
        c += 1
    print("\n=== 1 HOUR COMPLETE! PROFILE 10X UPGRADE FINISHED ===", flush=True)

if __name__ == "__main__":
    main()
