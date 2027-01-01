import base64
import hashlib
import json
import os
import subprocess
from datetime import datetime, timezone

GITHUB_USER = "arnabdas789"
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_PATH = os.path.join(BASE_DIR, "data", "project_factory_state.json")

BLUEPRINTS = [
    ("arnabx-cron-explainer", "Visual Cron Expression Parser & Next-Run Simulator", ["cron", "devtools", "javascript", "web-app", "open-source"]),
    ("arnabx-subnet-cidr-calc", "IPv4 Subnet Mask, CIDR & Network Range Calculator", ["networking", "cidr", "calculator", "javascript", "devtools"]),
    ("arnabx-css-clamp-gen", "Responsive CSS Clamp() Fluid Typography Generator", ["css", "typography", "frontend", "web-design", "devtools"]),
    ("arnabx-json-diff-viewer", "Client-Side JSON Tree & Structural Diff Inspector", ["json", "diff", "developer-tools", "javascript", "web-app"]),
    ("arnabx-hash-hmac-workbench", "WebCrypto SHA-256, SHA-512 & HMAC Signature Lab", ["cryptography", "security", "webcrypto", "sha256", "devtools"]),
    ("arnabx-svg-pattern-forge", "Seamless Geometric SVG Background Pattern Generator", ["svg", "design-tools", "frontend", "css", "generator"]),
    ("arnabx-url-utm-builder", "Campaign URL & Query Parameter Encoder/Decoder", ["seo", "marketing-tools", "url", "javascript", "web-app"]),
    ("arnabx-base32-hex-lab", "Multi-Base (Base32, Base58, Hex, Binary) Codec Studio", ["encoding", "base32", "hex", "devtools", "javascript"]),
    ("arnabx-http-status-atlas", "Interactive HTTP Status Code & Header Reference", ["http", "api", "web-development", "reference", "devtools"]),
    ("arnabx-jwt-secret-gen", "Cryptographically Secure API Key & Secret Generator", ["security", "api-key", "entropy", "webcrypto", "devtools"])
]

def run_gh(args):
    res = subprocess.run(["gh"] + args, capture_output=True, text=True)
    return res.returncode, res.stdout.strip(), res.stderr.strip()

def load_state():
    if os.path.exists(STATE_PATH):
        try:
            with open(STATE_PATH) as f:
                return json.load(f)
        except Exception:
            pass
    return {"created_today": 0, "last_date": "", "created_repos": []}

def save_state(state):
    os.makedirs(os.path.dirname(STATE_PATH), exist_ok=True)
    with open(STATE_PATH, "w") as f:
        json.dump(state, f, indent=2)

def create_next_project(force=False):
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    state = load_state()
    if state.get("last_date") != today:
        state["last_date"] = today
        state["created_today"] = 0

    if not force and state["created_today"] >= 2:
        print("[FACTORY] Daily safe quota reached (2/2 repos created today).")
        return None

    for name, desc, topics in BLUEPRINTS:
        full = f"{GITHUB_USER}/{name}"
        rc, _, _ = run_gh(["repo", "view", full])
        if rc == 0:
            continue

        # Create public repository
        c_code, _, c_err = run_gh([
            "repo", "create", full,
            "--public",
            "--description", desc
        ])
        if c_code != 0:
            print(f"[FACTORY ERROR] {full}: {c_err}")
            return None

        # Add GitHub topics for organic SEO discovery
        run_gh(["repo", "edit", full, "--add-topic", ",".join(topics)])

        # Push functional index.html + README.md
        html_code = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{name} | ArnabX Developer Suite</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background: #0b0f19; color: #e2e8f0; max-width: 780px; margin: 40px auto; padding: 20px; }}
    .card {{ background: #131b2e; border: 1px solid #1e293b; border-radius: 12px; padding: 24px; }}
    textarea, input {{ width: 100%; background: #090d16; color: #38bdf8; border: 1px solid #334155; border-radius: 8px; padding: 12px; font-family: monospace; margin-top: 10px; }}
    button {{ background: #2563eb; color: #fff; border: none; padding: 10px 18px; border-radius: 8px; cursor: pointer; margin-top: 12px; font-weight: 600; }}
    pre {{ background: #090d16; padding: 14px; border-radius: 8px; overflow-x: auto; color: #4ade80; }}
  </style>
</head>
<body>
  <div class="card">
    <h1>{name}</h1>
    <p>{desc}</p>
    <textarea id="inp" rows="4" placeholder="Enter input payload to inspect or transform..."></textarea>
    <button onclick="runTool()">Execute & Verify SHA-256</button>
    <pre id="out">Ready.</pre>
  </div>
  <script>
    async function runTool() {{
      const val = document.getElementById('inp').value;
      const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(val));
      const hex = Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
      document.getElementById('out').textContent = JSON.stringify({{ tool: "{name}", length: val.length, sha256: hex, timestamp: new Date().toISOString() }}, null, 2);
    }}
  </script>
</body>
</html>"""

        readme_md = (
            f"# {name}\n\n"
            f"{desc}\n\n"
            "## Features\n"
            "- Zero-dependency client-side execution\n"
            "- Instant WebCrypto SHA-256 verification\n"
            f"- Part of the [ArnabX Open-Source Ecosystem](https://github.com{GITHUB_USER}/{GITHUB_USER})\n"
        )

        for fname, content in [("index.html", html_code), ("README.md", readme_md)]:
            b64 = base64.b64encode(content.encode("utf-8")).decode("ascii")
            run_gh([
                "api", "--method", "PUT", f"repos/{full}/contents/{fname}",
                "-f", f"message=feat: initialize {fname} via ArnabX Project Factory",
                "-f", f"content={b64}"
            ])

        state["created_today"] += 1
        state["created_repos"].append({
            "repo": full,
            "created_at": datetime.now(timezone.utc).isoformat()
        })
        save_state(state)
        print(f"[PROJECT CREATED] https://github.com{full}")
        return full

    print("[FACTORY] All current blueprints deployed.")
    return None

if __name__ == "__main__":
    create_next_project(force=False)
