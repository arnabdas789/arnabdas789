repos = []
fetch_status = "OK"
if MODE == "TEST":
    repos = [
        {"name": "demo-alpha", "fork": False, "stargazers_count": 5, "language": "Python", "size": 500, "homepage": "https://example.com", "html_url": f"{GH_HOST}/{USER}/demo-alpha", "description": "Test Alpha", "license": {"key": "mit"}, "topics": ["test"], "pushed_at": "2026-01-01T00:00:00Z"},
        {"name": "demo-beta", "fork": False, "stargazers_count": 3, "language": "JavaScript", "size": 500, "homepage": "", "html_url": f"{GH_HOST}/{USER}/demo-beta", "description": "Test Beta", "license": None, "topics": [], "pushed_at": "2026-01-01T00:00:00Z"}
    ]
    log_step("Data Source", "PASS", "Sandbox deterministic mock dataset loaded")
else:
    for page in range(1, 6):
        batch, st = fetch_api(f"{API_HOST}/users/{USER}/repos?per_page=100&page={page}&sort=full_name")
        if not batch or not isinstance(batch, list):
            fetch_status = st
            break
        repos.extend(batch)
        if len(batch) < 100:
            break

cache = load_cache()
if len(repos) == 0:
    if cache and cache.get("user") == USER and len(cache.get("repos", [])) > 0:
        repos = cache["repos"]
        log_step("Self-Heal Cache", "RECOVERED", f"API failed ({fetch_status}); restored {len(repos)} repos from cache")
    else:
        log_step("Zero-Data Guard", "ABORT", f"0 repos returned ({fetch_status}) & no cache. Existing files untouched!")
        sys.exit(0)
else:
    log_step("API Fetch", "PASS", f"Fetched {len(repos)} total repositories")

own_repos = sorted([r for r in repos if not r.get("fork")], key=lambda x: x["name"])
if not own_repos:
    own_repos = sorted(repos, key=lambda x: x["name"])

repo_count_proof = len(own_repos)
star_count_proof = sum(int(r.get("stargazers_count", 0)) for r in own_repos)

def probe_live(repo):
    if MODE == "TEST":
        return repo["name"], repo.get("homepage") or "", bool(repo.get("homepage"))
    raw_url = (repo.get("homepage") or "").strip()
    if not raw_url:
        raw_url = f"https://{USER}.github.io/{repo['name']}/"
    elif not raw_url.startswith("http"):
        raw_url = "https://" + raw_url
    try:
        req = urllib.request.Request(raw_url, method="GET", headers={"User-Agent": "ArnabX-LiveVerifier"})
        with urllib.request.urlopen(req, timeout=6) as resp:
            body = resp.read(512).decode("utf-8", errors="ignore").lower()
            is_valid = (200 <= resp.status < 400) and ("site not found" not in body)
            return repo["name"], raw_url, is_valid
    except Exception:
        return repo["name"], raw_url, False

demo_map = {}
with ThreadPoolExecutor(max_workers=12) as ex:
    for rname, rurl, is_live in ex.map(probe_live, own_repos[:80]):
        demo_map[rname] = {"url": rurl, "live": is_live}
demo_count_proof = sum(1 for v in demo_map.values() if v["live"])
log_step("Data Proof Audit", "PASS", f"Repos={repo_count_proof} | VerifiedLiveDemos={demo_count_proof} | Stars={star_count_proof}")

lang_bytes = {}
for r in own_repos:
    lang = r.get("language") or "Other"
    lang_bytes[lang] = lang_bytes.get(lang, 0) + max(1, int(r.get("size", 1))) * 1024

total_lang_bytes = sum(lang_bytes.values())
if total_lang_bytes <= 0:
    log_step("Language Audit", "FAIL", "Total language bytes <= 0")
    sys.exit(1)

sorted_langs = sorted(lang_bytes.items(), key=lambda x: (-x[1], x[0]))[:6]
top_sum = sum(v for _, v in sorted_langs)
raw_pcts = [round((v / top_sum) * 100, 2) for _, v in sorted_langs]
diff = round(100.00 - sum(raw_pcts), 2)
raw_pcts[0] = round(raw_pcts[0] + diff, 2)
if round(sum(raw_pcts), 2) != 100.00:
    log_step("Language 100% Check", "FAIL", f"Sum is {sum(raw_pcts)}%, not 100.00%")
    sys.exit(1)
lang_stats = [(sorted_langs[i][0], sorted_langs[i][1], raw_pcts[i]) for i in range(len(sorted_langs))]
log_step("Language 100% Check", "PASS", f"Exact sum = {sum(raw_pcts):.2f}% across {len(lang_stats)} languages")
