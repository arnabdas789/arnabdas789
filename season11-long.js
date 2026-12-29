const fs=require("fs"),crypto=require("crypto");
const {execSync}=require("child_process");
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function main(){
 console.log("=======================================");
 console.log(" ARNABX SEASON 11 LONG PROCESS");
 console.log(" 480 rounds | har 5 second output");
 console.log("=======================================");
 fs.mkdirSync("season11-reports",{recursive:true});
 const csv=fs.createWriteStream("season11-reports/long.csv");
 csv.write("round,timestamp,files,json_valid,json_invalid,git,sha256\n");
 for(let i=1;i<=480;i++){
  let files=0,valid=0,invalid=0;
  const walk=d=>{for(const e of fs.readdirSync(d,{withFileTypes:true})){
   if(["node_modules",".git","arnabx-ai-agent-hub","arnabx-developer-hub"].includes(e.name))continue;
   const p=d+"/"+e.name;
   if(e.isDirectory())walk(p);
   else{files++;if(e.name.endsWith(".json")){try{JSON.parse(fs.readFileSync(p,"utf8"));valid++}catch{invalid++}}}}
  };
  walk(".");
  let git="CLEAN";
  try{git=execSync("git status --short",{encoding:"utf8"}).trim()?"CHANGED":"CLEAN"}catch{git="UNKNOWN"}
  const hash=crypto.createHash("sha256").update(files+valid+git+i).digest("hex");
  csv.write(`${i},${new Date().toISOString()},${files},${valid},${invalid},${git},${hash}\n`);
  console.log(`ROUND ${i}/480 | FILES ${files} | JSON ${valid}/${valid+invalid} | GIT ${git} | ${hash.slice(0,16)}`);
  await sleep(5000);
 }
 csv.end();
 fs.writeFileSync("season11-reports/summary.json",JSON.stringify({status:"COMPLETED",rounds:480,completedAt:new Date().toISOString()},null,2));
 console.log("SEASON 11 COMPLETED!");
}
main();
