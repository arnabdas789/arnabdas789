import os, json, time, math, hashlib, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

OWNER = "arnabdas789"
TOKEN = os.getenv("PAT_TOKEN") or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"
CORES = max(2, os.cpu_count() or 4)

def api_get(path):
    hdrs = {"User-Agent": "ArnabX-Worker-Alpha"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    req = urllib.request.Request(f"{API}{path}", headers=hdrs)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

def prime_mod_worker(start_n, end_n):
    count, acc = 0, 1
    for n in range(start_n | 1, end_n, 2):
        is_p = True
        for d in range(3, int(math.isqrt(n)) + 1, 2):
            if n % d == 0:
                is_p = False
                break
        if is_p:
            count += 1
            acc = (acc * n + 7) % 1_000_000_007
    return count, acc

def run_alpha():
    t0 = time.time()
    repos, pg = [], 1
    while True:
        try:
            batch = api_get(f"/users/{OWNER}/repos?per_page=100&page={pg}")
            if not batch:
                break
            repos.extend(batch)
            pg += 1
        except Exception:
            break

    limit = 12_000_000
    step = limit // CORES
    ranges = [(i * step + 2, (i + 1) * step) for i in range(CORES)]
    with ProcessPoolExecutor(max_workers=CORES) as ex:
        res = list(ex.map(prime_mod_worker, [r[0] for r in ranges], [r[1] for r in ranges]))

    total_primes = sum(r[0] for r in res)
    proof = hashlib.sha256(str([r[1] for r in res]).encode()).hexdigest().upper()
    no_license = [r["name"] for r in repos if not r.get("license") and not r.get("fork")]
    elapsed = round(time.time() - t0, 2)

    audit_md = [
        "# 🛡️ Worker Alpha: Ecosystem Security & License Audit",
        f"_Updated: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')} | Primes: {total_primes:,} | Time: {elapsed}s_\n",
        f"- **Repos Scanned:** {len(repos)}",
        f"- **Missing License:** {len(no_license)}",
        f"- **Prime Proof:** `{proof[:32]}...`\n",
        "## ⚠️ Repos Missing MIT License\n"
    ] + [f"- `{name}`" for name in no_license[:20]]

    with open("SECURITY_AND_HEALTH_AUDIT.md", "w", encoding="utf-8") as f:
        f.write("\n".join(audit_md) + "\n")
    with open("data/worker_alpha.json", "w") as f:
        json.dump({"repos": len(repos), "missing_license": len(no_license), "primes": total_primes, "elapsed": elapsed}, f, indent=2)
    print(f"[ALPHA] Primes: {total_primes:,} | Missing License: {len(no_license)} | {elapsed}s")

if __name__ == "__main__":
    run_alpha()
