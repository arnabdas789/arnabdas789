import os
import time
import json
import math
import hashlib
import subprocess
import urllib.request
from datetime import datetime, timezone
from concurrent.futures import ProcessPoolExecutor

GITHUB_USER = "arnabdas789"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
WORKERS = max(2, os.cpu_count() or 4)
HASH_TARGET_PER_CYCLE = 250_000_000  # Heavy CPU compute per cycle
MATRIX_SIZE = 1400
SLEEP_BETWEEN_CYCLES = 900  # 15 mins cooldown after heavy run

def fetch_github_stats():
    headers = {"User-Agent": "ArnabX-V1Z-Daemon"}
    if GITHUB_TOKEN:
        headers["Authorization"] = f"token {GITHUB_TOKEN}"
    
    repos = []
    page = 1
    while True:
        url = f"https://api.github.com/users/{GITHUB_USER}/repos?per_page=100&page={page}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = json.loads(resp.read().decode())
                if not data:
                    break
                repos.extend(data)
                page += 1
        except Exception as e:
            print(f"[WARN] API Fetch issue: {e}")
            break

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    total_forks = sum(r.get("forks_count", 0) for r in repos)
    languages = {}
    for r in repos:
        lang = r.get("language")
        if lang:
            languages[lang] = languages.get(lang, 0) + 1

    # Fetch followers
    followers = 0
    try:
        u_req = urllib.request.Request(f"https://api.github.com/users/{GITHUB_USER}", headers=headers)
        with urllib.request.urlopen(u_req, timeout=15) as resp:
            u_data = json.loads(resp.read().decode())
            followers = u_data.get("followers", 0)
    except Exception:
        pass

    return {
        "repo_count": len(repos),
        "stars": total_stars,
        "forks": total_forks,
        "followers": followers,
        "top_languages": sorted(languages.items(), key=lambda x: x[1], reverse=True)[:5]
    }

def hash_worker(chunk_size, seed):
    h = hashlib.sha256(seed.encode()).digest()
    for _ in range(chunk_size):
        h = hashlib.sha256(h).digest()
    return h.hex()

def fractal_row_worker(y, size):
    row_sum = 0
    cy = (y / size) * 3.0 - 1.5
    for x in range(size):
        cx = (x / size) * 3.0 - 1.5
        zx, zy = cx, cy
        it = 0
        while zx * zx + zy * zy < 4.0 and it < 120:
            zx, zy = zx * zx - zy * zy - 0.7269, 2.0 * zx * zy + 0.1889
            it += 1
        row_sum += it
    return row_sum

def generate_telemetry_svg(cycle, stats, merkle_root, fractal_checksum, elapsed_sec):
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    langs_str = " | ".join([f"{k} ({v})" for k, v in stats["top_languages"]]) or "Python | JS | Shell"
    
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="310" viewBox="0 0 900 310">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050811"/>
      <stop offset="50%" stop-color="#0b132b"/>
      <stop offset="100%" stop-color="#111d3a"/>
    </linearGradient>
    <linearGradient id="neon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00f5d4"/>
      <stop offset="50%" stop-color="#00bbf9"/>
      <stop offset="100%" stop-color="#9b5de5"/>
    </linearGradient>
  </defs>
  <rect width="900" height="310" rx="14" fill="url(#bg)" stroke="#1f365c" stroke-width="2"/>
  <rect x="20" y="18" width="860" height="4" rx="2" fill="url(#neon)"/>
  
  <text x="30" y="52" fill="#00f5d4" font-family="monospace" font-size="20" font-weight="bold">
    ⚡ ARNABX V1Z // 24x7 AUTONOMOUS ECOSYSTEM ENGINE
  </text>
  <text x="30" y="76" fill="#8d99ae" font-family="monospace" font-size="13">
    STATUS: ACTIVE DAEMON | CYCLE: #{cycle} | LAST SYNC: {now_utc}
  </text>

  <rect x="30" y="96" width="195" height="80" rx="8" fill="#0d1b2a" stroke="#00f5d4" stroke-width="1"/>
  <text x="45" y="122" fill="#8d99ae" font-family="monospace" font-size="12">REPOSITORIES</text>
  <text x="45" y="156" fill="#ffffff" font-family="monospace" font-size="28" font-weight="bold">{stats['repo_count']}</text>

  <rect x="245" y="96" width="195" height="80" rx="8" fill="#0d1b2a" stroke="#00bbf9" stroke-width="1"/>
  <text x="260" y="122" fill="#8d99ae" font-family="monospace" font-size="12">TOTAL STARS</text>
  <text x="260" y="156" fill="#ffd166" font-family="monospace" font-size="28" font-weight="bold">★ {stats['stars']}</text>

  <rect x="460" y="96" width="195" height="80" rx="8" fill="#0d1b2a" stroke="#9b5de5" stroke-width="1"/>
  <text x="475" y="122" fill="#8d99ae" font-family="monospace" font-size="12">FOLLOWERS</text>
  <text x="475" y="156" fill="#00f5d4" font-family="monospace" font-size="28" font-weight="bold">{stats['followers']}</text>

  <rect x="675" y="96" width="195" height="80" rx="8" fill="#0d1b2a" stroke="#f15bb5" stroke-width="1"/>
  <text x="690" y="122" fill="#8d99ae" font-family="monospace" font-size="12">CYCLE COMPUTE</text>
  <text x="690" y="156" fill="#ffffff" font-family="monospace" font-size="24" font-weight="bold">{elapsed_sec:.1f}s</text>

  <text x="30" y="210" fill="#00bbf9" font-family="monospace" font-size="13">TOP STACK   : {langs_str}</text>
  <text x="30" y="236" fill="#9b5de5" font-family="monospace" font-size="13">MERKLE PROOF: {merkle_root[:48]}...</text>
  <text x="30" y="262" fill="#00f5d4" font-family="monospace" font-size="13">FRACTAL HASH: {fractal_checksum} | WORKERS: {WORKERS} CORES</text>
  <text x="30" y="288" fill="#6c757d" font-family="monospace" font-size="11">AUTO-SYNCED BY V1Z DAEMON • STAR &amp; FORK TO COLLABORATE</text>
