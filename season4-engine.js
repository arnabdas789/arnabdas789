const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const ROOT = process.cwd();
const OUT = "season4-logs";
const ROUNDS = 180;
const DELAY = 5000;

fs.mkdirSync(OUT, { recursive: true });

const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));

function scan(dir, results = []) {
  let entries = [];

  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch {
    return results;
  }

  for (const entry of entries) {
    if (entry.name === ".git" || entry.name === "node_modules") continue;

    const full = path.join(dir, entry.name);

    if (entry.isDirectory()) {
      scan(full, results);
    } else if (entry.isFile()) {
      results.push(full);
    }
  }

  return results;
}

async function main() {
  console.log("======================================");
  console.log(" ARNABX SEASON 4 INTELLIGENCE ENGINE");
  console.log("======================================");

  const files = scan(ROOT).filter(file =>
    !file.startsWith(path.join(ROOT, OUT))
  );

  const inventory = files.map(file => ({
    file: path.relative(ROOT, file),
    bytes: fs.statSync(file).size
  }));

  fs.writeFileSync(
    `${OUT}/inventory.json`,
    JSON.stringify(inventory, null, 2)
  );

  console.log(`PROJECT INVENTORY: ${inventory.length} files`);

  const report = fs.createWriteStream(`${OUT}/season4.csv`);
  report.write("round,timestamp,files,bytes,sha256,status\n");

  for (let round = 1; round <= ROUNDS; round++) {
    const bytes = inventory.reduce((sum, item) => sum + item.bytes, 0);

    const hash = crypto.createHash("sha256")
      .update(JSON.stringify(inventory) + round)
      .digest("hex");

    report.write(
      `${round},${new Date().toISOString()},${inventory.length},${bytes},${hash},OK\n`
    );

    console.log(
      `ROUND ${round}/${ROUNDS} | FILES ${inventory.length} | SIZE ${bytes} BYTES | ${hash.slice(0, 16)}`
    );

    await sleep(DELAY);
  }

  report.end();

  fs.writeFileSync(
    `${OUT}/summary.json`,
    JSON.stringify({
      project: "ArnabX Ecosystem",
      season: 4,
      rounds: ROUNDS,
      files: inventory.length,
      completedAt: new Date().toISOString(),
      status: "COMPLETED"
    }, null, 2)
  );

  console.log("\nSEASON 4 COMPLETED!");
  console.log("Reports saved inside season4-logs/");
}

main().catch(console.error);
