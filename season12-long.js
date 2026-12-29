const fs=require("fs"),crypto=require("crypto");
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function isPrime(n){if(n<2)return false;for(let i=2;i*i<=n;i++)if(n%i===0)return false;return true}
async function main(){
 console.log("=======================================");
 console.log(" ARNABX SEASON 12 LONG PROCESS");
 console.log(" 600 rounds | har 5 second output");
 console.log("=======================================");
 fs.mkdirSync("season12-reports",{recursive:true});
 const csv=fs.createWriteStream("season12-reports/long.csv");
 csv.write("round,timestamp,primes_found,last_prime,sha256\n");
 let num=2,primes=0,last=2;
 for(let i=1;i<=600;i++){
  let found=0;
  while(found<100){if(isPrime(num)){primes++;last=num;found++}num++}
  const hash=crypto.createHash("sha256").update(primes+""+last+i).digest("hex");
  csv.write(`${i},${new Date().toISOString()},${primes},${last},${hash}\n`);
  console.log(`ROUND ${i}/600 | PRIMES ${primes} | LAST PRIME ${last} | ${hash.slice(0,16)}`);
  await sleep(5000);
 }
 csv.end();
 fs.writeFileSync("season12-reports/summary.json",JSON.stringify({status:"COMPLETED",rounds:600,primes,lastPrime:last,completedAt:new Date().toISOString()},null,2));
 console.log("SEASON 12 COMPLETED!");
}
main();
