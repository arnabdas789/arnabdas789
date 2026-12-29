const fs=require("fs"),crypto=require("crypto");
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function main(){
 console.log("=======================================");
 console.log(" ARNABX SEASON 13 LONG PROCESS");
 console.log(" 720 rounds | har 5 second output");
 console.log("=======================================");
 fs.mkdirSync("season13-reports",{recursive:true});
 const csv=fs.createWriteStream("season13-reports/long.csv");
 csv.write("round,timestamp,hash_chain,sha256\n");
 let chain="arnabdas789-season13";
 for(let i=1;i<=720;i++){
  for(let k=0;k<50000;k++) chain=crypto.createHash("sha256").update(chain+k).digest("hex");
  csv.write(`${i},${new Date().toISOString()},${chain},${chain}\n`);
  console.log(`ROUND ${i}/720 | HASH CHAIN ${chain.slice(0,32)}`);
  await sleep(5000);
 }
 csv.end();
 fs.writeFileSync("season13-reports/summary.json",JSON.stringify({status:"COMPLETED",rounds:720,finalHash:chain,completedAt:new Date().toISOString()},null,2));
 console.log("SEASON 13 COMPLETED!");
}
main();
