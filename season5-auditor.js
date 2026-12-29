const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { execFileSync } = require("child_process");

const ROOT = process.cwd();
const OUT = path.join(ROOT, "season5-reports");
const ROUNDS = 150;

fs.mkdirSync(OUT, { recursive: true });

const sleep = ms => new Promise(r => setTimeout(r, ms));

function scan(dir, result = []) {
  for (const item of fs.readdirSync(dir, { withFileTypes: true })) {
    if ([".git", "node_modules", "season5-reports"].includes(item.name)) continue;

    const full = path.join(dir, item.name);

    if (item.isDirectory()) scan(full, result);
    else if (item.isFile()) result.push(full);
  }
  return result;
}

async function main() {
  console.log("========================================");
  console.log(" ARNABX SEASON 5 AUTONOMOUS AUDITOR");
  console.log("========================================");

  const files = scan(ROOT);
  const manifest = [];
  let validJson = 0;
  let invalidJson = 0;

  console.log("\n[1] SCANNING PROJECT FILES");

  for (const file of files) {
    const content = fs.readFileSync(file);
    const hash = crypto.createHash("sha256").update(content).digest("hex");

    manifest.push({
      file: path.relative(ROOT, file),
      bytes: content.length,
      sha256: hash
    });

    if (file.endsWith(".json")) {
      try {
        JSON.parse(content.toString("utf8"));
        validJson++;
      } catch {
        invalidJson++;
      }
    }
  }

  fs.writeFileSync(
    path.join(OUT, "integrity-manifest.json"),
    JSON.stringify(manifest, null, 2)
  );

  console.log(`Files scanned: ${files.length}`);
  console.log(`Valid JSON: ${validJson}`);
  console.log(`Invalid JSON: ${invalidJson}`);

  let gitStatus = "NOT AVAILABLE";

  try {
    gitStatus = execFileSync("git", ["status", "--short"], {
      cwd: ROOT,
      encoding: "utf8"
    }).trim() || "CLEAN";
  } catch {}

  console.log("\n[2] GIT STATUS: " + gitStatus);

  const report = fs.createWriteStream(
    path.join(OUT, "season5-rounds.csv")
  );

  report.write("round,timestamp,files,valid_json,invalid_json,checksum\n");

  console.log("\n[3] STARTING 150 AUDIT ROUNDS");

  for (let i = 1; i <= ROUNDS; i++) {
    const checksum = crypto.createHash("sha256")
      .update(JSON.stringify(manifest) + i)
      .digest("hex");

    report.write(
      `${i},${new Date().toISOString()},${files.length},${validJson},${invalidJson},${checksum}\n`
    );

    console.log(
      `ROUND ${i}/${ROUNDS} | FILES ${files.length} | JSON ${validJson}/${validJson + invalidJson} | HASH ${checksum.slice(0, 18)}`
    );

    await sleep(5000);
  }

  report.end();

  fs.writeFileSync(
    path.join(OUT, "final-summary.json"),
    JSON.stringify({
      project: "ArnabX Ecosystem",
      season: 5,
      filesScanned: files.length,
      validJson,
      invalidJson,
      rounds: ROUNDS,
      gitStatus,
      completedAt: new Date().toISOString()
    }, null, 2)
  );

  console.log("\n========================================");
  console.log(" SEASON 5 AUDIT COMPLETED");
  console.log(" REPORTS: season5-reports/");
  console.log("========================================");
}

main().catch(console.error);
