"use strict";
const cfg=globalThis.FIVER_NATIVE_CONFIG;
const $=id=>document.getElementById(id);
const status=s=>{$("status").textContent=s;};
const sourceFiles=()=>Array.from($("source").files);
let active=null,registration=null;
function permitted(){
 return cfg && location.origin===cfg.origin && location.pathname===new URL("mount.html",cfg.base).pathname &&
 location.origin!=="https://linheng1230.github.io" && window.top===window.self && isSecureContext &&
 (cfg.edition==="5R_2024" || cfg.edition==="5E_2014");
}
function list(input,prefix=""){
 const files=Array.from(input.files);
 if(!files.length)return [];
 return files.map(file=>{
  const parts=file.webkitRelativePath.split("/");
  if(parts.length<2)throw Error("請選擇完整資料夾，不是單一檔案。");
  return [prefix+parts.slice(1).join("/"),file];
 });
}
async function send(type,payload={}){
 const worker=registration.active||registration.waiting;
 if(!worker)throw Error("本機載入服務尚未啟動。");
 const channel=new MessageChannel();
 return new Promise((resolve,reject)=>{
  const timer=setTimeout(()=>{channel.port1.close();reject(Error("載入服務未回應，請重新整理。"));},30000);
  channel.port1.onmessage=e=>{clearTimeout(timer);channel.port1.close();e.data.ok?resolve(e.data):reject(Error(e.data.error||"載入失敗"));};
  worker.postMessage({type,...payload},[channel.port2]);
 });
}
navigator.serviceWorker?.addEventListener("message",e=>{
 if(e.data?.type==="five-r-remount"&&active&&registration?.active&&e.source===registration.active)
  send("mount",{entries:active}).catch(()=>{});
});
async function init(){
 if(!permitted()){status("此網址未通過獨立來源檢查。請使用專屬 5Rtool 網址；目前不開放私人書庫載入。");return;}
 if(!navigator.serviceWorker){status("此瀏覽器不支援安全本機載入服務。建議使用 Chrome 或 Brave。");return;}
 $("edition").textContent=cfg.edition==="5R_2024"?"2024 規則（5R）｜2.28.1":"2014 規則（5E）｜1.217.1";
 registration=await navigator.serviceWorker.register("native-mount-sw.js",{scope:"./"});
 await navigator.serviceWorker.ready;
 $("fields").disabled=false;
 status("請選擇與此版次相符的原生網站資料夾。");
 $("mount").onclick=async()=>{
  $("mount").disabled=true;$("open").hidden=true;
  try{
   if(!sourceFiles().length)throw Error("尚未選擇原生資料夾。");
   const entries=[...list($("source")),...list($("images"),"img/"),...list($("icons"),"card-icons/")];
   status("檢查版次與本機來源…");
   const r=await send("mount",{entries});
   active=entries;$("open").hidden=false;
   status("已載入 "+r.count+" 個本機資源。可開啟完整原生版；原始檔案未修改、未上傳。");
  }catch(e){status(e.message);}
  finally{$("mount").disabled=false;}
 };
 $("clear").onclick=async()=>{
  try{active=null;await send("clear");for(const id of ["source","images","icons"])$(id).value="";$("open").hidden=true;status("已卸載書庫。本機來源檔案未修改。");}
  catch(e){status(e.message);}
 };
}
init().catch(e=>status(e.message));
