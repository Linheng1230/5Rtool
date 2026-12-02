from pathlib import Path
import json,subprocess,tempfile,time,urllib.request,websocket,os
R=Path(__file__).resolve().parent; P=R/"private-data"; C=P/"native-candidates/5R_2024"; BASE=os.environ.get("FIVER_QA_BASE","http://127.0.0.1:17824/")
def rec(file,kind,name,source="XPHB"):
 d=json.loads((C/"data"/file).read_text(encoding="utf8"))
 return next(x for x in d[kind] if x["name"]==name and x["source"]==source)
checks={};errors=[];bad=[];detail={}
with tempfile.TemporaryDirectory(prefix="5rtool-glossary-qa-") as profile:
 p=subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile}","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  pf=Path(profile)/"DevToolsActivePort"
  for _ in range(100):
   if pf.exists():break
   time.sleep(.1)
  port=int(pf.read_text().splitlines()[0])
  tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
  ws=websocket.create_connection(next(x["webSocketDebuggerUrl"] for x in tabs if x["type"]=="page"),timeout=15,suppress_origin=True)
  seq=0
  def call(method,params=None):
   global seq
   seq+=1;ident=seq;ws.send(json.dumps({"id":ident,"method":method,"params":params or {}}))
   while True:
    m=json.loads(ws.recv())
    if m.get("method")=="Runtime.exceptionThrown":errors.append(m["params"]["exceptionDetails"].get("exception",{}).get("description","exception")[:250])
    if m.get("method")=="Network.responseReceived" and m["params"]["response"]["status"]>=400:bad.append(m["params"]["response"]["url"])
    if m.get("id")==ident:return m
  def ev(js):return call("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True}).get("result",{}).get("result",{}).get("value")
  def wait(js,secs=8):
   end=time.monotonic()+secs
   while time.monotonic()<end:
    if ev(js):return True
    time.sleep(.15)
   return False
  def nav(path):call("Page.navigate",{"url":BASE+path})
  def input_text(selector,text):
   ev("(()=>{let x=document.querySelector("+json.dumps(selector)+");x.focus();x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));})()")
   call("Input.insertText",{"text":text})
   ev("document.querySelector("+json.dumps(selector)+").dispatchEvent(new Event('keyup',{bubbles:true}))")
  def click(selector):
   return ev("(()=>{let x=document.querySelector("+json.dumps(selector)+");if(!x)return false;x.click();return true})()")
  for m in ("Page.enable","Runtime.enable","Network.enable"):call(m)
  call("Emulation.setDeviceMetricsOverride",{"width":1440,"height":900,"deviceScaleFactor":1,"mobile":False})
  cases=[("classes","class/class-fighter.json","class","Fighter","XPHB"),("races","races.json","race","Dwarf","XPHB"),("backgrounds","backgrounds.json","background","Acolyte","XPHB"),("feats","feats.json","feat","Alert","XPHB"),("optionalfeatures","optionalfeatures.json","optionalfeature","Agonizing Blast","XPHB"),("items","items-base.json","baseitem","Longsword","XPHB"),("items","items.json","item","Axe of the Dwarvish Lords","XDMG")]
  from urllib.parse import quote
  for page,file,kind,name,source in cases:
   r=rec(file,kind,name,source); zh=r["nameZh"]; key=page+":"+name; h=quote(name.lower(),safe="!'()*~-._")+"_"+source.lower()
   nav(page+".html#"+h)
   # Wait for page initialization before clearing any prior list query saved by the same page.
   wait("document.readyState==='complete' && !!document.querySelector('#lst__search') && document.querySelectorAll('a.ve-lst__row-inner').length>0",15)
   input_text("#lst__search","")
   expr="Array.from(document.querySelectorAll('a.ve-lst__row-inner')).some(a=>a.getAttribute('href')?.toLowerCase()==="+json.dumps("#"+h)+" && a.innerText.includes("+json.dumps(zh)+"))"
   checks[key+":label"]=wait(expr,15)
   if not checks[key+":label"]:
    detail[key]=ev("Array.from(document.querySelectorAll('a.ve-lst__row-inner')).filter(a=>a.innerText.includes("+json.dumps(name)+")).slice(0,4).map(a=>({t:a.innerText,h:a.getAttribute('href')}))")
   checks[key+":detail"]=wait("document.querySelector('#pagecontent, .ve-cls-tbl__disp-name')?.innerText.includes("+json.dumps(zh)+")")
   input_text("#lst__search",zh)
   checks[key+":search"]=wait("("+expr+") && Array.from(document.querySelectorAll('a.ve-lst__row-inner')).filter(a=>a.getClientRects().length).length<30")
   if not checks[key+":search"]:detail[key+":search"]=ev("({value:document.querySelector('#lst__search')?.value,rows:document.querySelectorAll('a.ve-lst__row-inner').length})")
   if page=="classes":
    checks["subclass:champion"]=wait("Array.from(document.querySelectorAll('button')).some(b=>b.innerText.includes('Champion') && /[\\u3400-\\u9fff]/.test(b.innerText))")
  nav("spells.html#fire%20bolt_xphb")
  checks["spellRegression"]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes('火焰箭')",15)
  nav("index.html")
  checks["globalInput"]=wait("!!document.querySelector('input.omni__input')",5)
  if not checks["globalInput"]:
   detail["inputs"]=ev("Array.from(document.querySelectorAll('input')).map(x=>({id:x.id,cls:x.className,placeholder:x.placeholder}))")
  else:
   input_text("input.omni__input",rec("backgrounds.json","background","Acolyte")["nameZh"])
   checks["globalSearch"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('backgrounds.html#acolyte_xphb') && /[\\u3400-\\u9fff]/.test(a.innerText))",15)
  ws.close()
 finally:
  p.terminate()
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
result={"checks":checks,"errors":errors,"bad":bad,"detail":detail,"pass":all(checks.values()) and not errors and not bad}
(P/"qa-shared-glossary.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf8")
print(json.dumps(result,ensure_ascii=True),flush=True)
raise SystemExit(0 if result["pass"] else 1)
