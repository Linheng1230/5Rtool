"""Real Chrome file-directory selection and native page navigation, no private network upload."""
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
import json,threading,tempfile,subprocess,time,urllib.request,hashlib,websocket
from build_browser_native import ROOT,OUT,build
from native_preview_server import PORTS,images,C
import sys
raw_source="--original" in sys.argv
archive=json.loads((ROOT/"private-data/native-archive-inventory.json").read_text(encoding="utf8"))
source_roots={x["edition"]:Path(x["extracted"]) for x in archive if not x["withImages"]} if raw_source else {e:C/e for e in PORTS}
from qa_native_visible import CHROME
from urllib.parse import quote
P=ROOT/"private-data"
checks={};detail={};servers=[]
def check(name,value):
 checks[name]=bool(value)
 if not value:print("FAIL",name,flush=True)
static_requests=[]
class Static(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  static_requests.append((self.command,self.path));super().do_GET()
 def do_POST(self):
  static_requests.append((self.command,self.path));self.send_error(405)
 def handle(self):
  try:super().handle()
  except (ConnectionResetError,ConnectionAbortedError,BrokenPipeError):pass
class Tab:
 def __init__(self,wsurl):
  self.ws=websocket.create_connection(wsurl,timeout=30,suppress_origin=True);self.seq=0;self.errors=[];self.bad=[];self.remote=[]
  for m in ("Page.enable","DOM.enable","Runtime.enable","Network.enable"):self.call(m)
 def call(self,method,params=None):
  self.seq+=1;n=self.seq;self.ws.send(json.dumps({"id":n,"method":method,"params":params or {}}))
  while True:
   m=json.loads(self.ws.recv());p=m.get("params",{})
   if m.get("method")=="Runtime.exceptionThrown":self.errors.append(p["exceptionDetails"].get("exception",{}).get("description",p["exceptionDetails"].get("text",""))[:200])
   if m.get("method")=="Network.responseReceived" and p["response"]["status"]>=400:self.bad.append([p["response"]["status"],p["response"]["url"]])
   if m.get("method")=="Network.requestWillBeSent" and not p["request"]["url"].startswith(("http://127.0.0.1:","data:","blob:","about:")):self.remote.append(p["request"]["url"])
   if m.get("id")==n:
    if m.get("error"):raise RuntimeError(m["error"])
    return m.get("result",{})
 def ev(self,expr):return self.call("Runtime.evaluate",{"expression":expr,"awaitPromise":True,"returnByValue":True}).get("result",{}).get("value")
 def wait(self,expr,sec=20):
  end=time.monotonic()+sec
  while time.monotonic()<end:
   if self.ev(expr):return True
   time.sleep(.15)
  return False
 def nav(self,url):self.call("Page.navigate",{"url":url});return self.wait("document.readyState==='complete'&&location.href.startsWith("+json.dumps(url.split("#")[0])+")")
 def select(self,selector,directory):
  root=self.call("DOM.getDocument")["root"]["nodeId"]
  node=self.call("DOM.querySelector",{"nodeId":root,"selector":selector})["nodeId"]
  self.call("DOM.setFileInputFiles",{"files":[str(directory)],"nodeId":node})
  return self.wait("document.querySelector("+json.dumps(selector)+").files.length>0",60)
 def close(self):self.ws.close()
try:
 for ed,port in PORTS.items():
  out=build(ed,f"http://127.0.0.1:{port}")
  srv=ThreadingHTTPServer(("127.0.0.1",port),lambda *a,d=out,**kw:Static(*a,directory=str(d),**kw));servers.append(srv);threading.Thread(target=srv.serve_forever,daemon=True).start()
 # Serving an identical candidate on a different origin must fail closed.
 bad_server=ThreadingHTTPServer(("127.0.0.1",0),lambda *a,**kw:Static(*a,directory=str(OUT/"5R_2024"),**kw));servers.append(bad_server);threading.Thread(target=bad_server.serve_forever,daemon=True).start()
 with tempfile.TemporaryDirectory(prefix="5r-browser-native-") as prof:
  proc=subprocess.Popen([CHROME,"--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={prof}","--window-size=1440,950","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  tabs=[]
  try:
   pf=Path(prof)/"DevToolsActivePort"
   for _ in range(100):
    if pf.exists():break
    time.sleep(.1)
   debug=int(pf.read_text().splitlines()[0])
   def new_tab():
    data=json.load(urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{debug}/json/new?about:blank",method="PUT")))
    tab=Tab(data["webSocketDebuggerUrl"]);tabs.append(tab);return tab
   t=new_tab();t.nav(f"http://127.0.0.1:{bad_server.server_port}/mount.html")
   check("wrong-origin-disabled",t.wait("document.querySelector('#fields').disabled && document.querySelector('#status').textContent.includes('獨立來源檢查')"))
   check("wrong-origin-no-worker",t.ev("navigator.serviceWorker.getRegistrations().then(a=>a.length===0)") is True)
   for ed,port in PORTS.items():
    prefix=f"http://127.0.0.1:{port}/";tag=ed+":"
    launch=new_tab();check(tag+"launcher",launch.nav(prefix+"mount.html"))
    check(tag+"ready",launch.wait("!document.querySelector('#fields').disabled && !!navigator.serviceWorker.controller"))
    src=source_roots[ed]
    other=next(x for x in PORTS if x!=ed)
    # Wrong-version test is a separate launcher tab: Chrome directory picker
    # state must not contaminate the positive selection in the real source tab.
    wrong=new_tab();wrong.nav(prefix+"mount.html")
    wrong.wait("!document.querySelector('#fields').disabled && !!navigator.serviceWorker.controller")
    check(tag+"wrongEditionSelected",wrong.select("#source",source_roots[other]))
    wrong.ev("document.querySelector('#mount').click()")
    check(tag+"wrongEditionRejected",wrong.wait("!document.querySelector('#mount').disabled && document.querySelector('#open').hidden && document.querySelector('#status').textContent.includes('資料版本不符')",30))
    wrong.nav("about:blank")
    launch.call("Page.bringToFront")
    check(tag+"selected",launch.select("#source",src))
    # Actual user-selected image library and shared licensed icons, not fake network files.
    check(tag+"imagesSelected",launch.select("#images",images[ed]/"img"))
    if ed=="5E_2014" or raw_source:check(tag+"iconsSelected",launch.select("#icons",C/"5R_2024/card-icons"))
    detail[tag+"selectedCounts"]=launch.ev("[...document.querySelectorAll('input[type=file]')].map(x=>x.files.length)")
    print(tag,"selected",detail[tag+"selectedCounts"],flush=True)
    launch.ev("document.querySelector('#mount').click()")
    if not launch.wait("!document.querySelector('#open').hidden",90):
     detail[tag+"mountStatus"]=launch.ev("document.querySelector('#status').textContent");check(tag+"mount",False);continue
    check(tag+"mount",True)
    print(tag,"mounted",launch.ev("document.querySelector('#status').textContent.length"),flush=True)
    xy=launch.ev("(()=>{const e=document.querySelector('#open');e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
    for typ in ("mousePressed","mouseReleased"):launch.call("Input.dispatchMouseEvent",{"type":typ,"button":"left","clickCount":1,"x":xy[0],"y":xy[1]})
    tab=None
    for _ in range(80):
     tt=json.load(urllib.request.urlopen(f"http://127.0.0.1:{debug}/json/list"))
     tab=next((v for v in tt if v["type"]=="page" and v["url"]==prefix+"index.html"),None)
     if tab:break
     time.sleep(.2)
    check(tag+"actualOpenClick",bool(tab))
    if not tab:continue
    t=Tab(tab["webSocketDebuggerUrl"]);tabs.append(t)
    check(tag+"home",t.wait("!!document.querySelector('#five-r-edition-bar') && window.opener===null"))
    s="xphb" if ed=="5R_2024" else "phb";n=391 if ed=="5R_2024" else 361
    for rel in ["data/books.json","search/index.json","data/spells/spells-"+s+".json"]:
     got=t.ev("fetch("+json.dumps(rel)+").then(r=>r.arrayBuffer()).then(b=>crypto.subtle.digest('SHA-256',b)).then(b=>Array.from(new Uint8Array(b)).map(x=>x.toString(16).padStart(2,'0')).join(''))")
     check(tag+"sourceHash:"+rel,got==hashlib.sha256((src/rel).read_bytes()).hexdigest())
    check(tag+"cover",t.ev("new Promise(ok=>{const i=new Image;i.onload=()=>ok(i.naturalWidth>0);i.onerror=()=>ok(false);i.src='img/covers/"+s.upper()+".webp'})") is True)
    check(tag+"bookList",t.nav(prefix+"books.html") and t.wait("Array.from(document.querySelectorAll('a')).some(a=>a.getAttribute('href')?.toLowerCase()==='book.html#"+s+"')"))
    check(tag+"bookReader",t.nav(prefix+"book.html#"+s+",0") and t.wait("document.querySelector('#pagecontent')?.innerText.length>100"))
    first=t.ev("document.querySelector('#pagecontent').innerText")
    t.ev("location.hash="+json.dumps(s+",1"))
    check(tag+"chapterSwitch",t.wait("document.querySelector('#pagecontent')?.innerText.length>100&&document.querySelector('#pagecontent').innerText!=="+json.dumps(first)))
    check(tag+"spell",t.nav(prefix+"spells.html#fire%20bolt_"+s) and t.wait("document.querySelector('#pagecontent')?.innerText.includes('1d10')"))
    check(tag+"spellCount",t.wait("Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_"+s+"')).length==="+str(n)))
    if ed=="5R_2024" and not raw_source:check(tag+"translation",t.ev("document.querySelector('#pagecontent')?.innerText.includes('火焰箭') && document.querySelector('#pagecontent')?.innerText.includes('繁體中文規則')") is True)
    for page in ["classes","backgrounds","races","feats","items","bestiary","adventures","tables"]:
     cond="document.body.innerText.includes('Fighter')&&document.body.innerText.includes('Wizard')" if page=="classes" else "document.querySelectorAll('a[href^=\"adventure.html#\"]').length>10" if page=="adventures" else "document.querySelectorAll('#listcontainer a,.ve-lst__row,.lst__row').length>5"
     check(tag+page,t.nav(prefix+page+".html") and t.wait(cond))
    for page,expr in [("encountergen","!!document.querySelector('.ve-lst__row-inner')"),("lootgen","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='Roll Loot')"),("statgen","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='Point Buy')"),("dmscreen","!!document.querySelector('button[title=\"New Save Slot\"]')"),("makecards","document.querySelectorAll('#wrp_config .cards__btn-choose-icon').length===7")]:
     check(tag+page,t.nav(prefix+page+".html") and t.wait(expr))
    # Terminate the actual worker and require recovery from the still-open source tab.
    launch.call("ServiceWorker.enable")
    launch.call("ServiceWorker.stopAllWorkers")
    recovered=t.ev("fetch('data/books.json').then(async r=>({status:r.status,hash:Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',await r.arrayBuffer()))).map(x=>x.toString(16).padStart(2,'0')).join('')}))")
    check(tag+"workerRestartRecovery",recovered=={"status":200,"hash":hashlib.sha256((src/"data/books.json").read_bytes()).hexdigest()})
    check(tag+"deniedPackage",t.ev("fetch('package.json').then(r=>r.status)") ==404)
    check(tag+"deniedOutside",t.ev("fetch('private-data/secret.json').then(r=>r.status)") ==404)
    check(tag+"deniedPost",t.ev("fetch('mount.html',{method:'POST',body:'synthetic-test'}).then(r=>r.status)") ==405)
    check(tag+"deniedQuery",t.ev("fetch('mount.js?synthetic-test').then(r=>r.status)") ==400)
    check(tag+"noExternal",not t.remote)
    detail[tag+"browserErrors"]=t.errors;detail[tag+"badResponses"]=t.bad
    check(tag+"noExceptions",not t.errors)
    unexpected=[x for x in t.bad if not (x[0]==404 and any(x[1].endswith(y) for y in ("/package.json","/private-data/secret.json"))) and not (x[0]==405 and x[1].endswith("/mount.html")) and not (x[0]==400 and x[1].endswith("/mount.js?synthetic-test"))]
    check(tag+"noUnexpectedHTTP",not unexpected)
    launch.ev("document.querySelector('#clear').click()")
    check(tag+"unload",launch.wait("document.querySelector('#status').textContent.includes('已卸載')"))
    check(tag+"unloadedData",t.ev("fetch('data/books.json').then(r=>r.status)") ==503)
    print(tag,"completed",sum(v for k,v in checks.items() if k.startswith(tag)),flush=True)
  finally:
   for t in tabs:t.close()
   proc.terminate()
   try:proc.wait(timeout=5)
   except subprocess.TimeoutExpired:proc.kill();proc.wait()
finally:
 for srv in servers:srv.shutdown();srv.server_close()
 # The network server must have served only authored bootstrap files, never private payloads.
 from urllib.parse import urlsplit
 allowed_static={"/mount.html","/mount.js","/mount-config.js","/native-mount-sw.js","/ui-labels.js","/favicon.ico"}
 detail["staticNetworkPaths"]=sorted({path for method,path in static_requests})
 check("networkNoPrivatePayload",all(method=="GET" and urlsplit(path).path in allowed_static for method,path in static_requests))
 report={"checks":checks,"detail":detail,"pass":bool(checks) and all(checks.values())}
 (P/("qa-browser-native-original.json" if raw_source else "qa-browser-native.json")).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
 print("BROWSER_NATIVE",sum(checks.values()),len(checks),report["pass"],flush=True)
assert report["pass"],[k for k,v in checks.items() if not v]
