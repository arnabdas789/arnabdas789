from pathlib import Path

p = Path("portfolio/index.html")
s = p.read_text()

if "V2600-GITHUB-INTELLIGENCE" in s:
    print("V2600 already exists. No changes made.")
    raise SystemExit(0)

css = r"""
/* V2600-GITHUB-INTELLIGENCE */
.github-intel{margin:24px 0;padding:22px;border:1px solid #334155;border-radius:20px;background:linear-gradient(135deg,#0b172b,#080d1b);box-shadow:0 15px 45px #02061788}
.gi-head{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.gi-kicker{font-size:.66rem;font-weight:900;letter-spacing:.2em;color:#67e8f9}
.gi-title{font-size:1.35rem;margin:7px 0;color:#f0f9ff}
.gi-status{font-size:.7rem;color:#fbbf24;border:1px solid #fbbf2444;padding:7px 10px;border-radius:30px}
.gi-status.ok{color:#86efac;border-color:#22c55e55}
.gi-status.error{color:#fca5a5;border-color:#ef444455}
.gi-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:11px;margin-top:18px}
.gi-stat{padding:15px;border:1px solid #263750;border-radius:13px;background:#0f1b30}
.gi-stat span{display:block;font-size:.65rem;color:#94a3b8;font-weight:800;letter-spacing:.08em}
.gi-stat strong{display:block;font-size:1.55rem;color:#e0f2fe;margin-top:7px;font-variant-numeric:tabular-nums}
.gi-bottom{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:16px}
.gi-note{font-size:.7rem;color:#64748b}
.gi-refresh,.gi-command{border:1px solid #2563eb88;background:#102747;color:#bae6fd;padding:10px 14px;border-radius:9px;font-weight:800;cursor:pointer}
.gi-refresh:disabled{opacity:.5;cursor:wait}
.command-trigger{position:fixed;right:16px;bottom:16px;z-index:50;background:linear-gradient(120deg,#0369a1,#6d28d9);color:white;border:1px solid #67e8f9;border-radius:13px;padding:12px 16px;font-weight:900;box-shadow:0 0 24px #0ea5e955;cursor:pointer}
.command-overlay{display:none;position:fixed;inset:0;z-index:100;background:#020617dd;backdrop-filter:blur(8px);padding:18px;align-items:flex-start;justify-content:center}
.command-overlay.open{display:flex}
.command-box{width:min(540px,100%);margin-top:min(16vh,110px);padding:18px;border:1px solid #38bdf8;border-radius:17px;background:#0b172b;box-shadow:0 20px 70px #000b}
.command-box h3{margin:0 0 12px;color:#e0f2fe}
.command-box input{width:100%;min-width:0;margin-bottom:12px}
.command-list{display:grid;gap:8px}
.command-list button{width:100%;text-align:left;padding:12px;border:1px solid #263750;border-radius:9px;background:#111f35;color:#cbd5e1;font-weight:750;cursor:pointer}
.command-list button:hover{border-color:#38bdf8;color:white}
@media(max-width:650px){.github-intel{padding:16px}.gi-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.gi-stat{padding:12px}.gi-stat strong{font-size:1.35rem}}
@media(prefers-reduced-motion:reduce){.command-trigger{box-shadow:none}}
"""

html = r"""
  <!-- V2600-GITHUB-INTELLIGENCE -->
  <section class="github-intel" aria-label="Live GitHub intelligence">
    <div class="gi-head">
      <div>
        <div class="gi-kicker">ARNABX / GITHUB INTELLIGENCE / V2600</div>
        <h2 class="gi-title">PUBLIC REPOSITORY INTELLIGENCE</h2>
      </div>
      <div class="gi-status" id="giStatus" role="status">CONNECTING TO GITHUB...</div>
    </div>
    <div class="gi-grid">
      <div class="gi-stat"><span>PUBLIC REPOSITORIES</span><strong id="giRepos">--</strong></div>
      <div class="gi-stat"><span>TOTAL STARS</span><strong id="giStars">--</strong></div>
      <div class="gi-stat"><span>TOTAL FORKS</span><strong id="giForks">--</strong></div>
      <div class="gi-stat"><span>API RATE LIMIT</span><strong id="giRate">--</strong></div>
    </div>
    <div class="gi-bottom">
      <small class="gi-note" id="giUpdated">Waiting for GitHub API response...</small>
      <button class="gi-refresh" id="giRefresh" type="button">↻ Refresh GitHub Data</button>
    </div>
  </section>

  <button class="command-trigger" id="giCommandOpen" type="button">⌘ COMMAND</button>
  <div class="command-overlay" id="giCommandOverlay" aria-hidden="true">
    <div class="command-box" role="dialog" aria-modal="true" aria-labelledby="giCommandTitle">
      <h3 id="giCommandTitle">ARNABX COMMAND PALETTE</h3>
      <input id="giCommandInput" type="text" placeholder="Search projects and commands..." autocomplete="off">
      <div class="command-list">
        <button type="button" data-command="projects">⌕ Search all projects</button>
        <button type="button" data-command="flagships">⚡ Explore flagship systems</button>
        <button type="button" data-command="github">🐙 Open GitHub profile</button>
        <button type="button" data-command="top">↑ Back to top</button>
      </div>
      <small class="gi-note">ESC to close · CTRL + K to open</small>
    </div>
  </div>
"""

