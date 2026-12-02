from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading, subprocess, tempfile, json, time, urllib.request, websocket
root=Path(__file__).resolve().parent/"upstream-local"
requests=[]
class H(SimpleHTTPRequestHandler):
 def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(root),**kwargs)
 def translate_path(self,path):return super().translate_path(path[len("/5Rtool"):] if path.startswith("/5Rtool/") else "/__wrong_base_path__")
 def log_message(self,fmt,*args):requests.append(fmt%args)
server=ThreadingHTTPServer(("127.0.0.1",0),H)
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/5Rtool/spells.html"
result={"url":url}
try:
 with tempfile.TemporaryDirectory(prefix="5rtool-cdp-") as profile:
  chrome=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
  p=subprocess.Popen([chrome,"--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile}","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
   portfile=Path(profile)/"DevToolsActivePort"
   for i in range(80):
    if portfile.exists():break
    time.sleep(.1)
   port=int(portfile.read_text().splitlines()[0])
   tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list",timeout=3))
   ws=websocket.create_connection(next(t["webSocketDebuggerUrl"] for t in tabs if t["type"]=="page"),timeout=4,suppress_origin=True)
   seq=0; errors=[]
   def call(method,params=None):
    global seq
    seq+=1; ident=seq
    ws.send(json.dumps({"id":ident,"method":method,"params":params or {}}))
    while True:
     msg=json.loads(ws.recv())
     if msg.get("method")=="Runtime.exceptionThrown":errors.append(str(msg["params"]["exceptionDetails"].get("exception",{}).get("description",""))[:500])
     if msg.get("id")==ident:return msg
   call("Runtime.enable");call("Page.enable");call("Page.navigate",{"url":url})
   for i in range(18):
    time.sleep(.6)
    reply=call("Runtime.evaluate",{"expression":"JSON.stringify({title:document.title,ready:document.readyState,noindex:document.querySelector('meta[name=robots]')?.content,body:document.body?.innerText||'',rows:document.querySelectorAll('.ve-lst__row').length})","returnByValue":True})
    try:dom=json.loads(reply["result"]["result"]["value"])
    except (KeyError,ValueError):continue
    if all(x in dom["body"] for x in ["療傷術","火焰箭","護盾術"]):break
   result.update({k:v for k,v in dom.items() if k!="body"})
   result["samples"]={x:x in dom["body"] for x in ["療傷術","火焰箭","護盾術"]}
   result["bodyStart"]=dom["body"][:1200];result["exceptions"]=errors[-10:]
   ws.close()
  finally:
   p.terminate()
   try:p.wait(timeout=5)
   except subprocess.TimeoutExpired:p.kill();p.wait()
except Exception as e:result["error"]=str(e)
finally:
 server.shutdown();server.server_close()
 result["missingPaths"]=[s for s in requests if " 404 " in s][-35:]
 (root.parent/"qa-local-result.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps(result,ensure_ascii=True))
