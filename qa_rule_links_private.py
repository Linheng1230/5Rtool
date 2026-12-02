from pathlib import Path
import json,subprocess,tempfile,time,urllib.request,websocket
ROOT=Path(__file__).resolve().parent
BASE="http://127.0.0.1:17824/"
mapping=json.load(urllib.request.urlopen(BASE+"rule-links.json",timeout=5))
assert len(mapping["entries"])==391
checks={};errors=[];bad=[]
with tempfile.TemporaryDirectory(prefix="5rtool-link-qa-") as profile:
 p=subprocess.Popen([r"C:\Program Files\Google\Chrome\Application\chrome.exe","--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile}","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  pf=Path(profile)/"DevToolsActivePort"
  for _ in range(100):
   if pf.exists():break
   time.sleep(.1)
  port=int(pf.read_text().splitlines()[0])
  tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
  ws=websocket.create_connection(next(x["webSocketDebuggerUrl"] for x in tabs if x["type"]=="page"),timeout=12,suppress_origin=True)
  seq=0
  def call(method,params=None):
   global seq
   seq+=1;ident=seq
   ws.send(json.dumps({"id":ident,"method":method,"params":params or {}}))
   while True:
    m=json.loads(ws.recv())
    if m.get("method")=="Runtime.exceptionThrown":errors.append(m["params"]["exceptionDetails"].get("exception",{}).get("className","exception"))
    if m.get("method")=="Network.responseReceived" and m["params"]["response"]["status"]>=400:bad.append(m["params"]["response"]["url"])
    if m.get("id")==ident:return m
  def ev(js):return call("Runtime.evaluate",{"expression":js,"returnByValue":True}).get("result",{}).get("result",{}).get("value")
  def wait(js):
   end=time.monotonic()+12
   while time.monotonic()<end:
    if ev(js):return True
    time.sleep(.2)
   return False
  for method in ("Runtime.enable","Network.enable","Page.enable"):call(method)
  for ident in ("fire-bolt","bigbys-hand","arcane-vigor"):
   entry=mapping["entries"][ident]
   call("Page.navigate",{"url":BASE+"rules-link.html?edition=2024&kind=spell&id="+ident})
   checks[ident]=wait("location.pathname.endsWith('/spells.html') && decodeURIComponent(location.hash.toLowerCase())===decodeURIComponent("+json.dumps("#"+entry["hash"])+") && document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(entry["name"])+")")
  for ident,q in [("wrongEdition","edition=2014&kind=spell&id=fire-bolt"),("unknown","edition=2024&kind=spell&id=qa-unknown-spell")]:
   call("Page.navigate",{"url":BASE+"rules-link.html?"+q})
   checks[ident]=wait("location.pathname.endsWith('/rules-link.html') && document.querySelector('#rule-link-status')?.innerText.includes("+json.dumps("不支援" if ident=="wrongEdition" else "沒有這筆")+")")
  ws.close()
 finally:
  p.terminate()
  try:p.wait(timeout=5)
  except subprocess.TimeoutExpired:p.kill();p.wait()
result={"checks":checks,"count":len(mapping["entries"]),"errors":errors,"bad":bad,"pass":all(checks.values()) and len(checks)==5 and not errors and not bad}
(ROOT/"private-data/qa-private-rule-links.json").write_text(json.dumps(result,indent=2),encoding="utf8")
print(json.dumps(result,ensure_ascii=True))
raise SystemExit(0 if result["pass"] else 1)