js = r"""
// V2600: public GitHub API intelligence and keyboard command palette.
(function(){
  const user = "arnabdas789";
  const status = document.getElementById("giStatus");
  const refresh = document.getElementById("giRefresh");

  async function loadGitHub(){
    refresh.disabled = true;
    status.textContent = "FETCHING PUBLIC DATA...";
    status.className = "gi-status";

    try {
      const response = await fetch(
        "https://api.github.com/users/" + user +
        "/repos?per_page=100&sort=updated&type=owner",
        {headers:{"Accept":"application/vnd.github+json"}}
      );

      const remaining = response.headers.get("X-RateLimit-Remaining");
      document.getElementById("giRate").textContent =
        remaining === null ? "N/A" : remaining;

      if(!response.ok){
        throw new Error("GitHub API HTTP " + response.status);
      }

      const repos = await response.json();
      if(!Array.isArray(repos)) throw new Error("Unexpected API response");

      const stars = repos.reduce((sum,repo)=>sum+(repo.stargazers_count||0),0);
      const forks = repos.reduce((sum,repo)=>sum+(repo.forks_count||0),0);

      document.getElementById("giRepos").textContent = repos.length;
      document.getElementById("giStars").textContent = stars.toLocaleString();
      document.getElementById("giForks").textContent = forks.toLocaleString();

      const newest = repos.reduce((latest,repo)=>
        !latest || repo.updated_at > latest ? repo.updated_at : latest, null);

      document.getElementById("giUpdated").textContent =
        "Live public API · " + repos.length +
        " repositories returned · Last update: " +
        (newest ? new Date(newest).toLocaleDateString() : "N/A");

      status.textContent = "● GITHUB API ONLINE";
      status.className = "gi-status ok";
    } catch(error) {
      status.textContent = "● API UNAVAILABLE";
      status.className = "gi-status error";
      document.getElementById("giUpdated").textContent =
        error.message + " · Check connection or API rate limit.";
    } finally {
      refresh.disabled = false;
    }
  }

  refresh.addEventListener("click",loadGitHub);
  loadGitHub();

  const overlay = document.getElementById("giCommandOverlay");
  const input = document.getElementById("giCommandInput");

  function openPalette(){
    overlay.classList.add("open");
    overlay.setAttribute("aria-hidden","false");
    input.value = "";
    setTimeout(()=>input.focus(),30);
  }

  function closePalette(){
    overlay.classList.remove("open");
    overlay.setAttribute("aria-hidden","true");
  }

  document.getElementById("giCommandOpen").addEventListener("click",openPalette);

  document.addEventListener("keydown",event=>{
    if((event.ctrlKey || event.metaKey) && event.key.toLowerCase()==="k"){
      event.preventDefault();
      openPalette();
    }
    if(event.key==="Escape") closePalette();
    if(event.key==="Enter" && overlay.classList.contains("open")){
      const q=input.value.trim();
      if(q){
        const search=document.getElementById("q");
        if(search){
          search.value=q;
          if(typeof flt==="function") flt();
          closePalette();
        }
      }
    }
  });

  overlay.addEventListener("click",event=>{
    if(event.target===overlay) closePalette();
  });

  overlay.querySelectorAll("[data-command]").forEach(button=>{
    button.addEventListener("click",()=>{
      const command=button.dataset.command;
      if(command==="projects"){
        closePalette();
        const search=document.getElementById("q");
        if(search) search.focus();
      }
      if(command==="flagships"){
        document.getElementById("flagship-title")?.scrollIntoView({behavior:"smooth"});
        closePalette();
      }
      if(command==="github"){
        window.open("https://github.com/"+user,"_blank","noopener");
        closePalette();
      }
      if(command==="top"){
        window.scrollTo({top:0,behavior:"smooth"});
        closePalette();
      }
    });
  });
})();
"""

anchors = [
    ("\n</style>", css + "\n</style>"),
    ('  <!-- V2400-FLAGSHIP-SHOWCASE -->', html + '\n  <!-- V2400-FLAGSHIP-SHOWCASE -->'),
    ('</script>', js + '\n</script>')
]

for old, new in anchors:
    if s.count(old) != 1:
        print("STOP: Anchor missing or duplicated:", repr(old))
        raise SystemExit(1)
    s = s.replace(old, new, 1)

p.write_text(s)
print("V2600 GitHub Intelligence + Command Palette installed.")
