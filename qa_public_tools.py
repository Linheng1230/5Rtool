"""Native public tool UI QA on a clean disposable browser."""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_release.py").read_text(encoding="utf8")
a=s.index('   call("Page.navigate",{"url":base})')
b=s.index('   result["errors"]=errors',a)
new=r'''
   call("Page.navigate",{"url":base})
   checks["home:tools"]=wait("!!document.querySelector('a[href=\"statgen.html\"]')&&!!document.querySelector('a[href=\"search.html\"]')")
   ev("document.querySelector('a[href=\"statgen.html\"]').click()")
   checks["statgen:loaded"]=wait("Array.from(document.querySelectorAll('button')).some(b=>b.textContent.trim()==='Point Buy')",20)
   checks["statgen:noindex"]=ev("document.querySelector('meta[name=robots]')?.content.includes('noindex')") is True
   checks["statgen:importDisabled"]=ev("!document.querySelector('button[title=\"Load from File\"],button[title=\"Copy Link\"]')") is True
   ev("Array.from(document.querySelectorAll('button')).find(b=>b.textContent.trim()==='Point Buy')?.click()")
   expr="Array.from(document.querySelectorAll('.ve-statgen-pb__ipt-budget')).filter(x=>x.getClientRects().length).map(x=>x.value).join(',')"
   checks["statgen:budget"]=wait(expr+"==='27,27'")
   ev("Array.from(document.querySelectorAll('button')).find(b=>b.textContent.trim()==='Random'&&b.getClientRects().length)?.click()")
   checks["statgen:randomSpend"]=wait(expr+"==='27,0'")
   time.sleep(1)
   call("Page.reload",{"ignoreCache":True})
   checks["statgen:reload"]=wait(expr+"==='27,0'",15)
   ev("Array.from(document.querySelectorAll('button')).find(b=>b.textContent.trim()==='Standard Array')?.click()")
   checks["statgen:array"]=wait("document.body.innerText.includes('15, 14, 13, 12, 10, 8')")
   ev("Array.from(document.querySelectorAll('button')).find(b=>b.textContent.trim()==='Roll'&&b.getClientRects().length)?.click()")
   wait("!!document.querySelector('#statgen-main button.ve-btn-primary.ve-bold')")
   ev("Array.from(document.querySelectorAll('#statgen-main button.ve-btn-primary.ve-bold')).find(b=>b.textContent.trim()==='Roll'&&b.getClientRects().length)?.click()")
   checks["statgen:rollSix"]=wait("document.querySelectorAll('.ve-statgen-rolled__disp-result').length===6&&Array.from(document.querySelectorAll('.ve-statgen-rolled__disp-result')).every(x=>parseInt(x.textContent)>=3&&parseInt(x.textContent)<=18)")
   from pathlib import Path
   dl=Path(profile)/"downloads";dl.mkdir()
   call("Browser.setDownloadBehavior",{"behavior":"allow","downloadPath":str(dl)})
   ev("document.querySelector('button[title=\\\"Save to File\\\"]')?.click()")
   fs=[]
   for _ in range(60):
    fs=list(dl.glob("*.json"))
    if fs:break
    time.sleep(.15)
   checks["statgen:export"]=bool(fs) and isinstance(json.loads(fs[0].read_text(encoding="utf-8-sig")),dict)
   call("Page.navigate",{"url":base+"statgen.html#pointbuy,%7B%22state%22%3A%7B%22pb_budget%22%3A999%7D%7D"})
   checks["statgen:rejectUrlState"]=wait("location.hash==='#pointbuy' && ("+expr+")==='27,0'",15)
   call("Page.navigate",{"url":base+"search.html?q="+__import__("urllib.parse",fromlist=["quote"]).quote("火焰箭")})
   checks["search:result"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('spells.html#fire%20bolt_xphb')&&a.innerText.includes('Fire Bolt'))",15)
   checks["search:noindex"]=ev("document.querySelector('meta[name=robots]')?.content.includes('noindex')") is True
   ev("Array.from(document.querySelectorAll('a')).find(a=>a.href.includes('spells.html#fire%20bolt_xphb')&&a.innerText.includes('Fire Bolt'))?.click()")
   checks["search:open"]=wait("location.pathname.endsWith('/spells.html')&&document.querySelector('#pagecontent')?.innerText.includes('1d10')")
   result["body"]=ev("document.body.innerText.slice(0,500)")
'''
s=s[:a]+new+s[b:]
s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"qa-public-tools-live.json" if len(sys.argv)>1 else "qa-public-tools-local.json"')
exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
