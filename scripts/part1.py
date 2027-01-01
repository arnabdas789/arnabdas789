import os, sys, re, json, time, math, hashlib, shutil, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

START_TS = time.time()
USER = os.getenv("TARGET_USER", "").strip()
if not USER:
    print("[FATAL] Empty TARGET_USER")
    sys.exit(1)

OUT_DIR = os.getenv("OUT_DIR", ".").strip()
MODE = os.getenv("RUN_MODE", "PROD").strip()
TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
API_HOST = "https://" + "api.github.com"
GH_HOST = "https://" + "github.com"
CACHE_FILE = ".cache/verified_snapshot.json"
REPORT_LOG = []

def log_step(name, status, detail=""):
    REPORT_LOG.append({"step": name, "status": status, "detail": detail, "t": round(time.time() - START_TS, 2)})
    print(f"[{status}] {name}: {detail}")

def fetch_api(url, retries=3):
    last_err = "UNKNOWN"
    for attempt in range(retries):
        req = urllib.request.Request(url, headers={
            "User-Agent": "ArnabX-18Point-Hardened-Engine/3.1",
            "Accept": "application/vnd.github.v3+json"
        })
        if TOKEN:
            req.add_header("Authorization", f"Bearer {TOKEN}")
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                return json.loads(r.read().decode("utf-8")), "OK"
        except urllib.error.HTTPError as e:
            if e.code in (403, 429):
                time.sleep(2 ** attempt)
                last_err = "RATE_LIMIT"
            else:
                return None, f"HTTP_{e.code}"
        except Exception:
            time.sleep(1.5 ** attempt)
            last_err = "NETWORK_ERR"
    return None, last_err

def load_cache():
    if os.path.exists(CACHE_FILE):
        try:
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return None
    return None
