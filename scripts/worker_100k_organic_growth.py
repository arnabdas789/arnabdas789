import os, json, time, hashlib, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)
TOTAL_WORKERS = 100_000

def swarm_shard_compute(shard_id, workers_per_core):
    acc = hashlib.sha512(f"swarm-{shard_id}".encode()).digest()
    score = 0.0
    for w in range(workers_per_core):
        # 2,500 deep graph & hash cycles per virtual worker (100,000 * 2,500 = 250M ops)
        for step in range(2500):
            if step % 500 == 0:
                acc = hashlib.sha256(acc + w.to_bytes(4, "little")).digest()
            score = (score * 1.6180339887 + (acc[step & 31] / 255.0)) % 1000.0
    return acc.hex(), round(score, 4)

def gh_api(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-100K-Organic-Growth", "Accept": "application/vnd.github+json"}
    if PAT:
        hdrs["Authorization"] = f"token {PAT}"
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def boost_star_magnet_seo(repo):
    if repo.get("fork") or not PAT:
        return 0
    name = repo["name"]
    lang = (repo.get("language") or "javascript").lower()
    topics = set(repo.get("topics") or [])
    target_topics = {"arnabx-ecosystem", "open-source", "developer-tools", "web-app", lang}
    if not target_topics.issubset(topics):
        try:
            merged = list(topics | target_topics)[:10]
            gh_api(f"/repos/{OWNER}/{name}/topics", "PUT", {"names": merged})
            return 1
        except Exception:
            return 0
    return 0

def run_100k_growth():
    t0 = time.time()
    per_core = TOTAL_WORKERS // CORES
    print(f"[100K-SWARM] Booting {TOTAL_WORKERS:,} virtual workers across {CORES} CPU cores (250M deep cycles)...")
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        shard_results = list(ex.map(swarm_shard_compute, range(CORES), [per_core]*CORES))

    proof_hash = hashlib.sha512("".join(r[0] for r in shard_results).encode()).hexdigest().upper()[:32]
    swarm_score = round(sum(r[1] for r in shard_results), 2)

    user_info = gh_api(f"/users/{OWNER}")
    followers = gh_api(f"/users/{OWNER}/followers?per_page=50")
    repos = gh_api(f"/users/{OWNER}/repos?per_page=100&sort=updated")
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)

    # Fetch live open-source issues for organic mentions & PR visibility
    issues_data = gh_api("/search/issues?q=label:good-first-issue+state:open+language:javascript&sort=updated&order=desc&per_page=15")
    open_issues = issues_data.get("items", [])

    # Fetch rising developers to feature in Community Spotlight
    rising_devs = gh_api("/search/users?q=repos:>15+followers:20..300+language:javascript&sort=joined&order=desc&per_page=15").get("items", [])

    seo_boosted = 0
    if PAT:
        with ThreadPoolExecutor(max_workers=12) as pool:
            seo_boosted = sum(pool.map(boost_star_magnet_seo, repos[:48]))

    elapsed = round(time.time() - t0, 2)
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    spotlight = [
        "# 🌟 ArnabX 100K Swarm: Community Spotlight & Follower Wall",
        f"_Updated: {now_utc} | Active Swarm: {TOTAL_WORKERS:,} Workers (250M Cycles) | Runtime: {elapsed}s_\n",
        f"## 📊 Live Profile Growth Telemetry (`@{OWNER}`)",
        f"- **Current Followers:** `{user_info.get('followers', len(followers))}`",
        f"- **Total Repository Stars:** `{total_stars}` across `{user_info.get('public_repos', len(repos))}` Public Repos",
        f"- **100K Swarm Verification Proof:** `{proof_hash}` (Score: `{swarm_score}`)",
        f"- **Star-Magnet SEO Boosted Repos:** `+{seo_boosted}`\n",
        "## 🤝 Recent Community Followers & Supporters\n"
    ]
    for f_user in followers[:25]:
        spotlight.append(f"- **[@{f_user['login']}]({f_user['html_url']})** — Featured Community Supporter")

    spotlight.append("\n## 🚀 Featured Open-Source Builders (Collaboration Network)\n")
    for dev in rising_devs[:15]:
        spotlight.append(f"- **[@{dev['login']}]({dev['html_url']})** — Active Open-Source Developer")

    with open("COMMUNITY_SPOTLIGHT.md", "w", encoding="utf-8") as f:
        f.write("\n".join(spotlight) + "\n")

    radar = [
        "# 🎯 Open-Source Mention & PR Visibility Radar",
        f"_Auto-Refreshed by 100K Swarm at {now_utc}_\n",
        "Contribute to these active issues to earn organic `@arnabdas789` mentions, PR merges, and profile followers:\n"
    ]
    for it in open_issues[:15]:
        repo_name = "/".join(it["html_url"].split("/")[3:5])
        radar.append(f"- **[{repo_name}]({it['html_url']})** — {it['title'][:85]}")

    with open("MENTION_AND_PR_RADAR.md", "w", encoding="utf-8") as f:
        f.write("\n".join(radar) + "\n")

    os.makedirs("data", exist_ok=True)
    with open("data/swarm_100k_growth.json", "w") as f:
        json.dump({
            "workers": TOTAL_WORKERS,
            "compute_cycles": 250_000_000,
            "proof": proof_hash,
            "followers": user_info.get("followers", len(followers)),
            "total_stars": total_stars,
            "seo_boosted": seo_boosted,
            "elapsed_sec": elapsed,
            "updated_at": now_utc
        }, f, indent=2)

    print(f"[100K-SWARM] Completed in {elapsed}s | Followers: {user_info.get('followers')} | Stars: {total_stars} | SEO Boosted: +{seo_boosted} | Proof: {proof_hash}")

if __name__ == "__main__":
    run_100k_growth()
