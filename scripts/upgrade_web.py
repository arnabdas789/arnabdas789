import re

p = "scripts/sync_ecosystem.py"
code = open(p).read()

# Replace the portfolio HTML template inside sync_ecosystem.py with the Cyber-HUD v5 Web App
new_html_block = '''html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Arnab Das • Cyber-HUD App Store ({len(repos)} Live Engines)</title>
<style>
*{{box-sizing:border-box}}
body{{margin:0;font-family:system-ui,-apple-system,sans-serif;background:#030712;color:#f8fafc;background-image:linear-gradient(rgba(30,41,59,.35) 1px,transparent 1px),linear-gradient(90deg,rgba(30,41,59,.35) 1px,transparent 1px);background-size:32px 32px;padding:20px}}
.wrap{{max-width:1200px;margin:auto}}
.hero{{background:linear-gradient(135deg,#060d1f,#0f172a);border:1.5px solid #00f0ff;border-radius:20px;padding:24px;display:flex;gap:22px;align-items:center;flex-wrap:wrap;box-shadow:0 0 30px rgba(0,240,255,.15);margin-bottom:20px}}
.av{{width:92px;height:92px;border-radius:50%;border:3px solid #a855f7;box-shadow:0 0 18px rgba(168,85,247,.6);object-fit:cover}}
.hero h1{{margin:0;font-size:2rem;background:linear-gradient(90deg,#fff,#38bdf8,#a855f7);-webkit-background-clip:text;-webkit-text-fill-color:transparent}}
.sub{{color:#94a3b8;margin:6px 0 12px;font-size:.95rem}}
.pills{{display:flex;gap:8px;flex-wrap:wrap}}
.btn{{padding:8px 14px;border-radius:10px;text-decoration:none;font-weight:700;font-size:.85rem;transition:.2s}}
.b1{{background:#0284c7;color:#fff}}.b2{{background:#7c3aed;color:#fff}}.b3{{background:#059669;color:#fff}}.b4{{background:#1e293b;color:#38bdf8;border:1px solid #334155}}
.btn:hover{{transform:translateY(-2px);filter:brightness(1.15)}}
.controls{{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:18px}}
input{{flex:1;min-width:240px;padding:12px 16px;border-radius:12px;border:1px solid #00f0ff;background:rgba(15,23,42,.9);color:#fff;font-size:1rem;outline:none}}
.tabs{{display:flex;gap:8px;flex-wrap:wrap}}
.tab{{background:#0f172a;color:#cbd5e1;border:1px solid #334155;padding:9px 14px;border-radius:10px;cursor:pointer;font-weight:700;font-size:.85rem}}
.tab.active,.tab:hover{{background:#0284c7;color:#fff;border-color:#38bdf8}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:15px}}
.card{{background:rgba(15,23,42,.88);backdrop-filter:blur(10px);border:1px solid #1e293b;border-radius:16px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;transition:.22s}}
.card:hover{{border-color:#00f0ff;transform:translateY(-4px);box-shadow:0 8px 24px rgba(0,240,255,.15)}}
.card h3{{margin:0 0 8px;color:#38bdf8;font-size:1.08rem}}
.card p{{margin:0 0 14px;color:#94a3b8;font-size:.88rem;line-height:1.45}}
.links{{display:flex;gap:8px}}
.links a{{flex:1;text-align:center;padding:8px;border-radius:8px;text-decoration:none;font-weight:700;font-size:.82rem}}
.live{{background:linear-gradient(90deg,#0284c7,#2563eb);color:#fff}}
.src{{background:#1e293b;color:#cbd5e1;border:1px solid #334155}}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <img class="av" src="https://githubusercontent.com" alt="Arnab Das"/>
    <div>
      <h1>Arnab Das • Cyber-HUD App Store</h1>
      <div class="sub">31-Pillar ArnabX Ecosystem • {len(repos)} Live Engines • {total_stars} Stars</div>
      <div class="pills">
        <a class="btn b1" href="./lab/">⚡ 15-Engine Super-Lab</a>
        <a class="btn b2" href="https://github.io">🛰️ Live Ops Tower</a>
        <a class="btn b3" href="https://vercel.app">🌐 Master Portal</a>
        <a class="btn b4" href="https://github.com">🐙 GitHub Profile</a>
      </div>
    </div>
  </div>
  <div class="controls">
    <input id="q" placeholder="🔍 Search {len(repos)} live engines (quantum, crypto, ai, graph, physics, tree)..." oninput="flt()"/>
    <div class="tabs">
      <button class="tab active" onclick="setCat('',this)">All ({len(repos)})</button>
      <button class="tab" onclick="setCat('crypto security aes rsa sha crc elliptic',this)">🔐 Crypto</button>
      <button class="tab" onclick="setCat('quantum physics gravity lorenz bloch black',this)">⚛️ Quantum & Physics</button>
      <button class="tab" onclick="setCat('ai ml kmeans markov kalman neural',this)">🤖 AI & ML</button>
      <button class="tab" onclick="setCat('tree graph dijkstra sort parser vm cli',this)">⚙️ CS & Systems</button>
    </div>
  </div>
  <div class="grid" id="grid">
    {"".join(f'<div class="card"><div><h3>{r["name"]}</h3><p>{r.get("description") or "Interactive ArnabX Engine"}</p></div><div class="links"><a class="live" href="https://github.io{r["name"]}/" target="_blank">🚀 Launch Live</a><a class="src" href="{r["html_url"]}" target="_blank">💻 Code</a></div></div>' for r in repos)}
  </div>
</div>
<script>
let cat="";
function setCat(c,el){{cat=c;document.querySelectorAll(".tab").forEach(b=>b.classList.remove("active"));el.classList.add("active");flt();}}
function flt(){{
  const v=document.getElementById("q").value.toLowerCase();
  const keys=cat?cat.split(" "):[];
  document.querySelectorAll(".card").forEach(c=>{{
    const txt=c.textContent.toLowerCase();
    const mSearch=!v||txt.includes(v);
    const mCat=!keys.length||keys.some(k=>txt.includes(k));
    c.style.display=(mSearch&&mCat)?"":"none";
  }});
}}
</script>
</body>
</html>"""'''

pattern = re.compile(r'html\s*=\s*f""".*?"""', re.S)
if pattern.search(code):
    code = pattern.sub(new_html_block, code, count=1)
    open(p, "w").write(code)
    print("✅ Upgraded sync_ecosystem.py with Cyber-HUD v5 Website!")
else:
    print("⚠️ Pattern not matched; check template.")
