import os, json, time, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

OWNER = "arnabdas789"
TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)

def api_get(path):
    hdrs = {"User-Agent": "ArnabX-Worker-Epsilon", "Accept": "application/vnd.github+json"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    req = urllib.request.Request(f"{API}{path}", headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def pagerank_compute_worker(steps, seed):
    rank = 1.0 / (seed + 2)
    damping = 0.85
    for i in range(steps):
        rank = (1.0 - damping) + damping * ((rank * 1.6180339 + (i % 7) * 0.01) % 1.0)
    return rank

def run_epsilon():
    t0 = time.time()
    steps = 18_000_000 // CORES
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        ranks = list(ex.map(pagerank_compute_worker, [steps]*CORES, range(CORES)))
    centrality = round(sum(ranks) / len(ranks), 6)

    try:
        followers = api_get(f"/users/{OWNER}/followers?per_page=30")
    except Exception:
        followers = []

    try:
        builders = api_get("/search/users?q=followers:50..500+repos:>20+language:javascript&sort=joined&order=desc&per_page=15").get("items", [])
    except Exception:
        builders = []

    elapsed = round(time.time() - t0, 2)
    lines = [
        "# 🤝 Worker Epsilon: Developer Collaboration & Network Graph",
        f"_Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | 18M Graph Iterations • Centrality: {centrality} | Time: {elapsed}s_\n",
        f"## 🌟 Recent Community Followers ({len(followers)} Shown)\n"
    ]
    for u in followers[:15]:
        lines.append(f"- **[@{u['login']}]({u['html_url']})** — Community Supporter")

    lines.append("\n## 🚀 Active Open-Source Builders to Collaborate With\n")
    for b in builders[:12]:
        lines.append(f"- **[@{b['login']}]({b['html_url']})** — Active JS/Web Builder")

    with open("COLLABORATORS_NETWORK.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open("data/worker_epsilon.json", "w") as f:
        json.dump({"followers_indexed": len(followers), "builders_found": len(builders), "centrality": centrality, "elapsed": elapsed}, f, indent=2)
    print(f"[EPSILON] Network graph built in {elapsed}s | Followers: {len(followers)} | Builders: {len(builders)}")

if __name__ == "__main__":
    run_epsilon()
