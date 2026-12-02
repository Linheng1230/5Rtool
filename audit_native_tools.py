"""Smoke original local-only native UI routes; no execution of imported macros."""
from pathlib import Path
import json,subprocess,tempfile,time,urllib.request,websocket,os
ROOT=Path(__file__).resolve().parent
P=ROOT/"private-data"
BASE=os.environ.get("FIVER_QA_BASE","http://127.0.0.1:17824/")
pages=["tables","encountergen","lootgen","dmscreen","crcalculator","statgen","quickreference","maps","names","decks","actions","conditionsdiseases","variantrules","bastions","vehicles","objects","languages","deities","rewards","recipes","trapshazards","cultsboons","optionalfeatures","charcreationoptions","search","blocklist","makecards","converter","managebrew","makebrew"]
with tempfile.TemporaryDirectory(prefix="5r-native-tools-") as prof:
 p=subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={prof}","--window-size=1440,950","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 report={}
 try:
  pf=Path(prof)/"DevToolsActivePort"
  for _ in range(100):
   if pf.exists():break
   time.sleep(.1)
  port=int(pf.read_text().splitlines()[0]);tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
  ws=websocket.create_connection(next(x["webSocketDebuggerUrl"] for x in tabs if x["type"]=="page"),timeout=15,suppress_origin=True)
  seq=0;errors=[];bad=[];blocked=[]
  def call(method,params=None):
   global seq
   seq+=1;n=seq;ws.send(json.dumps({"id":n,"method":method,"params":params or {}}))
   while True:
    m=json.loads(ws.recv());q=m.get("params",{})
    if m.get("method")=="Runtime.exceptionThrown":errors.append(q["exceptionDetails"].get("exception",{}).get("description",q["exceptionDetails"].get("text",""))[:300])
    if m.get("method")=="Network.responseReceived" and q["response"]["status"]>=400:bad.append(q["response"]["url"])
    if m.get("method")=="Network.loadingFailed" and q.get("blockedReason"):blocked.append(q["blockedReason"])
    if m.get("id")==n:return m
  def ev(js):return call("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True}).get("result",{}).get("result",{}).get("value")
  def wait(js,secs=8):
   t=time.monotonic()+secs
   while time.monotonic()<t:
    if ev(js):return True
    time.sleep(.15)
   return False
  for x in ("Page.enable","Runtime.enable","Network.enable"):call(x)
  for page in pages:
   errors.clear();bad.clear();blocked.clear()
   call("Page.navigate",{"url":BASE+page+".html"})
   ready=wait("document.readyState==='complete' && location.pathname==='/"+page+".html'")
   time.sleep(.7)
   state=ev("""(()=>({title:document.querySelector('#page__title')?.innerText||document.title,rows:document.querySelectorAll('.ve-lst__row,.lst__row').length,bodyLength:document.body?.innerText.length,loading:!!Array.from(document.querySelectorAll('#wrp-loading,.initial-message')).find(x=>x.getClientRects().length&&/Loading/i.test(x.innerText)),buttons:Array.from(document.querySelectorAll('button')).filter(x=>x.getClientRects().length).map(x=>({t:x.innerText.trim(),title:x.title,id:x.id})).filter(x=>x.t||x.title||x.id).slice(0,30)}))()""")
   report[page]={"ready":ready,"state":state,"errors":list(errors),"bad":list(dict.fromkeys(bad)),"blocked":list(blocked)}
   print(page,ready,"rows",state.get("rows") if state else None,"errors",len(errors),"bad",len(bad),"blocked",len(blocked),flush=True)
  ws.close()
 finally:
  p.terminate()
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
(P/"qa-native-tool-audit.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf8")
