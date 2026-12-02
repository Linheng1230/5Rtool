from pathlib import Path
import collections,hashlib,json,subprocess,tempfile,time,urllib.request,websocket
ROOT=Path(__file__).resolve().parent
C=ROOT/"private-data/native-candidates"
RUNTIME=Path(r"D:\Tools\zizi-ai-runtime")/"5rtool-native-visible"
CHROME=r"C:\Program Files\Google\Chrome\Application\chrome.exe"
def run(ports,headless,source_roots=None,require_translation=True):
 profile=tempfile.TemporaryDirectory(prefix="native-qa-") if headless else None
 profile_path=Path(profile.name) if profile else RUNTIME/"user-profile"
 profile_path.mkdir(parents=True,exist_ok=True)
 args=[CHROME,"--no-first-run","--no-default-browser-check","--disable-background-networking","--remote-debugging-port=0",f"--user-data-dir={profile_path}","--window-size=1440,950","about:blank"]
 if headless:args.insert(1,"--headless=new")
 p=subprocess.Popen(args,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 report={"checks":{},"counts":{},"missing":[],"exceptions":[]}
 checks=report["checks"]
 try:
  pf=profile_path/"DevToolsActivePort"
  for i in range(100):
   if pf.exists():break
   time.sleep(.1)
  port=int(pf.read_text().splitlines()[0])
  tabs=json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
  ws=websocket.create_connection(next(t["webSocketDebuggerUrl"] for t in tabs if t["type"]=="page"),timeout=15,suppress_origin=True)
  seq=0;errs=[];missing=[]
  def call(method,params=None):
   nonlocal seq
   seq+=1;ident=seq
   ws.send(json.dumps({"id":ident,"method":method,"params":params or {}}))
   while True:
    m=json.loads(ws.recv())
    if m.get("method")=="Runtime.exceptionThrown":errs.append(m["params"]["exceptionDetails"].get("exception",{}).get("description","")[:250])
    if m.get("method")=="Network.responseReceived" and m["params"]["response"]["status"]>=400:missing.append(m["params"]["response"]["url"])
    if m.get("id")==ident:return m
  def ev(js):return call("Runtime.evaluate",{"expression":js,"returnByValue":True,"awaitPromise":True}).get("result",{}).get("result",{}).get("value")
  def wait(js,sec=15):
   until=time.monotonic()+sec
   while time.monotonic()<until:
    if ev(js):return True
    time.sleep(.15)
   return False
  def base(ed):return f"http://127.0.0.1:{ports[ed]}/"
  def nav(ed,path,cond):
   call("Page.navigate",{"url":base(ed)+path})
   return wait("document.readyState==='complete' && ("+cond+")")
  for method in ("Page.enable","Runtime.enable","Network.enable"):call(method)
  if headless:call("Emulation.setDeviceMetricsOverride",{"width":1440,"height":900,"deviceScaleFactor":1,"mobile":False})
  checks["2024:home"]=nav("5R_2024","index.html","!!document.querySelector('#five-r-edition-bar')")
  def click(selector):
   coords=ev("(()=>{let x=document.querySelector("+json.dumps(selector)+");if(!x)return null;x.scrollIntoView({block:'center'});let r=x.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()")
   if not coords:return False
   x,y=coords
   for typ in ("mousePressed","mouseReleased"):call("Input.dispatchMouseEvent",{"type":typ,"button":"left","clickCount":1,"x":x,"y":y})
   return True
  assert click('#five-r-edition-bar a[href^="'+base("5E_2014")+'"]')
  checks["editionSwitch"]=wait("location.port==='"+str(ports["5E_2014"])+"' && !!document.querySelector('#five-r-edition-bar')")
  for ed,src,n in (("5R_2024","xphb",391),("5E_2014","phb",361)):
   checks[ed+":index"]=nav(ed,"books.html","Array.from(document.querySelectorAll('a')).some(a=>a.getAttribute('href')?.toLowerCase()==='book.html#"+src+"')")
   # Native cover loads via the edition-specific image repository.
   cover=src.upper()+".webp"
   checks[ed+":cover"]=ev("new Promise(resolve=>{let img=new Image();img.onload=()=>resolve(img.naturalWidth>0);img.onerror=()=>resolve(false);img.src='img/covers/"+cover+"'})") is True
   b=json.loads(((Path(source_roots[ed]) if source_roots else C/ed)/"data/book"/("book-"+src+".json")).read_text(encoding="utf8"))
   checks[ed+":reader"]=nav(ed,"book.html#"+src+",0","document.querySelector('#pagecontent')?.innerText.length>100")
   fingerprints=[]
   for i,ch in enumerate(b["data"]):
    if i:ev("location.hash="+json.dumps(src+","+str(i)))
    # The actual rendered content must change, not just the route.
    expr="(()=>{const t=document.querySelector('#pagecontent')?.innerText||'';if(t.length<100)return '';let h=0;for(let c of t)h=(Math.imul(31,h)+c.charCodeAt(0))|0;return t.length+':'+h})()"
    prev=fingerprints[-1] if fingerprints else ""
    if wait("("+expr+")!==''&&("+expr+")!=="+json.dumps(prev),8):fingerprints.append(ev(expr))
   report["counts"][ed+":chapterDistinct"]=len(set(fingerprints))
   checks[ed+":allChaptersDistinct"]=len(set(fingerprints))==len(b["data"])
   checks[ed+":spellDetail"]=nav(ed,"spells.html#fire%20bolt_"+src,"document.querySelector('#pagecontent')?.innerText.includes('1d10')")
   count=ev("Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_"+src+"')).length")
   report["counts"][ed+":spellCount"]=count
   checks[ed+":nativeSpellCount"]=count==n
   if ed=="5R_2024" and require_translation:
    checks["2024:translatedBody"]=ev("document.querySelector('#pagecontent')?.innerText.includes('繁體中文規則') && document.querySelector('#pagecontent')?.innerText.includes('火焰箭')") is True
    checks["2024:englishOriginal"]=ev("Array.from(document.querySelectorAll('#pagecontent details')).some(d=>d.querySelector('summary')?.innerText.includes('英文原文'))") is True
    checks["2024:expandEnglishClick"]=click('#pagecontent details summary') and wait("!!document.querySelector('#pagecontent details[open]')")
   # Native pages preserve access to expanded data beyond SRD.
   for page in ("classes","backgrounds","races","feats","items","bestiary","adventures"):
    cond="document.body.innerText.includes('Fighter')&&document.body.innerText.includes('Wizard')" if page=="classes" else "document.querySelectorAll('a[href^=\"adventure.html#\"]').length>10" if page=="adventures" else "document.querySelectorAll('#listcontainer a,.ve-lst__row,.lst__row').length>5"
    checks[ed+":"+page]=nav(ed,page+".html",cond)
  checks["2024:returnHome"]=nav("5R_2024","index.html","!!document.querySelector('#five-r-edition-bar')")
  report["visibility"]=ev("({visibility:document.visibilityState,focused:document.hasFocus()})")
  report["exceptions"]=errs
  report["missing"]=list(dict.fromkeys(missing))[:50]
  report["pass"]=all(checks.values()) and not errs and not missing
  call("Page.bringToFront");ws.close()
 except Exception as e:report["error"]=str(e);report["pass"]=False
 finally:
  if headless:
   p.terminate()
   try:p.wait(timeout=5)
   except subprocess.TimeoutExpired:p.kill();p.wait()
   profile.cleanup()
 return report if headless else (report,p)
