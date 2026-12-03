from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_release.py").read_text(encoding="utf8").replace('OUT=ROOT/"release"','OUT=ROOT/"private-data/reference-ui"')
a=s.index('   call("Page.navigate",{"url":base})');b=s.index('   result["errors"]=errors',a)
n=r'''
   call("Page.navigate",{"url":base+"5rtools.html"})
   checks["referenceGroups"]=wait("Array.from(document.querySelectorAll('#reference-home h2')).map(x=>x.textContent).join('|')==='玩家專區|工具|地下城主專區'")
   checks["directLinks"]=ev("!!document.querySelector('#reference-home a[href=\"optionalfeatures.html\"]')&&!document.querySelector('#native-installation')&&!document.querySelector('#reference-home a[href^=\"http://127.0.0.1\"]')") is True
   ev("document.querySelector('#reference-home a[href=\"optionalfeatures.html\"]').click()")
   checks["nativeList"]=wait("document.querySelectorAll('#listcontainer .ve-lst__row').length===36",20)
   checks["nativeLabels"]=ev("document.querySelector('button[data-sort=type]').textContent==='類型'&&document.querySelector('button[data-sort=prerequisite]').textContent==='前置條件'") is True
   checks["nameAliases"]=wait("Array.from(document.querySelectorAll('#listcontainer a')).every(a=>/[\u3400-\u9fff]/.test(a.textContent))")
   ev("location.hash='agonizing%20blast_srd52'")
   checks["nativeDetail"]=wait("document.querySelector('#pagecontent')?.textContent.includes('Agonizing Blast')&&document.querySelector('#pagecontent')?.textContent.includes('Charisma')")
   checks["noindex"]=ev("document.querySelector('meta[name=robots]').content.includes('noindex')") is True
   result["visible"]=ev("document.body.innerText.slice(0,1200)")
   from urllib.parse import quote
   record=next(x for x in json.loads((OUT/"data/optionalfeatures.json").read_text(encoding="utf8"))["optionalfeature"] if x["name"]=="Agonizing Blast")
   call("Page.navigate",{"url":base+"search.html?q="+quote(record["nameZh"])})
   checks["searchFeature"]=wait("Array.from(document.querySelectorAll('a')).some(a=>a.href.includes('optionalfeatures.html#agonizing%20blast_srd52'))",15)
'''
s=s[:a]+n+s[b:]
s=s.replace('"qa-live-release.json" if len(sys.argv)>1 else "qa-local-release.json"','"private-data/qa-reference-ui-live.json" if len(sys.argv)>1 else "private-data/qa-reference-ui-local.json"')
exec(compile(s,str(R/"qa_release.py"),"exec"),{"__file__":str(R/"qa_release.py"),"__name__":"__main__"})
