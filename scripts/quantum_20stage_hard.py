import os, sys, ast, json, math, time, zlib, struct, hashlib
from datetime import datetime, timezone, timedelta

sys.set_int_max_str_digits(500000)
t0 = time.time()
NS = "http://" + "www.w3.org/2000/svg"
IST = timezone(timedelta(hours=5, minutes=30))
CKPT = "data/stage20_ckpt.json"
MANIFEST = "data/stage20_manifest.json"

st = json.loads(open(CKPT).read()) if os.path.exists(CKPT) else {}
def save(k, v):
    st[k] = v
    open(CKPT, "w").write(json.dumps(st))

def hash_chain(seed_hex, rounds):
    d = bytes.fromhex(seed_hex)
    sha = hashlib.sha256
    for _ in range(rounds):
        d = sha(d).digest()
    return d.hex()

def prime_sieve(limit):
    s = bytearray(b"\x01") * (limit + 1)
    s[0:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if s[p]:
            s[p*p:limit+1:p] = b"\x00" * ((limit - p*p)//p + 1)
    cnt = sum(s)
    peak = max(i for i in range(limit, 1, -1) if s[i])
    return cnt, peak

def fib_fast(n):
    def fd(k):
        if k == 0:
            return (0, 1)
        a, b = fd(k >> 1)
        c = a * ((b << 1) - a)
        d = a * a + b * b
        return (d, c + d) if (k & 1) else (c, d)
    val = fd(n)[0]
    s = str(val)
    return len(s), s[-16:], hashlib.sha256(s.encode()).hexdigest()[:16]

def render_mandelbrot(path, w, h, cx, cy, zoom, max_it):
    rows = bytearray()
    esc = 0
    for y in range(h):
        row = bytearray(1 + w * 3)
        ci = cy + (y - h * 0.5) * (zoom / h)
        idx = 1
        for x in range(w):
            cr = cx + (x - w * 0.5) * (zoom / h)
            zr = zi = zr2 = zi2 = 0.0
            it = 0
            while zr2 + zi2 <= 4.0 and it < max_it:
                zi = 2.0 * zr * zi + ci
                zr = zr2 - zi2 + cr
                zr2 = zr * zr
                zi2 = zi * zi
                it += 1
            if it < max_it:
                esc += 1
                t = (it % 48) / 48.0
                row[idx] = int(12 + 190 * (t * t))
                row[idx+1] = int(24 + 220 * t)
                row[idx+2] = int(56 + 199 * math.sqrt(t))
            else:
                row[idx], row[idx+1], row[idx+2] = 4, 7, 16
            idx += 3
        rows.extend(row)
    def chunk(tag, data):
        return struct.pack("!I", len(data)) + tag + data + struct.pack("!I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    ihdr = struct.pack("!IIBBBBB", w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(rows), level=6)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))
    return esc

def run_galaxy(stars, steps=120):
    px = [math.cos(i * 2.39996) * (24.0 + (i % 25) * 12.0) for i in range(stars)]
    py = [math.sin(i * 2.39996) * (16.0 + (i % 25) * 3.8) for i in range(stars)]
    vx = [-math.sin(i * 2.39996) * 0.9 for i in range(stars)]
    vy = [math.cos(i * 2.39996) * 0.45 for i in range(stars)]
    for _ in range(steps):
        for i in range(stars):
            x, y = px[i], py[i]
            d2 = x * x + y * y + 36.0
            f = 24.0 / (d2 * math.sqrt(d2))
            vx[i] -= x * f
            vy[i] -= y * f
            px[i] = max(-400.0, min(400.0, x + vx[i]))
            py[i] = max(-110.0, min(110.0, y + vy[i]))
    return [(round(430 + px[i], 1), round(140 + py[i], 1)) for i in range(0, stars, max(1, stars // 180))]

def run_step(num, label, fn):
    key = f"s{num}"
    if key not in st:
        ts = time.time()
        res = fn()
        save(key, {"stage": num, "label": label, "sec": round(time.time() - ts, 2), "out": res})
    print(f"[Stage {num:02d}/20] {label} -> {st[key]['sec']}s | {st[key]['out']}")

gen_seed = hashlib.sha256(b"arnabdas789-20stage-quantum").hexdigest()

run_step(1, "Hash Chain 20 Lakh (2,000,000)", lambda: hash_chain(gen_seed, 2_000_000)[:20])
run_step(2, "Prime Sieve 20,000", lambda: dict(zip(["count", "peak"], prime_sieve(20_000))))
run_step(3, "Mandelbrot 800x600", lambda: {"escaped": render_mandelbrot("assets/mandelbrot-s03-800x600.png", 800, 600, -0.7436, 0.1318, 0.015, 250)})
run_step(4, "N-Body Galaxy 300 Stars", lambda: {"stars": 300, "sample_count": len(run_galaxy(300))})
run_step(5, "Fibonacci F(200,000)", lambda: dict(zip(["digits", "tail", "sha256"], fib_fast(200_000))))

def scan_all_files():
    f_cnt, b_cnt, l_cnt = 0, 0, 0
    for r, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("recovery-backup", "legacy", "__pycache__")]
        for fn in files:
            p = os.path.join(r, fn)
            try:
                data = open(p, "rb").read()
                f_cnt += 1
                b_cnt += len(data)
                l_cnt += data.count(b"\n")
            except Exception:
                pass
    return {"files": f_cnt, "bytes": b_cnt, "lines": l_cnt}

run_step(6, "Full Repo File & Byte Scan", scan_all_files)
run_step(7, "Hash Chain 30 Lakh (3,000,000)", lambda: hash_chain(st["s1"]["out"].ljust(64, "0"), 3_000_000)[:20])
run_step(8, "Mandelbrot Zoom 1000x750", lambda: {"escaped": render_mandelbrot("assets/mandelbrot-s08-1000x750.png", 1000, 750, -0.74364, 0.13182, 0.004, 350)})
run_step(9, "Prime Sieve 30,000", lambda: dict(zip(["count", "peak"], prime_sieve(30_000))))
run_step(10, "N-Body Galaxy 400 Stars", lambda: {"stars": 400, "sample_count": len(run_galaxy(400))})
run_step(11, "Fibonacci F(300,000)", lambda: dict(zip(["digits", "tail", "sha256"], fib_fast(300_000))))

def full_ast_scan():
    py_f, py_c, js_f, html_t = 0, 0, 0, 0
    for r, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in ("recovery-backup", "legacy", "__pycache__")]
        for fn in files:
            p = os.path.join(r, fn)
            try:
                txt = open(p, "r", encoding="utf-8", errors="ignore").read()
            except Exception:
                continue
            if fn.endswith(".py"):
                try:
                    tr = ast.parse(txt)
                    for nd in ast.walk(tr):
                        if isinstance(nd, ast.FunctionDef): py_f += 1
                        elif isinstance(nd, ast.ClassDef): py_c += 1
                except Exception:
                    pass
            elif fn.endswith(".js"):
                js_f += txt.count("function ") + txt.count("=>")
            elif fn.endswith(".html"):
                html_t += txt.count("<")
    return {"py_funcs": py_f, "py_classes": py_c, "js_funcs": js_f, "html_tags": html_t}

run_step(12, "Multi-Repo AST Code Scan", full_ast_scan)
run_step(13, "Hash Chain 40 Lakh (4,000,000)", lambda: hash_chain(st["s7"]["out"].ljust(64, "0"), 4_000_000)[:20])
run_step(14, "Mandelbrot 1200x900", lambda: {"escaped": render_mandelbrot("assets/mandelbrot-s14-1200x900.png", 1200, 900, -0.743643, 0.131825, 0.0012, 450)})
run_step(15, "Prime Sieve 40,000", lambda: dict(zip(["count", "peak"], prime_sieve(40_000))))

def galaxy_500_svg():
    pts = run_galaxy(500, 160)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{2.4 if i%10==0 else 1.4}" fill="{"#FACC15" if i%10==0 else "#38BDF8"}"/>' for i, (x, y) in enumerate(pts))
    svg = f'<svg width="860" height="260" viewBox="0 0 860 260" fill="none" xmlns="{NS}"><rect x="2" y="2" width="856" height="256" rx="16" fill="#050811" stroke="#38BDF8" stroke-width="2"/><text x="24" y="32" fill="#38BDF8" font-family="monospace" font-size="12" font-weight="bold">STAGE 16 // 500-STAR N-BODY GRAVITATIONAL GALAXY</text><circle cx="430" cy="140" r="9" fill="#FACC15"/>{dots}</svg>'
    open("assets/galaxy-s16-500stars.svg", "w").write(svg)
    return {"stars": 500, "rendered_nodes": len(pts)}

run_step(16, "N-Body Galaxy 500 Stars", galaxy_500_svg)
run_step(17, "Fibonacci F(400,000)", lambda: dict(zip(["digits", "tail", "sha256"], fib_fast(400_000))))
run_step(18, "Hash Chain 50 Lakh (5,000,000)", lambda: hash_chain(st["s13"]["out"].ljust(64, "0"), 5_000_000)[:20])
run_step(19, "Mandelbrot Ultra 1600x1200", lambda: {"escaped": render_mandelbrot("assets/mandelbrot-s19-1600x1200.png", 1600, 1200, -0.7436438, 0.1318259, 0.00035, 600)})
run_step(20, "Final Hash Seal 60 Lakh (6,000,000)", lambda: hash_chain(st["s18"]["out"].ljust(64, "0"), 6_000_000))

tot_sec = round(time.time() - t0, 2)
now_ist = datetime.now(IST).strftime("%d %b %Y • %I:%M %p IST")
manifest = {
    "synced_ist": now_ist,
    "total_runtime_sec": tot_sec,
    "total_chained_hashes": 20_000_000,
    "final_seal_hash": st["s20"]["out"],
    "stages": [st[f"s{i}"] for i in range(1, 21)]
}
open(MANIFEST, "w").write(json.dumps(manifest, indent=2))
print(f"🏆 ALL 20 HARD STAGES COMPLETED IN {tot_sec}s | FINAL SEAL: {st['s20']['out'][:24]}...")
