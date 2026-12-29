const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { execFileSync } = require("child_process");

const ROOT = process.cwd();
const OUT = path.join(ROOT, "season7-reports");
const ROUNDS = 240;
const DELAY = 5000;

fs.mkdirSync(OUT, { recursive: true });

const sleep = ms => new Promise(r => setTimeout(r, ms));

function discover(dir, repos = []) {
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    if (["node_modules", ".git", "season7-reports"].includes(item.name)) continue;
    const full = path.join(dir, item.name);

    if (item.isDirectory()) {
      if (fs.existsSync(path.join(full, ".git"))) repos.push(full);
      discover(full, repos);
    }
  }
  return repos;
}

function status(repo) {
  try {
    return execFileSync("git", ["status", "--short"], {
      cwd: repo,
      encoding: "utf8",
      timeout: 5000
    }).trim() || "CLEAN";
  } catch {
    return "UNKNOWN";
  }
}

function validateJson(dir, result = { valid: 0, invalid: 0 }) {
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    if (["node_modules", ".git", "season7-reports"].includes(item.name)) continue;

    const full = path.join(dir, item.name);

    if (item.isDirectory()) {
      validateJson(full, result);
    } else if (item.isFile() && item.name.endsWith(".json")) {
      try {
        JSON.parse(fs.readFileSync(full, "utf8"));
        result.valid++;
      } catch {
        result.invalid++;
      }
    }
  }
  return result;
}

async function main() {
  console.log("=======================================");
  console.log(" ARNABX SEASON 7 MASTER OBSERVATORY");
  console.log("=======================================");

  const repos = discover(ROOT);
  const repositoryData = repos.map(repo => ({
    name: path.relative(ROOT, repo),
    status: status(repo)
  }));

  const json = validateJson(ROOT);

  console.log("\nREPOSITORY DISCOVERY");
  repositoryData.forEach(r => console.log(`${r.name} | ${r.status}`));
  console.log(`Repositories: ${repos.length}`);
  console.log(`JSON valid: ${json.valid} | Invalid: ${json.invalid}`);

  const csv = fs.createWriteStream(path.join(OUT, "observatory.csv"));
  csv.write("round,timestamp,repositories,json_valid,json_invalid,sha256\n");

  console.log("\nSTARTING LIVE OBSERVATION");

  for (let i = 1; i <= ROUNDS; i++) {
    const timestamp = new Date().toISOString();
    const fingerprint = crypto.createHash("sha256")
      .update(JSON.stringify({ repositoryData, json, round: i }))
      .digest("hex");

    csv.write(`${i},${timestamp},${repos.length},${json.valid},${json.invalid},${fingerprint}\n`);

    console.log(
      `ROUND ${i}/${ROUNDS} | REPOS ${repos.length} | JSON ${json.valid}/${json.valid + json.invalid} | ${fingerprint.slice(0, 16)}`
    );

    await sleep(DELAY);
  }

  csv.end();

  const summary = {
    project: "ArnabX Ecosystem",
    season: 7,
    completedAt: new Date().toISOString(),
    repositories: repositoryData,
    json,
    rounds: ROUNDS
  };

  fs.writeFileSync(
    path.join(OUT, "master-report.json"),
    JSON.stringify(summary, null, 2)
  );

  fs.writeFileSync(
    path.join(OUT, "dashboard.html"),
    `<!doctype html>
<html><head><meta charset="utf-8"><title>ArnabX Season 7</title>
<style>
body{background:#101522;color:#eee;font-family:Arial;padding:35px}
h1{color:#55dfff}.card{background:#202c40;padding:20px;margin:12px;border-radius:12px}
</style></head><body>
<h1>ARNABX MASTER OBSERVATORY</h1>
<div class="card">Repositories: ${repos.length}</div>
<div class="card">Valid JSON: ${json.valid}</div>
<div class="card">Invalid JSON: ${json.invalid}</div>
<div class="card">Completed rounds: ${ROUNDS}</div>
<div class="card">Completed: ${summary.completedAt}</div>
</body></html>`
  );

  console.log("\nSEASON 7 COMPLETED!");
  console.log("Reports: season7-reports/");
}

main().catch(console.error);
