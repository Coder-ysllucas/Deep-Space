const api=(()=>{
/* Versão web: substitui o servidor Python. */
const store={get:k=>{try{return localStorage.getItem(k)}catch(e){return null}},set:(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}}};
const RISKY="exe dll sys scr msi bat cmd ps1 vbs jar".split(" "),IGN=[".git","node_modules","__pycache__",".venv",".DS_Store"];
const LIMIT=500,MAXF=650*1048576,cache=new Map();
let picked=[],found=[],last=0,queue=Promise.resolve(),stopF=false,stopI=false;
let job={state:"idle",done:0,total:0,current:"",message:"",root:""},ind={state:"idle",done:0,total:0,message:"",rows:[]};
const day=()=>new Date().toISOString().slice(0,10);
const used=()=>+store.get("q"+day())||0,left=()=>Math.max(0,LIMIT-used());
const key=()=>store.get("vtkey")||"";
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function vt(path,opt={},k=key()){ // uma requisição a cada 15,5 s (plano gratuito)
  const run=async()=>{
    await sleep(Math.max(0,last+15500-Date.now()));last=Date.now();store.set("q"+day(),used()+1);
    const r=await fetch("/vt/"+path,{...opt,headers:{"x-apikey":k}});
    if(r.status===404)return null;
    if(r.status===401||r.status===403)throw new Error("O VirusTotal recusou essa chave.");
    if(r.status===429)throw new Error("Limite de requisições do VirusTotal atingido.");
    if(!r.ok)throw new Error("Erro do VirusTotal (HTTP "+r.status+")");
    return (await r.json()).data;
  };
  const p=queue.then(run);queue=p.catch(()=>{});return p;
}
function summary(a,stats){
  const m=stats.malicious||0,s=stats.suspicious||0,total=m+s+(stats.harmless||0)+(stats.undetected||0);
  const engines=Object.entries(a.last_analysis_results||a.results||{}).filter(([,v])=>v.category==="malicious"||v.category==="suspicious")
    .map(([e,v])=>({e,c:v.category,r:v.result})).sort((x,y)=>(x.c!=="malicious")-(y.c!=="malicious")||x.e.localeCompare(y.e));
  return {veredito:m>=3?"malicioso":m||s?"suspeito":"limpo",deteccoes:m+"/"+total,engines,
    ameaca:a.popular_threat_classification?.suggested_threat_label||"",tipo_arq:a.type_description||""};
}
async function lookup(path){const d=await vt(path),a=d?.attributes;return a?.last_analysis_stats&&Object.keys(a.last_analysis_stats).length?{...summary(a,a.last_analysis_stats),a}:null}
async function wait(id){for(let i=0;i<12;i++){const a=(await vt("analyses/"+id)).attributes;if(a.status==="completed")return summary(a,a.stats)}return null}
const sha=async buf=>[...new Uint8Array(await crypto.subtle.digest("SHA-256",buf))].map(b=>b.toString(16).padStart(2,"0")).join("");
function choose(folder){
  return new Promise(res=>{
    const i=document.createElement("input");i.type="file";i.webkitdirectory=folder;
    i.onchange=()=>{picked=[...i.files];const f=picked[0];res({path:f?(folder?f.webkitRelativePath.split("/")[0]:f.name):""})};
    i.oncancel=()=>res({path:""});i.click();
  });
}
const ext=n=>{const i=n.lastIndexOf(".");return i>0?n.slice(i+1).toLowerCase():""};
function files(ignore){
  const res=[...IGN,...ignore].map(p=>new RegExp("^"+p.replace(/[.+^${}()|[\]\\]/g,"\\$&").replace(/\*/g,".*").replace(/\?/g,".")+"$"));
  return picked.filter(f=>!(f.webkitRelativePath||f.name).split("/").some(part=>res.some(r=>r.test(part))));
}
async function scan(list,b){
  for(const [n,f] of list.entries()){
    if(stopF)break;
    const name=f.webkitRelativePath||f.name,row={veredito:"pendente",deteccoes:"",arquivo:name,tamanho:f.size,engines:[],sha256:"",link:"",observacao:""};
    job={...job,state:"scanning",done:n,current:name};found.push(row);
    try{
      if(f.size>MAXF){row.veredito="ignorado";row.observacao="acima de 650 MB";continue}
      row.sha256=await sha(await f.arrayBuffer());row.link="https://www.virustotal.com/gui/file/"+row.sha256;
      let r=cache.get(row.sha256);
      if(!r)r=await lookup("files/"+row.sha256);
      if(!r&&b.upload){
        if(f.size>Math.min(+b.upload_max_mb||32,32)*1048576)row.observacao="grande demais para envio pela web (máx. 32 MB)";
        else{const fd=new FormData();fd.append("file",f);r=await wait((await vt("files",{method:"POST",body:fd})).id);if(!r)row.veredito="em análise"}
      }
      if(r){cache.set(row.sha256,r);const {a,...rest}=r;Object.assign(row,rest)}else if(row.veredito==="pendente")row.veredito="desconhecido";
    }catch(e){row.veredito="erro";row.observacao=e.message;if(/chave|Limite/.test(e.message)){job.message=e.message;break}}
    job.done=n+1;
  }
  job={...job,state:"done",current:"",message:/chave|Limite/.test(job.message)?job.message:stopF?"Interrompido":"Concluído"};
}
function classify(t){
  if(/^(\d{1,3}\.){3}\d{1,3}$/.test(t)||/^[0-9a-f]*:[0-9a-f:]+$/i.test(t))return ["ip",t];
  if(/^https?:\/\//i.test(t))return ["url",t];
  if(/[\/?]/.test(t))return ["url","http://"+t];
  if(/^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}\.?$/i.test(t))return ["domain",t.toLowerCase().replace(/\.$/,"")];
  throw new Error("Não reconheci como URL, domínio ou IP: "+t.slice(0,60));
}
async function scanInd(list,submit){
  for(const [kind,v] of list){
    if(stopI)break;
    const row={alvo:v,tipo:kind,veredito:"desconhecido",deteccoes:"",engines:[],extra:{},link:""};
    try{
      const id=btoa(String.fromCharCode(...new TextEncoder().encode(v))).replace(/\+/g,"-").replace(/\//g,"_").replace(/=+$/,"");
      row.link="https://www.virustotal.com/gui/"+(kind==="url"?"url/"+await sha(new TextEncoder().encode(v)):(kind==="ip"?"ip-address/":"domain/")+v);
      let r=await lookup(kind==="url"?"urls/"+id:(kind==="ip"?"ip_addresses/":"domains/")+v);
      if(!r&&submit&&kind==="url")r=await wait((await vt("urls",{method:"POST",body:new URLSearchParams({url:v})})).id);
      if(r){row.veredito=r.veredito;row.deteccoes=r.deteccoes;row.engines=r.engines;
        for(const k of ["country","as_owner","registrar","reputation","title"])if(r.a?.[k]!=null&&r.a[k]!=="")row.extra[k]=r.a[k]}
    }catch(e){row.veredito="erro";row.extra={erro:e.message}}
    ind.rows.push(row);ind.done++;
  }
  ind.state="done";ind.message="Concluído";
}
async function api(url,b){
  const needKey=()=>{if(!key())throw new Error("Cadastre sua chave na aba Chave de API.")};
  switch(url){
    case "/api/key":{
      if(!b)return {has_key:!!key()};
      const k=String(b.key).trim();
      if(!/^[0-9a-f]{64}$/i.test(k))throw new Error("A chave tem 64 caracteres (letras de a a f e números). Copie de novo.");
      await vt("files/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f",{},k);store.set("vtkey",k);return {};
    }
    case "/api/pick-folder":return choose(true);
    case "/api/pick-file":return choose(false);
    case "/api/preview":{
      const list=files(b.ignore);if(!list.length)throw new Error("Escolha um arquivo ou uma pasta.");
      const c={};list.forEach(f=>{const e=ext(f.name);if(e)c[e]=(c[e]||0)+1});
      return {exts:Object.entries(c).map(([e,count])=>({ext:e,count,risky:RISKY.includes(e)})).sort((x,y)=>y.risky-x.risky||y.count-x.count),
        remaining:left(),has_key:!!key(),is_file:!picked[0].webkitRelativePath,oversized:list.filter(f=>f.size>MAXF).length,sig_supported:false};
    }
    case "/api/start":{
      needKey();if(job.state==="scanning")throw new Error("Já há uma verificação em andamento.");
      const list=files(b.ignore).filter(f=>!picked[0].webkitRelativePath||b.exts.includes(ext(f.name)))
        .sort((x,y)=>RISKY.includes(ext(y.name))-RISKY.includes(ext(x.name)));
      if(!list.length)throw new Error("Marque pelo menos um tipo de arquivo.");
      found=[];stopF=false;job={state:"scanning",done:0,total:list.length,current:"",message:"",root:b.path};scan(list,b);return {};
    }
    case "/api/stop":stopF=true;return {};
    case "/api/status":return {...job,used:used(),limit:LIMIT};
    case "/api/results":return found.map(r=>({...r}));
    case "/api/diff":return {has:false};
    case "/api/details":{const r=found.find(x=>x.arquivo===b.path);return {...r,label:r.ameaca,type:r.tipo_arq}}
    case "/api/ind/start":{
      needKey();const list=b.items.map(s=>s.trim()).filter(Boolean).slice(0,50).map(classify);
      if(!list.length)throw new Error("Digite pelo menos um alvo.");
      stopI=false;ind={state:"running",done:0,total:list.length,message:"Verificando",rows:[]};scanInd(list,b.submit_urls);return {};
    }
    case "/api/ind/stop":stopI=true;return {};
    case "/api/ind/status":return ind;
  }
}
document.querySelector("#path").readOnly=true;
document.querySelector("#path").placeholder="Use os botões para escolher um arquivo ou pasta";
return api;
})();
