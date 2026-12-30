import os, json, time, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"

def fetch_repos():
    hdrs = {"User-Agent": "ArnabX-Worker-Delta", "Accept": "application/vnd.github+json"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    repos, pg = [], 1
    while True:
        req = urllib.request.Request(f"{API}/users/{OWNER}/repos?per_page=100&page={pg}", headers=hdrs)
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                batch = json.loads(r.read().decode())
                if not batch:
                    break
                repos.extend(batch)
                pg += 1
        except Exception:
            break
    return repos

def run_delta():
    t0 = time.time()
    repos = fetch_repos()
    own = [r for r in repos if not r.get("fork") and r["name"] != OWNER]
    ranked = sorted(own, key=lambda x: (x.get("stargazers_count", 0), x.get("updated_at", "")), reverse=True)

    projects = []
    for r in ranked[:36]:
        name = r["name"]
        demo = r.get("homepage") or (f"https://{OWNER}.github.io/{name}/" if r.get("has_pages") else r["html_url"])
        projects.append({
            "name": name,
            "stars": r.get("stargazers_count", 0),
            "forks": r.get("forks_count", 0),
            "language": r.get("language") or "Web",
            "description": r.get("description") or f"{name.replace('-', ' ').title()} — ArnabX Project",
            "repo_url": r["html_url"],
            "demo_url": demo,
            "topics": r.get("topics") or []
        })

    os.makedirs("data", exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "total_public_repos": len(own),
        "total_stars": sum(r.get("stargazers_count", 0) for r in repos),
        "featured_projects": projects
    }
    with open("data/portfolio_projects.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    elapsed = round(time.time() - t0, 2)
    print(f"[DELTA] Synced {len(projects)} top projects to data/portfolio_projects.json in {elapsed}s")

if __name__ == "__main__":
    run_delta()
