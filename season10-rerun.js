const fs = require("fs");
const crypto = require("crypto");
const sleep = ms => new Promise(r => setTimeout(r, ms));
const seasons = [
  ["SEASON 2", "OPEN_SOURCE_TARGETS.md"],
  ["SEASON 4", "REPO_HEALTH.md"],
  ["SEASON 5", "season5-reports/final-summary.json"],
  ["SEASON 6", "season6-reports/latest-status.json"],
  ["SEASON 7", "season7-reports/master-report.json"],
  ["SEASON 8", "season8-reports/final-report.json"],
  ["SEASON 9", "season9-reports/live.csv"]
];
async function main() {
  console.log("=======================================");
  console.log(" ARNABX SEASON 10 - SAB FIR SE RUN");
  console.log(" 360 rounds | har 10 second output");
  console.log("=======================================");
  fs.mkdirSync("season10-reports", { recursive: true });
  const csv = fs.createWriteStream("season10-reports/rerun.csv");
  csv.write("round,season,file,exists,size,sha256\n");
  for (let i = 1; i <= 360; i++) {
    const [name, file] = seasons[(i - 1) % seasons.length];
    const exists = fs.existsSync(file);
    const size = exists ? fs.statSync(file).size : 0;
    const data = exists ? fs.readFileSync(file) : Buffer.from("missing");
    const hash = crypto.createHash("sha256").update(data).digest("hex");
    csv.write(`${i},${name},${file},${exists},${size},${hash}\n`);
    console.log(`ROUND ${i}/360 | ${name} | ${file} | ${exists ? "OK" : "MISSING"} | ${size} bytes | ${hash.slice(0,16)}`);
    await sleep(10000);
  }
  csv.end();
  fs.writeFileSync("season10-reports/summary.json", JSON.stringify({status:"COMPLETED",rounds:360,completedAt:new Date().toISOString()}, null, 2));
  console.log("SEASON 10 COMPLETED!");
}
main();
