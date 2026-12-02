"""Check actual native roll tables, embedded item/spell rendering and original dice."""
from pathlib import Path
R=Path(__file__).resolve().parent
s=(R/"qa_shared_glossary.py").read_text(encoding="utf8")
a=s.index('  cases=[');b=s.index('  ws.close()',a)
new=r'''
  from urllib.parse import quote
  report=json.loads((P/"native-table-reference-report.json").read_text(encoding="utf8"))
  for row in report["mapped"]:
   kind,name,source=row["kind"],row["name"],row["source"]
   page={"table":"tables","item":"items","spell":"spells","monsterFluff":"bestiary"}[kind]
   route=name
   if kind=="monsterFluff":
    fluff=json.loads((C/"data/bestiary/fluff-bestiary-xmm.json").read_text(encoding="utf8"))["monsterFluff"]
    names={x["name"] for x in json.loads((C/"data/bestiary/bestiary-xmm.json").read_text(encoding="utf8"))["monster"] if x["source"]=="XMM"}
    route=sorted(x["name"] for x in fluff if x["name"] in names and (x["name"]==name or x.get("_copy",{}).get("name")==name))[0]
   h=quote(route.lower(),safe="!'()*~-._")+"_"+source.lower()
   nav(page+".html#"+h)
   if kind=="monsterFluff":
    checks["fluff:"+name+":tab"]=wait("Array.from(document.querySelectorAll('button')).some(b=>b.innerText.trim()==='Info'&&b.getClientRects().length)",15)
    ev("Array.from(document.querySelectorAll('button')).find(b=>b.innerText.trim()==='Info'&&b.getClientRects().length)?.click()")
   key=page+":"+name
   checks[key+":reference"]=wait("Array.from(document.querySelectorAll('#pagecontent .five-r-table-reference')).some(x=>x.querySelectorAll('.five-r-table-reference-row').length==="+str(row["rows"])+")",18)
   if not checks[key+":reference"]:
    detail[key]=ev("({url:location.href,text:document.querySelector('#pagecontent')?.textContent.slice(0,300),refs:document.querySelectorAll('#pagecontent .five-r-table-reference').length})")
    continue
   ev("Array.from(document.querySelectorAll('#pagecontent details')).filter(x=>!x.classList.contains('five-r-table-reference')&&x.querySelector('.five-r-table-reference')).forEach(x=>x.open=true)")
   ev("document.querySelector('#pagecontent .five-r-table-reference summary')?.click()")
   checks[key+":readable"]=wait("!!document.querySelector('#pagecontent .five-r-table-reference[open]') && Array.from(document.querySelectorAll('#pagecontent .five-r-table-reference-row')).some(x=>x.getClientRects().length&&/[\\u3400-\\u9fff]/.test(x.innerText))")
   checks[key+":nativeTable"]=ev("!!document.querySelector('#pagecontent table th[data-rd-isroller=true]') && !document.querySelector('#pagecontent .five-r-table-reference table')") is True
  nav("tables.html#mixing%20potions%3B%20potion%20miscibility_xdmg")
  checks["potion:originalDice"]=wait("!!document.querySelector('#pagecontent .five-r-table-reference') && !!document.querySelector('#pagecontent th[data-rd-isroller=true] [data-packed-dice]')",15)
  before=ev("document.querySelector('.out-roll')?.innerText||''")
  ev("document.querySelector('#pagecontent th[data-rd-isroller=true] [data-packed-dice]')?.click()")
  checks["potion:roll"]=wait("document.querySelector('.out-roll')?.innerText.trim().length>0 && document.querySelector('.out-roll').innerText!=="+json.dumps(before))
  nav("tables.html")
  checks["table:searchReady"]=wait("!!document.querySelector('#lst__search')&&document.querySelectorAll('#listcontainer a').length>1000",15)
  tr=next(x for x in json.loads((C/"data/generated/gendata-tables.json").read_text(encoding="utf8"))["table"] if x["name"]=="Mixing Potions; Potion Miscibility" and x["source"]=="XDMG")
  input_text("#lst__search",tr["foundryTableReference"]["nameZh"])
  checks["table:chineseSearch"]=wait("Array.from(document.querySelectorAll('#listcontainer a')).some(a=>a.getClientRects().length&&a.textContent.includes('Potion Miscibility')&&a.getAttribute('href')?.endsWith('_xdmg'))")
  nav("book.html#xdmg,6")
  checks["book:embeddedTable"]=wait("Array.from(document.querySelectorAll('.five-r-table-reference')).some(x=>x.querySelectorAll('.five-r-table-reference-row').length===8)",15)
  nav("spells.html#confusion_xphb")
  checks["confusion:held"]=wait("document.querySelector('#pagecontent')?.textContent.includes('Confusion') && !!document.querySelector('#pagecontent table') && !document.querySelector('#pagecontent .five-r-table-reference')",15)
'''
s=s[:a]+new+s[b:]
s=s.replace('P/"qa-shared-glossary.json"','P/"qa-native-table-reuse.json"')
exec(compile(s,str(R/"qa_shared_glossary.py"),"exec"),{"__file__":str(R/"qa_shared_glossary.py"),"__name__":"__main__"})
