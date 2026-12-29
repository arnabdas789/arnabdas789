const fs = require("fs");
const crypto = require("crypto");
const { execSync } = require("child_process");
const ROUNDS = 360;
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function main() {
  console.log("=======================================");
  console.log(" ARNABX SEASON 9 LIVE MONITOR");
  console.log(" 360 rounds | har 5 second me output");
  console.log("=======================================");
  fs.mkdirSync("season9-reports", { recursive: true });
  const csv = fs.createWriteStream("season9-reports/live.csv");
  csv.write("round,timestamp,git_status,json_valid,json_invalid,sha256\n");

  for (let i = 1; i <= ROUNDS; i++) {
    let git = "CLEAN";
    try {
      git = execSync("git status --short", { encoding: "utf8" }).trim() || "CLEAN";
    } catch { git = "UNKNOWN"; }

    let valid = 0, invalid = 0;
    const walk = d => {
      for (const e of fs.readdirSync(d, { withFileTypes: true })) {
        if (["node_modules", ".git", "arnabx-ai-agent-hub", "arnabx-developer-hub"].includes(e.name)) continue;
        const p = d + "/" + e.name;
        if (e.isDirectory()) walk(p);
        else if (e.name.endsWith(".json")) {
          try { JSON.parse(fs.readFileSync(p, "utf8")); valid++; }
          catch { invalid++; }
        }
      }
    };
    walk(".");

    const hash = crypto.createHash("sha256").update(git + valid + i).digest("hex");
    csv.write(`${i},${new Date().toISOString()},"${git.replace(/\n/g, ";")}",${valid},${invalid},${hash}\n`);
    console.log(`ROUND ${i}/${ROUNDS} | GIT ${git === "CLEAN" ? "CLEAN" : "CHANGED"} | JSON ${valid}/${valid + invalid} | ${hash.slice(0, 16)}`);
    await sleep(5000);
  }
  csv.end();
  console.log("SEASON 9 COMPLETED!");
}
main();
