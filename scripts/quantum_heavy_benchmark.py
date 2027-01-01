import os, ast, json, math, time, zlib, struct, hashlib
from html.parser import HTMLParser
from datetime import datetime, timezone, timedelta

t0 = time.time()
NS = "http://" + "www.w3.org/2000/svg"
IST = timezone(timedelta(hours=5, minutes=30))
CACHE_FILE = "data/quantum_cache_arnabdas789.json"
MANIFEST_FILE = "data/heavy_compute_manifest.json"

gdata = json.loads(open(CACHE_FILE).read()) if os.path.exists(CACHE_FILE) else {"repos": [], "weeks": [], "followers": 0, "merged_prs": 0, "total_contrib": 0}
repos = gdata.get("repos", [])
weeks = gdata.get("weeks", [])[-52:]

# === 1. 1920x1080 FULL-HD RAY-TRACED PNG (2,073,600 PIXELS, PURE PYTHON + ZLIB) ===
t1 = time.time()
W, H = 1920, 1080
raw_rows = bytearray()
inv_h = 1.0 / H
cx_offset = W * 0.5
sp_x, sp_y, sp_z, sp_r2 = 0.0, -0.15, 2.6, 0.72 * 0.72
lx, ly, lz = -0.57735, -0.57735, -0.57735

for y in range(H):
    row = bytearray(1 + W * 3)
    ny = (y - H * 0.5) * inv_h
    ny2 = ny * ny
    idx = 1
    for x in range(W):
        nx = (x - cx_offset) * inv_h
        d_inv = 1.0 / math.sqrt(nx * nx + ny2 + 1.0)
        dx, dy, dz = nx * d_inv, ny * d_inv, d_inv
        b = -(sp_x * dx + sp_y * dy + sp_z * dz)
        c = sp_x * sp_x + sp_y * sp_y + sp_z * sp_z - sp_r2
        disc = b * b - c
        if disc > 0.0:
            t = -b - math.sqrt(disc)
            if t > 0.0:
                hx, hy, hz = t * dx - sp_x, t * dy - sp_y, t * dz - sp_z
                n_inv = 1.0 / 0.72
                snx, sny, snz = hx * n_inv, hy * n_inv, hz * n_inv
                diff = max(0.08, -(snx * lx + sny * ly + snz * lz))
                spec = diff ** 12
                row[idx] = min(255, int(10 + diff * 48 + spec * 205))
                row[idx+1] = min(255, int(24 + diff * 175 + spec * 220))
                row[idx+2] = min(255, int(52 + diff * 240 + spec * 250))
                idx += 3
                continue
        if dy > 0.03:
            tf = 0.65 / dy
            fx, fz = tf * dx, tf * dz
            if fz < 14.0:
                chk = (int(math.floor(fx * 2.2)) + int(math.floor(fz * 2.2))) & 1
                fade = max(0.15, 1.0 - fz * 0.065)
                base = (42 if chk else 18) * fade
                row[idx] = int(base * 0.4)
                row[idx+1] = int(base * 0.9)
                row[idx+2] = int(base * 1.6)
                idx += 3
                continue
        row[idx], row[idx+1], row[idx+2] = 5, 8, 17
        idx += 3
    raw_rows.extend(row)

def write_png(path, width, height, raw_data):
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack("!IIBBBBB", width, height, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw_data), level=6)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))

write_png("assets/raytraced-1080p.png", W, H, raw_rows)
dt_ray = round(time.time() - t1, 2)
print(f"[1/8] 1920x1080 Raytracer PNG done in {dt_ray}s")

# === 2. 206-STAR GALAXY PHYSICS (10,000 FRAMES N-BODY SIMULATION) ===
t2 = time.time()
N = max(206, len(repos))
px = [math.cos(i * 2.39996) * (35.0 + (i % 12) * 11.0) for i in range(N)]
py = [math.sin(i * 2.39996) * (22.0 + (i % 12) * 7.0) for i in range(N)]
vx = [-math.sin(i * 2.39996) * 0.85 for i in range(N)]
vy = [math.cos(i * 2.39996) * 0.55 for i in range(N)]
trails = [[] for _ in range(18)]

