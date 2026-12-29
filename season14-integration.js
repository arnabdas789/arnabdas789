const fs = require("fs");
const path = require("path");
const http = require("http");
const crypto = require("crypto");

const ROOT = process.cwd();
const OS = path.join(ROOT, "arnabx-ai-agent-hub", "os");
const OUT = path.join(ROOT, "season14-reports");
const TOTAL = 90;
const DELAY = 10000;

fs.mkdirSync(OUT, { recursive: true });

const sleep = ms => new Promise(r => setTimeout(r, ms));

function request(endpoint) {
  return new Promise(resolve => {
    const req = http.get(
      `http://127.0.0.1:3030${endpoint}`,
      { timeout: 4000 },
      res => {
        let body = "";
        res.setEncoding("utf8");
        res.on("data", chunk => body += chunk);
        res.on("end", () => {
          let valid = false;
          try {
            JSON.parse(body);
            valid = true;
          } catch {}
          resolve({
            status: res.statusCode,
            valid,
            ok: res.statusCode === 200 && valid
          });
        });
      }
    );
    req.on("timeout", () => req.destroy());
    req.on("error", () => resolve({
      status: 0, valid: false, ok: false
    }));
  });
}

function csv(value) {
  return `"${String(value).replace(/"/g, '""')}"`;
}

async function main() {
  const csvFile = path.join(OUT, "integration.csv");
  fs.writeFileSync(
    csvFile,
    "round,time,health,stages,agents,dashboard,files,hash\n"
  );

  console.log("==========================================");
  console.log(" ARNABX SEASON 14 - INTEGRATION BUILDER");
  console.log(" 90 rounds | 10-second interval");
  console.log("==========================================");

  let passed = 0;
  let failed = 0;
  let lastHash = "";

  for (let i = 1; i <= TOTAL; i++) {
    const health = await request("/api/health");
    const stages = await request("/api/stages");
    const agents = await request("/api/agents");

    const dashboard = fs.existsSync(
      path.join(OS, "public", "index.html")
    );
    const server = fs.existsSync(path.join(OS, "server.js"));
    const packageFile = fs.existsSync(path.join(OS, "package.json"));

    const files = [dashboard, server, packageFile].filter(Boolean).length;
    const ok = health.ok && stages.ok && agents.ok &&
               dashboard && server && packageFile;

    if (ok) passed++;
    else failed++;

    lastHash = crypto.createHash("sha256")
      .update(JSON.stringify({
        round: i, health, stages, agents, files,
        time: new Date().toISOString()
      }))
      .digest("hex");

    const timestamp = new Date().toISOString();

    fs.appendFileSync(csvFile, [
      i, timestamp, health.status, stages.status,
      agents.status, dashboard, files, lastHash
    ].map(csv).join(",") + "\n");

    fs.writeFileSync(
      path.join(OUT, "latest-status.json"),
      JSON.stringify({
        season: 14,
        round: i,
        total: TOTAL,
        passed,
        failed,
        health,
        stages,
        agents,
        dashboard,
        files,
        lastHash,
        updatedAt: timestamp
      }, null, 2)
    );

    console.log(
      `ROUND ${i}/${TOTAL} | HEALTH ${health.status} | ` +
      `STAGES ${stages.status} | AGENTS ${agents.status} | ` +
      `FILES ${files}/3 | ${ok ? "PASS" : "CHECK"}`
    );

    if (i < TOTAL) await sleep(DELAY);
  }

  const summary = {
    season: 14,
    status: failed === 0 ? "COMPLETED" : "COMPLETED_WITH_ISSUES",
    totalRounds: TOTAL,
    passed,
    failed,
    finalHash: lastHash,
    completedAt: new Date().toISOString()
  };

  fs.writeFileSync(
    path.join(OUT, "summary.json"),
    JSON.stringify(summary, null, 2)
  );

  console.log("\nSEASON 14 COMPLETED!");
  console.log(JSON.stringify(summary, null, 2));
  console.log("Reports: season14-reports/");
}

main().catch(error => {
  console.error("SEASON 14 ERROR:", error);
  process.exitCode = 1;
});
