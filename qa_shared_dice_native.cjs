"use strict";
const assert=require("node:assert/strict"),{chromium}=require("playwright"),fs=require("node:fs"),http=require("node:http"),path=require("node:path"),crypto=require("node:crypto");
const input=process.argv[2],isLive=/^https:/.test(input||"");
const root=isLive?null:path.resolve(input);let server;
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
const pin="1862bae39bf6da9d7c4a32579b7304e0e868eb75e5f506623b59823064883cf2";
(async()=>{
 let base=input;
 if(!isLive){server=http.createServer((req,res)=>{try{let name=decodeURIComponent(new URL(req.url,"http://localhost").pathname).replace(/^\/+/,"")||"index.html";if(/^img\//.test(name))name="asset-unavailable.svg";if(/^audio\//.test(name))name="asset-unavailable.html";let f=path.resolve(root,name);if(!f.startsWith(root+path.sep))throw Error("out of root");if(!fs.existsSync(f)&&!path.extname(f))f+=".html";const ext=path.extname(f);res.setHeader("Content-Type",({".html":"text/html; charset=utf-8",".js":"text/javascript; charset=utf-8",".mjs":"text/javascript; charset=utf-8",".json":"application/json; charset=utf-8",".css":"text/css",".svg":"image/svg+xml",".woff2":"font/woff2"})[ext]||"application/octet-stream");res.end(fs.readFileSync(f));}catch(e){res.statusCode=404;res.end("missing");}});await new Promise(ok=>server.listen(0,"127.0.0.1",ok));base="http://127.0.0.1:"+server.address().port;}
 const b=await chromium.launch({headless:true,executablePath:"C:/Program Files/Google/Chrome/Application/chrome.exe"});let checks=0;
 try{
  const p=await b.newPage({viewport:{width:1649,height:900}}),errors=[];p.on("pageerror",e=>errors.push(e.message));
  const info=await (await p.request.get(base+"/release-info.json")).json();assert.equal(info.sharedDice.artifactSha256,pin);checks++;
  const module=await (await p.request.get(base+"/js/shared-dice-core.js")).body();assert.equal(sha(module),pin);checks++;
  const samples=[["1d20+5",[12]],["2d20kh1+3",[4,17]],["2d20kl1-1",[4,17]],["2d6+1d8+3",[2,4,8]],["4d6dl1",[1,4,5,6]],["2d6r1",[1,4,5]],["1d6x6",[6,2]],["3d6cs>=4",[2,4,6]]];
  for(const route of ["spells.html#fire%20bolt_xphb","bestiary.html#aboleth_xmm","tables.html","lootgen.html","dmscreen.html","encountergen.html"]){
   await p.goto(base+"/"+route,{waitUntil:"domcontentloaded"});await p.waitForFunction(()=>typeof Renderer!=="undefined"&&Renderer.dice?.sharedCoreArtifactSha256&&typeof SharedDiceCore?.roll==="function",{timeout:30000});
   assert.equal(await p.evaluate(()=>Renderer.dice.sharedCoreArtifactSha256),pin);checks++;
   const r=await p.evaluate(()=>Renderer.dice.lang.getTree3("1d20+5",false).tree.avg({}));assert.equal(r,15.5);checks++;
   if(route.startsWith("spells")||route.startsWith("bestiary")){
    await p.waitForFunction(()=>document.querySelector("#pagecontent")?.innerText?.length>80,{timeout:30000});
    await p.waitForLoadState("load");await p.waitForFunction(()=>!!document.querySelector(".ipt-roll")&&!!Renderer.dice._eleOutRoll);
    await p.mouse.move(8,8);
    // The deployed zh overlay places the original native rule inside a closed details element.
    // Expand its actual summary before attempting to click any original dice.
    const summaries=await p.evaluate(()=>[...document.querySelectorAll("#pagecontent details:not([open])")].filter(d=>d.querySelector("[data-packed-dice]")).map(d=>{const e=d.querySelector("summary"),r=e.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2};}));
    for(const pt of summaries){await p.mouse.click(pt.x,pt.y);await p.waitForTimeout(100);}
    await p.mouse.move(8,8);
    const point=await p.waitForFunction(()=>{for(const el of document.querySelectorAll("#pagecontent [data-packed-dice]")){const d=JSON.parse(el.getAttribute("data-packed-dice"));if(!/^\d+d\d+(?:[+-]\d+)?$/.test(d.toRoll))continue;const r=el.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2,hit=document.elementFromPoint(x,y);if(r.width&&r.height&&(hit===el||el.contains(hit)))return {x,y};}return false;},{},{timeout:10000});
    const pt=await point.jsonValue();await p.mouse.click(pt.x,pt.y);
    await p.waitForFunction(()=>!!document.querySelector(".out-roll-item")?.innerText,{}, {timeout:10000});checks++;
    const nativeLog=await p.evaluate(()=>({out:document.querySelector(".out-roll-item")?.innerText||"",box:!!document.querySelector(".out-roll-item")}));
    assert.ok(nativeLog.box&&nativeLog.out,route+" actual native roll");checks++;
   }
   if(route.startsWith("spells")){
    // The actual native UI is open from the preceding entity roll; enter a formula by keyboard.
    const before=await p.evaluate(()=>document.querySelectorAll(".out-roll-item").length);
    await p.evaluate(()=>document.querySelector(".ipt-roll").focus());
    await p.keyboard.type("2d6+3");await p.keyboard.press("Enter");
    await p.waitForFunction(n=>document.querySelectorAll(".out-roll-item").length>n,before,{timeout:10000});checks++;
   }
   if(route.startsWith("spells"))for(const [expression,values] of samples){
    const result=await p.evaluate(({expression,values})=>{let i=0,j=0;const standalone=SharedDiceCore.roll(expression,{rng:()=>values[i++]});const old=RollerUtil.randomise;try{RollerUtil.randomise=()=>values[j++];const ast=Renderer.dice.lang.getTree3(expression,false),meta={},total=ast.tree.evl(meta);return {standalone,native:{total,detail:(meta.text||[]).join(""),detailMarkdown:(meta.md||[]).join("")},i,j};}finally{RollerUtil.randomise=old;}},{expression,values});assert.equal(result.standalone.total,result.native.total,expression);assert.equal(result.standalone.detail,result.native.detail,expression);assert.equal(result.standalone.detailMarkdown,result.native.detailMarkdown,expression);assert.equal(result.i,result.j,expression);checks+=4;
   }
  }
  assert.deepEqual(errors,[]);checks++;console.log(JSON.stringify({pass:true,checks,artifactSha256:pin,mode:isLive?"live":"candidate"}));
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>{if(server)server.close();});