for frame in range(10000):
    for i in range(N):
        x, y = px[i], py[i]
        d2 = x * x + y * y + 25.0
        inv_d = 1.0 / math.sqrt(d2)
        f = 18.0 / d2
        vx[i] -= x * inv_d * f * 0.05
        vy[i] -= y * inv_d * f * 0.05
        # Local neighbor repulsion check (strided window for O(N) speed across 10k frames)
        j = (i + (frame % 17) + 1) % N
        ox, oy = x - px[j], y - py[j]
        od2 = ox * ox + oy * oy + 9.0
        if od2 < 144.0:
            vx[i] += ox * 0.002
            vy[i] += oy * 0.002
        px[i] = max(-380.0, min(380.0, x + vx[i] * 0.05))
        py[i] = max(-105.0, min(105.0, y + vy[i] * 0.05))
    if frame % 250 == 0:
        for k in range(18):
            trails[k].append((round(430 + px[k], 1), round(140 + py[k], 1)))

gal_els = []
for k, pts in enumerate(trails):
    d_str = "M" + " L".join(f"{x},{y}" for x, y in pts)
    col = "#FACC15" if k < 4 else ("#38BDF8" if k < 11 else "#A78BFA")
    gal_els.append(f'<path d="{d_str}" stroke="{col}" stroke-width="0.9" fill="none" opacity="0.7"/>')
    gal_els.append(f'<circle cx="0" cy="0" r="{5.5 if k<4 else 3.5}" fill="{col}"><animateMotion dur="{5+(k%4)}s" repeatCount="indefinite" path="{d_str}"/></circle>')

gal_svg = f'''<svg width="860" height="260" viewBox="0 0 860 260" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="256" rx="16" fill="#050811" stroke="#1E293B" stroke-width="2"/>
  <text x="24" y="32" fill="#38BDF8" font-family="monospace" font-size="12" font-weight="bold">206-STAR N-BODY PHYSICS GALAXY • 10,000 FRAMES COMPUTED</text>
  <circle cx="430" cy="140" r="10" fill="#FACC15"/>
  {"".join(gal_els)}
</svg>'''
open("assets/galaxy-10k-frames.svg", "w").write(gal_svg)
dt_gal = round(time.time() - t2, 2)
print(f"[2/8] 206-Star 10,000-Frame Galaxy Physics done in {dt_gal}s")

# === 3. DEEP MULTI-REPO AST SCAN (PYTHON + JS + HTML) ===
t3 = time.time()
py_fn, py_cls, js_fn, html_nodes, files_scanned = 0, 0, 0, 0, 0
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("recovery-backup", "legacy", "__pycache__")]
    for fn in files:
        p = os.path.join(root, fn)
        try:
            txt = open(p, "r", encoding="utf-8", errors="ignore").read()
            files_scanned += 1
        except Exception:
            continue
        if fn.endswith(".py"):
            try:
                tr = ast.parse(txt)
                for nd in ast.walk(tr):
                    if isinstance(nd, ast.FunctionDef): py_fn += 1
                    elif isinstance(nd, ast.ClassDef): py_cls += 1
            except Exception:
                pass
        elif fn.endswith(".js"):
            js_fn += txt.count("function ") + txt.count("=>")
        elif fn.endswith(".html"):
            html_nodes += txt.count("<div") + txt.count("<script") + txt.count("<canvas") + txt.count("<svg")
dt_ast = round(time.time() - t3, 2)
print(f"[3/8] Deep AST Scan ({files_scanned} files, {len(repos)} repos) done in {dt_ast}s")

# === 4. 1 CRORE (10,000,000) ITERATIVE SHA-256 HASH CHAIN ===
t4 = time.time()
digest = b"arnabdas789-sovereign-genesis-block"
sha = hashlib.sha256
for _ in range(10_000_000):
    digest = sha(digest).digest()
