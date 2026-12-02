"""Actual public landing page -> native edition navigation; no cross-origin data bridge."""
from pathlib import Path
from native_preview_server import handler,ThreadingHTTPServer,PORTS,build_programs
import threading
R=Path(__file__).resolve().parent
s=(R/"qa_release.py").read_text(encoding="utf8")
a=s.index('   call("Page.navigate",{"url":base})')
b=s.index('   result["errors"]=errors',a)
new=r'''
   call("Page.navigate",{"url":base})
   checks["landing"]=wait("!!document.querySelector('#native-installation')")
   checks["exactLinks"]=ev("Array.from(document.querySelectorAll('#native-installation a[href^=http]')).filter(a=>a.hostname==='127.0.0.1').map(a=>a.href).join(',')==='http://127.0.0.1:17824/,http://127.0.0.1:17214/'") is True
   checks["safeLinks"]=ev("Array.from(document.querySelectorAll('#native-installation a[href^=http]')).every(a=>a.target==='_blank'&&a.rel.includes('noopener')&&a.rel.includes('noreferrer'))") is True
   checks["noBridge"]=ev("!document.querySelector('#native-installation iframe,#native-installation script') && !performance.getEntriesByType('resource').some(x=>x.name.includes('127.0.0.1:17824')||x.name.includes('127.0.0.1:17214'))") is True
   for ed,pnum,count,src in [("2024",17824,391,"xphb"),("2014",17214,361,"phb")]:
    target=f"http://127.0.0.1:{pnum}/"
    selector='#native-installation a[href="'+target+'"]'
    coords=ev("(()=>{const a=document.querySelector("+json.dumps(selector)+");a.scrollIntoView({block:'center'});const r=a.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
    for typ in ("mousePressed","mouseReleased"):call("Input.dispatchMouseEvent",{"type":typ,"button":"left","clickCount":1,"x":coords[0],"y":coords[1]})
    newtab=None
    for _ in range(60):
     ts=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list",timeout=3))
     newtab=next((x for x in ts if x["type"]=="page" and x["url"].startswith(target)),None)
     if newtab:break
     time.sleep(.2)
    checks[ed+":newTab"]=bool(newtab)
    if not newtab:continue
    nw=websocket.create_connection(newtab["webSocketDebuggerUrl"],timeout=10,suppress_origin=True)
    ident2=0
    def call2(method,params=None):
     global ident2
     ident2+=1;n=ident2;nw.send(json.dumps({"id":n,"method":method,"params":params or {}}))
     while True:
      m=json.loads(nw.recv())
      if m.get("method")=="Runtime.exceptionThrown":errors.append("native:"+str(m["params"]["exceptionDetails"].get("text","")))
      if m.get("method")=="Network.responseReceived" and m["params"]["response"]["status"]>=400:bad.append([m["params"]["response"]["status"],m["params"]["response"]["url"]])
      if m.get("id")==n:return m
    def ev2(js):return call2("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True}).get("result",{}).get("result",{}).get("value")
    def wait2(js,t=20):
     end=time.monotonic()+t
     while time.monotonic()<end:
      if ev2(js):return True
      time.sleep(.2)
     return False
    for method in ("Page.enable","Runtime.enable","Network.enable"):call2(method)
    checks[ed+":nativeHome"]=wait2("!!document.querySelector('#five-r-edition-bar') && window.opener===null")
    ev2("document.querySelector('#five-r-edition-bar a[href=\"spells.html\"]')?.click()")
    checks[ed+":nativeSpells"]=wait2("location.pathname.endsWith('/spells.html') && Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_"+src+"')).length==="+str(count))
    nw.close()
   checks["publicUnchanged"]=ev("!!document.querySelector('a[href=\"spells.html\"]') && location.pathname.includes('/5Rtool')") is True
'''
s=s[:a]+new+s[b:]
s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"private-data/qa-public-native-entry-live.json" if len(sys.argv)>1 else "private-data/qa-public-native-entry-local.json"')
servers=[]
try:
 build_programs()
 for ed,num in PORTS.items():
  server=ThreadingHTTPServer(("127.0.0.1",num),handler(ed));servers.append(server)
  threading.Thread(target=server.serve_forever,daemon=True).start()
 exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
finally:
 for server in servers:server.shutdown();server.server_close()
