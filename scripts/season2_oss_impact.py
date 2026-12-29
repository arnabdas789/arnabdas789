import os, re, json, time, urllib.request, urllib.parse
from datetime import datetime, timezone

USER = "arnabdas789"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
S = chr(47)
API = "https:" + S + S + "api." + "github.com"
GH = "https:" + S + S + "github.com" + S
t0 = time.time()

print("===================================================================", flush=True)
print("[SEASON 2/8 - FAYDA WALA] OSS IMPACT ENGINE", flush=True)
print("===================================================================", flush=True)

def gh_get(url):
    h = {"Accept": "application/vnd.github+json", "User-Agent": "ArnabX-Season2"}
    if TOKEN:
        h["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))

# STAGE 1: Apne top repo
print("[STAGE 1/3] Tumhare best repo chun raha hu...", flush=True)
own = []
for page in range(1, 4):
    try:
        chunk = gh_get(f"{API}/users/{USER}/repos?per_page=100&page={page}&sort=updated")
        if not chunk:
            break
        own.extend(chunk)
    except Exception as e:
        print(f"  -> Error: {e}", flush=True)
        break

filtered = [r for r in own if not r.get("fork") and r["name"] != USER and r.get("description")]
filtered.sort(key=lambda r: r.get("stargazers_count",0)*10 + (5 if r.get("homepage") else 0), reverse=True)
top = filtered[:6]
for r in top:
    print(f"  -> {r['name']} | Stars: {r.get('stargazers_count',0)}", flush=True)

# STAGE 2: Asli PR wale issue, sirf 8 search, rate-limit safe
print("[STAGE 2/3] Merge hone wale issue dhundh raha hu...", flush=True)
queries = [
    'label:"good first issue" language:python state:open is:issue no:assignee comments:0..3',
    'label:"help wanted" language:python state:open is:issue no:assignee comments:0..3',
    'label:"good first issue" language:javascript state:open is:issue no:assignee comments:0..3',
    'label:"help wanted" language:javascript state:open is:issue no:assignee comments:0..3',
    'label:"good first issue" language:html state:open is:issue no:assignee',
    'label:bug language:python state:open is:issue no:assignee comments:0..2',
    'label:bug language:javascript state:open is:issue no:assignee comments:0..2',
    'label:documentation language:python state:open is:issue no:assignee',
]

candidates = {}
repo_cache = {}
api_calls = 0

for qi, q in enumerate(queries, 1):
    url = f"{API}/search/issues?q={urllib.parse.quote(q)}&sort=updated&order=desc&per_page=10"
    try:
        data = gh_get(url)
        items = data.get("items", [])
    except Exception as e:
        print(f"  -> Search {qi} fail: {e}", flush=True)
        items = []

    for it in items:
        repo_api = it.get("repository_url", "")
        slug = repo_api.replace(f"{API}/repos/", "")
        if slug.startswith(f"{USER}/") or it.get("html_url") in candidates:
            continue
        if slug not in repo_cache:
            if api_calls >= 40:
                continue
            try:
                repo_cache[slug] = gh_get(repo_api)
                api_calls += 1
            except Exception:
                repo_cache[slug] = None
        rinfo = repo_cache.get(slug)
        if not rinfo:
            continue
        stars = rinfo.get("stargazers_count", 0)
        if rinfo.get("archived") or stars < 50 or stars > 10000:
            continue
        candidates[it["html_url"]] = {
            "repo": slug, "stars": stars,
            "title": it.get("title","").strip(),
            "url": it["html_url"],
            "comments": it.get("comments",0),
            "updated": it.get("updated_at","")[:10]
        }
    print(f"  -> Search [{qi}/8] | Mile hue asli target: {len(candidates)}", flush=True)
    time.sleep(7)  # search rate-limit se bachne ke liye, bas itna hi

ranked = sorted(candidates.values(), key=lambda x: x["stars"], reverse=True)[:20]

# STAGE 3: File banao
print("[STAGE 3/3] OPEN_SOURCE_TARGETS.md bana raha hu...", flush=True)
now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
lines = [
    "# Open Source Targets - Season 2",
    f"Generated: **{now}** | Targets: **{len(ranked)}**",
    "",
    "> Ek issue chuno, repo fork karo, fix karo, PR me `Fixes #number` likho. Generic comment mat karo.",
    "",
    "| Repo | Stars | Issue | Comments | Updated |",
    "| :--- | :---: | :--- | :---: | :--- |"
]
for x in ranked:
    title = x["title"].replace("|","-")[:70]
    lines.append(f"| `{x['repo']}` | {x['stars']} | [{title}]({x['url']}) | {x['comments']} | {x['updated']} |")

with open(os.path.join(REPO_DIR, "OPEN_SOURCE_TARGETS.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"=== [SEASON 2 DONE] {round((time.time()-t0)/60,2)} mins | Targets: {len(ranked)} ===", flush=True)
for x in ranked[:5]:
    print(f"  * {x['repo']} ({x['stars']} stars) - {x['title'][:60]}", flush=True)
    print(f"    {x['url']}", flush=True)
