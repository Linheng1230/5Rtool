"""Verify full static candidate at the actual Pages-style subpath.
Report asset failures as failures; do not hide missing content or images.
"""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_release.py").read_text(encoding="utf8").replace('OUT=ROOT/"release"','OUT=ROOT/"private-data/full-static-candidate"')
a=s.index('   call("Page.navigate",{"url":base})');b=s.index('   result["errors"]=errors',a)
n=r'''
   def nav(path,expr,t=15):
    call("Page.navigate",{"url":base+path})
    return wait("location.href.startsWith("+json.dumps(base+path.split("#")[0])+") && document.readyState==='complete' && ("+expr+")",t)
   checks["home"]=nav("5rtools.html","!!document.querySelector('#reference-native-home')")
   checks["noLocalLauncher"]=ev("!document.querySelector('#five-r-edition-bar') && !document.querySelector('a[href^=\"http://127.0.0.1\"]')") is True
   checks["groups"]=ev("Array.from(document.querySelectorAll('#reference-native-home .home__stripe-header')).map(x=>x.textContent.trim()).join('|')==='玩家專區|工具|地下城主專區'") is True
   from pathlib import Path
   import base64
   (ROOT/"private-data/full-static-home.png").write_bytes(base64.b64decode(call("Page.captureScreenshot",{"format":"png"})["result"]["data"]))
   checks["books"]=nav("books.html","document.querySelectorAll('a[href^=\"book.html#\"]').length>=61")
   checks["adventures"]=nav("adventures.html","document.querySelectorAll('a[href^=\"adventure.html#\"]').length>=98")
   for code in ("xphb","xdmg","xmm","xge","tce","fraif","frhof","efa"):
    checks["book:"+code]=nav("book.html#"+code+",0","document.querySelector('#pagecontent')?.innerText.length>100",20)
   checks["spell391"]=nav("spells.html#fire%20bolt_xphb","document.querySelector('#pagecontent')?.innerText.includes('1d10') && Array.from(document.querySelectorAll('#listcontainer a')).filter(a=>a.getAttribute('href')?.toLowerCase().endsWith('_xphb')).length===391",20)
   checks["loot"]=nav("lootgen.html","Array.from(document.querySelectorAll('button')).some(b=>b.innerText==='Roll Loot')")
   checks["classes"]=nav("classes.html","document.body.innerText.includes('Fighter') && document.body.innerText.includes('Wizard')")
   checks["monster"]=nav("bestiary.html#aboleth_xmm","document.querySelector('#pagecontent')?.innerText.includes('Aboleth')",20)
'''
s=s[:a]+n+s[b:]
s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"private-data/qa-full-static-candidate.json"')
exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
