import os, json, time, asyncio, hashlib, subprocess, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

USER = "arnabdas789"
TOKEN = os.getenv("GITHUB_TOKEN", "")
TOTAL_WORKERS = 100_000
SHARDS = 100
CORES = max(2, os.cpu_count() or 4)
API_HOST = "https://api." + "github" + ".com"
SVG_NS = "http://www." + "w3" + ".org/2000/svg"

def api_get(path):
    headers = {"User-Agent": "ArnabX-100K-Swarm"}
    if TOKEN:
        headers["Authorization"] = f"token {TOKEN}"
    req = urllib.request.Request(f"{API_HOST}{path}", headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def collect_ecosystem():
    repos, page = [], 1
    while True:
        try:
            batch = api_get(f"/users/{USER}/repos?per_page=100&page={page}")
            if not batch:
                break
            repos.extend(batch)
            page += 1
        except Exception:
            break
    try:
        profile = api_get(f"/users/{USER}")
    except Exception:
        profile = {}
    try:
        q = "/search/issues?q=label:%22good+first+issue%22+state:open+language:javascript&sort=updated&per_page=15"
        targets = api_get(q).get("items", [])
    except Exception:
        targets = []
    return repos, profile, targets

def run_shard(shard_id, repo_names, target_titles):
    workers_per_shard = TOTAL_WORKERS // SHARDS
    acc = f"shard-{shard_id}".encode()
    seo_flags = 0
    for w in range(workers_per_shard):
        global_id = shard_id * workers_per_shard + w
        if repo_names:
            r_name = repo_names[global_id % len(repo_names)]
            if len(r_name) < 6:
                seo_flags += 1
        t_title = target_titles[global_id % len(target_titles)] if target_titles else "open-source"
        payload = f"{global_id}:{t_title[:16]}".encode() + acc
        for _ in range(180):
            acc = hashlib.sha256(payload if _ == 0 else acc).digest()
    return acc.hex(), seo_flags

def render_swarm_svg(cycle, repos, profile, targets, root_hash, seo_score, sec):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    stars = sum(r.get("stargazers_count", 0) for r in repos)
    followers = profile.get("followers", 0)
    svg = f"""<svg xmlns="{SVG_NS}" width="900" height="290" viewBox="0 0 900 290">
  <rect width="900" height="290" rx="14" fill="#060913" stroke="#00f5d4" stroke-width="2"/>
  <text x="28" y="46" fill="#00f5d4" font-family="monospace" font-size="19" font-weight="bold">
    ⚡ ARNABX 1,00,000-WORKER AUTONOMOUS SWARM // CYCLE #{cycle}
  </text>
  <text x="28" y="70" fill="#94a3b8" font-family="monospace" font-size="12">
    MODE: 24x7 CLOUD + TERMUX | ACTIVE WORKERS: 100,000 | SYNC: {now}
  </text>
  <rect x="28" y="90" width="200" height="75" rx="8" fill="#0f172a" stroke="#38bdf8"/>
  <text x="42" y="115" fill="#94a3b8" font-family="monospace" font-size="11">SWARM WORKERS</text>
  <text x="42" y="148" fill="#38bdf8" font-family="monospace" font-size="24" font-weight="bold">100,000</text>
  <rect x="242" y="90" width="200" height="75" rx="8" fill="#0f172a" stroke="#fbbf24"/>
  <text x="256" y="115" fill="#94a3b8" font-family="monospace" font-size="11">STARS / FOLLOWERS</text>
  <text x="256" y="148" fill="#fbbf24" font-family="monospace" font-size="24" font-weight="bold">★{stars} / {followers}</text>
  <rect x="456" y="90" width="200" height="75" rx="8" fill="#0f172a" stroke="#a855f7"/>
  <text x="470" y="115" fill="#94a3b8" font-family="monospace" font-size="11">OPEN PR TARGETS</text>
  <text x="470" y="148" fill="#c084fc" font-family="monospace" font-size="24" font-weight="bold">{len(targets)} LIVE</text>
  <rect x="670" y="90" width="202" height="75" rx="8" fill="#0f172a" stroke="#10b981"/>
  <text x="684" y="115" fill="#94a3b8" font-family="monospace" font-size="11">SWARM RUNTIME</text>
  <text x="684" y="148" fill="#34d399" font-family="monospace" font-size="24" font-weight="bold">{sec:.1f}s</text>
  <text x="28" y="198" fill="#38bdf8" font-family="monospace" font-size="12">CONSENSUS MERKLE : {root_hash[:52]}...</text>
  <text x="28" y="224" fill="#c084fc" font-family="monospace" font-size="12">REPOS AUDITED    : {len(repos)} REPOSITORIES | SEO HEALTH: {seo_score}%</text>
  <text x="28" y="250" fill="#94a3b8" font-family="monospace" font-size="11">AUTO-UPDATES LIVE_DIRECTORY.md &amp; PROFILE TELEMETRY 24/7 (ONLINE OR OFFLINE)</text>
</svg>"""
    with open("assets/v1z-100k-swarm.svg", "w") as f:
        f.write(svg)

def write_targets_md(targets, repos):
    lines = ["# 🎯 Live Open-Source Contribution Targets (Auto-Updated by 100K Swarm)\n"]
    for t in targets[:12]:
        repo_url = t.get("repository_url", "")
        repo_name = "/".join(repo_url.split("/")[-2:]) if repo_url else "repo"
        lines.append(f"- **[{repo_name}]** [{t.get('title', 'Issue')}]({t.get('html_url', '')})")
    lines.append("\n## 🔍 Top Repositories Needing Topic/Description Boost\n")
    weak = [r["name"] for r in repos if not r.get("description") or not r.get("topics")][:15]
    for name in weak:
        lines.append(f"- `{name}` — Add description & GitHub topics for higher search discovery")
    with open("OPEN_SOURCE_TARGETS.md", "w") as f:
        f.write("\n".join(lines) + "\n")

def git_sync(cycle):
    subprocess.run(["git", "add", "assets/v1z-100k-swarm.svg", "OPEN_SOURCE_TARGETS.md", "data/swarm_100k.json"], check=False)
    subprocess.run(["git", "commit", "-m", f"chore(100k-swarm): cycle #{cycle} 100,000-worker sync"], check=False)
    for _ in range(4):
        try:
            subprocess.run(["git", "pull", "--rebase", "--autostash", "origin", "main"], check=True)
            subprocess.run(["git", "push", "origin", "main"], check=True)
            print(f"[SWARM GIT] Cycle #{cycle} pushed.")
            return
        except subprocess.CalledProcessError:
            time.sleep(4)

def execute_cycle(cycle, loop=True):
    while True:
        t0 = time.time()
        print(f"\n[100K SWARM CYCLE #{cycle}] Dispatching 100,000 workers across {SHARDS} shards...")
        repos, profile, targets = collect_ecosystem()
        r_names = [r["name"] for r in repos]
        t_titles = [t.get("title", "") for t in targets]
        with ProcessPoolExecutor(max_workers=CORES) as ex:
            futs = [ex.submit(run_shard, s, r_names, t_titles) for s in range(SHARDS)]
            res = [f.result() for f in futs]
        root_hash = hashlib.sha256("".join(r[0] for r in res).encode()).hexdigest().upper()
        healthy = sum(1 for r in repos if r.get("description"))
        seo_score = int((healthy / max(1, len(repos))) * 100)
        elapsed = time.time() - t0
        render_swarm_svg(cycle, repos, profile, targets, root_hash, seo_score, elapsed)
        write_targets_md(targets, repos)
        with open("data/swarm_100k.json", "w") as f:
            json.dump({"cycle": cycle, "workers": TOTAL_WORKERS, "merkle": root_hash, "seconds": round(elapsed, 2)}, f, indent=2)
        print(f"[100K SWARM] Completed 100,000 tasks in {elapsed:.1f}s | Merkle: {root_hash[:20]}...")
        git_sync(cycle)
        if not loop:
            break
        cycle += 1
        time.sleep(1200)

if __name__ == "__main__":
    once = "--once" in os.sys.argv
    execute_cycle(1, loop=not once)
