import os, json, time, hashlib, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"

def req(path, method="GET", body=None, media="application/vnd.github+json"):
    hdrs = {"User-Agent": "ArnabX-Autonomous-Maintainer", "Accept": media}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(r, timeout=20) as resp:
        return json.loads(resp.read().decode())

def fetch_all_repos():
    items, pg = [], 1
    while True:
        batch = req(f"/users/{OWNER}/repos?per_page=100&page={pg}")
        if not batch:
            break
        items.extend(batch)
        pg += 1
    return items

def optimize_repo_seo(repos):
    updated = 0
    if not os.getenv("PAT_TOKEN"):
        return 0
    for r in repos:
        if r.get("fork") or updated >= 15:
            continue
        name = r["name"]
        lang = (r.get("language") or "web").lower()
        desc = r.get("description")
        topics = r.get("topics") or []
        if not desc:
            clean_title = name.replace("-", " ").title()
            new_desc = f"{clean_title} — Built by Arnab Das (@{OWNER}) in {lang.upper()} as part of ArnabX Ecosystem."
            try:
                req(f"/repos/{OWNER}/{name}", "PATCH", {"description": new_desc})
                updated += 1
            except Exception:
                pass
        if len(topics) < 4:
            tags = list(dict.fromkeys(topics + ["arnabx-ecosystem", "open-source", lang, "web-app", "developer-tools"]))[:7]
            try:
                req(f"/repos/{OWNER}/{name}/topics", "PUT", {"names": tags})
                updated += 1
            except Exception:
                pass
    return updated

def build_live_directory(repos):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    ranked = sorted(repos, key=lambda x: (x.get("stargazers_count", 0), x.get("updated_at", "")), reverse=True)
    out = [f"# 🌐 ArnabX Live Ecosystem Directory ({len(repos)} Repositories)", f"_Auto-maintained 24/7 • Last Sync: {now}_\n"]
    for r in ranked:
        st = r.get("stargazers_count", 0)
        lg = r.get("language") or "Code"
        ds = r.get("description") or "ArnabX Ecosystem Module"
        out.append(f"- **[{r['name']}]({r['html_url']})** (`{lg}` • ★ {st}) — {ds}")
    with open("LIVE_DIRECTORY.md", "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")

def main():
    repos = fetch_all_repos()
    seo_edits = optimize_repo_seo(repos)
    build_live_directory(repos)
    digest = hashlib.sha256(f"{len(repos)}:{time.time()}".encode()).hexdigest().upper()
    with open("data/maintainer_state.json", "w") as f:
        json.dump({"repos": len(repos), "seo_updates": seo_edits, "proof": digest}, f, indent=2)
    print(f"[MAINTAINER] Indexed {len(repos)} repos | SEO updates: {seo_edits} | Proof: {digest[:16]}")

if __name__ == "__main__":
    main()
