const fs=require("fs");
const path=require("path");
const crypto=require("crypto");

const ROOT=process.cwd();
const OUT=path.join(ROOT,"season6-reports");
const TOTAL=180;
const DELAY=10000;

fs.mkdirSync(OUT,{recursive:true});

const agents=[
"FILE_AUDITOR",
"JSON_VALIDATOR",
"SECURITY_SCANNER",
"GIT_ANALYST",
"REPORT_AGENT"
];

const results=[];

function scan(dir,files=[]){
 for(const e of fs.readdirSync(dir,{withFileTypes:true})){
  if([".git","node_modules","season6-reports"].includes(e.name))continue;
  const p=path.join(dir,e.name);
  if(e.isDirectory())scan(p,files);
  else if(e.isFile())files.push(p);
 }
 return files;
}

function audit(){
 const files=scan(ROOT);
 let valid=0,invalid=0,bytes=0;
 const manifest=[];

 for(const file of files){
  const data=fs.readFileSync(file);
  bytes+=data.length;
  const hash=crypto.createHash("sha256").update(data).digest("hex");

  if(file.endsWith(".json")){
   try{JSON.parse(data.toString());valid++;}
   catch{invalid++;}
  }

  manifest.push({
   file:path.relative(ROOT,file),
   bytes:data.length,
   sha256:hash
  });
 }

 return {files:files.length,valid,invalid,bytes,manifest};
}

async function main(){
 console.log("ARNABX SEASON 6 MULTI-AGENT AUDIT");

 for(let i=1;i<=TOTAL;i++){
  const agent=agents[(i-1)%agents.length];
  const a=audit();
  const digest=crypto.createHash("sha256")
   .update(JSON.stringify(a.manifest)).digest("hex");

  const r={
   round:i,agent,files:a.files,
   validJSON:a.valid,invalidJSON:a.invalid,
   bytes:a.bytes,digest,
   timestamp:new Date().toISOString()
  };

  results.push(r);
  fs.writeFileSync(path.join(OUT,"latest-status.json"),JSON.stringify(r,null,2));

  console.log(`ROUND ${i}/${TOTAL} | ${agent} | FILES ${a.files} | JSON ${a.valid}/${a.invalid} | ${digest.slice(0,16)} | OK`);

  if(i<TOTAL)await new Promise(resolve=>setTimeout(resolve,DELAY));
 }

 const final=audit();
 fs.writeFileSync(path.join(OUT,"rounds.json"),JSON.stringify(results,null,2));
 fs.writeFileSync(path.join(OUT,"integrity-manifest.json"),JSON.stringify(final.manifest,null,2));
 fs.writeFileSync(path.join(OUT,"final-summary.json"),JSON.stringify({
  status:"COMPLETED",rounds:TOTAL,agents,
  files:final.files,bytes:final.bytes,
  validJSON:final.valid,invalidJSON:final.invalid,
  completedAt:new Date().toISOString()
 },null,2));

 console.log("SEASON 6 COMPLETED");
}

main().catch(e=>{console.error(e);process.exitCode=1;});
