"""Run native Chrome acceptance with full indexed DLC and reference home checks."""
from pathlib import Path
import json,threading,inspect,base64
import qa_native_visible as q
from native_preview_server import handler,PORTS,ThreadingHTTPServer
R=Path(__file__).resolve().parent
P=R/"private-data"
catalog=json.loads((P/"full-reference-native-report.json").read_text(encoding="utf8"))
src=inspect.getsource(q.run)
a='  checks["2024:returnHome"]=nav("5R_2024","index.html","!!document.querySelector(\'#five-r-edition-bar\')")'
assert a in src
extra=r'''
  checks["reference:home"]=nav("5R_2024","5rtools.html","!!document.querySelector('#reference-native-home')")
  checks["reference:groups"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__stripe-header')).map(x=>x.textContent.trim()).join('|')==='玩家專區|工具|地下城主專區'") is True
  checks["reference:visibleTiles"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__btn-page')).filter(x=>x.getClientRects().length).length===14") is True
  report["homeIcons"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__icn-page')).filter(x=>x.getClientRects().length).map(x=>({class:x.className,content:getComputedStyle(x,'::before').content,font:getComputedStyle(x).fontFamily}))")
  checks["reference:icons"]=all(x["content"] not in ("none","normal",'""') for x in report["homeIcons"])
  checks["reference:booksLink"]=click('#reference-native-library a[href="books.html"]') and wait("location.pathname.endsWith('books.html')")
  for kind in ("book","adventure"):
   expected=[k.lower() for k,v in catalog["indexedSources"].items() if v["kind"]==kind]
   checks["DLC:"+kind+"List"]=nav("5R_2024",kind+"s.html","Array.from(document.querySelectorAll('a[href^="+json.dumps(kind+".html#")+"]')).length>0")
   actual=ev("Array.from(document.querySelectorAll('a')).map(a=>a.getAttribute('href')||'').filter(h=>h.toLowerCase().startsWith("+json.dumps(kind+".html#")+")).map(h=>h.split('#')[1].split(',')[0].toLowerCase())")
   report["counts"]["DLC:"+kind]=len(set(actual))
   checks["DLC:"+kind+"AllIndexed"]=set(expected)<=set(actual)
  for code in ("XGE","TCE","FRAiF","FRHoF","EFA","LMoP","DrDe-DaS","HotB"):
   k=catalog["indexedSources"][code]["kind"]
   checks["DLC:reader:"+code]=nav("5R_2024",k+".html#"+code.lower()+",0","document.querySelector('#pagecontent')?.innerText.length>100")
  checks["reference:loot"]=nav("5R_2024","lootgen.html","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='Roll Loot')")
'''
src=src.replace(a,extra+a)
ns=dict(vars(q));ns["catalog"]=catalog
exec(compile(src,str(R/"qa_full_reference_home.py"),"exec"),ns)
servers=[]
try:
 for ed,port in PORTS.items():
  server=ThreadingHTTPServer(("127.0.0.1",port),handler(ed));servers.append(server)
  threading.Thread(target=server.serve_forever,daemon=True).start()
 result=ns["run"](PORTS,True)
 (P/"qa-full-reference-home.json").write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf8")
 print(json.dumps({"pass":result["pass"],"checks":len(result["checks"]),"failed":[k for k,v in result["checks"].items() if not v],"counts":result["counts"],"errors":result["exceptions"],"missing":result["missing"],"error":result.get("error")},ensure_ascii=True),flush=True)
 assert result["pass"]
finally:
 for s in servers:s.shutdown();s.server_close()
