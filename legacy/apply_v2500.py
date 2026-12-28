from pathlib import Path

p = Path("portfolio/index.html")
s = p.read_text()

if "V2500-NEURAL-COMMAND-CENTER" in s:
    print("V2500 already exists. No changes made.")
    raise SystemExit(0)

css = r"""
/* V2500-NEURAL-COMMAND-CENTER */
.neural-console{position:relative;overflow:hidden;margin:24px 0;padding:25px;border:1px solid #2563eb66;border-radius:23px;background:radial-gradient(ellipse at 50% 40%,#102b4b 0%,#081426 48%,#050b18 100%);box-shadow:0 15px 55px #020617aa,inset 0 0 35px #0ea5e911}
.neural-console:before{content:"";position:absolute;inset:0;background:linear-gradient(transparent 49%,#38bdf808 50%,transparent 51%);background-size:100% 5px;pointer-events:none}
.nc-head{position:relative;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.nc-kicker{font-size:.68rem;letter-spacing:.22em;color:#67e8f9;font-weight:900}
.nc-status{font-size:.7rem;color:#86efac;border:1px solid #22c55e55;background:#052e1644;padding:7px 11px;border-radius:30px}
.nc-status i{display:inline-block;width:7px;height:7px;border-radius:50%;background:#4ade80;box-shadow:0 0 12px #4ade80;margin-right:7px;animation:ncPulse 1.5s infinite}
.nc-title{font-size:clamp(1.35rem,4vw,2rem);margin:9px 0 4px;color:#f0f9ff;letter-spacing:-.04em}
.nc-sub{color:#94a3b8;font-size:.82rem;margin:0}
.nc-layout{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:center;margin-top:20px}
.nc-core-stage{min-height:270px;display:grid;place-items:center;position:relative;overflow:hidden}
.nc-orbit{position:absolute;width:210px;height:210px;border:1px solid #38bdf855;border-radius:50%;animation:ncSpin 15s linear infinite}
.nc-orbit:before,.nc-orbit:after{content:"";position:absolute;inset:19px;border:1px dashed #a78bfa66;border-radius:50%}
.nc-orbit:after{inset:43px;border-style:solid;border-color:#22d3ee55}
.nc-orbit.two{width:250px;height:115px;transform:rotate(-28deg);animation:ncSpin 11s linear infinite reverse}
.nc-orbit.three{width:250px;height:115px;transform:rotate(55deg);animation:ncSpin 13s linear infinite}
.nc-core{z-index:2;width:112px;height:112px;border-radius:50%;display:grid;place-items:center;text-align:center;background:radial-gradient(circle at 35% 30%,#67e8f9,#2563eb 35%,#581c87 72%,#090b24);border:2px solid #a5f3fc;box-shadow:0 0 20px #22d3eeaa,0 0 65px #7c3aed77,inset 0 0 20px #fff5;animation:ncFloat 3s ease-in-out infinite}
.nc-core strong{font-size:1.08rem;letter-spacing:.12em;color:white;text-shadow:0 0 12px #fff}
.nc-core small{display:block;font-size:.52rem;letter-spacing:.18em;color:#cffafe;margin-top:4px}
.nc-node{position:absolute;width:9px;height:9px;border-radius:50%;background:#67e8f9;box-shadow:0 0 15px #22d3ee}
.nc-node.n1{top:16%;left:23%}.nc-node.n2{top:24%;right:16%;background:#c4b5fd}.nc-node.n3{bottom:17%;left:18%;background:#a78bfa}.nc-node.n4{bottom:14%;right:22%}
.nc-metrics{display:grid;grid-template-columns:1fr 1fr;gap:11px}
.nc-metric{padding:15px;border:1px solid #334155;background:#0b172bd9;border-radius:13px;min-width:0}
.nc-metric span{display:block;color:#94a3b8;font-size:.67rem;letter-spacing:.1em;font-weight:800}
.nc-metric strong{display:block;font-size:1.55rem;color:#e0f2fe;margin:7px 0 8px;font-variant-numeric:tabular-nums}
.nc-bar{height:4px;border-radius:5px;background:#1e293b;overflow:hidden}
.nc-bar i{display:block;height:100%;width:40%;border-radius:5px;background:linear-gradient(90deg,#06b6d4,#a78bfa);transition:width .8s}
.nc-footer{position:relative;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:18px;padding-top:15px;border-top:1px solid #334155}
.nc-footer small{color:#64748b;font-size:.68rem}
.nc-links{display:flex;gap:9px;flex-wrap:wrap}
.nc-links a{font-size:.75rem;font-weight:800;text-decoration:none;padding:9px 13px;border-radius:9px}
.nc-primary{color:#fff;background:linear-gradient(90deg,#0284c7,#4f46e5)}
.nc-secondary{color:#bae6fd;border:1px solid #334155;background:#0f172a}
@keyframes ncSpin{to{rotate:360deg}}
@keyframes ncFloat{50%{transform:translateY(-8px) scale(1.035)}}
@keyframes ncPulse{50%{opacity:.35;box-shadow:0 0 2px #4ade80}}
@media(max-width:650px){.neural-console{padding:17px}.nc-layout{grid-template-columns:1fr;gap:8px}.nc-core-stage{min-height:245px}.nc-metrics{gap:8px}.nc-metric{padding:12px}.nc-metric strong{font-size:1.35rem}}
@media(prefers-reduced-motion:reduce){.nc-orbit,.nc-core,.nc-status i{animation:none}}
"""