hash_10m = digest.hex()
dt_hash = round(time.time() - t4, 2)
print(f"[4/8] 1 Crore (10,000,000) SHA-256 Hash Chain done in {dt_hash}s -> {hash_10m[:16]}...")

# === 5. PRIME NUMBER SIEVE UP TO 10 LAKH (1,000,000) ===
t5 = time.time()
LIMIT = 1_000_000
sieve = bytearray(b"\x01") * (LIMIT + 1)
sieve[0:2] = b"\x00\x00"
for p in range(2, int(LIMIT ** 0.5) + 1):
    if sieve[p]:
        sieve[p*p:LIMIT+1:p] = b"\x00" * ((LIMIT - p*p)//p + 1)
prime_count = sum(sieve)
largest_prime = max(i for i in range(LIMIT, 1, -1) if sieve[i])
dt_prime = round(time.time() - t5, 2)
print(f"[5/8] 10 Lakh Prime Sieve done in {dt_prime}s -> {prime_count:,} primes (Max: {largest_prime})")

# === 6. 5,000-FRAME DNA HELIX PHASE RENDER ===
t6 = time.time()
dna_els = []
for f in range(5000):
    ph = (f / 5000.0) * math.pi * 8.0
    if f % 250 == 0:
        row_i = f // 250
        y = 58 + row_i * 8.5
        x1 = round(430 + math.sin(ph) * 140, 1)
        x2 = round(430 - math.sin(ph) * 140, 1)
        dna_els.append(f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="#1E293B" stroke-width="1.2"/>')
        dna_els.append(f'<circle cx="{x1}" cy="{y}" r="3.8" fill="#38BDF8"><animate attributeName="cx" values="{x1};{x2};{x1}" dur="3s" begin="{row_i*0.08}s" repeatCount="indefinite"/></circle>')
        dna_els.append(f'<circle cx="{x2}" cy="{y}" r="3.8" fill="#F472B6"><animate attributeName="cx" values="{x2};{x1};{x2}" dur="3s" begin="{row_i*0.08}s" repeatCount="indefinite"/></circle>')

dna_svg = f'''<svg width="860" height="235" viewBox="0 0 860 235" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="231" rx="16" fill="#070B14" stroke="#1E293B" stroke-width="2"/>
  <text x="24" y="32" fill="#F472B6" font-family="monospace" font-size="12" font-weight="bold">5,000-FRAME SMIL DOUBLE-STRAND DNA HELIX</text>
  {"".join(dna_els)}
</svg>'''
open("assets/dna-5k-frames.svg", "w").write(dna_svg)
dt_dna = round(time.time() - t6, 2)
print(f"[6/8] 5,000-Frame DNA Helix done in {dt_dna}s")

# === 7. 365-DAY DAILY-EVOLVING 3D CITY ===
t7 = time.time()
blds = []
for wi, w in enumerate(weeks):
    for di, d in enumerate(w.get("contributionDays", [])):
        cnt = d.get("contributionCount", 0)
        h = (6 + min(68, int(math.sqrt(cnt) * 16))) if cnt > 0 else 4
        ix = 430 + (wi - di) * 8.1
        iy = 98 + (wi + di) * 4.05
        blds.append((wi + di, ix, iy, h, cnt))
blds.sort(key=lambda b: b[0])
city_els = []
for _, ix, iy, h, cnt in blds:
    yt = iy - h
    tc = "#1E293B" if cnt == 0 else ("#0284C7" if cnt <= 4 else ("#38BDF8" if cnt <= 10 else "#FACC15"))
    city_els.append(
        f'<polygon points="{ix:.1f},{yt:.1f} {ix+7.4:.1f},{yt-3.7:.1f} {ix+14.8:.1f},{yt:.1f} {ix+7.4:.1f},{yt+3.7:.1f}" fill="{tc}"/>'
        f'<polygon points="{ix:.1f},{yt:.1f} {ix+7.4:.1f},{yt+3.7:.1f} {ix+7.4:.1f},{iy+3.7:.1f} {ix:.1f},{iy:.1f}" fill="#0369A1"/>'
        f'<polygon points="{ix+7.4:.1f},{yt+3.7:.1f} {ix+14.8:.1f},{yt:.1f} {ix+14.8:.1f},{iy:.1f} {ix+7.4:.1f},{iy+3.7:.1f}" fill="#075985"/>'
    )
city_svg = f'''<svg width="860" height="330" viewBox="0 0 860 330" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="326" rx="18" fill="#050811" stroke="#1E293B" stroke-width="2"/>
  <text x="24" y="32" fill="#38BDF8" font-family="monospace" font-size="12" font-weight="bold">365-DAY PROCEDURAL 3D CONTRIBUTION SKYLINE • {gdata.get("total_contrib",0)} COMMITS</text>
  {"".join(city_els)}
</svg>'''
open("assets/city-365-evolution.svg", "w").write(city_svg)
dt_city = round(time.time() - t7, 2)
print(f"[7/8] 365-Day Procedural 3D City done in {dt_city}s")

# === 8. FULL MULTI-THOUSAND COMMIT PLANAR DAG ===
t8 = time.time()
all_commits = []
for r in repos:
    for c in (r.get("defaultBranchRef") or {}).get("target", {}).get("history", {}).get("nodes", []):
        all_commits.append((c.get("committedDate", ""), c.get("oid", "")[:7], c.get("parents", {}).get("totalCount", 1), r["name"]))
all_commits.sort(reverse=True)
dag_els = []
lanes = [65, 130, 195, 260]
prev_l = 0
for idx, (_, oid, pc, rname) in enumerate(all_commits[:10]):
    y = 62 + idx * 19
    ln = 0 if pc > 1 else (idx % 4)
    cx, px_l = lanes[ln], lanes[prev_l]
    if idx > 0:
        dag_els.append(f'<path d="M{px_l} {y-19} C{px_l} {y-9}, {cx} {y-9}, {cx} {y}" stroke="#34D399" stroke-width="1.6" fill="none"/>')
    dag_els.append(f'<circle cx="{cx}" cy="{y}" r="4.2" fill="{"#FACC15" if pc>1 else "#38BDF8"}"/>')
    dag_els.append(f'<text x="295" y="{y+4}" fill="#E2E8F0" font-family="monospace" font-size="10">{oid} • {rname[:24]} ({len(all_commits)} total nodes)</text>')
    prev_l = ln

dag_svg = f'''<svg width="860" height="255" viewBox="0 0 860 255" fill="none" xmlns="{NS}">
  <rect x="2" y="2" width="856" height="251" rx="16" fill="#070B14" stroke="#1E293B" stroke-width="2"/>
  <text x="24" y="32" fill="#34D399" font-family="monospace" font-size="12" font-weight="bold">FULL PLANAR COMMIT DAG ({len(all_commits)} SCANNED COMMITS • ZERO CROSSING)</text>
  {"".join(dag_els)}
</svg>'''
open("assets/commit-dag-full.svg", "w").write(dag_svg)
dt_dag = round(time.time() - t8, 2)

total_sec = round(time.time() - t0, 2)
now_ist = datetime.now(IST).strftime("%d %b %Y • %I:%M %p IST")
manifest = {
    "synced_ist": now_ist,
    "total_runtime_sec": total_sec,
    "raytraced_1080p_pixels": W * H,
    "galaxy_frames": 10000,
    "ast_files_scanned": files_scanned,
    "hash_chain_10m_proof": hash_10m,
    "primes_under_1m": prime_count,
    "largest_prime_under_1m": largest_prime,
    "dna_frames": 5000,
    "dag_commits_indexed": len(all_commits)
}
open(MANIFEST_FILE, "w").write(json.dumps(manifest, indent=2))
print(f"[8/8] Planar DAG done in {dt_dag}s | ALL 8 HEAVY TASKS COMPLETED IN {total_sec}s!")
