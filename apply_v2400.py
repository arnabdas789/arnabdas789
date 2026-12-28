from pathlib import Path

p = Path("portfolio/index.html")
html = p.read_text(encoding="utf-8")

if "V2400-FLAGSHIP-SHOWCASE" in html:
    print("V2400 already exists. No changes made.")
    raise SystemExit(0)

css = """
/* V2400-FLAGSHIP-SHOWCASE */
body{background-color:#020617;background-image:radial-gradient(ellipse at 12% 0%,rgba(14,165,233,.16),transparent 34%),radial-gradient(ellipse at 88% 8%,rgba(139,92,246,.14),transparent 32%),linear-gradient(rgba(30,41,59,.24) 1px,transparent 1px),linear-gradient(90deg,rgba(30,41,59,.24) 1px,transparent 1px);background-size:auto,auto,32px 32px,32px 32px}
.showcase{margin:24px 0;padding:22px;border:1px solid rgba(56,189,248,.3);border-radius:20px;background:linear-gradient(135deg,#08142bf2,#0f172aeb)}
.showcase-head{display:flex;justify-content:space-between;align-items:end;gap:12px;flex-wrap:wrap;margin-bottom:17px}
.showcase-kicker{color:#22d3ee;font-size:.7rem;font-weight:900;letter-spacing:.2em}
.showcase h2{font-size:1.35rem;color:#f8fafc;margin:6px 0}
.showcase-note{font-size:.78rem;color:#94a3b8}
.featured-grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.feature-card{min-height:190px;display:flex;flex-direction:column;justify-content:space-between;gap:16px;padding:16px;border:1px solid #263750;border-radius:15px;background:linear-gradient(155deg,#0f233d,#070f1f);transition:.22s}
.feature-card:hover{transform:translateY(-5px);border-color:#38bdf8;box-shadow:0 12px 28px #0ea5e922}
.feature-index{font-size:.66rem;color:#64748b;font-weight:900;letter-spacing:.16em}
.feature-card h3{font-size:1rem;color:#e0f2fe;margin:9px 0 7px}
.feature-card p{font-size:.78rem;line-height:1.5;color:#94a3b8;margin:0}
.feature-tag{display:inline-block;margin-top:10px;padding:4px 7px;border:1px solid #22d3ee44;border-radius:6px;color:#67e8f9;font-size:.62rem;font-weight:800}
.feature-actions{display:flex;gap:7px}
.feature-actions a{flex:1;text-align:center;text-decoration:none;padding:8px 5px;border-radius:8px;font-size:.7rem;font-weight:850}
.feature-live{background:linear-gradient(90deg,#0284c7,#2563eb);color:white}
.feature-source{background:#17243a;border:1px solid #334155;color:#cbd5e1}
.section-line{height:1px;background:linear-gradient(90deg,transparent,#38bdf8,#a855f7,transparent);margin:22px 0}
@media(max-width:1050px){.featured-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:650px){.showcase{padding:15px}.featured-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.feature-card{min-height:205px;padding:12px}}
@media(max-width:390px){.featured-grid{grid-template-columns:1fr}}
"""

projects = [
("01 / RUNTIME","ARNAB × WASM","WebAssembly binary emitter, LEB128 encoder and native V8 execution engine.","WEBASSEMBLY","arnab-x-wasm"),
("02 / CRYPTOGRAPHY","ARNAB × ZKP","secp256k1 arithmetic, Schnorr zero-knowledge proofs and Pedersen commitments.","ZERO-KNOWLEDGE","arnab-x-zkp"),
("03 / DATABASE","ARNAB × SQL","MVCC snapshot-isolated relational SQL engine with B+Tree range indexing.","DATABASE ENGINE","arnab-x-sql"),
("04 / STORAGE","ARNAB × KV","LSM storage engine with Bloom filters, SSTables and leveled compaction.","STORAGE SYSTEM","arnab-x-kv"),
("05 / WORKSPACE","NEXUS COMMAND","Developer workspace with productivity tools and live telemetry.","DEV COMMAND CENTER","nexus-dev-command-center")
]

cards = ""
for num,name,desc,tag,repo in projects:
    cards += f"""
      <article class="feature-card">
        <div><div class="feature-index">{num}</div><h3>{name}</h3><p>{desc}</p><span class="feature-tag">{tag}</span></div>
        <div class="feature-actions">
          <a class="feature-live" href="https://arnabdas789.github.io/{repo}/" target="_blank" rel="noopener">Launch ↗</a>
          <a class="feature-source" href="https://github.com/arnabdas789/{repo}" target="_blank" rel="noopener">Source</a>
        </div>
      </article>"""

section = """
  <!-- V2400-FLAGSHIP-SHOWCASE -->
  <section class="showcase" aria-labelledby="flagship-title">
    <div class="showcase-head">
      <div><div class="showcase-kicker">ARNABX / FLAGSHIP SYSTEMS / V2400</div>
      <h2 id="flagship-title">Featured Engineering Projects</h2></div>
      <div class="showcase-note">Selected builds · Open-source · Live demos</div>
    </div>
    <div class="featured-grid">
""" + cards + """
    </div>
    <div class="section-line"></div>
    <div class="showcase-note">Explore the complete engine directory below. Existing search and category filters remain available.</div>
  </section>
"""

anchors = ("</style>", '  <div class="controls">')

for anchor in anchors:
    if html.count(anchor) != 1:
        raise SystemExit(
            f"STOP: Expected anchor missing or duplicated: {anchor!r}. "
            "Original file unchanged."
        )

html = html.replace("</style>", css + "\n</style>", 1)
html = html.replace('  <div class="controls">', section + '\n  <div class="controls">', 1)
p.write_text(html, encoding="utf-8")
print("V2400 applied successfully.")
