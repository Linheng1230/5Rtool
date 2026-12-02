from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading,subprocess,tempfile,json,time,urllib.request,websocket,sys
ROOT=Path(__file__).resolve().parent
OUT=ROOT/"release"
requests=[]
class H(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=str(OUT),**kw)
 def translate_path(self,path):
  return super().translate_path(path[len("/5Rtool"):] if path.startswith("/5Rtool/") else "/__wrong_base_path__")
 def log_message(self,fmt,*args):requests.append(fmt%args)
server=None
base=sys.argv[1].rstrip("/")+"/" if len(sys.argv)>1 else None
if not base:
 server=ThreadingHTTPServer(("127.0.0.1",0),H)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 base=f"http://127.0.0.1:{server.server_port}/5Rtool/"
result={"base":base,"checks":{}}
checks=result["checks"]
try:
 with tempfile.TemporaryDirectory(prefix="5rtool-release-") as profile:
  chrome=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
  p=subprocess.Popen([chrome,"--headless=new","--no-first-run","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile}","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  try:
   portfile=Path(profile)/"DevToolsActivePort"
   for i in range(100):
    if portfile.exists():break
    time.sleep(.1)
   port=int(portfile.read_text().splitlines()[0])
   tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list",timeout=3))
   ws=websocket.create_connection(next(t["webSocketDebuggerUrl"] for t in tabs if t["type"]=="page"),timeout=5,suppress_origin=True)
   seq=0;errors=[];bad=[]
   def call(method,params=None):
    global seq
    seq+=1;ident=seq
    ws.send(json.dumps({"id":ident,"method":method,"params":params or {}}))
    while True:
     m=json.loads(ws.recv());event=m.get("method")
     if event=="Runtime.exceptionThrown":errors.append(str(m["params"]["exceptionDetails"].get("exception",{}).get("description",""))[:450])
     if event=="Network.responseReceived" and m["params"]["response"]["status"]>=400:bad.append([m["params"]["response"]["status"],m["params"]["response"]["url"]])
     if m.get("id")==ident:return m
   def ev(js):
    r=call("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True})
    return r.get("result",{}).get("result",{}).get("value")
   def wait(js,t=12):
    end=time.monotonic()+t
    while time.monotonic()<end:
     if ev(js):return True
     time.sleep(.3)
    return False
   call("Runtime.enable");call("Network.enable");call("Page.enable")
   call("Emulation.setDeviceMetricsOverride",{"width":1440,"height":900,"deviceScaleFactor":1,"mobile":False})
   call("Page.navigate",{"url":base})
   checks["home"]=wait("document.title.includes('5Rtool') && !!document.querySelector('a[href=\"spells.html\"]')")
   checks["homeNoindex"]=ev("document.querySelector('meta[name=robots]')?.content?.includes('noindex')") is True
   ev("document.querySelector('a[href=\"spells.html\"]').click()")
   checks["list339"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===339")
   checks["spellNoindex"]=ev("document.querySelector('meta[name=robots]')?.content?.includes('noindex')") is True
   checks["brand"]=ev("document.title.endsWith('5Rtool')") is True
   result["initialRows"]=ev("document.querySelectorAll('#listcontainer .ve-lst__row').length")
   result["initialBody"]=str(ev("document.body.innerText.slice(0,700)"))
   for zh,en in [("火焰箭","Fire Bolt"),("療傷術","Cure Wounds"),("護盾術","Shield"),("奧術之手","Arcane Hand")]:
    ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));x.focus();})()")
    call("Input.insertText",{"text":zh})
    ok=wait("Array.from(document.querySelectorAll('#listcontainer .ve-lst__row a')).some(x=>x.innerText.includes("+json.dumps(zh)+")&&x.innerText.includes("+json.dumps(en)+"))",6)
    count=ev("document.querySelectorAll('#listcontainer .ve-lst__row').length")
    checks["search:"+en]=ok and count<339
    ev("Array.from(document.querySelectorAll('#listcontainer .ve-lst__row a')).find(x=>x.innerText.includes("+json.dumps(en)+"))?.click()")
    checks["detail:"+en]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+")",6)
    if en=="Fire Bolt":checks["fireDamage"]=ev("document.body.innerText.includes('1d10')&&document.body.innerText.includes('施法時間')") is True
    if en=="Shield":checks["shieldAC"]=ev("document.body.innerText.includes('AC')&&document.body.innerText.includes('+5')") is True
    if en=="Arcane Hand":checks["englishFallbackLabel"]=ev("document.body.innerText.includes('繁中正文校訂中')") is True
   ev("(()=>{let x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));})()")
   checks["reset"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===339",5)
   checks["filterButton"]=ev("Array.from(document.querySelectorAll('button')).some(b=>b.innerText.trim()==='篩選')") is True
   checks["globalSearchPresent"]=ev("!!document.querySelector('input[placeholder=\"搜尋所有資料…\"]')") is True
   if checks["globalSearchPresent"]:
    ev("document.querySelector('input[placeholder=\"搜尋所有資料…\"]').focus()")
    call("Input.insertText",{"text":"火焰箭"})
    checks["globalSearchZh"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('spells.html#fire%20bolt_xphb')&&a.innerText.includes('火焰箭'))",6)
   # Version-aware cross-application identity links, including renamed SRD aliases.
   for ident,dest,zh in [("fire-bolt","fire%20bolt_xphb","火焰箭"),("bigbys-hand","arcane%20hand_xphb","奧術之手"),("shield","shield_xphb","護盾術")]:
    call("Page.navigate",{"url":base+"rules-link.html?edition=2024&kind=spell&id="+ident})
    checks["ruleLink:"+ident]=wait("location.pathname.endsWith('/spells.html') && location.hash.toLowerCase()==="+json.dumps("#"+dest)+" && document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+")")
   for key,query,message in [("wrongEdition","edition=2014&kind=spell&id=fire-bolt","不支援"),("unavailable","edition=2024&kind=spell&id=arcane-vigor","沒有這筆"),("duplicate","edition=2024&kind=spell&id=shield&id=fire-bolt","格式錯誤"),("unsafe","edition=2024&kind=spell&id=%3Cscript%3E","格式錯誤")]:
    call("Page.navigate",{"url":base+"rules-link.html?"+query})
    checks["ruleLink:"+key]=wait("location.pathname.endsWith('/rules-link.html') && document.querySelector('#rule-link-status')?.textContent.includes("+json.dumps(message)+") && document.querySelector('#rule-link-target')?.hidden===true")
   # Licensed background expansion: real native UI and global search.
   call("Page.navigate",{"url":base})
   checks["backgroundHomeLink"]=wait("!!document.querySelector('a[href=\"backgrounds.html\"]')")
   ev("document.querySelector('a[href=\"backgrounds.html\"]').click()")
   checks["backgroundList4"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===4")
   checks["backgroundNoindex"]=ev("document.querySelector('meta[name=robots]')?.content?.includes('noindex')") is True
   for zh,en,skill in [("侍僧","Acolyte","洞悉"),("罪犯","Criminal","隱匿"),("智者","Sage","奧秘"),("士兵","Soldier","運動")]:
    ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));x.focus();})()")
    call("Input.insertText",{"text":zh})
    checks["backgroundSearch:"+en]=wait("Array.from(document.querySelectorAll('#listcontainer .ve-lst__row a')).some(a=>a.innerText.includes("+json.dumps(zh)+")&&a.innerText.includes("+json.dumps(en)+")&&a.innerText.includes("+json.dumps(skill)+")) && document.querySelectorAll('#listcontainer .ve-lst__row').length===1")
    ev("document.querySelector('#listcontainer .ve-lst__row a')?.click()")
    checks["backgroundDetail:"+en]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+") && document.querySelector('#pagecontent')?.innerText.includes('50 GP')")
   ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));})()")
   checks["backgroundReset"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===4")
   ev("document.querySelector('input[placeholder=\"搜尋所有資料…\"]').focus()")
   call("Input.insertText",{"text":"侍僧"})
   checks["backgroundGlobalSearch"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('backgrounds.html#acolyte_xphb')&&a.innerText.includes('侍僧'))")
   # Test every newly published species and feat via the actual native lists.
   from urllib.parse import quote
   for page,filename,kind,expected in [("races","races.json","race",9),("feats","feats.json","feat",17)]:
    records=json.loads((ROOT/"release/data"/filename).read_text(encoding="utf8"))[kind]
    call("Page.navigate",{"url":base})
    checks[page+":homeLink"]=wait("!!document.querySelector('a[href="+json.dumps(page+".html")+"]')")
    ev("document.querySelector('a[href="+json.dumps(page+".html")+"]').click()")
    checks[page+":listCount"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length==="+str(expected))
    checks[page+":noindex"]=ev("document.querySelector('meta[name=robots]')?.content?.includes('noindex')") is True
    for record in records:
     name,zh=record["name"],record["nameZh"]
     h=quote(name.lower(),safe="!'()*~-._")+"_xphb"
     ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));x.focus();})()")
     call("Input.insertText",{"text":zh})
     selector="Array.from(document.querySelectorAll('#listcontainer .ve-lst__row a')).find(a=>a.getAttribute('href')?.toLowerCase()==="+json.dumps("#"+h)+" && a.innerText.includes("+json.dumps(zh)+"))"
     checks[page+":search:"+name]=wait("!!("+selector+")")
     ev("("+selector+")?.click()")
     first=next(x for x in record["entries"] if isinstance(x,str))
     # Select a plain-text prefix of the first rule paragraph.
     import re
     first=re.sub(r"\{@[ib] ([^}]+)\}",r"\1",first)
     checks[page+":detail:"+name]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+") && document.querySelector('#pagecontent')?.innerText.includes("+json.dumps(first[:45])+")")
     if kind=="race" and any(isinstance(x,dict) and x.get("type")=="table" for x in record["entries"]):
      checks[page+":table:"+name]=wait("!!document.querySelector('#pagecontent table')")
    ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));})()")
    checks[page+":reset"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length==="+str(expected))
    ev("document.querySelector('input[placeholder=\"搜尋所有資料…\"]').focus()")
    call("Input.insertText",{"text":records[0]["nameZh"]})
    checks[page+":globalSearch"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes("+json.dumps(page+".html#"+quote(records[0]["name"].lower(),safe="!'()*~-._")+"_xphb")+") && a.innerText.includes("+json.dumps(records[0]["nameZh"])+"))")
   # Native item lists and source-correct details.
   call("Page.navigate",{"url":base})
   checks["items:homeLink"]=wait("!!document.querySelector('a[href=\"items.html\"]')")
   ev("document.querySelector('a[href=\"items.html\"]').click()")
   checks["items:count"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===57")
   checks["items:noindex"]=ev("document.querySelector('meta[name=robots]')?.content?.includes('noindex')") is True
   records=json.loads((ROOT/"release/data/items-base.json").read_text(encoding="utf8"))["baseitem"]+json.loads((ROOT/"release/data/items.json").read_text(encoding="utf8"))["item"]
   for record in records:
    name,zh=record["name"],record["nameZh"]
    h=quote(name.lower(),safe="!'()*~-._")+"_"+record["source"].lower()
    ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));x.focus();})()")
    call("Input.insertText",{"text":zh})
    selector="Array.from(document.querySelectorAll('#listcontainer .ve-lst__row a')).find(a=>a.getAttribute('href')?.toLowerCase()==="+json.dumps("#"+h)+" && a.innerText.includes("+json.dumps(zh)+"))"
    checks["items:search:"+name]=wait("!!("+selector+")",5)
    ev("("+selector+")?.click()")
    checks["items:detail:"+name]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(zh)+")",5)
   for name,src,terms in [("Longsword","xphb",["1d8","Sap"]),("Chain Mail","xphb",["16","75"]),("Lance","xphb",["unless mounted","Topple"]),("Cloak of Protection","xdmg",["+1","saving throws","attunement"]),("Wand of Magic Missiles","xdmg",["7 charges"])]:
    call("Page.navigate",{"url":base+"items.html#"+quote(name.lower())+"_"+src})
    checks["items:rules:"+name]=wait("document.querySelector('.ve-stats__h-name')?.innerText.includes("+json.dumps(name)+") && "+json.dumps(terms)+".every(t=>document.querySelector('#pagecontent')?.innerText.toLowerCase().includes(t.toLowerCase()))",8)
   ev("(()=>{const x=document.querySelector('#lst__search');x.value='';x.dispatchEvent(new Event('input',{bubbles:true}));})()")
   checks["items:reset"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===57")
   ev("document.querySelector('input[placeholder=\"搜尋所有資料…\"]').focus()")
   call("Input.insertText",{"text":"防護斗篷"})
   checks["items:globalSearch"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('items.html#cloak%20of%20protection_xdmg')&&a.innerText.includes('防護斗篷'))")
   result["errors"]=errors
   result["badResponses"]=bad
   ws.close()
  finally:
   p.terminate()
   try:p.wait(timeout=5)
   except subprocess.TimeoutExpired:p.kill();p.wait()
except Exception as e:result["error"]=str(e)
finally:
 if server:server.shutdown();server.server_close()
 result["missingPaths"]=[s for s in requests if " 404 " in s][-30:]
 result["pass"]=bool(checks) and all(checks.values()) and not result.get("errors") and not result.get("badResponses") and not result.get("error")
 path=ROOT/("qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json")
 path.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps(result,ensure_ascii=True))
 sys.exit(0 if result["pass"] else 1)
