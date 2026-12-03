"use strict";
importScripts("mount-config.js","ui-labels.js");
const cfg=globalThis.FIVER_NATIVE_CONFIG;
const valid=cfg&&location.origin===cfg.origin&&location.origin!=="https://linheng1230.github.io"&&self.registration.scope===cfg.base;
const version=cfg?.edition==="5R_2024"?"2.28.1":cfg?.edition==="5E_2014"?"1.217.1":null;
const launchURL=new URL("mount.html",self.registration.scope).href;
const reserved=new Set(["mount.html","mount.js","mount-config.js","native-mount-sw.js","ui-labels.js"]);
const mime={html:"text/html; charset=utf-8",js:"text/javascript; charset=utf-8",css:"text/css; charset=utf-8",json:"application/json; charset=utf-8",webmanifest:"application/manifest+json",xml:"application/xml",svg:"image/svg+xml",png:"image/png",jpg:"image/jpeg",jpeg:"image/jpeg",webp:"image/webp",gif:"image/gif",avif:"image/avif",ico:"image/x-icon",woff:"font/woff",woff2:"font/woff2",ttf:"font/ttf",otf:"font/otf",opus:"audio/opus",mp3:"audio/mpeg",ogg:"audio/ogg",txt:"text/plain; charset=utf-8",md:"text/plain; charset=utf-8"};
let current=null,recovering=null,revoked=false;
function cleanPath(p){
 return typeof p==="string"&&p.length<=1024&&p.split("/").every(s=>s&&s!=="."&&s!==".."&&!s.startsWith(".")&&!/[\\:\u0000-\u001f]/.test(s));
}
function allowed(p){
 if(!cleanPath(p)||reserved.has(p))return false;
 if(p==="package.json")return true; // validation only, not served
 const seg=p.split("/"),ext=p.split(".").pop().toLowerCase();
 if(!Object.hasOwn(mime,ext))return false;
 if(seg.length===1)return ["html","svg","png","ico","webmanifest","xml"].includes(ext)||["LICENSE.md","sw-injector.js","sw-template.js","sw-injector-template.js","rule-links.json"].includes(p);
 const dir=seg[0];
 if(["data","search","homebrew","prerelease"].includes(dir))return ext==="json";
 if(dir==="img")return ["svg","png","jpg","jpeg","webp","gif","avif"].includes(ext);
 if(dir==="card-icons")return ["svg","json","js","txt"].includes(ext);
 if(dir==="js")return ext==="js";
 if(dir==="css")return ext==="css";
 if(dir==="lib")return ["js","txt","css"].includes(ext);
 if(dir==="fonts")return ["woff","woff2","ttf","otf"].includes(ext);
 if(dir==="audio")return ["opus","mp3","ogg"].includes(ext);
 if(dir==="icon")return ["png","svg"].includes(ext);
 return ["bestiary","spells","items"].includes(dir)&&ext==="html";
}
function headers(type){
 return {"Content-Type":type,"Cache-Control":"no-store","X-Robots-Tag":"noindex, nofollow, noarchive","X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer","Content-Security-Policy":"default-src 'self' data: blob:; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; frame-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'self'"};
}
function reply(body,type="text/plain; charset=utf-8",status=200){
 return new Response(body,{status,headers:headers(type)});
}
self.addEventListener("install",e=>e.waitUntil(self.skipWaiting()));
self.addEventListener("activate",e=>e.waitUntil(self.clients.claim()));
self.addEventListener("message",e=>{
 const port=e.ports[0];
 if(!port)return;
 e.waitUntil((async()=>{
  try{
   if(!valid||!version||!e.source||e.source.url!==launchURL)throw Error("未通過來源或設定頁檢查。");
   if(e.data?.type==="clear"){
    if(current&&current.owner!==e.source.id)throw Error("請由原設定頁卸載。");
    current=null;revoked=true;port.postMessage({ok:true});return;
   }
   if(e.data?.type!=="mount"||!Array.isArray(e.data.entries)||e.data.entries.length>100000)throw Error("無效的本機檔案清單。");
   if(current&&current.owner!==e.source.id&&await self.clients.get(current.owner))throw Error("另一個設定分頁已載入書庫；請先卸載。");
   const map=new Map();
   for(const row of e.data.entries){
    if(!Array.isArray(row)||row.length!==2||!(row[1] instanceof File))throw Error("無效檔案。");
    if(allowed(row[0]))map.set(row[0],row[1]);
   }
   const spell=cfg.edition==="5R_2024"?"data/spells/spells-xphb.json":"data/spells/spells-phb.json";
   if(!map.has("package.json"))throw Error("缺少原生檔案：package.json");
   const manifest=JSON.parse(await map.get("package.json").text());
   if(manifest.version!==version)throw Error("資料版本不符：預期 "+version);
   for(const p of ["index.html","js/render.js","data/books.json","data/adventures.json","search/index.json",spell])if(!map.has(p))throw Error("缺少原生檔案："+p);
   current={owner:e.source.id,map};revoked=false;
   port.postMessage({ok:true,count:map.size});
  }catch(err){port.postMessage({ok:false,error:String(err.message||err)});}
 })());
});
async function mount(){
 if(current){
  if(await self.clients.get(current.owner))return current;
  current=null;revoked=true;
 }
 if(revoked)return null;
 if(!recovering){
  recovering=(async()=>{
   const owners=(await self.clients.matchAll({type:"window",includeUncontrolled:true})).filter(c=>c.url===launchURL);
   if(!owners.length)return null;
   owners.forEach(c=>c.postMessage({type:"five-r-remount"}));
   for(let i=0;i<40&&!current;i++)await new Promise(r=>setTimeout(r,100));
   return current;
  })().finally(()=>{recovering=null;});
 }
 return recovering;
}
function localizedHtml(text,path,hasIcons){
 text=text.replace('<html lang="en">','<html lang="zh-Hant-TW">');
 if(!/name=["']robots["']/i.test(text))text=text.replace(/<head>/i,'<head><meta name="robots" content="noindex, nofollow, noarchive">');
 text=text.replace(/(<title>)([^<]*)(<\/title>)/i,(_,a,t,b)=>a+(globalThis.FIVER_UI_LABELS[t.split(" - ")[0]]||t.split(" - ")[0]).replace("5etools","5Rtool")+(t.includes(" - ")?" - 5Rtool":"")+b);
 text=text.replaceAll('5e<span>tools</span>','5R<span>tool</span>');
 for(const [en,zh] of Object.entries(globalThis.FIVER_UI_LABELS))text=text.replaceAll(">"+en+"<",">"+zh+"<");
 if(path==="index.html"){
  // The old local edition links must not point to someone else's localhost.
  text=text.replace(/<div id="five-r-edition-bar"[^>]*>[\s\S]*?<\/div>/,'');
  const label=cfg.edition==="5R_2024"?"2024（5R）":"2014（5E）";
  const bar='<div id="five-r-edition-bar" style="padding:12px;background:#21364a;color:white">5Rtool｜'+label+'｜<a style="color:white" href="books.html">規則書庫</a>｜<a style="color:white" href="spells.html">法術資料庫</a>｜<a style="color:white" href="mount.html">書庫設定</a></div>';
  text=text.replace(/<body\b[^>]*>/i,m=>m+bar);
 }
 if(path==="makecards.html"&&hasIcons)text=text.replace('src="https://rpg-cards.vercel.app/js/icons.js"','src="card-icons/icons.js"');
 return text;
}
function localizedJs(text,path,hasIcons){
 if(path==="js/navigation.js")for(const [en,zh] of Object.entries(globalThis.FIVER_UI_LABELS)){
  const escaped=en.replace(/[.*+?^$${}()|[\]\\]/g,"\\$&");
  text=text.replace(new RegExp('(\\b(?:aText|html):\\s*")'+escaped+'(")',"g"),(_,a,b)=>a+zh+b);
 }
 if(path==="js/utils.js")for(const [key,value] of [["VeCt.URL_ROOT_BREW","homebrew/"],["VeCt.URL_ROOT_PRERELEASE","prerelease/"]])text=text.replaceAll("new _DataUtilBrewHelper({defaultUrlRoot: "+key+"})",'new _DataUtilBrewHelper({defaultUrlRoot: "'+value+'"})');
 if(path==="js/tablepage.js"&&!text.includes("These grouped roll-table pages")&&!text.includes("Grouped roll-table pages have no book-view controls.")){
  const old="\tasync _pOnLoad_pInitPrimaryLists () { /* No-op */ }";
  text=text.replace(old,"\tasync _pOnLoad_pBookView () { /* Grouped roll-table pages have no book-view controls. */ }\n"+old);
 }
 if(path==="js/makecards.js"&&hasIcons&&!text.includes("fiveRCardIconNames")){
  const a=text.indexOf("\tstatic _getIconPath (iconName) {"),b=text.indexOf("\n\tstatic _pGetUserIcon",a);
  if(a>=0&&b>a)text=text.slice(0,a)+'\tstatic _getIconPath (iconName) {\n\t\tconst safeName = fiveRCardIconNames.has(iconName) ? iconName : "perspective-dice-six-faces-random";\n\t\treturn "card-icons/" + safeName + ".svg";\n\t}\n'+text.slice(b);
 }
 return text;
}
async function serve(e,path){
 if(!valid||!version)return reply("5Rtool: isolated origin not approved.",undefined,403);
 if(!["GET","HEAD"].includes(e.request.method))return reply("Read only",undefined,405);
 const mounted=await mount();
 if(!mounted)return reply('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><p>書庫尚未載入或已卸載。</p><a href="'+launchURL+'">返回設定</a>',"text/html; charset=utf-8",503);
 if(path==="sw-injector.js")return reply("// Native worker registration disabled.","text/javascript");
 if(path==="package.json"||!allowed(path))return reply("Not found",undefined,404);
 const file=mounted.map.get(path);
 if(!file){
  if(/^(?:homebrew|prerelease)\/(?:index\.json|_generated\/index-(?:sources|props|meta|timestamps|adventure-book-ids)\.json)$/.test(path))return reply("{}","application/json");
  return reply("Local file not found",undefined,404);
 }
 const ext=path.split(".").pop().toLowerCase();
 if(e.request.method==="HEAD")return reply(null,mime[ext]);
 const hasIcons=mounted.map.has("card-icons/icons.js");
 if(ext==="html")return reply(localizedHtml(await file.text(),path,hasIcons),mime.html);
 if(["js/navigation.js","js/utils.js","js/makecards.js","js/tablepage.js"].includes(path))return reply(localizedJs(await file.text(),path,hasIcons),mime.js);
 return reply(file,mime[ext]);
}
self.addEventListener("fetch",e=>{
 const u=new URL(e.request.url);
 if(u.origin!==location.origin){e.respondWith(reply("External request blocked",undefined,403));return;}
 if(!u.href.startsWith(self.registration.scope)){e.respondWith(reply("Outside local scope",undefined,403));return;}
 if(!["GET","HEAD"].includes(e.request.method)){e.respondWith(reply("Read only",undefined,405));return;}
 let path;
 try{path=decodeURIComponent(u.pathname.slice(new URL(self.registration.scope).pathname.length))||"index.html";}catch{e.respondWith(reply("Invalid path",undefined,400));return;}
 if(reserved.has(path)){
  // Only fixed authored bootstrap URLs can reach the network, without
  // forwarding caller query strings, request headers, credentials or body.
  if(u.search){e.respondWith(reply("Invalid bootstrap URL",undefined,400));return;}
  e.respondWith(fetch(new URL(path,self.registration.scope),{method:e.request.method,cache:"no-store",credentials:"omit",referrerPolicy:"no-referrer"}));
  return;
 }
 e.respondWith(serve(e,path));
});
