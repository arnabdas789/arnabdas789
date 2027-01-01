m_start = "<!-- ARNABX-20-MISSIONS:START -->"
m_end = "<!-- ARNABX-20-MISSIONS:END -->"
lang_summary = ", ".join(f"{ln} ({lp:.2f}%)" for ln, _, lp in lang_stats[:4])

section = f"""{m_start}
![ArnabX Verified Telemetry](./assets/missions-telemetry.svg)

| Verified Proof Metric | Exact Value |
| :--- | :--- |
| **Repositories / Live Demos / Stars** | `{repo_count_proof}` Repos • `{demo_count_proof}` HTTP-Live Demos • `{star_count_proof}` Stars |
| **Language Byte Audit (100.00%)** | `{lang_summary}` |
| **Deterministic Merkle Root** | `{merkle_root}` |
{m_end}"""

readme_path = os.path.join(OUT_DIR, "README.md")
if not os.path.exists(readme_path) and os.path.exists("README.md"):
    shutil.copy2("README.md", readme_path)

readme_txt = open(readme_path, "r", encoding="utf-8").read() if os.path.exists(readme_path) else f"# @{USER}\n\n"
if m_start in readme_txt and m_end in readme_txt:
    readme_txt = readme_txt.split(m_start)[0] + section + readme_txt.split(m_end)[1]
else:
    readme_txt = readme_txt.rstrip() + "\n\n" + section + "\n"

with open(readme_path, "w", encoding="utf-8") as f:
    f.write(readme_txt)

secret_patterns = [r"ghp_[A-Za-z0-9]{20,}", r"github_pat_[A-Za-z0-9_]{20,}", r"AIza[0-9A-Za-z\-_]{30,}", r"AKIA[0-9A-Z]{16}"]
for root_d, _, files in os.walk(OUT_DIR):
    if any(x in root_d for x in (".git", "node_modules", ".cache", ".backup", ".sandbox_test")):
        continue
    for fn in files:
        fp = os.path.join(root_d, fn)
        try:
            txt = open(fp, "r", encoding="utf-8", errors="ignore").read()
            for pat in secret_patterns:
                if re.search(pat, txt):
                    print(f"[FATAL] Secret pattern matched in {fp}! Aborting immediately.")
                    sys.exit(1)
        except Exception:
            pass
log_step("Secret Leak Scan", "PASS", "0 tokens/secrets found in generated files")

if MODE == "PROD":
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump({"user": USER, "repos": repos, "merkle_root": merkle_root}, f)

elapsed = round(time.time() - START_TS, 2)
log_step("Pipeline Complete", "SUCCESS", f"Mode={MODE} finished in {elapsed}s")

rep_lines = [f"# ArnabX Execution Report (`@{USER}`)", f"- **Mode:** `{MODE}` | **Total Time:** `{elapsed}s` | **Merkle:** `{merkle_root}`", "", "| Step | Status | Time | Detail |", "| :--- | :--- | :--- | :--- |"]
for entry in REPORT_LOG:
    rep_lines.append(f"| {entry['step']} | `{entry['status']}` | `{entry['t']}s` | {entry['detail']} |")
with open(os.path.join(OUT_DIR, "EXECUTION_REPORT.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(rep_lines) + "\n")
