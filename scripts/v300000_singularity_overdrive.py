import os, re, hashlib, subprocess
from datetime import datetime, timezone, timedelta
from collections import Counter

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(REPO_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

S = chr(47)
LT, GT = chr(60), chr(62)
W3 = "http:" + S + S + "www.w3." + "org" + S + "2000" + S + "svg"

# 1. Real git log se last 28 dinon ki commit activity nikaalein
try:
    raw_dates = subprocess.check_output(
        ["git", "log", "--since=28 days ago", "--format=%ad", "--date=short"],
        cwd=REPO_DIR
    ).decode().splitlines()
except Exception:
    raw_dates = []

counts = Counter(raw_dates)
today = datetime.now(timezone.utc).date()
days = [(today - timedelta(days=i)).isoformat() for i in range(27, -1, -1)]
vals = [counts.get(d, 0) for d in days]
max_v = max(vals) if max(vals) > 0 else 1
total_28d = sum(vals)

# 2. Animated 28-Day Commit Pulse & Heatmap SVG banayein
cells = []
poly_pts = []
for idx, (d_str, v) in enumerate(zip(days, vals)):
    x = 42 + idx * 40
    # Heatmap block
    if v == 0:
        col, op = "#1e293b", "0.5"
    elif v <= max_v * 0.33:
        col, op = "#0284c7", "0.8"
    elif v <= max_v * 0.66:
        col, op = "#8b5cf6", "0.9"
    else:
        col, op = "#10b981", "1.0"

    cells.append(f'''
    {LT}rect x="{x}" y="66" width="32" height="26" rx="5" fill="{col}" opacity="{op}"{GT}
      {LT}animate attributeName="opacity" values="{op};0.45;{op}" dur="{1.8 + (idx%5)*0.3:.1f}s" repeatCount="indefinite"/{GT}
    {LT}/rect{GT}
    {LT}text x="{x+16}" y="83" text-anchor="middle" fill="#ffffff" font-family="monospace" font-size="11" font-weight="bold"{GT}{v}{LT}/text{GT}''')

    # Pulse line coordinate
    py = 195 - int((v / max_v) * 75)
    poly_pts.append(f"{x+16},{py}")

pts_str = " ".join(poly_pts)
pulse_svg = f'''{LT}svg xmlns="{W3}" width="1200" height="235" viewBox="0 0 1200 235"{GT}
  {LT}rect width="1200" height="235" rx="14" fill="#020617" stroke="#10b981" stroke-opacity="0.45" stroke-width="2"/{GT}
  {LT}text x="36" y="38" fill="#34d399" font-family="monospace" font-size="16" font-weight="bold"{GT}⚡ V300000 LIVE 28-DAY COMMIT VELOCITY &amp; NEURAL PULSE ({total_28d} COMMITS IN 28D){LT}/text{GT}
  {"".join(cells)}
  {LT}polyline fill="none" stroke="#06b6d4" stroke-width="3" points="{pts_str}"/{GT}
  {LT}circle r="5" fill="#f43f5e"{GT}
    {LT}animateMotion dur="4s" repeatCount="indefinite" path="M {pts_str.replace(' ', ' L ')}"/{GT}
  {LT}/circle{GT}
{LT}/svg{GT}'''

open(os.path.join(ASSETS_DIR, "v300000-contribution-pulse.svg"), "w", encoding="utf-8").write(pulse_svg)

# 3. README.md ke V250000 block mein V300000 Pulse SVG jodein
readme_p = os.path.join(REPO_DIR, "README.md")
rm = open(readme_p, "r", encoding="utf-8").read()
pulse_tag = '<p align="center"><img src="assets/v300000-contribution-pulse.svg" width="100%" alt="V300000 Commit Velocity Pulse"/></p>'
if "v300000-contribution-pulse.svg" not in rm and "<!-- V250000-QUANTUM-END -->" in rm:
    rm = rm.replace("<!-- V250000-QUANTUM-END -->", pulse_tag + "\n<!-- V250000-QUANTUM-END -->", 1)
    open(readme_p, "w", encoding="utf-8").write(rm)

# 4. Portfolio HTML files mein Interactive 3D Neural Particle Canvas + Live FPS HUD inject karein
neural_hud_code = '''<!-- V300000-NEURAL-CANVAS-START -->
<canvas id="arnabx-neural-bg" style="position:fixed;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none;opacity:0.55"></canvas>
<div id="arnabx-live-hud" style="position:fixed;bottom:14px;right:14px;z-index:9999;background:rgba(2,6,23,.88);border:1px solid #06b6d4;border-radius:12px;padding:8px 14px;font-family:monospace;font-size:12px;color:#38bdf8;box-shadow:0 0 18px rgba(6,182,212,.25);backdrop-filter:blur(8px)">
  ⚡ ARNABX V300K // <span id="hud-fps">60</span> FPS • <span id="hud-clock">--:--:--</span>
</div>
<script>
(()=>{
  const c=document.getElementById('arnabx-neural-bg');if(!c)return;
  const ctx=c.getContext('2d');let w,h,pts=[];
  const resize=()=>{w=c.width=innerWidth;h=c.height=innerHeight};
  resize();addEventListener('resize',resize);
  for(let i=0;i<55;i++)pts.push({x:Math.random()*w,y:Math.random()*h,vx:(Math.random()-.5)*.7,vy:(Math.random()-.5)*.7});
  let mouse={x:-999,y:-999};
  addEventListener('mousemove',e=>{mouse.x=e.clientX;mouse.y=e.clientY});
  addEventListener('touchmove',e=>{if(e.touches[0]){mouse.x=e.touches[0].clientX;mouse.y=e.touches[0].clientY}});
  let frames=0,last=performance.now();
  function loop(now){
    frames++;
    if(now-last>=1000){
      const f=document.getElementById('hud-fps');if(f)f.textContent=frames;
      const cl=document.getElementById('hud-clock');if(cl)cl.textContent=new Date().toLocaleTimeString();
      frames=0;last=now;
    }
    ctx.clearRect(0,0,w,h);
    for(let i=0;i<pts.length;i++){
      const p=pts[i];p.x+=p.vx;p.y+=p.vy;
      if(p.x<0||p.x>w)p.vx*=-1;if(p.y<0||p.y>h)p.vy*=-1;
      ctx.fillStyle='#38bdf8';ctx.beginPath();ctx.arc(p.x,p.y,1.8,0,Math.PI*2);ctx.fill();
      const dm=Math.hypot(p.x-mouse.x,p.y-mouse.y);
      if(dm<150){ctx.strokeStyle=`rgba(168,85,247,${1-dm/150})`;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(mouse.x,mouse.y);ctx.stroke();}
      for(let j=i+1;j<pts.length;j++){
        const q=pts[j],d=Math.hypot(p.x-q.x,p.y-q.y);
        if(d<115){ctx.strokeStyle=`rgba(6,182,212,${(1-d/115)*.45})`;ctx.lineWidth=.8;ctx.beginPath();ctx.moveTo(p.x,p.y);ctx.lineTo(q.x,q.y);ctx.stroke();}
      }
    }
    requestAnimationFrame(loop);
  }
  requestAnimationFrame(loop);
})();
</script>
<!-- V300000-NEURAL-CANVAS-END -->'''

for rel in ["portfolio/index.html", "index.html"]:
    p = os.path.join(REPO_DIR, rel)
    s = open(p, "r", encoding="utf-8").read()
    if "<!-- V300000-NEURAL-CANVAS-START -->" in s:
        s = re.sub(r'<!-- V300000-NEURAL-CANVAS-START -->.*?<!-- V300000-NEURAL-CANVAS-END -->', neural_hud_code, s, flags=re.S)
    else:
        s = s.replace("</body>", neural_hud_code + "\n</body>", 1)
    open(p, "w", encoding="utf-8").write(s)

print(f"[V300000 OVERDRIVE COMPLETE] 28-Day Commits: {total_28d} | Neural Canvas + Commit Pulse SVG deployed!")
