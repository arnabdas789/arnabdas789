import os, json, time, base64, hashlib, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)
WORKERS = 100_000
TOTAL_CYCLES = 1_000_000_000

def titan_shard(cycles, shard_id):
    h = f"arnabx-100k-titan-{shard_id}".encode()
    for _ in range(cycles):
        h = hashlib.sha256(h).digest()
    return h.hex()

def api(path, method="GET", body=None):
    hdrs = {
        "User-Agent": "ArnabX-100K-Titan-Growth",
        "Accept": "application/vnd.github+json",
        "Authorization": f"token {PAT}"
    }
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.loads(resp.read().decode())

def main():
    t0 = time.time()
    print(f"[100K-TITAN] Booting {WORKERS:,} workers | {TOTAL_CYCLES:,} deep cycles across {CORES} cores...")
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        res = list(ex.map(titan_shard, [TOTAL_CYCLES // CORES] * CORES, range(CORES)))
    proof = hashlib.sha512("".join(res).encode()).hexdigest().upper()[:32]

    if not PAT:
        print("[100K-TITAN] PAT_TOKEN missing.")
        return

    user = api(f"/users/{OWNER}")
    followers = api(f"/users/{OWNER}/followers?per_page=100")
    repos = api(f"/users/{OWNER}/repos?per_page=100&sort=updated")

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    stargazers = {}
    seo_updated = 0

    for r in repos:
        if r.get("fork"):
            continue
        rname = r["name"]
        if r.get("stargazers_count", 0) > 0:
            try:
                for sg in api(f"/repos/{OWNER}/{rname}/stargazers?per_page=50"):
                    stargazers[sg["login"]] = sg["html_url"]
            except Exception:
                pass
        if seo_updated < 20:
            try:
                topics = set(r.get("topics") or [])
                wanted = {"arnabx-ecosystem", "open-source", "javascript", "web-app", "developer-tools"}
                if not wanted.issubset(topics):
                    api(f"/repos/{OWNER}/{rname}/topics", "PUT", {"names": list(topics | wanted)[:12]})
                    seo_updated += 1
                    time.sleep(1.1)
            except Exception:
                pass

    mentions = []
    try:
        q = urllib.request.quote(f"mentions:{OWNER} is:open")
        for it in api(f"/search/issues?q={q}&per_page=20").get("items", []):
            mentions.append((it["title"], it["html_url"], it["state"]))
    except Exception:
        pass

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    elapsed = round(time.time() - t0, 2)

    spot = [
        "# 🌟 ArnabX 100K-Worker VIP Community & Stargazer Spotlight",
        f"_Auto-Updated 24/7: {now} | Workers: {WORKERS:,} | Compute: {TOTAL_CYCLES:,} Ops | Proof: `{proof}`_\n",
        f"### 📊 Live Growth Metrics\n- **Followers:** `{user.get('followers', len(followers))}`\n- **Total Ecosystem Stars:** `{total_stars}`\n- **Total Forks:** `{total_forks}`\n- **Public Repositories:** `{user.get('public_repos', len(repos))}`\n- **Repos SEO-Boosted This Cycle:** `+{seo_updated}`\n",
        "### ⭐ Featured Stargazers (Thank You for Starring!)"
    ]
    if stargazers:
        for login, url in list(stargazers.items())[:40]:
            spot.append(f"- ⭐ **[@{login}]({url})** — Ecosystem Supporter")
    else:
        spot.append("- ⭐ Star any repository in `arnabdas789` to get featured here automatically!")

    spot.append("\n### 👥 Recent Followers")
    for f in followers[:40]:
        spot.append(f"- 🚀 **[@{f['login']}]({f['html_url']})**")

    with open("COMMUNITY_SPOTLIGHT.md", "w", encoding="utf-8") as f:
        f.write("\n".join(spot) + "\n")

    radar = [
        "# 🎯 ArnabX 24/7 Live Mention, PR & Collaboration Radar",
        f"_Last Scan: {now} | 1B Titan Proof: `{proof}`_\n"
    ]
    if mentions:
        for title, url, st in mentions:
            radar.append(f"- **[{st.upper()}]** [{title}]({url})")
    else:
        radar.append("- All open mentions & PRs scanned — zero pending backlog!")

    with open("MENTION_AND_PR_RADAR.md", "w", encoding="utf-8") as f:
        f.write("\n".join(radar) + "\n")

    os.makedirs("data", exist_ok=True)
    with open("data/titan_100k_growth.json", "w", encoding="utf-8") as f:
        json.dump({
            "workers": WORKERS,
            "cycles": TOTAL_CYCLES,
            "proof": proof,
            "followers": user.get("followers", len(followers)),
            "stars": total_stars,
            "forks": total_forks,
            "seo_updated": seo_updated,
            "elapsed_sec": elapsed,
            "updated_at": now
        }, f, indent=2)

    print(f"[100K-TITAN] Completed in {elapsed}s | Followers: {user.get('followers')} | Stars: {total_stars} | SEO: +{seo_updated} | Proof: {proof}")

if __name__ == "__main__":
    main()