</svg>"""
    with open("assets/v1z-live-pulse.svg", "w") as f:
        f.write(svg)

def git_push_cycle(cycle, stars, followers):
    subprocess.run(["git", "add", "assets/v1z-live-pulse.svg", "data/v1z_state.json"], check=False)
    msg = f"chore(v1z-daemon): cycle #{cycle} telemetry sync [stars:{stars} | followers:{followers}]"
    subprocess.run(["git", "commit", "-m", msg], check=False)
    for attempt in range(1, 4):
        try:
            subprocess.run(["git", "pull", "--rebase", "--autostash", "origin", "main"], check=True)
            subprocess.run(["git", "push", "origin", "main"], check=True)
            print(f"[GIT] Pushed cycle #{cycle} successfully on attempt {attempt}.")
            return
        except subprocess.CalledProcessError as e:
            print(f"[GIT RETRY {attempt}/3] Lock contention, waiting 4s... ({e})")
            time.sleep(4)

def run_daemon():
    cycle = 1
    if os.path.exists("data/v1z_state.json"):
        try:
            with open("data/v1z_state.json") as f:
                cycle = json.load(f).get("last_cycle", 0) + 1
        except Exception:
            pass

    print(f"=== Starting V1Z 24/7 Autonomous Worker on {WORKERS} cores ===")
    while True:
        start_t = time.time()
        print(f"\n[CYCLE #{cycle}] Starting heavy ecosystem & compute pipeline...")

        # 1. Fetch Live GitHub Stats
        stats = fetch_github_stats()
        print(f"[STAGE 1] Repos: {stats['repo_count']} | Stars: {stats['stars']} | Followers: {stats['followers']}")

        # 2. Multi-core SHA-256 Proof-of-Work
        chunk = HASH_TARGET_PER_CYCLE // WORKERS
        with ProcessPoolExecutor(max_workers=WORKERS) as ex:
            futures = [ex.submit(hash_worker, chunk, f"arnabx-{cycle}-{i}") for i in range(WORKERS)]
            digests = [f.result() for f in futures]
        merkle_root = hashlib.sha256("".join(digests).encode()).hexdigest().upper()
        print(f"[STAGE 2] Merkle Root: {merkle_root[:24]}...")

        # 3. Heavy Julia Fractal Matrix
        with ProcessPoolExecutor(max_workers=WORKERS) as ex:
            rows = list(ex.map(fractal_row_worker, range(MATRIX_SIZE), [MATRIX_SIZE]*MATRIX_SIZE))
        fractal_checksum = hashlib.md5(str(sum(rows)).encode()).hexdigest().upper()
        print(f"[STAGE 3] Fractal Matrix ({MATRIX_SIZE}x{MATRIX_SIZE}) Checksum: {fractal_checksum}")

        elapsed = time.time() - start_t

        # 4. Save State & Render Live SVG
        state = {
            "last_cycle": cycle,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "stats": stats,
            "merkle_root": merkle_root,
            "fractal_checksum": fractal_checksum,
            "compute_seconds": round(elapsed, 2)
        }
        with open("data/v1z_state.json", "w") as f:
            json.dump(state, f, indent=2)

        generate_telemetry_svg(cycle, stats, merkle_root, fractal_checksum, elapsed)
        print(f"[STAGE 4] SVG Rendered in {elapsed:.1f}s. Pushing to GitHub...")

        # 5. Auto-Commit & Push
        git_push_cycle(cycle, stats["stars"], stats["followers"])

        cycle += 1
        print(f"[SLEEP] Cooling down for {SLEEP_BETWEEN_CYCLES // 60} minutes before next cycle...")
        time.sleep(SLEEP_BETWEEN_CYCLES)

if __name__ == "__main__":
    run_daemon()