html = r"""
  <!-- V2500-NEURAL-COMMAND-CENTER -->
  <section class="neural-console" aria-label="ArnabX Neural Command Center">
    <div class="nc-head">
      <div>
        <div class="nc-kicker">ARNABX / NEURAL SYSTEMS / V2500</div>
        <h2 class="nc-title">NEURAL COMMAND CENTER</h2>
        <p class="nc-sub">A live visual interface for the ArnabX engineering ecosystem.</p>
      </div>
      <div class="nc-status"><i></i>CORE ONLINE</div>
    </div>
    <div class="nc-layout">
      <div class="nc-core-stage" aria-label="Animated ArnabX neural core">
        <div class="nc-orbit"></div>
        <div class="nc-orbit two"></div>
        <div class="nc-orbit three"></div>
        <span class="nc-node n1"></span><span class="nc-node n2"></span>
        <span class="nc-node n3"></span><span class="nc-node n4"></span>
        <div class="nc-core"><div><strong>ARNABX</strong><small>NEURAL CORE</small></div></div>
      </div>
      <div class="nc-metrics">
        <div class="nc-metric"><span>CPU LOAD · SIMULATED</span><strong id="ncCpu">34%</strong><div class="nc-bar"><i id="ncCpuBar"></i></div></div>
        <div class="nc-metric"><span>MEMORY · SIMULATED</span><strong id="ncMem">62%</strong><div class="nc-bar"><i id="ncMemBar"></i></div></div>
        <div class="nc-metric"><span>NETWORK · SIMULATED</span><strong id="ncNet">128</strong><div class="nc-bar"><i id="ncNetBar"></i></div></div>
        <div class="nc-metric"><span>ACTIVE ENGINES</span><strong>98</strong><div class="nc-bar"><i style="width:98%"></i></div></div>
      </div>
    </div>
    <div class="nc-footer">
      <small>VISUAL TELEMETRY · DEMO VALUES · NOT REAL DEVICE MONITORING</small>
      <div class="nc-links">
        <a class="nc-primary" href="#flagship-title">Explore Flagships ↗</a>
        <a class="nc-secondary" href="https://github.com/arnabdas789" target="_blank" rel="noopener">GitHub ↗</a>
      </div>
    </div>
  </section>
"""

js = r"""
// V2500: simulated visual telemetry; no external services or device access.
(function(){
  const metrics=[
    ["ncCpu","ncCpuBar",18,86,"%"],
    ["ncMem","ncMemBar",35,91,"%"],
    ["ncNet","ncNetBar",65,240,""]
  ];
  function updateTelemetry(){
    metrics.forEach(([valueId,barId,min,max,suffix])=>{
      const value=Math.floor(min+Math.random()*(max-min+1));
      const valueEl=document.getElementById(valueId);
      const barEl=document.getElementById(barId);
      if(valueEl)valueEl.textContent=value+suffix;
      if(barEl)barEl.style.width=(suffix?value:value/max*100)+"%";
    });
  }
  updateTelemetry();
  window.setInterval(updateTelemetry,2200);
})();
"""

anchors = [
    ("\n</style>", css + "\n</style>"),
    ('  <!-- V2400-FLAGSHIP-SHOWCASE -->', html + '\n  <!-- V2400-FLAGSHIP-SHOWCASE -->'),
    ('</script>', js + '\n</script>')
]

for old, new in anchors:
    if s.count(old) != 1:
        print("STOP: Expected anchor missing or duplicated:", repr(old))
        raise SystemExit(1)
    s = s.replace(old, new, 1)

p.write_text(s)
print("V2500 Neural Command Center added.")
