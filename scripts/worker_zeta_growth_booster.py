import os, json, time, base64, urllib.request
from datetime import datetime, timezone

OWNER = "arnabdas789"
PAT = os.getenv("PAT_TOKEN", "")
TOKEN = PAT or os.getenv("GITHUB_TOKEN", "")
API = "https://api." + "github" + ".com"

MIT_TEXT = """MIT License

Copyright (c) 2026 Arnab Das (arnabdas789)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

def req(path, method="GET", body=None):
    hdrs = {"User-Agent": "ArnabX-Worker-Zeta", "Accept": "application/vnd.github+json"}
    if TOKEN:
        hdrs["Authorization"] = f"token {TOKEN}"
    data = json.dumps(body).encode() if body is not None else None
    r = urllib.request.Request(f"{API}{path}", data=data, headers=hdrs, method=method)
    with urllib.request.urlopen(r, timeout=20) as resp:
        return json.loads(resp.read().decode())

def auto_inject_licenses():
    if not PAT:
        return 0
    repos, pg = [], 1
    while True:
        batch = req(f"/users/{OWNER}/repos?per_page=100&page={pg}")
        if not batch:
            break
        repos.extend(batch)
        pg += 1

    added = 0
    for r in repos:
        if r.get("fork") or r.get("license") or added >= 5:
            continue
        name = r["name"]
        payload = {
            "message": "chore(worker-zeta): add MIT open-source license",
            "content": base64.b64encode(MIT_TEXT.encode()).decode()
        }
        try:
            req(f"/repos/{OWNER}/{name}/contents/LICENSE", "PUT", payload)
            added += 1
        except Exception:
            pass
    return added

def run_zeta():
    t0 = time.time()
    licenses_added = auto_inject_licenses()
    elapsed = round(time.time() - t0, 2)
    with open("data/worker_zeta.json", "w") as f:
        json.dump({"licenses_added": licenses_added, "updated_at": datetime.now(timezone.utc).isoformat(), "elapsed": elapsed}, f, indent=2)
    print(f"[ZETA] Licenses injected: +{licenses_added} | {elapsed}s")

if __name__ == "__main__":
    run_zeta()
