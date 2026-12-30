import os, json, time, random, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)

def monte_carlo_worker(iterations, seed):
    rng = random.Random(seed)
    hits = 0
    for _ in range(iterations):
        x, y = rng.random(), rng.random()
        if x * x + y * y <= 1.0:
            hits += 1
    return hits

def fetch_trending_topics():
    hdrs = {"User-Agent": "ArnabX-Worker-Beta"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    q = "/search/repositories?q=stars:>500+pushed:>2026-12-01&sort=stars&order=desc&per_page=20"
    req = urllib.request.Request(f"{API}{q}", headers=hdrs)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            items = json.loads(r.read().decode()).get("items", [])
    except Exception:
        items = []

    topic_counts = {}
    top_repos = []
    for it in items:
        top_repos.append((it.get("full_name", ""), it.get("stargazers_count", 0), it.get("description", "")))
        for t in it.get("topics", []):
            topic_counts[t] = topic_counts.get(t, 0) + 1
    ranked_topics = sorted(topic_counts.items(), key=lambda x: x[1], reverse=True)[:12]
    return top_repos, ranked_topics

def run_beta():
    t0 = time.time()
    sims = 20_000_000
    chunk = sims // CORES
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        hits = sum(ex.map(monte_carlo_worker, [chunk]*CORES, range(CORES)))
    pi_est = (4.0 * hits) / sims
    top_repos, ranked_topics = fetch_trending_topics()
    elapsed = round(time.time() - t0, 2)

    lines = [
        "# 📡 Worker Beta: Global GitHub Trend Radar & Monte Carlo Forecast",
        f"_Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | 20M Sims pi={pi_est:.6f} | Time: {elapsed}s_\n",
        "## 🔥 Hot Viral Topics to Build & Tag Right Now\n"
    ]
    for tag, cnt in ranked_topics:
        lines.append(f"- `#{tag}` (seen in {cnt} trending repos)")
    lines.append("\n## ⭐ Top Active Repositories This Month\n")
    for name, stars, desc in top_repos[:10]:
        lines.append(f"- **{name}** (★ {stars:,}) — {desc}")

    with open("TRENDING_RADAR.md", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    with open("data/worker_beta.json", "w") as f:
        json.dump({"sims": sims, "pi_est": round(pi_est, 6), "hot_topics": [t[0] for t in ranked_topics[:6]], "elapsed": elapsed}, f, indent=2)
    print(f"[BETA] 20M Monte Carlo done in {elapsed}s | Hot topics: {len(ranked_topics)}")

if __name__ == "__main__":
    run_beta()
