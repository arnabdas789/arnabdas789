import os, re

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def patch_html(rel_path, asset_prefix):
    full_path = os.path.join(REPO_DIR, rel_path)
    html = open(full_path, "r", encoding="utf-8").read()

    # 1. Broken GitHub avatar ko aapki asli photo se replace karein
    html = re.sub(
        r'<img class="av" src="[^"]*"',
        f'<img class="av" src="{asset_prefix}/arnab-das.jpg"',
        html
    )

    # 2. Hero pills mein Resume PDF Download button add karein (agar pehle se nahi hai)
    resume_btn = f'<a class="btn b3" href="{asset_prefix}/ArnabDasResume.pdf" target="_blank">📄 Resume PDF</a>'
    if "ArnabDasResume.pdf" not in html:
        html = html.replace('🐙 GitHub Profile</a>', f'🐙 GitHub Profile</a>\n      {resume_btn}', 1)

    # 3. 6 Animated SVG Project Cards ka Visual Showcase Deck inject karein
    cards = [
        ("card-portal.svg", "ARNABX 4D PORTAL", "3D Web HUD // 112+ Live Engines", "https://github.io"),
        ("card-devtools.svg", "ARNABX DEVTOOLS", "React // TypeScript // CLI Suite", "https://vercel.app"),
        ("card-expense.svg", "EXPENSE TRACKER PRO", "Real-Time Financial Analytics", "https://github.com"),
        ("card-kanban.svg", "KANBAN MANAGER", "Agile Sprint & State Board", "https://github.com"),
        ("card-weather.svg", "WEATHER PRO HUD", "Live Telemetry & Forecast API", "https://github.com"),
        ("card-android.svg", "ANDROID COMPOSE", "Kotlin // Jetpack Material 3", "https://github.com"),
    ]

    deck_cards = []
    for svg_file, title, sub, link in cards:
        deck_cards.append(f'''
        <a href="{link}" target="_blank" style="text-decoration:none;background:rgba(15,23,42,.92);border:1px solid rgba(56,189,248,.35);border-radius:16px;overflow:hidden;display:block;transition:transform .2s">
          <img src="{asset_prefix}/{svg_file}" alt="{title}" style="width:100%;height:175px;object-fit:cover;display:block;border-bottom:1px solid rgba(56,189,248,.2)"/>
          <div style="padding:14px">
            <div style="color:#38bdf8;font-weight:800;font-size:.95rem;letter-spacing:.5px">{title}</div>
            <div style="color:#94a3b8;font-size:.8rem;margin-top:4px">{sub}</div>
          </div>
        </a>''')

    deck_block = f'''<!-- V260000-ANIMATED-DECK-START -->
<section style="margin:24px 0;padding:22px;border:1.5px solid rgba(168,85,247,.45);border-radius:20px;background:linear-gradient(135deg,rgba(6,13,31,.96),rgba(15,23,42,.94));box-shadow:0 0 28px rgba(168,85,247,.15)">
  <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:16px">
    <div>
      <div style="color:#c084fc;font-family:monospace;font-size:.8rem;font-weight:700">ARNABX // V260000 ANIMATED VISUAL MODULES</div>
      <h2 style="margin:4px 0 0;font-size:1.35rem;color:#fff">Interactive Live-Animated Project Showcase</h2>
    </div>
    <a href="{asset_prefix}/ArnabDasResume.pdf" target="_blank" style="padding:9px 16px;border-radius:10px;background:linear-gradient(90deg,#059669,#10b981);color:#fff;text-decoration:none;font-weight:700;font-size:.85rem">📄 Download Verified CV</a>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:16px">
    {"".join(deck_cards)}
  </div>
</section>
<!-- V260000-ANIMATED-DECK-END -->'''

    if "<!-- V260000-ANIMATED-DECK-START -->" in html:
        html = re.sub(r'<!-- V260000-ANIMATED-DECK-START -->.*?<!-- V260000-ANIMATED-DECK-END -->', deck_block, html, flags=re.S)
    else:
        html = html.replace('<div class="controls">', deck_block + '\n<div class="controls">', 1)

    open(full_path, "w", encoding="utf-8").write(html)
    print(f"[V260000] Upgraded {rel_path} with photo, Resume PDF & 6 animated cards!")

patch_html("portfolio/index.html", "./assets")
patch_html("index.html", "./portfolio/assets")
